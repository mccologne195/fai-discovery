from flask import Blueprint, Response, redirect, render_template, request, url_for

import chboot
import diskconfig
import i18n
import logs
import prefixes
import profiles
import progress
import storage
from auth import foreign_origin, https_only_redirect, require_auth

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/", methods=["GET"])
@require_auth
def dashboard(username):
    devices = storage.list_waiting_devices()
    return render_template("dashboard.html", devices=devices, username=username)


@bp.route("/approve/<mac>", methods=["GET"])
@require_auth
def approve_form(username, mac):
    device = storage.get_device(mac)
    if device is None:
        return i18n.t("errors.unknown_mac"), 404

    try:
        profile_list = profiles.load_profiles(profiles.profile_path())
        profile_error = None
    except OSError:
        profile_list = []
        profile_error = i18n.t("approve.error_profile_unreadable", path=profiles.profile_path())

    return render_template(
        "approve.html",
        device=device,
        profiles=profile_list,
        default_profile=profiles.load_default_profile(profiles.profile_path()),
        profile_error=profile_error,
        form_error=None,
        type_prefixes=prefixes.load_type_prefixes(),
        location_prefixes=prefixes.load_location_prefixes(),
        serial_suggestion=chboot.suggest_hostname_fragment(device.get("serial")),
        uuid_suggestion=chboot.suggest_hostname_fragment_from_uuid(device.get("uuid")),
        previous_hostname_suggestion=device.get("previous_hostname"),
    )


@bp.route("/approve/<mac>", methods=["POST"])
@require_auth
def approve_submit(username, mac):
    device = storage.get_device(mac)
    if device is None:
        return i18n.t("errors.unknown_mac"), 404

    try:
        profile_list = profiles.load_profiles(profiles.profile_path())
    except OSError:
        return (
            render_template(
                "approve.html",
                device=device,
                profiles=[],
                profile_error=i18n.t("approve.error_profile_unreadable", path=profiles.profile_path()),
                form_error=None,
                type_prefixes=prefixes.load_type_prefixes(),
                location_prefixes=prefixes.load_location_prefixes(),
                serial_suggestion=chboot.suggest_hostname_fragment(device.get("serial")),
                uuid_suggestion=chboot.suggest_hostname_fragment_from_uuid(device.get("uuid")),
                previous_hostname_suggestion=device.get("previous_hostname"),
            ),
            500,
        )

    hostname = request.form.get("hostname", "").strip()
    profile_name = request.form.get("profile", "")
    matching = [p for p in profile_list if p["name"] == profile_name]

    if not chboot.HOSTNAME_RE.fullmatch(hostname) or not matching:
        return (
            render_template(
                "approve.html",
                device=device,
                profiles=profile_list,
                profile_error=None,
                form_error=i18n.t("approve.error_invalid_form"),
                type_prefixes=prefixes.load_type_prefixes(),
                location_prefixes=prefixes.load_location_prefixes(),
                serial_suggestion=chboot.suggest_hostname_fragment(device.get("serial")),
                uuid_suggestion=chboot.suggest_hostname_fragment_from_uuid(device.get("uuid")),
                previous_hostname_suggestion=device.get("previous_hostname"),
            ),
            400,
        )

    classes = matching[0]["classes"]
    classes = diskconfig.classes_with_efi_variants(classes, device.get("firmware") or "")
    reboot = request.form.get("reboot") == "on"
    verbose = request.form.get("verbose") == "on"
    ok, output = chboot.run_fai_chboot(mac, classes, reboot=reboot, verbose=verbose)
    if not ok:
        return (
            render_template(
                "approve.html",
                device=device,
                profiles=profile_list,
                profile_error=None,
                form_error=i18n.t("approve.error_chboot_failed", detail=output),
                type_prefixes=prefixes.load_type_prefixes(),
                location_prefixes=prefixes.load_location_prefixes(),
                serial_suggestion=chboot.suggest_hostname_fragment(device.get("serial")),
                uuid_suggestion=chboot.suggest_hostname_fragment_from_uuid(device.get("uuid")),
                previous_hostname_suggestion=device.get("previous_hostname"),
            ),
            502,
        )

    storage.approve_device(mac, hostname, classes, username)
    return redirect(url_for("admin.dashboard"))


def _waiting_device(mac):
    device = storage.get_device(mac)
    if device is None or device["status"] != "waiting":
        return None
    return device


def _suggested_hostname(device):
    suffix = chboot.suggest_hostname_fragment(device.get("serial")) or (
        chboot.suggest_hostname_fragment_from_uuid(device.get("uuid"))
    )
    return suffix or ""


def _render_batch(rows, status=200, form_error=None, started=(), selected_profile=None, options=None):
    try:
        profile_list = profiles.load_profiles(profiles.profile_path())
        profile_error = None
    except OSError:
        profile_list = []
        profile_error = i18n.t("approve.error_profile_unreadable", path=profiles.profile_path())

    return (
        render_template(
            "approve_batch.html",
            rows=rows,
            profiles=profile_list,
            selected_profile=selected_profile or profiles.load_default_profile(profiles.profile_path()),
            profile_error=profile_error,
            form_error=form_error,
            started=started,
            options=options or {"reboot": False, "verbose": True},
            type_prefixes=prefixes.load_type_prefixes(),
            location_prefixes=prefixes.load_location_prefixes(),
        ),
        status,
    )


def _batch_row(device, hostname, error=None):
    return {
        "device": device,
        "hostname": hostname,
        "suffix": _suggested_hostname(device),
        "error": error,
    }


@bp.route("/approve-batch", methods=["GET"])
@require_auth
def approve_batch_form(username):
    macs = dict.fromkeys(chboot.normalize_mac(m) for m in request.args.getlist("mac"))
    devices = [d for d in (_waiting_device(m) for m in macs if m) if d]
    if not devices:
        return redirect(url_for("admin.dashboard"))
    return _render_batch(
        [_batch_row(d, d.get("previous_hostname") or _suggested_hostname(d)) for d in devices]
    )


@bp.route("/approve-batch", methods=["POST"])
@require_auth
def approve_batch_submit(username):
    macs = [chboot.normalize_mac(m) for m in request.form.getlist("mac")]
    hostnames = [h.strip() for h in request.form.getlist("hostname")]
    if not macs or None in macs or len(set(macs)) != len(macs) or len(macs) != len(hostnames):
        return i18n.t("batch.error_invalid_request"), 400

    # Erst alles prüfen, dann starten: bei einem Fehler wird kein Gerät angefasst.
    devices = [_waiting_device(m) for m in macs]
    if None in devices:
        still_waiting = [_batch_row(d, h) for d, h in zip(devices, hostnames) if d]
        return _render_batch(still_waiting, 409, form_error=i18n.t("batch.error_not_waiting"))

    profile_name = request.form.get("profile", "")
    options = {
        "reboot": request.form.get("reboot") == "on",
        "verbose": request.form.get("verbose") == "on",
    }
    try:
        profile_list = profiles.load_profiles(profiles.profile_path())
    except OSError:
        profile_list = []
    matching = [p for p in profile_list if p["name"] == profile_name]

    rows = []
    for device, hostname in zip(devices, hostnames):
        error = None
        if not chboot.HOSTNAME_RE.fullmatch(hostname):
            error = i18n.t("batch.error_hostname_invalid")
        elif hostnames.count(hostname) > 1:
            error = i18n.t("batch.error_hostname_duplicate")
        rows.append(_batch_row(device, hostname, error))

    if not matching or any(row["error"] for row in rows):
        return _render_batch(
            rows,
            400,
            form_error=i18n.t("batch.error_invalid_form"),
            selected_profile=profile_name,
            options=options,
        )

    started, failed = [], []
    for device, hostname in zip(devices, hostnames):
        # _EFI-Klassen hängen an der Firmware und werden je Gerät bestimmt.
        classes = diskconfig.classes_with_efi_variants(
            matching[0]["classes"], device.get("firmware") or ""
        )
        ok, output = chboot.run_fai_chboot(device["mac"], classes, **options)
        if ok:
            storage.approve_device(device["mac"], hostname, classes, username)
            started.append(hostname)
        else:
            error = i18n.t("approve.error_chboot_failed", detail=output)
            failed.append(_batch_row(device, hostname, error))

    if failed:
        return _render_batch(
            failed,
            502,
            form_error=i18n.t("batch.error_some_failed"),
            started=started,
            selected_profile=profile_name,
            options=options,
        )
    return redirect(url_for("admin.dashboard"))


@bp.route("/history", methods=["GET"])
@require_auth
def history(username):
    query = request.args.get("q", "").strip()
    installs = progress.list_active_installs()
    installing_macs = {entry["mac"] for entry in installs if entry["overall"] == "running"}
    # Das Badge muss nicht nur geloescht werden, wenn der Lauf live erwischt
    # wird, sondern auch, wenn er bereits fertig ist (ok/failed) - sonst
    # bleibt es haengen, falls niemand die Historie-Seite waehrend des
    # laufenden Installs aufgerufen hat (live beobachtet, z.B. bei manuell
    # per fai-chboot ausgeloesten Neuinstallationen).
    storage.clear_pending_reinstall(installs)
    records = storage.list_history(query=query)
    return render_template(
        "history.html", records=records, query=query, installing_macs=installing_macs
    )


@bp.route("/fleet", methods=["GET"])
@require_auth
def fleet(username):
    query = request.args.get("q", "").strip()
    records = storage.list_history(query=query)
    return render_template("fleet.html", records=records, query=query)


@bp.route("/history/<mac>/delete", methods=["POST"])
@require_auth
def history_delete(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400
    device = storage.get_device(mac)
    if device is None or device["status"] != "reboot":
        return i18n.t("errors.unknown_or_undeletable"), 404

    # PXE-Config zuerst deaktivieren: eine noch aktive Install- oder
    # Wipe-Config (fehlgeschlagene Installation, scharf geschalteter Wipe)
    # bliebe sonst ohne Eintrag in der Webkonsole liegen und wuerde das Geraet
    # beim naechsten PXE-Boot unbemerkt neu installieren bzw. loeschen.
    ok, output = chboot.run_fai_chboot_disable(mac)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    if not storage.delete_device(mac):
        return i18n.t("errors.unknown_or_undeletable"), 404
    return redirect(url_for("admin.history"))


@bp.route("/history/<mac>/wipe", methods=["POST"])
@require_auth
def history_wipe(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] != "reboot":
        return i18n.t("errors.unknown_or_not_wipeable"), 404
    if device["firmware"] not in ("bios", "uefi"):
        return i18n.t("errors.firmware_unknown"), 400

    ok, output = chboot.run_fai_chboot_wipe(mac)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    storage.set_pending_action(mac, "wipe")
    return redirect(url_for("admin.history"))


@bp.route("/history/<mac>/reset-pxe", methods=["POST"])
@require_auth
def history_reset_pxe(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] != "reboot":
        return i18n.t("errors.unknown_or_not_wipeable"), 404

    ok, output = chboot.run_fai_chboot_disable(mac)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    storage.set_pending_action(mac, None)
    return redirect(url_for("admin.history"))


@bp.route("/history/<mac>/reinstall", methods=["POST"])
@require_auth
def history_reinstall(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] != "reboot":
        return i18n.t("errors.unknown_or_not_reinstallable"), 404

    ok, output = chboot.run_fai_chboot_discovery(mac)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    # Ueberschreibt dieselbe PXE-Konfigdatei wie ein zuvor ausgeloester Wipe -
    # ein noch angezeigtes "Wartet auf sicheres Loeschen" waere ab hier falsch.
    storage.set_pending_action(mac, None)
    storage.mark_reinstalling(mac)
    return redirect(url_for("admin.history"))


@bp.route("/history/<mac>/reinstall-same", methods=["POST"])
@require_auth
def history_reinstall_same(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] != "reboot":
        return i18n.t("errors.unknown_or_not_reinstallable"), 404

    ok, output = chboot.run_fai_chboot(mac, device["classes"], reboot=True, verbose=True)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    storage.approve_device(mac, device["hostname"], device["classes"], username)
    previous_run = logs.find_latest_install_dir(logs.log_dir(), device["hostname"])
    storage.set_pending_action(mac, "reinstall", previous_run.name if previous_run else None)
    return redirect(url_for("admin.history"))


@bp.route("/history/<mac>/cancel-reinstall", methods=["POST"])
@require_auth
def history_cancel_reinstall(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    pending = device is not None and (
        device["status"] == "reinstalling"
        or (device["status"] == "reboot" and device["pending_action"] == "reinstall")
    )
    if not pending:
        return i18n.t("errors.unknown_or_not_cancellable"), 404
    if mac in progress.running_macs():
        return i18n.t("errors.install_running"), 409

    # PXE-Config zuerst deaktivieren, DB erst bei Erfolg zuruecksetzen (wie bei
    # /discard): sonst sieht der Eintrag aufgeraeumt aus, das Geraet wuerde aber
    # weiter in die Neuinstallation booten.
    ok, output = chboot.run_fai_chboot_disable(mac)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    storage.cancel_reinstall(mac)
    return redirect(url_for("admin.history"))


@bp.route("/history/<mac>/abort-install", methods=["POST"])
@require_auth
def history_abort_install(username, mac):
    # Ausweg fuer eine Installation, die als "laeuft" angezeigt wird, aber
    # haengt oder fehlgeschlagen ist: FAI meldet dann nie "TASKEND reboot",
    # der Eintrag bliebe fuer immer ohne Buttons (kein "PXE zuruecksetzen",
    # kein "Neuinstallation abbrechen" - letzteres gibt es bei der ersten
    # Installation eines Geraets ohnehin nicht).
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] not in ("reboot", "reinstalling"):
        return i18n.t("errors.unknown_or_not_abortable"), 404
    running = [
        entry
        for entry in progress.list_active_installs()
        if entry["mac"] == mac and entry["overall"] == "running"
    ]
    if not running:
        return i18n.t("errors.unknown_or_not_abortable"), 404

    # PXE-Config zuerst deaktivieren, DB erst bei Erfolg zuruecksetzen (wie bei
    # cancel-reinstall): sonst startet der naechste PXE-Boot dieselbe
    # Installation erneut.
    ok, output = chboot.run_fai_chboot_disable(mac)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    storage.abort_install(mac, running[0]["fingerprint"])
    return redirect(url_for("admin.history"))


@bp.route("/history/<mac>/logs", methods=["GET"])
@require_auth
def history_logs(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] not in ("reboot", "reinstalling"):
        return i18n.t("errors.unknown_or_no_logs"), 404

    install_dir = logs.find_latest_install_dir(logs.log_dir(), device["hostname"])
    if install_dir is None:
        return i18n.t("errors.unknown_or_no_logs"), 404

    log_data = logs.read_install_log(install_dir)
    return render_template(
        "logs.html",
        device=device,
        run_label=install_dir.name,
        log_data=log_data,
    )


@bp.route("/history/<mac>/logs/full", methods=["GET"])
@require_auth
def history_logs_full(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] not in ("reboot", "reinstalling"):
        return i18n.t("errors.unknown_or_no_logs"), 404

    install_dir = logs.find_latest_install_dir(logs.log_dir(), device["hostname"])
    if install_dir is None:
        return i18n.t("errors.unknown_or_no_logs"), 404

    fai_log_path = install_dir / "fai.log"
    if not fai_log_path.is_file():
        return i18n.t("errors.unknown_or_no_logs"), 404

    return Response(fai_log_path.read_text(errors="replace"), mimetype="text/plain")


@bp.route("/discard/<mac>", methods=["POST"])
@require_auth
def discard(username, mac):
    if not chboot.MAC_RE.fullmatch(mac):
        return i18n.t("errors.invalid_mac"), 400

    device = storage.get_device(mac)
    if device is None or device["status"] != "waiting":
        return i18n.t("errors.unknown_or_undiscardable"), 404

    ok, output = chboot.run_fai_chboot_disable(mac)
    if not ok:
        return i18n.t("errors.chboot_failed", detail=output), 502

    storage.discard_waiting_device(mac)
    return redirect(url_for("admin.dashboard"))


@bp.route("/logout", methods=["GET", "POST"])
def logout():
    # HTTP Basic Auth kennt kein serverseitiges Abmelden: der Browser schickt die
    # gemerkten Zugangsdaten bei jedem Request mit. Antwortet der Server auf einen
    # Request MIT Zugangsdaten mit 401, verwirft der Browser sie (Firefox, Chrome)
    # und fragt neu - "Abbrechen" im Dialog zeigt dann diese Abmelde-Seite. Ohne
    # Zugangsdaten (schon abgemeldet) gibt es 200. Bewusst ohne require_auth.
    response = https_only_redirect()
    if response is not None:
        return response
    if foreign_origin():
        return "Anfrage von fremder Seite abgelehnt", 403
    page = render_template("logout.html")
    if request.authorization is not None:
        return page, 401, {"WWW-Authenticate": 'Basic realm="fai-discovery"'}
    return page


@bp.route("/help", methods=["GET"])
@require_auth
def help_page(username):
    return render_template("help.html")


@bp.route("/discovery", methods=["GET"])
@require_auth
def discovery_form(username):
    return render_template("discovery.html", results=None, form_error=None)


@bp.route("/discovery", methods=["POST"])
@require_auth
def discovery_submit(username):
    raw = request.form.get("macs", "")
    candidates = [item.strip() for item in raw.split(",")]
    candidates = [item for item in candidates if item]

    if not candidates:
        return (
            render_template(
                "discovery.html",
                results=None,
                form_error=i18n.t("discovery.error_no_macs"),
            ),
            400,
        )

    seen = set()
    results = []
    for original in candidates:
        normalized = chboot.normalize_mac(original)
        if normalized is None:
            results.append({"mac": original, "ok": False, "message": i18n.t("discovery.error_invalid_mac")})
            continue
        if normalized in seen:
            continue
        seen.add(normalized)
        existing = storage.get_device(normalized)
        if existing is not None and existing["status"] != "discarded":
            results.append({
                "mac": normalized,
                "ok": False,
                "message": i18n.t("discovery.error_already_registered", status=existing["status"]),
            })
            continue
        ok, output = chboot.run_fai_chboot_discovery(normalized)
        results.append({"mac": normalized, "ok": ok, "message": output})

    return render_template("discovery.html", results=results, form_error=None)


@bp.route("/progress", methods=["GET"])
@require_auth
def progress_view(username):
    installs = progress.list_active_installs()
    return render_template("progress.html", installs=installs, username=username)
