import os

LANGUAGE_ENV = "FAI_DISCOVERY_LANGUAGE"
DEFAULT_LANGUAGE = "de"
SUPPORTED_LANGUAGES = {"de", "en"}

TRANSLATIONS = {
    "nav.dashboard": {"de": "Dashboard", "en": "Dashboard"},
    "nav.history": {"de": "Historie", "en": "History"},
    "nav.fleet": {"de": "Fleet", "en": "Fleet"},
    "nav.discovery": {"de": "Discovery", "en": "Discovery"},
    "nav.help": {"de": "Hilfe", "en": "Help"},
    "nav.logout": {"de": "Abmelden", "en": "Log out"},
    "logout.title": {"de": "Abgemeldet – fai-discovery", "en": "Logged out – fai-discovery"},
    "logout.heading": {"de": "Abgemeldet", "en": "Logged out"},
    "logout.text": {
        "de": (
            "Du wurdest abgemeldet. Falls der Browser nach einem Passwort fragt, "
            "auf „Abbrechen“ klicken. Zum Schutz bei fremdem Zugriff den Browser "
            "danach komplett schließen."
        ),
        "en": (
            "You have been logged out. If the browser asks for a password, "
            "click “Cancel”. If someone else may use this computer, "
            "close the browser completely afterwards."
        ),
    },
    "logout.login_again": {"de": "Erneut anmelden", "en": "Log in again"},
    "fontsize.aria_label": {"de": "Textgröße", "en": "Text size"},
    "footer.version_unknown": {"de": "unbekannt", "en": "unknown"},

    "dashboard.title": {"de": "Dashboard – fai-discovery", "en": "Dashboard – fai-discovery"},
    "dashboard.heading": {"de": "Wartende Geräte", "en": "Waiting devices"},
    "dashboard.search_placeholder": {
        "de": "Suche nach MAC oder Hostname …",
        "en": "Search by MAC or hostname …",
    },
    "dashboard.since": {"de": "seit", "en": "since"},
    "dashboard.approve_button": {"de": "Freigeben", "en": "Approve"},
    "dashboard.discard_confirm": {
        "de": (
            "Gerät {mac} wirklich stoppen/löschen?\n\n"
            "Deaktiviert die PXE-Boot-Konfiguration (kein erneutes Discovery-Booten) "
            "und entfernt den Eintrag aus dieser Liste. Bereits laufende "
            "Discovery-Sessions werden dadurch nicht sofort unterbrochen."
        ),
        "en": (
            "Really stop/delete device {mac}?\n\n"
            "Disables the PXE boot configuration (no further discovery boot) "
            "and removes the entry from this list. Already-running discovery "
            "sessions are not interrupted immediately by this."
        ),
    },
    "batch.select_label": {"de": "Auswählen", "en": "Select"},
    "batch.select_all": {"de": "Alle auswählen", "en": "Select all"},
    "batch.button": {"de": "Gemeinsam installieren", "en": "Install together"},
    "batch.hint": {
        "de": "Ab zwei angekreuzten Geräten: gleiche Einstellungen für alle, nur der Hostname je Gerät.",
        "en": "Tick two or more devices: same settings for all, only the hostname differs.",
    },
    "batch.title": {"de": "Sammelfreigabe – fai-discovery", "en": "Batch approval – fai-discovery"},
    "batch.heading": {"de": "Sammelfreigabe: {count} Geräte", "en": "Batch approval: {count} devices"},
    "batch.prefix_hint": {
        "de": "Setzt alle Hostnamen neu aus Typ, Standort und Seriennummer (bzw. UUID) zusammen.",
        "en": "Rebuilds all hostnames from type, location and serial number (or UUID).",
    },
    "batch.apply_prefix": {"de": "Auf alle Namen anwenden", "en": "Apply to all names"},
    "batch.device_column": {"de": "Gerät", "en": "Device"},
    "batch.submit_button": {"de": "Installationen starten", "en": "Start installations"},
    "batch.confirm": {
        "de": "Diese Geräte jetzt installieren? Die Festplatten werden überschrieben.",
        "en": "Install these devices now? Their disks will be overwritten.",
    },
    "batch.cancel": {"de": "Abbrechen", "en": "Cancel"},
    "batch.started": {"de": "Bereits freigegeben: {hostnames}", "en": "Already approved: {hostnames}"},
    "batch.error_invalid_request": {"de": "Ungültige Anfrage", "en": "Invalid request"},
    "batch.error_not_waiting": {
        "de": "Mindestens ein Gerät wartet nicht mehr auf Freigabe. Es wurde nichts gestartet.",
        "en": "At least one device is no longer waiting. Nothing was started.",
    },
    "batch.error_invalid_form": {
        "de": "Bitte Profil und Hostnamen prüfen. Es wurde nichts gestartet.",
        "en": "Please check profile and hostnames. Nothing was started.",
    },
    "batch.error_hostname_invalid": {
        "de": "Ungültiger Hostname (Kleinbuchstaben, Ziffern, Bindestrich)",
        "en": "Invalid hostname (lowercase letters, digits, hyphen)",
    },
    "batch.error_hostname_duplicate": {"de": "Hostname doppelt vergeben", "en": "Duplicate hostname"},
    "batch.error_some_failed": {
        "de": "Nicht alle Geräte konnten freigegeben werden.",
        "en": "Not all devices could be approved.",
    },
    "dashboard.discard_button": {"de": "Stop/Löschen", "en": "Stop/Delete"},
    "dashboard.empty": {
        "de": "Aktuell wartet kein Gerät auf Freigabe.",
        "en": "No device is currently waiting for approval.",
    },

    "history.title": {"de": "Historie – fai-discovery", "en": "History – fai-discovery"},
    "history.heading": {"de": "Freigabe-Historie", "en": "Approval history"},
    "history.search_placeholder": {
        "de": "Suche nach MAC, Hostname, Profil, Seriennummer, UUID oder Admin …",
        "en": "Search by MAC, hostname, profile, serial number, UUID or admin …",
    },
    "history.search_button": {"de": "Suchen", "en": "Search"},
    "history.col_mac": {"de": "MAC", "en": "MAC"},
    "history.col_hostname": {"de": "Hostname", "en": "Hostname"},
    "history.col_profile": {"de": "Profil", "en": "Profile"},
    "history.col_approved_by": {"de": "Freigegeben von", "en": "Approved by"},
    "history.col_approved_at": {"de": "Am", "en": "On"},
    "history.delete_confirm": {
        "de": "Eintrag für {mac} wirklich löschen?\n\nHinweis: Nur nach Abschluss der Installation löschen!",
        "en": "Really delete the entry for {mac}?\n\nNote: only delete after the installation has finished!",
    },
    "history.delete_button": {"de": "Löschen", "en": "Delete"},
    "history.wipe_confirm": {
        "de": (
            "!! ACHTUNG !! Festplatte von {mac} ({hostname}) unwiderruflich löschen?\n\n"
            "Das Gerät startet beim nächsten Netzwerkboot ShredOS statt des "
            "normalen Systems und beginnt dort die Festplatte sicher zu "
            "überschreiben. ALLE Daten auf dem Gerät gehen dabei UNWIEDERBRINGLICH "
            "verloren. Diese Aktion kann nicht rückgängig gemacht werden — nur "
            "fortfahren, wenn das wirklich beabsichtigt ist."
        ),
        "en": (
            "!! WARNING !! Irrevocably erase the disk of {mac} ({hostname})?\n\n"
            "On its next network boot the device will start ShredOS instead of "
            "the normal system and begin securely overwriting the disk. ALL "
            "data on the device will be UNRECOVERABLY lost. This action cannot "
            "be undone — only proceed if this is really intended."
        ),
    },
    "history.wipe_button": {"de": "Sicher löschen (PXE)", "en": "Secure erase (PXE)"},
    "history.wipe_unavailable_title": {
        "de": "Firmware-Typ unbekannt — sicheres Löschen nicht möglich",
        "en": "Firmware type unknown — secure erase not possible",
    },
    "history.reset_pxe_confirm": {
        "de": (
            "PXE-Boot-Konfiguration für {mac} auf Normalzustand zurücksetzen?\n\n"
            "Nur nötig, falls zuvor \"Sicher löschen (PXE)\" aktiviert wurde, "
            "aber (noch) nicht tatsächlich gebootet wurde."
        ),
        "en": (
            "Reset the PXE boot configuration for {mac} back to normal?\n\n"
            "Only needed if \"Secure erase (PXE)\" was activated before but "
            "the device has not (yet) actually booted into it."
        ),
    },
    "history.reset_pxe_button": {"de": "PXE zurücksetzen", "en": "Reset PXE"},
    "history.reinstall_confirm": {
        "de": (
            "Gerät {mac} wirklich neu installieren?\n\n"
            "Versetzt das Gerät zurück in den Discovery-Modus. Beim nächsten "
            "PXE-Boot erscheint es wieder im Dashboard und wartet auf erneute "
            "Freigabe."
        ),
        "en": (
            "Really reinstall device {mac}?\n\n"
            "Puts the device back into discovery mode. On its next PXE boot it "
            "reappears on the dashboard and waits for approval again."
        ),
    },
    "history.reinstall_button": {
        "de": "Mit Menü",
        "en": "With menu",
    },
    "history.reinstall_same_confirm": {
        "de": (
            "Gerät {mac} wirklich sofort mit demselben Profil neu installieren?\n\n"
            "Startet direkt dieselbe Installation erneut (Hostname/Profil bleiben "
            "gleich), kein Umweg über Discovery/Freigabe. Das Gerät startet nach "
            "der Installation automatisch neu."
        ),
        "en": (
            "Really reinstall device {mac} immediately with the same profile?\n\n"
            "Directly re-runs the same installation (hostname/profile stay the "
            "same), no detour via discovery/approval. The device reboots "
            "automatically after the installation."
        ),
    },
    "history.reinstall_same_button": {"de": "Reinstall", "en": "Reinstall"},
    "history.cancel_reinstall_confirm": {
        "de": (
            "Neuinstallation für {mac} abbrechen?\n\n"
            "Die PXE-Konfiguration wird deaktiviert, das Gerät bootet danach "
            "wieder von der lokalen Platte."
        ),
        "en": (
            "Cancel the reinstall for {mac}?\n\n"
            "The PXE configuration is disabled; the device will boot from its "
            "local disk again."
        ),
    },
    "history.cancel_reinstall_button": {"de": "Neuinstallation abbrechen", "en": "Cancel reinstall"},
    "history.abort_install_confirm": {
        "de": (
            "Installation für {mac} als abgebrochen markieren?\n\n"
            "Nur verwenden, wenn die Installation hängt oder fehlgeschlagen ist. "
            "Die PXE-Konfiguration wird deaktiviert, das Gerät startet beim "
            "nächsten PXE-Boot keine Installation mehr. Eine am Gerät tatsächlich "
            "noch laufende Installation wird dadurch nicht gestoppt."
        ),
        "en": (
            "Mark the installation for {mac} as aborted?\n\n"
            "Use this only if the installation hangs or has failed. The PXE "
            "configuration is disabled; the device no longer starts an "
            "installation on its next PXE boot. An installation that is still "
            "running on the device is not stopped by this."
        ),
    },
    "history.abort_install_button": {"de": "Installation abbrechen", "en": "Abort installation"},
    "history.action_pending_label": {"de": "Wird ausgelöst …", "en": "Triggering …"},
    "history.logs_button": {"de": "Logs", "en": "Logs"},
    "history.status_reinstalling": {
        "de": "Wartet auf Neuinstallation",
        "en": "Waiting for reinstall",
    },
    "history.status_installing": {
        "de": "Installation läuft",
        "en": "Installing",
    },
    "history.status_wipe_armed": {
        "de": "Wartet auf sicheres Löschen (ShredOS)",
        "en": "Waiting for secure erase (ShredOS)",
    },
    "history.no_results": {
        "de": "Keine Treffer für „{query}\".",
        "en": 'No results for "{query}".',
    },
    "history.no_entries": {"de": "Noch keine Freigaben.", "en": "No approvals yet."},

    "fleet.title": {"de": "Fleet – fai-discovery", "en": "Fleet – fai-discovery"},
    "fleet.heading": {"de": "Fleet-Übersicht", "en": "Fleet overview"},
    "fleet.search_placeholder": {
        "de": "Suche nach MAC, Hostname, Profil, Seriennummer, UUID oder Admin …",
        "en": "Search by MAC, hostname, profile, serial number, UUID or admin …",
    },
    "fleet.search_button": {"de": "Suchen", "en": "Search"},
    "fleet.col_mac": {"de": "MAC", "en": "MAC"},
    "fleet.col_hostname": {"de": "Hostname", "en": "Hostname"},
    "fleet.col_ip": {"de": "IP", "en": "IP"},
    "fleet.col_cpu": {"de": "CPU", "en": "CPU"},
    "fleet.col_ram": {"de": "RAM", "en": "RAM"},
    "fleet.col_disk": {"de": "Disk", "en": "Disk"},
    "fleet.col_uuid": {"de": "UUID", "en": "UUID"},
    "fleet.col_serial": {"de": "Seriennummer", "en": "Serial number"},
    "fleet.col_firmware": {"de": "Firmware", "en": "Firmware"},
    "fleet.col_profile": {"de": "Profil", "en": "Profile"},
    "fleet.col_approved_at": {"de": "Installiert am", "en": "Installed on"},
    "fleet.no_results": {
        "de": "Keine Treffer für „{query}\".",
        "en": 'No results for "{query}".',
    },
    "fleet.no_entries": {"de": "Noch keine installierten Geräte.", "en": "No installed devices yet."},

    "discovery.title": {
        "de": "Discovery-Modus auslösen – fai-discovery",
        "en": "Trigger discovery mode – fai-discovery",
    },
    "discovery.heading": {"de": "Discovery-Modus auslösen", "en": "Trigger discovery mode"},
    "discovery.description": {
        "de": (
            "Ein oder mehrere noch nicht registrierte Geräte per MAC-Adresse "
            "gezielt in den Discovery-Modus versetzen."
        ),
        "en": (
            "Explicitly put one or more not-yet-registered devices into "
            "discovery mode by MAC address."
        ),
    },
    "discovery.macs_label": {
        "de": "MAC-Adressen (kommagetrennt)",
        "en": "MAC addresses (comma-separated)",
    },
    "discovery.submit_button": {"de": "Discovery starten", "en": "Start discovery"},
    "discovery.col_mac": {"de": "MAC", "en": "MAC"},
    "discovery.col_status": {"de": "Status", "en": "Status"},
    "discovery.col_message": {"de": "Meldung", "en": "Message"},
    "discovery.status_ok": {"de": "OK", "en": "OK"},
    "discovery.status_error": {"de": "Fehler", "en": "Error"},
    "discovery.error_no_macs": {
        "de": "Bitte mindestens eine MAC-Adresse eingeben.",
        "en": "Please enter at least one MAC address.",
    },
    "discovery.error_invalid_mac": {
        "de": "ungültiges MAC-Format",
        "en": "invalid MAC format",
    },
    "discovery.error_already_registered": {
        "de": (
            "Gerät ist bereits registriert (Status: {status}) — Discovery-Trigger "
            "nur für unregistrierte Geräte."
        ),
        "en": (
            "Device is already registered (status: {status}) — discovery trigger "
            "only works for unregistered devices."
        ),
    },

    "approve.title": {"de": "Freigeben {mac} – fai-discovery", "en": "Approve {mac} – fai-discovery"},
    "approve.heading": {"de": "Gerät freigeben: {mac}", "en": "Approve device: {mac}"},
    "approve.error_profile_unreadable": {
        "de": "Profil-Datei nicht lesbar: {path}",
        "en": "Profile file not readable: {path}",
    },
    "approve.error_invalid_form": {
        "de": (
            "Bitte einen gültigen Hostnamen eingeben (nur Kleinbuchstaben, Ziffern, "
            "Bindestriche; muss mit Buchstabe oder Ziffer beginnen und enden; max. "
            "63 Zeichen) und ein Profil auswählen."
        ),
        "en": (
            "Please enter a valid hostname (lowercase letters, digits, hyphens "
            "only; must start and end with a letter or digit; max. 63 characters) "
            "and choose a profile."
        ),
    },
    "approve.error_chboot_failed": {
        "de": "fai-chboot fehlgeschlagen: {detail}",
        "en": "fai-chboot failed: {detail}",
    },
    "approve.hostname_help_heading": {
        "de": "Hilfen für den Hostnamen (optional)",
        "en": "Hostname helpers (optional)",
    },
    "approve.hostname_help_hint": {
        "de": (
            "Setzt jeweils einen festen Platz im Hostnamen-Feld unten (Typ – "
            "Standort – Serial/UUID) und baut es bei jedem Klick komplett neu "
            "zusammen — manuell eingetippter Text wird dabei ersetzt."
        ),
        "en": (
            "Each sets a fixed slot in the hostname field below (type – "
            "location – serial/UUID) and rebuilds it completely on every click "
            "— manually typed text is replaced by this."
        ),
    },
    "approve.apply_type": {"de": "Typ übernehmen", "en": "Apply type"},
    "approve.apply_location": {"de": "Standort übernehmen", "en": "Apply location"},
    "approve.apply_serial": {"de": "Serial übernehmen: {value}", "en": "Apply serial: {value}"},
    "approve.apply_uuid": {"de": "UUID übernehmen: {value}", "en": "Apply UUID: {value}"},
    "approve.hostname_label": {"de": "Hostname", "en": "Hostname"},
    "approve.hostname_hint": {
        "de": (
            "Nur Kleinbuchstaben, Ziffern, Bindestriche; muss mit Buchstabe oder "
            "Ziffer beginnen und enden; max. 63 Zeichen."
        ),
        "en": (
            "Lowercase letters, digits, hyphens only; must start and end with "
            "a letter or digit; max. 63 characters."
        ),
    },
    "approve.previous_hostname_heading": {
        "de": "Zuvor installiert als",
        "en": "Previously installed as",
    },
    "approve.previous_hostname_hint": {
        "de": (
            "Dieses Gerät lief zuletzt unter dem Hostnamen „{hostname}\". Übernehmen "
            "ersetzt den kompletten Inhalt des Hostnamen-Felds unten."
        ),
        "en": (
            'This device was last known under the hostname "{hostname}". '
            "Applying it replaces the entire content of the hostname field below."
        ),
    },
    "approve.apply_previous_hostname": {
        "de": "Vorherigen Hostnamen übernehmen",
        "en": "Apply previous hostname",
    },
    "approve.profile_label": {"de": "Zielprofil", "en": "Target profile"},
    "approve.profile_placeholder": {"de": "Profil wählen …", "en": "Choose profile …"},
    "approve.reboot_label": {
        "de": "Nach der Installation automatisch neu starten",
        "en": "Reboot automatically after installation",
    },
    "approve.reboot_hint": {
        "de": "Standardmäßig aus: der Client bleibt nach der Installation stehen, bis am Gerät selbst ENTER gedrückt wird.",
        "en": "Off by default: the client stays halted after installation until ENTER is pressed on the device itself.",
    },
    "approve.verbose_label": {
        "de": "Ausführliche Installationsausgabe",
        "en": "Verbose installation output",
    },
    "approve.verbose_hint": {
        "de": "Betrifft nur die Ausgabe des FAI-Installers auf dem Client, nicht die Fehlerausgabe von fai-chboot selbst in der Webkonsole (die bleibt immer erhalten).",
        "en": "Only affects the FAI installer's output on the client, not fai-chboot's own error output in the webconsole (which always stays on).",
    },
    "approve.submit_button": {"de": "Freigeben", "en": "Approve"},

    "logs.title": {"de": "Install-Logs – fai-discovery", "en": "Install logs – fai-discovery"},
    "logs.heading": {"de": "Install-Logs für {hostname}", "en": "Install logs for {hostname}"},
    "logs.run_label": {"de": "Lauf", "en": "Run"},
    "logs.status_ok": {"de": "Erfolgreich (task_error 0)", "en": "Successful (task_error 0)"},
    "logs.status_failed": {
        "de": "Fehler (task_error {code})",
        "en": "Error (task_error {code})",
    },
    "logs.status_unknown": {"de": "Status unbekannt", "en": "Status unknown"},
    "logs.status_heading": {"de": "Task-Status", "en": "Task status"},
    "logs.error_heading": {"de": "Fehler/Warnungen", "en": "Errors/warnings"},
    "logs.full_log_link": {"de": "Vollständiges fai.log ansehen", "en": "View full fai.log"},
    "logs.back_to_history": {"de": "Zurück zur Historie", "en": "Back to history"},

    "nav.progress": {"de": "Fortschritt", "en": "Progress"},

    "progress.title": {"de": "Installationsfortschritt – fai-discovery", "en": "Installation progress – fai-discovery"},
    "progress.heading": {"de": "Live-Installationsfortschritt", "en": "Live installation progress"},
    "progress.empty": {
        "de": "Aktuell läuft keine Installation, keine kürzlich abgeschlossene vorhanden.",
        "en": "No installation is currently running, and none finished recently.",
    },
    "progress.status_running": {"de": "läuft", "en": "running"},
    "progress.status_ok": {"de": "fertig", "en": "done"},
    "progress.status_failed": {"de": "fehlgeschlagen", "en": "failed"},
    "progress.run_label": {"de": "Lauf", "en": "Run"},

    "errors.unknown_mac": {"de": "Unbekannte MAC", "en": "Unknown MAC"},
    "errors.invalid_mac": {"de": "Ungültige MAC-Adresse", "en": "Invalid MAC address"},
    "errors.unknown_or_undeletable": {
        "de": "Unbekannter oder nicht löschbarer Eintrag",
        "en": "Unknown or non-deletable entry",
    },
    "errors.unknown_or_not_reinstallable": {
        "de": "Unbekannter oder nicht neu installierbarer Eintrag",
        "en": "Unknown or non-reinstallable entry",
    },
    "errors.unknown_or_not_cancellable": {
        "de": "Unbekannter Eintrag oder keine Neuinstallation offen",
        "en": "Unknown entry or no reinstall pending",
    },
    "errors.unknown_or_not_abortable": {
        "de": "Unbekannter Eintrag oder keine laufende Installation",
        "en": "Unknown entry or no installation running",
    },
    "errors.install_running": {
        "de": "Installation läuft bereits — Abbruch hier nicht möglich",
        "en": "Installation is already running — cannot be cancelled here",
    },
    "errors.unknown_or_no_logs": {
        "de": "Unbekannter Eintrag oder keine Logs vorhanden",
        "en": "Unknown entry or no logs available",
    },
    "errors.unknown_or_undiscardable": {
        "de": "Unbekanntes oder nicht verwerfbares Gerät",
        "en": "Unknown or non-discardable device",
    },
    "errors.chboot_failed": {
        "de": "fai-chboot fehlgeschlagen: {detail}",
        "en": "fai-chboot failed: {detail}",
    },
    "errors.unknown_or_not_wipeable": {
        "de": "Unbekannter oder nicht löschbarer/zurücksetzbarer Eintrag",
        "en": "Unknown or non-wipeable/non-resettable entry",
    },
    "errors.firmware_unknown": {
        "de": "Firmware-Typ (BIOS/UEFI) für dieses Gerät unbekannt — sicheres Löschen nicht möglich",
        "en": "Firmware type (BIOS/UEFI) unknown for this device — secure wipe not possible",
    },

    "help.title": {"de": "Hilfe – fai-discovery", "en": "Help – fai-discovery"},
    "help.heading": {"de": "Hilfe", "en": "Help"},

    "help.workflow_heading": {"de": "Ablauf", "en": "Workflow"},
    "help.workflow_text": {
        "de": (
            'Ein Gerät bootet im Discovery-Modus (bei aktivem Bootmenü durch Auswahl '
            'von „Discover this device“, siehe unten) und registriert sich selbst '
            'bei dieser Webkonsole. Es erscheint anschließend als Karte im '
            '<a href="{dashboard_url}">Dashboard</a> unter '
            '„Wartende Geräte". Ein Admin vergibt dort einen Hostnamen und ein '
            'Zielprofil (vorausgewählt ist das Profil, das in der Profil-Datei '
            'hinter „Default:" steht, siehe unten) und gibt das Gerät frei. '
            'Das Gerät bootet daraufhin neu '
            'und beginnt die eigentliche Installation. Nach der Freigabe erscheint '
            'der Eintrag in der <a href="{history_url}">Historie</a>.'
        ),
        "en": (
            'A device boots into discovery mode (with the boot menu enabled, by '
            'choosing "Discover this device", see below) and registers itself '
            'with this web console. It then appears as a card on the '
            '<a href="{dashboard_url}">dashboard</a> under '
            '"Waiting devices". An admin assigns a hostname and a target profile '
            'there (the profile named after "Default:" in the profile file is '
            'preselected, see below) and approves the device. The device then '
            'reboots and starts '
            'the actual installation. After approval, the entry appears in the '
            '<a href="{history_url}">history</a>.'
        ),
    },

    "help.manual_discovery_heading": {
        "de": "Discovery-Modus manuell auslösen",
        "en": "Triggering discovery mode manually",
    },
    "help.manual_discovery_text": {
        "de": (
            'Über <a href="{discovery_url}">Discovery</a> lässt sich ein noch '
            'nicht registriertes Gerät gezielt per MAC-Adresse in den '
            'Discovery-Modus versetzen (statt darauf zu warten, dass es sich von '
            'selbst meldet). Mehrere MAC-Adressen können kommagetrennt eingegeben '
            'werden — jede wird einzeln verarbeitet, ein Fehler bei einer MAC '
            'blockiert nicht die übrigen. Bereits registrierte Geräte (wartend '
            'oder schon freigegeben) werden abgelehnt, um ihren bestehenden '
            'PXE-Eintrag nicht versehentlich zu überschreiben. Über den '
            '"Stop/Löschen" Button kann der Discovery-Modus eines Clients '
            'gestoppt werden, anschließend startet der Client neu.'
        ),
        "en": (
            'Via <a href="{discovery_url}">Discovery</a> a not-yet-registered '
            'device can be explicitly put into discovery mode by MAC address '
            '(instead of waiting for it to report in on its own). Multiple MAC '
            'addresses can be entered comma-separated — each is processed '
            'individually, an error on one MAC does not block the others. '
            'Already-registered devices (waiting or already approved) are '
            'rejected, to avoid accidentally overwriting their existing PXE '
            'entry. The "Stop/Delete" button can be used to stop a client\'s '
            'discovery mode, after which the client reboots.'
        ),
    },

    "help.hostname_rules_heading": {"de": "Hostnamen-Regeln", "en": "Hostname rules"},
    "help.hostname_rules_text": {
        "de": (
            "Nur Kleinbuchstaben, Ziffern, Bindestriche; muss mit Buchstabe oder "
            "Ziffer beginnen und enden; max. 63 Zeichen."
        ),
        "en": (
            "Lowercase letters, digits, hyphens only; must start and end with "
            "a letter or digit; max. 63 characters."
        ),
    },

    "help.uefi_heading": {
        "de": "Automatische UEFI-Erkennung",
        "en": "Automatic UEFI detection",
    },
    "help.uefi_text": {
        "de": (
            'Meldet ein Gerät beim Discovery-Boot UEFI-Firmware, wählt die '
            'Webkonsole beim Freigeben automatisch die passende '
            '<code>_EFI</code>-Variante der Disk-Config (falls für das gewählte '
            'Profil eine existiert, z. B. <code>FAIBASE_EFI</code> statt '
            '<code>FAIBASE</code>) — mit GPT-Partitionstabelle und EFI System '
            'Partition. Existiert keine <code>_EFI</code>-Variante, bleibt es '
            'beim Standard-Layout, wie bisher. Das Verzeichnis, in dem nach '
            'diesen Dateien gesucht wird, lässt sich über '
            '<code>FAI_DISCOVERY_DISK_CONFIG_DIR</code> in '
            '<code>/etc/fai-discovery/site.conf</code> konfigurieren (Default: '
            '<code>/srv/fai/config/disk_config</code>). '
            'Voraussetzung: Ein Profil sollte nur eine einzige Disk-Layout-Klasse '
            'enthalten (z. B. <code>FAIBASE</code> oder <code>BTRFS</code>, nicht '
            'beide kombiniert) — sonst kann die automatische Auswahl auf UEFI ein '
            'anderes Layout treffen als auf BIOS.'
        ),
        "en": (
            'If a device reports UEFI firmware during the discovery boot, the '
            'web console automatically chooses the matching <code>_EFI</code> '
            'variant of the disk config when approving (if one exists for the '
            'selected profile, e.g. <code>FAIBASE_EFI</code> instead of '
            '<code>FAIBASE</code>) — with a GPT partition table and an EFI '
            'System Partition. If no <code>_EFI</code> variant exists, it falls '
            'back to the standard layout as before. The directory these files '
            'are searched in can be configured via '
            '<code>FAI_DISCOVERY_DISK_CONFIG_DIR</code> in '
            '<code>/etc/fai-discovery/site.conf</code> (default: '
            '<code>/srv/fai/config/disk_config</code>). '
            'Requirement: a profile should contain only a single disk-layout '
            'class (e.g. <code>FAIBASE</code> or <code>BTRFS</code>, not both '
            'combined) — otherwise the automatic selection may pick a different '
            'layout on UEFI than on BIOS.'
        ),
    },

    "help.boot_menu_heading": {
        "de": "PXE-Bootmenü für unbekannte Geräte",
        "en": "PXE boot menu for unknown devices",
    },
    "help.boot_menu_text": {
        "de": (
            'Ist das Bootmenü aktiviert (<code>FAI_DISCOVERY_MENU_ENABLED=true</code> '
            'in <code>/etc/fai-discovery/site.conf</code>), sehen Geräte, die die '
            'Webkonsole nicht kennt, beim PXE-Boot ein Menü: „Boot from local '
            'disk“ (wird nach Ablauf des Countdowns automatisch gewählt, Standard '
            '10 Sekunden, einstellbar über <code>FAI_DISCOVERY_MENU_TIMEOUT</code>) '
            'oder „Discover this device“, womit sich das Gerät bei der Webkonsole '
            'registriert. '
            '<strong>Bekannte Geräte</strong> sehen das Menü nicht: Alle Geräte in '
            'der Historie (freigegeben oder wartend auf Neuinstallation) booten '
            'direkt von der lokalen Platte — bis sie über „Neuinstallation“ wieder '
            'in den Discovery-Modus versetzt werden. Wird ein Eintrag in der '
            'Historie gelöscht, gilt das Gerät wieder als unbekannt und sieht beim '
            'nächsten PXE-Boot wieder das Menü (die Umstellung greift nach '
            'spätestens etwa einer Minute). Wartende und verworfene Geräte gelten '
            'ebenfalls als unbekannt.'
        ),
        "en": (
            'If the boot menu is enabled (<code>FAI_DISCOVERY_MENU_ENABLED=true</code> '
            'in <code>/etc/fai-discovery/site.conf</code>), devices the web '
            'console does not know see a menu on PXE boot: "Boot from local '
            'disk" (chosen automatically when the countdown ends, default 10 '
            'seconds, adjustable via <code>FAI_DISCOVERY_MENU_TIMEOUT</code>) or '
            '"Discover this device", which registers the device with the web '
            'console. '
            '<strong>Known devices</strong> do not see the menu: every device in '
            'the history (approved or waiting for reinstallation) boots straight '
            'from its local disk — until it is put back into discovery mode via '
            '"Reinstall". If a history entry is deleted, the device counts as '
            'unknown again and sees the menu on its next PXE boot (the change '
            'takes effect within about a minute). Waiting and discarded devices '
            'also count as unknown.'
        ),
    },

    "help.hostname_helpers_heading": {
        "de": "Hilfen für den Hostnamen: Präfixe & Vorschläge",
        "en": "Hostname helpers: prefixes & suggestions",
    },
    "help.hostname_helpers_text1": {
        "de": (
            'Ist in <code>/etc/fai-discovery/site.conf</code> mindestens eine der '
            'Variablen <code>FAI_DISCOVERY_TYPE_PREFIXES</code> (Gerätetyp, z. B. '
            '<code>NB:Notebook,DT:Desktop</code>) oder '
            '<code>FAI_DISCOVERY_LOCATION_PREFIXES</code> (Standort, z. B. '
            '<code>K:Köln,B:Berlin</code>) gesetzt, erscheint im Freigabe-Formular '
            'ein zusätzlicher Block mit einem Dropdown je Liste. Der jeweils '
            'erste Eintrag einer Liste ist im Dropdown vorausgewählt — die '
            'Reihenfolge in <code>site.conf</code> bestimmt also die '
            'Standardauswahl. Zusätzlich bietet die Webkonsole, sofern beim '
            'Discovery-Boot eine verwertbare Seriennummer bzw. UUID erfasst '
            'wurde, je einen Vorschlag-Button dafür an. '
            '<strong>Wichtig:</strong> Änderungen an <code>site.conf</code> '
            'werden erst nach einem Neustart des Webkonsole-Diensts wirksam — '
            'ein Eintragen der Präfix-Variablen allein reicht nicht, ohne '
            'Neustart bleibt der Hilfe-Block auf der Freigabe-Seite unverändert.'
        ),
        "en": (
            'If at least one of the variables '
            '<code>FAI_DISCOVERY_TYPE_PREFIXES</code> (device type, e.g. '
            '<code>NB:Notebook,DT:Desktop</code>) or '
            '<code>FAI_DISCOVERY_LOCATION_PREFIXES</code> (location, e.g. '
            '<code>K:Cologne,B:Berlin</code>) is set in '
            '<code>/etc/fai-discovery/site.conf</code>, the approval form shows '
            'an extra block with one dropdown per list. The first entry of a '
            'list is preselected in the dropdown — so the order in '
            '<code>site.conf</code> determines the default choice. In addition, '
            'if a usable serial number or UUID was captured during the '
            'discovery boot, the web console offers one suggestion button for '
            'each. <strong>Important:</strong> changes to <code>site.conf</code> '
            'only take effect after restarting the web console service — '
            'adding the prefix variables alone is not enough, without a '
            'restart the helper block on the approval page stays unchanged.'
        ),
    },
    "help.hostname_helpers_text2": {
        "de": (
            "Jeder der bis zu vier Buttons (Typ übernehmen, Standort übernehmen, "
            "Serial übernehmen, UUID übernehmen) setzt einen festen Platz im "
            "Hostnamen-Feld. Das Feld wird bei jedem Klick komplett aus allen "
            "bisher gesetzten Plätzen neu zusammengesetzt, in der festen "
            "Reihenfolge Typ – Standort – Serial/UUID, unabhängig davon in "
            "welcher Reihenfolge geklickt wurde. Serial und UUID teilen sich "
            "denselben (dritten) Platz — ein zweiter Klick auf den jeweils "
            "anderen Button ersetzt den vorherigen Wert. Das Hostnamen-Feld "
            "bleibt jederzeit frei editierbar; nur ein erneuter Button-Klick "
            "überschreibt manuell eingetippten Text wieder mit der "
            "Zusammensetzung aus den drei Plätzen. Alle vier Hilfen sind ein "
            "Angebot, kein Zwang — ein komplett frei eingetippter Hostname "
            "funktioniert unverändert."
        ),
        "en": (
            "Each of the up to four buttons (apply type, apply location, apply "
            "serial, apply UUID) sets a fixed slot in the hostname field. The "
            "field is completely rebuilt on every click from all slots set so "
            "far, in the fixed order type – location – serial/UUID, regardless "
            "of the order they were clicked in. Serial and UUID share the same "
            "(third) slot — a second click on the other button replaces the "
            "previous value. The hostname field stays freely editable at any "
            "time; only another button click overwrites manually typed text "
            "again with the composition from the three slots. All four helpers "
            "are an offer, not a requirement — a completely freely typed "
            "hostname works unchanged."
        ),
    },

    "help.default_profile_heading": {
        "de": "Standardprofil (Default)",
        "en": "Default profile",
    },
    "help.default_profile_text": {
        "de": (
            'Steht in der Profil-Datei eine Zeile <code>Default: &lt;Profilname&gt;</code>, '
            'ist dieses Profil im Freigabe-Formular unter „Zielprofil" '
            'vorausgewählt. Entscheidend ist nur das Schlüsselwort „Default:" — '
            'der Name dahinter ist beliebig, muss aber exakt (inklusive Groß-/'
            'Kleinschreibung) dem <code>Name:</code> eines vorhandenen Profils '
            'entsprechen; stehen mehrere Default-Zeilen in der Datei, gilt die '
            'erste. Fehlt die Zeile oder gibt es kein Profil mit diesem Namen, '
            'bleibt der gesperrte Platzhalter stehen und das Profil muss bewusst '
            'gewählt werden. Die Vorauswahl startet nichts von selbst: '
            'Installiert wird erst nach Klick auf „Freigeben".'
        ),
        "en": (
            'If the profile file contains a line <code>Default: &lt;profile name&gt;</code>, '
            'that profile is preselected under "Target profile" in the approve '
            'form. Only the keyword "Default:" matters — the name after it is '
            'arbitrary, but it must match the <code>Name:</code> of an existing '
            'profile exactly (including case); if the file contains several '
            'Default lines, the first one applies. If the line is missing or no '
            'profile has that name, the disabled placeholder stays and a '
            'profile has to be chosen deliberately. The preselection does not '
            'start anything by itself: the installation only starts after '
            'clicking "Approve".'
        ),
    },

    "help.history_delete_heading": {
        "de": "Historie-Einträge löschen",
        "en": "Deleting history entries",
    },
    "help.history_delete_text": {
        "de": (
            'In der Historie kann jeder Eintrag über den „Löschen"-Button '
            'endgültig entfernt werden (nach Bestätigung). Das betrifft nur '
            'bereits freigegebene Geräte, keine noch wartenden. '
            '<strong>Wichtig:</strong> Einträge sollten erst nach Abschluss der '
            'Installation auf dem Gerät gelöscht werden, da der Eintrag auch '
            'während der Installation als Quelle für die Hostnamen-Auflösung '
            'dient. Beim Löschen wird die PXE-Konfiguration des Geräts '
            'deaktiviert, damit keine noch aktive Installations- oder '
            'Lösch-Konfiguration ohne Eintrag zurückbleibt.'
        ),
        "en": (
            'In the history, every entry can be permanently removed via the '
            '"Delete" button (after confirmation). This only affects '
            'already-approved devices, not ones still waiting. '
            '<strong>Important:</strong> entries should only be deleted after '
            'the installation on the device has finished, since the entry also '
            'serves as the source for hostname resolution during the '
            'installation. Deleting an entry disables the PXE configuration of '
            'the device, so no still-active install or erase configuration is '
            'left behind without an entry.'
        ),
    },

    "help.history_search_heading": {
        "de": "Suche in der Historie",
        "en": "Searching the history",
    },
    "help.history_search_text": {
        "de": (
            'Das Suchfeld oberhalb der Historie-Tabelle durchsucht gleichzeitig '
            'MAC, Hostname, Profil, Seriennummer, UUID und „Freigegeben von" — '
            'es reicht, einen Teil eines dieser Werte einzugeben, eine exakte '
            'Übereinstimmung ist nicht nötig. <strong>Wichtig:</strong> Die '
            'Suche läuft serverseitig, die Seite lädt beim Absenden neu; anders '
            'als beim Suchfeld im Dashboard wird also nicht schon während der '
            'Eingabe gefiltert. Liefert die Suche keinen Treffer, erscheint '
            'statt der Tabellenzeilen ein Hinweis, dass es für den eingegebenen '
            'Begriff keine Treffer gibt.'
        ),
        "en": (
            'The search field above the history table simultaneously searches '
            'MAC, hostname, profile, serial number, UUID and "approved by" — '
            'it is enough to enter part of one of these values, an exact match '
            'is not required. <strong>Important:</strong> the search runs '
            'server-side, the page reloads on submit; unlike the search field '
            'on the dashboard, results are not filtered while typing. If the '
            'search finds no match, a message is shown instead of the table '
            'rows stating that there were no results for the entered term.'
        ),
    },

    "help.history_reinstall_heading": {
        "de": "Neuinstallation über die Historie",
        "en": "Reinstalling via the history",
    },
    "help.history_reinstall_text": {
        "de": (
            'In der Historie gibt es zwei Neuinstallations-Buttons pro Eintrag. '
            '„Reinstall" startet (nach Bestätigung) sofort dieselbe Installation '
            'erneut — Hostname und Profil bleiben unverändert, kein Umweg über '
            'Discovery/Freigabe, das Gerät muss nur noch physisch neu booten und '
            'startet danach automatisch neu. „Mit Menü" versetzt das Gerät '
            'stattdessen zurück in den Discovery-Modus — technisch identisch zum '
            'manuellen Discovery-Trigger, nur ohne die MAC-Adresse erneut '
            'eintippen zu müssen. Der Eintrag bleibt danach sichtbar, zeigt aber '
            'statt der Buttons das Badge „Wartet auf Neuinstallation" — als '
            'optische Bestätigung, dass der Klick gewirkt hat — und den Button '
            '„Neuinstallation abbrechen". Er nimmt die Anforderung zurück '
            '(z. B. wenn sie auf dem falschen FAI-Server ausgelöst wurde): Die '
            'PXE-Konfiguration wird deaktiviert, das Gerät bootet danach wieder '
            'von der lokalen Platte und der Eintrag ist wieder ein normaler '
            'Historie-Eintrag. Läuft die Installation bereits, zeigt der Eintrag '
            '„Installation läuft" und den Button „Installation abbrechen". Er ist '
            'für Installationen gedacht, die hängen oder fehlgeschlagen sind '
            '(auch bei der ersten Installation eines neuen Geräts): Die '
            'PXE-Konfiguration wird deaktiviert und der Eintrag bekommt seine '
            'normalen Buttons zurück; eine am Gerät tatsächlich noch laufende '
            'Installation wird dadurch nicht gestoppt. Sobald das Gerät '
            'daraufhin erneut per PXE bootet, meldet es sich wieder frisch bei '
            'der Webkonsole und erscheint im Dashboard unter „Wartende Geräte" — '
            'der Historie-Eintrag verschwindet dabei, da er ja nicht mehr '
            'freigegeben ist. Beim erneuten Freigeben wird der zuletzt vergebene '
            'Hostname als Ein-Klick-Vorschlag angeboten.'
        ),
        "en": (
            'The history offers two reinstall buttons per entry. "Reinstall" '
            'immediately re-runs (after confirmation) the same installation — '
            'hostname and profile stay unchanged, no detour via discovery/'
            'approval, the device only needs to physically reboot and restarts '
            'automatically once done. "With menu" instead puts the device back '
            'into discovery mode — technically identical to the manual discovery '
            'trigger, just without having to retype the MAC address. The entry '
            'stays visible afterwards, but shows the "Waiting for reinstall" '
            'badge instead of the buttons — a visual confirmation that the click '
            'took effect — and a "Cancel reinstall" button. It withdraws the '
            'request (e.g. if it was triggered on the wrong FAI server): the '
            'PXE configuration is disabled, the device boots from its local '
            'disk again and the entry is a normal history entry once more. '
            'Once the installation is running, the entry shows "Installing" and '
            'the button "Abort installation". It is meant for installations '
            'that hang or have failed (including the first installation of a '
            'new device): the PXE configuration is disabled and the entry gets '
            'its normal buttons back; an installation that is still running on '
            'the device is not stopped by this. '
            'Once the device boots via PXE again, it re-registers '
            'with the web console and reappears on the dashboard under "Waiting '
            'devices" — the history entry disappears in the process, since it is '
            'no longer approved. When approving it again, the most recently '
            'assigned hostname is offered as a one-click suggestion.'
        ),
    },

    "help.history_wipe_heading": {
        "de": "Sicher löschen (ShredOS)",
        "en": "Secure erase (ShredOS)",
    },
    "help.history_wipe_text": {
        "de": (
            'Für bereits installierte Geräte gibt es in der Historie zusätzlich '
            'den Button „Sicher löschen (PXE)" — er versetzt genau dieses eine '
            'Gerät beim nächsten Netzwerkboot in <a '
            'href="https://github.com/PartialVolume/shredos.x86_64" '
            'target="_blank" rel="noopener">ShredOS</a>, ein spezialisiertes '
            'Werkzeug zum sicheren, mehrfachen Überschreiben der Festplatte, '
            'statt in die normale Installation. <strong>Das ist endgültig und '
            'nicht rückgängig zu machen, sobald das Gerät tatsächlich in '
            'ShredOS gebootet hat</strong> — der Button verlangt deshalb eine '
            'doppelte Bestätigung mit Hostname und MAC-Adresse. Der Button ist '
            'deaktiviert, wenn die Firmware des Geräts (BIOS/UEFI) nicht '
            'bekannt ist, da die PXE-Konfiguration davon abhängt. Nach der '
            'Aktivierung bootet <strong>jeder</strong> künftige Netzwerkboot '
            'dieses Geräts in ShredOS, bis das über den Button „PXE '
            'zurücksetzen" wieder aufgehoben wird — das geschieht nicht '
            'automatisch, da ShredOS offline arbeitet und der Webkonsole nicht '
            'melden kann, dass der Löschvorgang abgeschlossen ist.'
        ),
        "en": (
            'For already-installed devices, the history additionally offers a '
            '"Secure erase (PXE)" button — it puts exactly this one device '
            'into <a href="https://github.com/PartialVolume/shredos.x86_64" '
            'target="_blank" rel="noopener">ShredOS</a>, a specialized tool '
            'for securely overwriting the disk multiple times, on its next '
            'network boot instead of the normal installation. <strong>This is '
            'final and cannot be undone once the device has actually booted '
            'into ShredOS</strong> — the button therefore requires a double '
            'confirmation with hostname and MAC address. The button is '
            'disabled if the device\'s firmware (BIOS/UEFI) is unknown, since '
            'the PXE configuration depends on it. Once activated, '
            '<strong>every</strong> future network boot of this device will '
            'boot into ShredOS until it is undone via the "Reset PXE" button '
            '— this does not happen automatically, since ShredOS works '
            'offline and cannot report back to the web console that the wipe '
            'has finished.'
        ),
    },

    "help.history_logs_heading": {
        "de": "Install-Logs ansehen",
        "en": "Viewing install logs",
    },
    "help.history_logs_text": {
        "de": (
            'Jeder Historie-Eintrag hat einen „Logs"-Button, der die von FAI nach '
            'jeder Installation automatisch abgelegten Log-Dateien anzeigt: eine '
            'kompakte Liste aller ausgeführten Scripts mit OK/Fehler-Status, sowie '
            '— falls vorhanden — gesammelte Fehler-/Warnmeldungen. Für die '
            'Tiefenanalyse verlinkt die Seite zusätzlich das vollständige, sehr '
            'ausführliche fai.log. Bei mehrfacher Neuinstallation unter demselben '
            'Hostnamen wird immer der jeweils neueste Installationslauf angezeigt.'
        ),
        "en": (
            'Every history entry has a "Logs" button showing the log files FAI '
            'automatically saves after each installation: a compact list of all '
            'executed scripts with OK/failed status, plus — if present — '
            'collected error/warning messages. For deeper analysis, the page also '
            'links to the full, very detailed fai.log. If a device was reinstalled '
            'multiple times under the same hostname, the most recent installation '
            'run is always shown.'
        ),
    },

    "help.progress_heading": {
        "de": "Live-Installationsfortschritt",
        "en": "Live installation progress",
    },
    "help.progress_text": {
        "de": (
            'Über <code>Fortschritt</code> in der Navigation zeigt die '
            'Webkonsole für alle gerade laufenden Installationen den '
            'FAI-Task-Status live an — ähnlich der originalen '
            '<code>fai-monitor-gui</code>, nur im Browser statt als '
            'X11/Tk-Anwendung. Datenquelle ist das globale '
            '<code>fai-monitor.log</code> auf dem Server (Dienst '
            '<code>fai-monitor.service</code>); die Zuordnung zu einem '
            'Gerät erfolgt über dessen MAC-Adresse, nicht über den '
            'Hostnamen — so bleibt die Zuordnung auch dann korrekt, wenn '
            'der Hostname erst während der laufenden Installation gesetzt '
            'wird. Bereits abgeschlossene Installationen erscheinen auf '
            'dieser Seite nicht mehr; deren Task-Status lässt sich weiterhin '
            'über die „Logs"-Ansicht in der Historie nachvollziehen.'
        ),
        "en": (
            'Via <code>Progress</code> in the navigation, the web console '
            'shows the live FAI task status for all currently running '
            'installations — similar to the original '
            '<code>fai-monitor-gui</code>, but in the browser instead of '
            'an X11/Tk application. The data source is the global '
            '<code>fai-monitor.log</code> on the server (service '
            '<code>fai-monitor.service</code>); matching to a device '
            'happens via its MAC address rather than its hostname — so '
            'the match stays correct even when the hostname is only set '
            'during the running installation. Already-finished '
            'installations no longer appear on this page; their task '
            'status can still be reviewed via the "Logs" view in the '
            'history.'
        ),
    },

    "help.language_heading": {
        "de": "Sprache der Webkonsole",
        "en": "Web console language",
    },
    "help.language_text": {
        "de": (
            'Über <code>FAI_DISCOVERY_LANGUAGE</code> in '
            '<code>/etc/fai-discovery/site.conf</code> lässt sich die Sprache '
            'der Webkonsole (Navigation, Formulare, Fehlermeldungen, diese '
            'Hilfe-Seite) auf <code>de</code> oder <code>en</code> festlegen. '
            'Fehlt die Variable oder hat sie einen anderen Wert, bleibt es beim '
            'bisherigen Verhalten (Deutsch). <strong>Wichtig:</strong> wie bei '
            'den übrigen <code>site.conf</code>-Variablen ist nach einer '
            'Änderung ein Neustart des Webkonsole-Diensts nötig.'
        ),
        "en": (
            'The <code>FAI_DISCOVERY_LANGUAGE</code> variable in '
            '<code>/etc/fai-discovery/site.conf</code> sets the web console '
            'language (navigation, forms, error messages, this help page) to '
            '<code>de</code> or <code>en</code>. If the variable is missing or '
            'has a different value, it falls back to the previous behavior '
            '(German). <strong>Important:</strong> as with the other '
            '<code>site.conf</code> variables, a restart of the web console '
            'service is required after a change.'
        ),
    },

    "help.display_heading": {
        "de": "Darstellung: Farbschema & Textgröße",
        "en": "Display: color scheme & text size",
    },
    "help.display_text": {
        "de": (
            'Der Button oben rechts in der Navigation schaltet zwischen '
            '„System" (folgt der Geräteeinstellung), „Light" und „Dark" um — '
            'ein Klick springt jeweils zur nächsten Option. Die Buttons '
            '„100%"/„125%"/„150%" daneben vergrößern nur den Text, nicht das '
            'restliche Layout (für bessere Lesbarkeit bei Sehschwäche). Beide '
            'Einstellungen werden im Browser gespeichert und gelten auf allen '
            'Seiten, bis sie geändert werden.'
        ),
        "en": (
            'The button in the top right of the navigation cycles between '
            '"System" (follows the device setting), "Light" and "Dark" — one '
            'click advances to the next option. The "100%"/"125%"/"150%" '
            'buttons next to it only enlarge the text, not the rest of the '
            'layout (for better readability with impaired vision). Both '
            'settings are stored in the browser and apply on all pages until '
            'changed.'
        ),
    },
}


def current_language():
    value = os.environ.get(LANGUAGE_ENV, DEFAULT_LANGUAGE)
    return value if value in SUPPORTED_LANGUAGES else DEFAULT_LANGUAGE


def t(key, **kwargs):
    text = TRANSLATIONS[key][current_language()]
    return text.format(**kwargs) if kwargs else text
