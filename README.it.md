[English](README.md) | **Italiano**

# Fix touchpad Chuwi per Linux: finestre che si minimizzano o cambiano da sole

Impedisce al touchpad di **Chuwi Hi10 X, Hi10 Air e tastiere staccabili simili** di minimizzare le finestre, mostrare il desktop o aprire la panoramica a caso su Linux con GNOME.

È la versione Linux del noto rimedio con AutoHotkey per Windows 10.

## È il mio problema?

- Le finestre si minimizzano, cambiano o si ridimensionano mentre muovi solo il puntatore.
- La griglia delle app si apre da sola.
- Mentre scorri compaiono lettere a caso come `d` o `b`, per esempio nella barra di ricerca di GNOME.
- `lsusb` mostra `1c4f:0063` (SiGma Micro), la tastiera usata sull'Hi10 X.
- Succedeva anche su Windows.

## Installazione

Solo per GNOME, senza root e senza riavviare:

```bash
git clone https://github.com/vinciraia99/chuwi-touchpad-fix-linux
cd chuwi-touchpad-fix-linux
python3 chuwi_touchpad_fix.py
```

Per ripristinare le tue scorciatoie:

```bash
python3 chuwi_touchpad_fix.py --undo
```

Non usare `sudo`: le scorciatoie appartengono al tuo utente.

## Perché succede

Il touchpad non dice a Linux di essere un touchpad: si presenta come un normale mouse USB e i gesti li gestisce il firmware della tastiera. Quando scambia un dito per tre, invia una scorciatoia di Windows. Sull'Hi10 X, per esempio, scorrere dal bordo superiore verso il basso invia Win+D.

Per lo stesso motivo le impostazioni touchpad di GNOME e libinput non hanno effetto. Il sistema vede solo normali tasti premuti.

## Cosa cambia

Toglie queste scorciatoie dalla loro azione normale, dopo aver salvato i valori precedenti:

| Scorciatoia | Cosa fa di solito in GNOME |
|---|---|
| Super+A | apre la griglia delle app |
| Super+Tab | cambia applicazione |
| Super+Su / Super+Giù | ingrandisce / ripristina |
| Super+D, Super+B | di solito nulla |

Le scorciatoie vengono poi assegnate a "passa all'area di lavoro 12", che non fa nulla perché quell'area non esiste. È un passaggio importante: se fossero solo rimosse, il tasto arriverebbe all'app, che scriverebbe una `d`, una `b` o una `a`.

Perdi queste scorciatoie anche sulla tastiera vera. **Alt+Tab** funziona ancora, e anche il tasto Super da solo.

## Altri desktop

Lo script non li supporta, ma l'idea è la stessa: nelle impostazioni della tastiera assegna quelle scorciatoie a un'azione che non fa nulla. Non limitarti a rimuoverle, o le app potrebbero scrivere lettere a caso. Su KDE Plasma guarda in Impostazioni di sistema → Scorciatoie.

## I tasti scrivono numeri invece di lettere?

Se U, I, O, J, K, L scrivono cifre, come se Fn fosse bloccato, è acceso il NumLock. Premi NumLk (forse con Fn), poi impedisci a GNOME di riaccenderlo a ogni accesso:

```bash
gsettings set org.gnome.desktop.peripherals.keyboard numlock-state false
gsettings set org.gnome.desktop.peripherals.keyboard remember-numlock-state false
```

## Cosa non risolve

Se il puntatore salta o clicca da solo, questo fix non aiuta. Chi ha questi tablet segnala lo stesso problema anche su Windows, senza una soluzione affidabile.

## Stato

Confermato nel primo uso reale su un Chuwi Hi10 X con CachyOS e GNOME 51. Verificato anche con tasti simulati: le sei scorciatoie vengono bloccate, non compaiono lettere a caso e `--undo` ripristina le impostazioni originali. L'elenco delle scorciatoie fantasma viene dalle segnalazioni degli utenti qui sotto. Se lo usi da tempo, apri una issue con modello e desktop: ogni riscontro è utile.

## Riferimenti

- [Il touchpad mi porta al desktop (Hi10 X, in inglese)](https://forum.chuwi.com/t/touchpad-takes-me-to-desktop/8320)
- [Gesti interpretati male (Hi10 Air, in inglese)](https://www.windowsphoneinfo.com/threads/chuwi-hi10-air-touchpad-issue-misinterpreted-gestures.180919/)

## Licenza

MIT
