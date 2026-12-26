**English** | [Italiano](README.it.md)

# Chuwi touchpad fix for Linux: windows minimizing or switching by themselves

Stops the touchpad on **Chuwi Hi10 X, Hi10 Air and similar detachable keyboards** from randomly minimizing windows, showing the desktop or opening the overview on Linux with GNOME.

It is the Linux version of the well-known AutoHotkey workaround for Windows 10.

## Is this my problem?

- Windows minimize, switch or resize while you are just moving the pointer.
- The app grid opens by itself.
- Random letters such as `d` or `b` appear while you scroll, for example in the GNOME search bar.
- `lsusb` shows `1c4f:0063` (SiGma Micro), the keyboard used on the Hi10 X.
- The same thing happened on Windows.

## Install

GNOME only, no root and no reboot needed:

```bash
git clone https://github.com/vinciraia99/chuwi-touchpad-fix-linux
cd chuwi-touchpad-fix-linux
python3 chuwi_touchpad_fix.py
```

To restore your shortcuts:

```bash
python3 chuwi_touchpad_fix.py --undo
```

Do not use `sudo`: shortcuts belong to your user.

## Why it happens

The touchpad does not tell Linux that it is a touchpad: it shows up as a plain USB mouse, and the keyboard firmware handles gestures by itself. When it mistakes one finger for three, it types a Windows shortcut. On the Hi10 X, for example, swiping down from the top edge sends Win+D.

For the same reason the touchpad settings in GNOME and libinput have no effect on it. The system only sees normal key presses.

## What it changes

It takes these shortcuts away from their normal action, and saves the old values first:

| Shortcut | What GNOME does with it by default |
|---|---|
| Super+A | open the app grid |
| Super+Tab | switch application |
| Super+Up / Super+Down | maximize / restore |
| Super+D, Super+B | usually nothing |

The shortcuts are then assigned to "switch to workspace 12", which does nothing because that workspace does not exist. This matters: if they were simply unassigned, the key would reach the app and type a stray `d`, `b` or `a`.

You also lose these shortcuts on the real keyboard. **Alt+Tab** still works, and so does the Super key alone.

## Other desktops

The script does not support them, but the idea is the same: in the keyboard settings, assign those shortcuts to an action that does nothing. Do not just remove them, or apps may type stray letters. On KDE Plasma look in System Settings → Shortcuts.

## Keys type numbers instead of letters?

If U, I, O, J, K, L type digits, as if Fn were stuck, NumLock is on. Press NumLk (maybe with Fn), then stop GNOME from turning it back on at login:

```bash
gsettings set org.gnome.desktop.peripherals.keyboard numlock-state false
gsettings set org.gnome.desktop.peripherals.keyboard remember-numlock-state false
```

## What it does not fix

If the pointer jumps or clicks by itself, this will not help. Owners report that problem on Windows too, with no reliable solution.

## Status

Confirmed in first real use on a Chuwi Hi10 X with CachyOS and GNOME 51. Also checked with simulated key presses: all six shortcuts are swallowed, no stray letters are typed, and `--undo` restores the original settings. The list of phantom shortcuts comes from the owner reports below. Long-term feedback is welcome: open an issue with your model and desktop.

## References

- [Touchpad takes me to desktop (Hi10 X)](https://forum.chuwi.com/t/touchpad-takes-me-to-desktop/8320)
- [Misinterpreted gestures (Hi10 Air)](https://www.windowsphoneinfo.com/threads/chuwi-hi10-air-touchpad-issue-misinterpreted-gestures.180919/)

## License

MIT
