# fai-discovery

Preboot discovery and zero-touch provisioning workflow for
[FAI](https://fai-project.org/) (Fully Automatic Installation): unknown
machines register themselves with a web console at PXE boot time, an
admin assigns a hostname and FAI classes and approves the actual
installation — no prior inventory or manually maintained MAC lists
required.

## Features

- **Web console** with an overview of all waiting machines (hardware
  data, IP, firmware type), an approval form, history and simple
  HTTP Basic Auth
- **Hostname suggestions**: configurable type/location prefixes
  (e.g. `NB-K-...` for a notebook in Cologne) plus a suggestion
  derived from the serial number or hardware UUID
- **Automatic UEFI detection**: automatically picks the matching
  `_EFI` variant of the chosen `disk_config` class when approving, if
  one exists — no manual switching between BIOS/UEFI layouts needed
- **Live installation progress**: real-time FAI task status for every
  running installation, similar to the original `fai-monitor-gui` but
  built into the web console — matched by MAC address, so it stays
  correct even before a hostname is assigned
- **Optional PXE boot menu** for unknown machines ("Boot from local disk" or
  "Discover this device"); machines that are already in the history skip it
  and boot from disk straight away — see
  [PXE boot menu](docs/installation-webconsole.md#10-pxe-boot-menu-for-unknown-machines-optional).
  UEFI clients need `fai/efi64/syslinux.efi` as DHCP boot file; a server
  installed from the FAI DVD still hands out `fai/syslinux.efi` and has to be
  changed
- **CLI fallback** to the web console for approvals without a browser
- **Portable setup script** (`install.sh`) for the initial setup on a
  new FAI server
- **Bilingual UI** (German/English), switchable via a single config
  variable — see [Configuration](#configuration) below

## Batch approval

Several machines booting at the same time? Tick them on the dashboard and approve
them in one step: one profile and one set of options for all, only the hostname
differs. Hostnames are pre-filled from the serial number or UUID, and UEFI/BIOS
is still detected per device.

![Select devices](docs/images-en/04a-Dashboard-Batch-Selection-en.png)
![Batch approval](docs/images-en/06a-Batch-Approval-en.png)

## Requirements

- A running FAI server (`fai-server`/`fai-client`/`fai-quickstart`,
  Debian/Ubuntu) with a working base PXE setup
- A DHCP server with ISC-dhcpd-compatible PXE boot options
  (`next-server`/`filename`) and a DNS server for dynamic updates of
  hostname and IP, e.g. [Technitium DNS](https://technitium.com/dns/)
- Python 3 with Flask for the web console
- Example Debian:
```bash
  apt-get install python3-flask
```

fai-discovery does **not** require any particular configuration
management tool — see [`docs/architecture.md`](docs/architecture.md).

## Quickstart

```bash
curl -fsSL https://raw.githubusercontent.com/mccologne195/fai-discovery/main/install.sh -o install.sh
less install.sh   # review before running
sudo bash install.sh
```

If you don't want to run someone else's script via `curl | bash` for
security reasons, the full manual walkthrough is in
[`docs/installation-manual.md`](docs/installation-manual.md).

## Configuration

All web console behavior is controlled through
`/etc/fai-discovery/site.conf` (read via systemd `EnvironmentFile=` —
restart the service after any change). The most notable variable:

| Variable | Required | Meaning |
|---|---|---|
| `FAI_DISCOVERY_LANGUAGE` | no | UI language: `de` or `en`. Missing or any other value falls back to German (the original default). |

See [`docs/installation-webconsole.md`](docs/installation-webconsole.md)
for the complete list of variables (profile file, internal URL, NFS
root, hostname-prefix lists, disk-config directory, language).

## Documentation

| File | Content |
|---|---|
| [`HOWTO-new-faiserver.md`](HOWTO-new-faiserver.md) | **Start here for a new server:** prerequisites (e.g. config space without Git), `install.sh`, updating, troubleshooting |
| [`docs/architecture.md`](docs/architecture.md) | Overall flow, which component runs where |
| [`docs/installation-discovery-client.md`](docs/installation-discovery-client.md) | PXE boot hook (`01-discovery-client/`) |
| [`docs/installation-webconsole.md`](docs/installation-webconsole.md) | Web console (`02-webconsole/`), admin accounts, `site.conf` |
| [`docs/installation-fai-configspace.md`](docs/installation-fai-configspace.md) | Hostname resolution during installation (`03-fai-configspace/`) |
| [`docs/installation-portable-setup.md`](docs/installation-portable-setup.md) | `install.sh` in detail |
| [`docs/installation-manual.md`](docs/installation-manual.md) | All steps done manually, without running `install.sh` |
| [`docs/fetch-shredos-kernel.md`](docs/fetch-shredos-kernel.md) | `fetch-shredos-kernel.sh`, provisions the kernel for "Securely wipe (ShredOS)" |
| [`HOWTO-eng-https.md`](HOWTO-eng-https.md) | Web console over HTTPS with Caddy: ACME (e.g. step-ca), Caddy's own CA or your own certificate ([German](HOWTO-https.md)) |
| [`08-installationsraum/README.md`](08-installationsraum/README.md) | All-in-one FAI server for an isolated installation room: FAI + fai-discovery + `dnsmasq` (DHCP and DNS) on a fresh Debian (German) |
| [`docs/images-en`](docs/images-en) | Screenshots (English UI) |

## License

[GPL-3.0](LICENSE)
