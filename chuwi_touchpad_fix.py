#!/usr/bin/env python3
"""Stop phantom touchpad gestures on Chuwi detachable keyboards from hijacking GNOME.

The keyboard firmware mistakes one finger for a multi-finger gesture and types
Super+D, Super+A, Super+Tab... This moves those shortcuts to an action that does
nothing. Just unassigning them is not enough: apps would then receive the key
and type a stray "d", "b" or "a".

  python3 chuwi_touchpad_fix.py            apply
  python3 chuwi_touchpad_fix.py --check    exit 0 if applied, 1 if not
  python3 chuwi_touchpad_fix.py --undo     restore the previous shortcuts
"""
import argparse
import ast
import json
import os
import shutil
import subprocess
import sys

SCHEMAS = (
    "org.gnome.desktop.wm.keybindings",
    "org.gnome.shell.keybindings",
    "org.gnome.mutter.keybindings",
    "org.gnome.settings-daemon.plugins.media-keys",
)
GHOSTS = ["<Super>a", "<Super>b", "<Super>d", "<Super>Tab", "<Super>Up", "<Super>Down"]
# Harmless target: workspace 12 does not exist unless you really open 12 of them.
SINK = "org.gnome.desktop.wm.keybindings switch-to-workspace-12"
STATE_DIR = os.environ.get("XDG_STATE_HOME") or os.path.expanduser("~/.local/state")
BACKUP = os.path.join(STATE_DIR, "chuwi-touchpad-fix.json")


def gsettings(*args, check=True):
    return subprocess.run(["gsettings", *args], check=check, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def normalize(accelerator):
    return accelerator.lower().replace("<mod4>", "<super>")


def is_ghost(accelerator):
    return normalize(accelerator) in map(normalize, GHOSTS)


def find_changes():
    """Return {"schema key": (old value, new value)} for every affected shortcut."""
    changes = {}
    for schema in SCHEMAS:
        for line in gsettings("list-recursively", schema, check=False).splitlines():
            _, key, value = line.split(" ", 2)
            if not value.startswith(("[", "@as [")):
                continue
            old = ast.literal_eval(value.removeprefix("@as "))
            new = [a for a in old if not is_ghost(a)]
            if f"{schema} {key}" == SINK:
                new += GHOSTS
                if sorted(map(normalize, new)) == sorted(map(normalize, old)):
                    continue
            if new != old:
                changes[f"{schema} {key}"] = (value, str(new) if new else "@as []")
    return changes


def load_backup():
    if not os.path.exists(BACKUP):
        return {}
    with open(BACKUP) as f:
        return json.load(f)


def apply():
    changes = find_changes()
    if not changes:
        print("Nothing to do: the phantom shortcuts are already blocked.")
        return
    # Older entries win: they hold the values from before the first run.
    backup = {name: old for name, (old, _) in changes.items()} | load_backup()
    os.makedirs(STATE_DIR, exist_ok=True)
    with open(BACKUP, "w") as f:
        json.dump(backup, f, indent=2)
    for name, (old, new) in changes.items():
        gsettings("set", *name.split(), new)
        print(f"{name.split()[1]}: {old} -> {new}")
    print("Done. No reboot needed.")


def undo():
    backup = load_backup()
    if not backup:
        sys.exit("No backup found: nothing to restore.")
    for name, value in backup.items():
        gsettings("set", *name.split(), value)
        print(f"{name.split()[1]}: restored {value}")
    os.remove(BACKUP)


def main():
    parser = argparse.ArgumentParser(description="Disable shortcuts triggered by phantom Chuwi touchpad gestures (GNOME)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="exit 0 if the fix is applied, 1 if not")
    group.add_argument("--undo", action="store_true", help="restore the previous shortcuts")
    args = parser.parse_args()
    if not shutil.which("gsettings"):
        sys.exit("gsettings not found: this script is for GNOME. See the README for other desktops.")
    if os.geteuid() == 0:
        sys.exit("Do not use sudo: shortcuts belong to your user.")
    if args.check:
        pending = find_changes()
        print("Not applied." if pending else "Applied.")
        sys.exit(1 if pending else 0)
    if args.undo:
        undo()
    else:
        apply()


if __name__ == "__main__":
    main()
