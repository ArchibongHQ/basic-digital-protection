#!/usr/bin/env python3
"""Read-only basic digital protection checker.

This script only reads a small amount of local system information and
prints a report. It makes no network calls, sends no telemetry, writes
no files, and never asks for passwords, codes, or private file contents.

Exit code: the script exits with code 0 when it ran and printed a
report, even when some checks need attention. A non-zero exit code
means the script itself could not run, for example because of a bad
command line option.
"""

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import time

LOOKS_GOOD = "Looks good"
NEEDS_ATTENTION = "Needs attention"
COULD_NOT_CHECK = "Could not check"
STATES = (LOOKS_GOOD, NEEDS_ATTENTION, COULD_NOT_CHECK)
KNOWN_SYSTEMS = ("Linux", "Darwin", "Windows")
SYSTEM_LABELS = {"Linux": "Linux", "Darwin": "macOS", "Windows": "Windows"}

CANNOT_CHECK = [
    "Whether your passwords are strong, unique, or stored safely.",
    "Whether your online accounts have good security settings.",
    "Whether a message, website, or download is a scam or phishing attempt.",
    "Whether a company or service provider keeps your data secure.",
    "Whether your device is free of harmful software.",
]


def make_check(check_id, title, status, detail, manual_step):
    """Return one check result as a plain dictionary."""
    if status not in STATES:
        status = COULD_NOT_CHECK
    return {
        "id": check_id,
        "title": title,
        "status": status,
        "detail": detail,
        "manual_step": manual_step,
    }


def could_not_check(check_id, title, reason, manual_step):
    return make_check(check_id, title, COULD_NOT_CHECK, reason, manual_step)


def run_read_only(command):
    """Run one local read-only command and return its text, or None.

    The command is always a fixed list built by this script. No shell
    is used, nothing is written, and a short time limit applies. Any
    failure returns None so the caller can report Could not check.
    """
    if not command or shutil.which(command[0]) is None:
        return None
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    output = (result.stdout or "") + (result.stderr or "")
    return output.strip()


def read_text_file(path):
    """Return the text of a small local settings file, or None."""
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            return handle.read(65536)
    except OSError:
        return None


def check_operating_system(system):
    title = "Operating system and version"
    manual = (
        "Open your system settings and confirm this operating system "
        "still receives security updates from its maker."
    )
    if system not in KNOWN_SYSTEMS:
        return could_not_check(
            "operating_system",
            title,
            "This script does not recognise the operating system name "
            "reported here, so it cannot judge the version.",
            manual,
        )
    try:
        version = platform.platform()
    except Exception:
        version = ""
    if not version:
        return could_not_check(
            "operating_system",
            title,
            "The operating system name was found, but its version "
            "could not be read.",
            manual,
        )
    return make_check(
        "operating_system",
        title,
        LOOKS_GOOD,
        "This machine reports %s (%s). Naming the system does not "
        "prove it is still supported." % (SYSTEM_LABELS[system], version),
        manual,
    )


def check_python_version():
    title = "Python version"
    manual = (
        "If you use Python for your own work, keep it updated from "
        "your usual trusted source."
    )
    version = platform.python_version()
    if sys.version_info >= (3, 8):
        return make_check(
            "python_version",
            title,
            LOOKS_GOOD,
            "Python %s ran this script." % version,
            manual,
        )
    return make_check(
        "python_version",
        title,
        NEEDS_ATTENTION,
        "Python %s ran this script. Very old Python versions no "
        "longer receive security fixes." % version,
        manual,
    )


def check_disk_encryption(system):
    title = "Disk encryption"
    manual = (
        "Open your system settings, find the disk encryption or "
        "device encryption setting, and confirm it is turned on. "
        "Keep the recovery key somewhere safe and offline."
    )
    if system == "Darwin":
        output = run_read_only(["fdesetup", "status"])
        if output and "FileVault is On" in output:
            return make_check(
                "disk_encryption", title, LOOKS_GOOD,
                "FileVault reports that it is on.", manual)
        if output and "FileVault is Off" in output:
            return make_check(
                "disk_encryption", title, NEEDS_ATTENTION,
                "FileVault reports that it is off.", manual)
    elif system == "Windows":
        output = run_read_only(["manage-bde", "-status", "C:"])
        if output and "Protection On" in output:
            return make_check(
                "disk_encryption", title, LOOKS_GOOD,
                "BitLocker reports protection on for drive C:.", manual)
        if output and "Protection Off" in output:
            return make_check(
                "disk_encryption", title, NEEDS_ATTENTION,
                "BitLocker reports protection off for drive C:.", manual)
    elif system == "Linux":
        output = run_read_only(["lsblk", "-o", "NAME,TYPE,FSTYPE"])
        if output and "crypto_LUKS" in output:
            return make_check(
                "disk_encryption", title, LOOKS_GOOD,
                "An encrypted LUKS volume was found on this machine.",
                manual)
        if output:
            return could_not_check(
                "disk_encryption",
                title,
                "No LUKS volume was visible from inside this system. "
                "Encryption may still be provided by the host machine "
                "or by a layer this script cannot see.",
                manual,
            )
    return could_not_check(
        "disk_encryption",
        title,
        "No clear encryption status could be read without extra "
        "permission, so this script will not guess.",
        manual,
    )


def check_firewall(system):
    title = "Firewall"
    manual = (
        "Open your system settings, find the firewall setting, and "
        "confirm the firewall is turned on."
    )
    if system == "Darwin":
        output = run_read_only([
            "/usr/libexec/ApplicationFirewall/socketfilterfw",
            "--getglobalstate",
        ])
        if output and "enabled" in output.lower():
            return make_check(
                "firewall", title, LOOKS_GOOD,
                "The macOS firewall reports that it is enabled.", manual)
        if output and "disabled" in output.lower():
            return make_check(
                "firewall", title, NEEDS_ATTENTION,
                "The macOS firewall reports that it is disabled.", manual)
    elif system == "Windows":
        output = run_read_only(
            ["netsh", "advfirewall", "show", "allprofiles", "state"])
        if output:
            lowered = output.lower()
            if "off" in lowered:
                return make_check(
                    "firewall", title, NEEDS_ATTENTION,
                    "At least one Windows firewall profile reports "
                    "that it is off.", manual)
            if "on" in lowered:
                return make_check(
                    "firewall", title, LOOKS_GOOD,
                    "The Windows firewall profiles report that they "
                    "are on.", manual)
    elif system == "Linux":
        output = run_read_only(["ufw", "status"])
        if output and "Status: active" in output:
            return make_check(
                "firewall", title, LOOKS_GOOD,
                "The ufw firewall reports that it is active.", manual)
        if output and "Status: inactive" in output:
            return make_check(
                "firewall", title, NEEDS_ATTENTION,
                "The ufw firewall reports that it is inactive. "
                "Another firewall tool may still be in use.", manual)
        output = run_read_only(["firewall-cmd", "--state"])
        if output and output.strip().lower() == "running":
            return make_check(
                "firewall", title, LOOKS_GOOD,
                "The firewalld service reports that it is running.",
                manual)
    return could_not_check(
        "firewall",
        title,
        "No clear firewall status could be read without extra "
        "permission, so this script will not guess.",
        manual,
    )


def check_automatic_updates(system):
    title = "Automatic updates"
    manual = (
        "Open your system settings, find the software update "
        "setting, and turn on automatic security updates if the "
        "option is offered."
    )
    if system == "Darwin":
        output = run_read_only(["softwareupdate", "--schedule"])
        if output and "Automatic check is on" in output:
            return make_check(
                "automatic_updates", title, LOOKS_GOOD,
                "macOS reports that automatic update checks are on.",
                manual)
        if output and "Automatic check is off" in output:
            return make_check(
                "automatic_updates", title, NEEDS_ATTENTION,
                "macOS reports that automatic update checks are off.",
                manual)
    elif system == "Windows":
        output = run_read_only([
            "reg", "query",
            r"HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion"
            r"\WindowsUpdate\Auto Update",
            "/v", "AUOptions",
        ])
        if output and "0x4" in output:
            return make_check(
                "automatic_updates", title, LOOKS_GOOD,
                "Windows reports the automatic download and install "
                "update option.", manual)
        if output and "0x1" in output:
            return make_check(
                "automatic_updates", title, NEEDS_ATTENTION,
                "Windows reports the never check for updates option.",
                manual)
    elif system == "Linux":
        apt_text = read_text_file("/etc/apt/apt.conf.d/20auto-upgrades")
        if apt_text is not None:
            if 'Unattended-Upgrade "1"' in apt_text:
                return make_check(
                    "automatic_updates", title, LOOKS_GOOD,
                    "Automatic security upgrades are enabled in the "
                    "apt settings file.", manual)
            if 'Unattended-Upgrade "0"' in apt_text:
                return make_check(
                    "automatic_updates", title, NEEDS_ATTENTION,
                    "Automatic security upgrades are disabled in the "
                    "apt settings file.", manual)
        dnf_text = read_text_file("/etc/dnf/automatic.conf")
        if dnf_text is not None:
            lowered = dnf_text.lower().replace(" ", "")
            if "apply_updates=yes" in lowered:
                return make_check(
                    "automatic_updates", title, LOOKS_GOOD,
                    "Automatic updates are enabled in the dnf "
                    "settings file.", manual)
            if "apply_updates=no" in lowered:
                return make_check(
                    "automatic_updates", title, NEEDS_ATTENTION,
                    "Automatic updates are disabled in the dnf "
                    "settings file.", manual)
    return could_not_check(
        "automatic_updates",
        title,
        "No clear automatic update setting could be read, so this "
        "script will not guess.",
        manual,
    )


def check_screen_lock(system):
    title = "Screen lock"
    manual = (
        "Open your system settings, find the screen lock setting, "
        "and set the screen to lock after a short idle time and to "
        "require sign in when it wakes."
    )
    if system == "Darwin":
        output = run_read_only([
            "defaults", "-currentHost", "read",
            "com.apple.screensaver", "askForPassword",
        ])
        if output and output.strip() == "1":
            return make_check(
                "screen_lock", title, LOOKS_GOOD,
                "macOS reports that a password is required after "
                "the screen saver starts.", manual)
        if output and output.strip() == "0":
            return make_check(
                "screen_lock", title, NEEDS_ATTENTION,
                "macOS reports that no password is required after "
                "the screen saver starts.", manual)
    elif system == "Windows":
        output = run_read_only([
            "reg", "query", r"HKCU\Control Panel\Desktop",
            "/v", "ScreenSaverIsSecure",
        ])
        if output and "0x1" in output:
            return make_check(
                "screen_lock", title, LOOKS_GOOD,
                "Windows reports that the screen saver requires "
                "sign in.", manual)
        if output and "0x0" in output:
            return make_check(
                "screen_lock", title, NEEDS_ATTENTION,
                "Windows reports that the screen saver does not "
                "require sign in.", manual)
    elif system == "Linux":
        output = run_read_only([
            "gsettings", "get",
            "org.gnome.desktop.screensaver", "lock-enabled",
        ])
        if output and output.strip().lower() == "true":
            return make_check(
                "screen_lock", title, LOOKS_GOOD,
                "The GNOME screen lock setting reports that locking "
                "is enabled.", manual)
        if output and output.strip().lower() == "false":
            return make_check(
                "screen_lock", title, NEEDS_ATTENTION,
                "The GNOME screen lock setting reports that locking "
                "is disabled.", manual)
    return could_not_check(
        "screen_lock",
        title,
        "No clear screen lock setting could be read for this "
        "desktop, so this script will not guess.",
        manual,
    )


def check_backup(backup_path=None, now=None):
    title = "Backup folder age"
    manual = (
        "Confirm your important files are backed up to a place "
        "separate from this machine, then test that one file can be "
        "restored. Run this script again with the backup folder "
        "path to see its age."
    )
    if not backup_path:
        return could_not_check(
            "backup_age",
            title,
            "No backup folder was given, so no backup age was "
            "checked. This script never searches your files on its "
            "own.",
            manual,
        )
    if not os.path.isdir(backup_path):
        return make_check(
            "backup_age",
            title,
            NEEDS_ATTENTION,
            "The backup folder path given does not exist or is not "
            "a folder. Check the path for a typing mistake.",
            manual,
        )
    newest = None
    seen = 0
    try:
        for root, _dirs, files in os.walk(backup_path):
            for name in files:
                seen += 1
                if seen > 20000:
                    break
                try:
                    modified = os.path.getmtime(os.path.join(root, name))
                except OSError:
                    continue
                if newest is None or modified > newest:
                    newest = modified
            if seen > 20000:
                break
    except OSError:
        newest = None
    if newest is None:
        return make_check(
            "backup_age",
            title,
            NEEDS_ATTENTION,
            "The backup folder exists, but no readable files were "
            "found in it.",
            manual,
        )
    current = time.time() if now is None else now
    age_days = max(0.0, (current - newest) / 86400.0)
    if age_days <= 7:
        return make_check(
            "backup_age",
            title,
            LOOKS_GOOD,
            "The newest file in the backup folder is about %.1f "
            "days old. A recent file does not prove a restore "
            "works." % age_days,
            manual,
        )
    return make_check(
        "backup_age",
        title,
        NEEDS_ATTENTION,
        "The newest file in the backup folder is about %.1f days "
        "old, which is more than a week." % age_days,
        manual,
    )


def run_checks(system=None, backup_path=None, now=None):
    """Run every check and return the full report dictionary."""
    if system is None:
        try:
            system = platform.system()
        except Exception:
            system = ""
    checks = [
        check_operating_system(system),
        check_python_version(),
        check_disk_encryption(system),
        check_firewall(system),
        check_automatic_updates(system),
        check_screen_lock(system),
        check_backup(backup_path=backup_path, now=now),
    ]
    summary = {state: 0 for state in STATES}
    for check in checks:
        summary[check["status"]] += 1
    return {
        "checks": checks,
        "summary": summary,
        "cannot_check": list(CANNOT_CHECK),
        "exit_code_note": (
            "Exit code 0 means this script ran and printed a "
            "report, even when some checks need attention."
        ),
    }


def render_text(report):
    lines = []
    lines.append("Basic digital protection check")
    lines.append(
        "This report was made locally. Nothing was sent anywhere, "
        "and nothing was changed."
    )
    lines.append("")
    for check in report["checks"]:
        lines.append("%s: %s" % (check["title"], check["status"]))
        lines.append("  %s" % check["detail"])
        lines.append("  Manual step: %s" % check["manual_step"])
        lines.append("")
    summary = report["summary"]
    lines.append(
        "Summary: %d looks good, %d needs attention, %d could not "
        "be checked."
        % (
            summary[LOOKS_GOOD],
            summary[NEEDS_ATTENTION],
            summary[COULD_NOT_CHECK],
        )
    )
    lines.append("")
    lines.append("What this script cannot check:")
    for item in report["cannot_check"]:
        lines.append("- %s" % item)
    lines.append("")
    lines.append(report["exit_code_note"])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Print a plain-language, read-only report about basic "
            "protection settings on this machine. The script makes "
            "no network calls, writes no files, and never asks for "
            "passwords or codes."
        ),
        epilog=(
            "Exit code 0 means the script ran and printed a "
            "report, even when some checks need attention."
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print the report as JSON for another program to read.",
    )
    parser.add_argument(
        "--backup-path",
        default=None,
        metavar="PATH",
        help=(
            "Optional path to your backup folder. Only file "
            "modification times in that folder are read."
        ),
    )
    args = parser.parse_args(argv)
    report = run_checks(backup_path=args.backup_path)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(render_text(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
