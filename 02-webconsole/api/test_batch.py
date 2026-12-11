"""Sammelfreigabe: mehrere wartende Geräte mit gleichen Parametern freigeben."""
import pytest

import chboot
import diskconfig
import storage
from test_admin import AUTH_HEADERS, client  # noqa: F401  (client ist eine Fixture)

MAC_A = "aa:bb:cc:dd:ee:01"
MAC_B = "aa:bb:cc:dd:ee:02"
PROFILE = "Debian 13 + EXT4 System"


@pytest.fixture
def two_devices(client):  # noqa: F811
    storage.register_device(MAC_A, "1.1.1.1", "cpu", "8", "256G", serial="PF000001", firmware="uefi")
    storage.register_device(MAC_B, "1.1.1.2", "cpu", "8", "256G", serial="PF000002", firmware="bios")
    return client


@pytest.fixture
def chboot_calls(monkeypatch):
    calls = []

    def fake(mac, classes, reboot=False, verbose=True):
        calls.append({"mac": mac, "classes": classes, "reboot": reboot, "verbose": verbose})
        return True, ""

    monkeypatch.setattr(chboot, "run_fai_chboot", fake)
    return calls


def submit(client, macs, hostnames, profile=PROFILE, **extra):
    data = {"mac": macs, "hostname": hostnames, "profile": profile}
    data.update(extra)
    return client.post("/admin/approve-batch", data=data, headers=AUTH_HEADERS)


def test_batch_requires_auth(client):  # noqa: F811
    assert client.get("/admin/approve-batch").status_code == 401
    assert client.post("/admin/approve-batch").status_code == 401


def test_batch_rejects_foreign_origin(two_devices, chboot_calls):
    resp = two_devices.post(
        "/admin/approve-batch",
        data={"mac": [MAC_A], "hostname": ["a"], "profile": PROFILE},
        headers={**AUTH_HEADERS, "Origin": "https://evil.example.com"},
    )
    assert resp.status_code == 403
    assert chboot_calls == []


def test_dashboard_offers_selection_from_two_devices(two_devices):
    body = two_devices.get("/admin/", headers=AUTH_HEADERS).get_data(as_text=True)
    assert body.count('class="batch-check"') == 2
    assert 'id="batch-form"' in body


def test_dashboard_has_no_selection_for_single_device(client):  # noqa: F811
    storage.register_device(MAC_A, "1.1.1.1", "cpu", "8", "256G")
    body = client.get("/admin/", headers=AUTH_HEADERS).get_data(as_text=True)
    assert 'class="batch-check"' not in body


def test_batch_form_lists_selected_devices_with_hostname_suggestions(two_devices):
    resp = two_devices.get(f"/admin/approve-batch?mac={MAC_A}&mac={MAC_B}", headers=AUTH_HEADERS)
    body = resp.get_data(as_text=True)
    assert resp.status_code == 200
    assert MAC_A in body and MAC_B in body
    assert 'value="pf000001"' in body and 'value="pf000002"' in body
    assert PROFILE in body


def test_batch_form_skips_devices_that_are_not_waiting(two_devices):
    storage.approve_device(MAC_B, "schon-weg", "FAIBASE", "admin")
    body = two_devices.get(
        f"/admin/approve-batch?mac={MAC_A}&mac={MAC_B}&mac=unsinn", headers=AUTH_HEADERS
    ).get_data(as_text=True)
    assert MAC_A in body
    assert MAC_B not in body


def test_batch_form_without_selection_redirects_to_dashboard(two_devices):
    resp = two_devices.get("/admin/approve-batch", headers=AUTH_HEADERS)
    assert resp.status_code == 302
    assert resp.headers["Location"].endswith("/admin/")


def test_batch_approves_all_with_same_parameters(two_devices, chboot_calls):
    resp = submit(two_devices, [MAC_A, MAC_B], ["nb-eins", "nb-zwei"], reboot="on")

    assert resp.status_code == 302
    assert [c["mac"] for c in chboot_calls] == [MAC_A, MAC_B]
    assert all(c["reboot"] is True and c["verbose"] is False for c in chboot_calls)
    assert storage.get_device(MAC_A)["hostname"] == "nb-eins"
    assert storage.get_device(MAC_B)["hostname"] == "nb-zwei"
    assert storage.get_status(MAC_A) == storage.get_status(MAC_B) == "reboot"


def test_batch_determines_efi_classes_per_device(two_devices, chboot_calls, monkeypatch):
    monkeypatch.setattr(
        diskconfig, "classes_with_efi_variants", lambda classes, firmware: f"{classes} FW_{firmware}"
    )
    submit(two_devices, [MAC_A, MAC_B], ["nb-eins", "nb-zwei"])

    assert chboot_calls[0]["classes"].endswith("FW_uefi")
    assert chboot_calls[1]["classes"].endswith("FW_bios")


@pytest.mark.parametrize(
    "hostnames",
    [["nb-gleich", "nb-gleich"], ["nb-gut", "Nicht Gültig"], ["nb-gut", ""]],
)
def test_batch_starts_nothing_if_any_hostname_is_bad(two_devices, chboot_calls, hostnames):
    resp = submit(two_devices, [MAC_A, MAC_B], hostnames)

    assert resp.status_code == 400
    assert chboot_calls == []
    assert storage.get_status(MAC_A) == "waiting"
    # Eingaben bleiben erhalten
    assert f'value="{hostnames[0]}"' in resp.get_data(as_text=True)


def test_batch_starts_nothing_without_valid_profile(two_devices, chboot_calls):
    resp = submit(two_devices, [MAC_A, MAC_B], ["nb-eins", "nb-zwei"], profile="gibt es nicht")

    assert resp.status_code == 400
    assert chboot_calls == []


def test_batch_starts_nothing_if_a_device_is_no_longer_waiting(two_devices, chboot_calls):
    storage.approve_device(MAC_B, "anderer-admin", "FAIBASE", "admin")

    resp = submit(two_devices, [MAC_A, MAC_B], ["nb-eins", "nb-zwei"])

    assert resp.status_code == 409
    assert chboot_calls == []
    assert storage.get_device(MAC_B)["hostname"] == "anderer-admin"


@pytest.mark.parametrize(
    "macs,hostnames",
    [([], []), ([MAC_A, MAC_B], ["nur-einer"]), ([MAC_A, MAC_A], ["a", "b"]), (["unsinn"], ["a"])],
)
def test_batch_rejects_malformed_requests(two_devices, chboot_calls, macs, hostnames):
    resp = submit(two_devices, macs, hostnames)

    assert resp.status_code == 400
    assert chboot_calls == []


def test_batch_continues_after_a_failed_device(two_devices, monkeypatch):
    monkeypatch.setattr(
        chboot,
        "run_fai_chboot",
        lambda mac, classes, reboot=False, verbose=True: (mac != MAC_A, "fai-chboot kaputt"),
    )

    resp = submit(two_devices, [MAC_A, MAC_B], ["nb-eins", "nb-zwei"])
    body = resp.get_data(as_text=True)

    assert resp.status_code == 502
    assert storage.get_status(MAC_A) == "waiting"
    assert storage.get_status(MAC_B) == "reboot"
    assert "fai-chboot kaputt" in body
    assert "nb-zwei" in body  # als gestartet gemeldet
    # nur das fehlgeschlagene Gerät steht noch im Formular
    assert f'name="mac" value="{MAC_A}"' in body
    assert f'name="mac" value="{MAC_B}"' not in body
