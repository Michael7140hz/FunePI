# FunePI landscape fork (test build)

This package is the **landscape fork** of FunePI, kept apart from the main (portrait) build
so it can be tried on hardware and thrown away if it goes wrong. It is built from the
`landscape` branch; the main build is unchanged.

## What this stage has

Stage 1 of the landscape work:

- The panel runs in landscape at 1024×600. Rotation is **0** or **180** (web panel:
  player > settings > screen, or `FUNEOS_ROTATE` in `/etc/funeos/funeos.conf`).
  Touch follows the rotation at each start.
- funeOS's own landscape layout (from its landscape handheld build), sized for the panel:
  home, music, artist and album pages, now playing, the volume overlay, queue, settings,
  menus and the screensaver.
- Everything else is the same as the main build (Bluetooth, DAC, screen timeout,
  media keys, web panel, music share).

The redesigned landscape screens (the mockups) come in later stages, a few screens
per build: now playing with the split controls overlay and the two-column queue first,
then home and the music lists, then settings, Bluetooth and the rest.

## Install

Same as the main build: copy `funeos-rpi-landscape-prebuilt.tar.gz` to the Pi and run the
installer, or upload it in the web panel's update page. An install over the portrait
build moves the rotation from 90/270 to 0. If the picture is upside down, pick
"landscape, 180°" in the web panel.

## Going back to the main build

Install the main `funeos-rpi-prebuilt.tar.gz` again, then set the portrait rotation:

    sudo sed -i 's/^FUNEOS_ROTATE=.*/FUNEOS_ROTATE=90/' /etc/funeos/funeos.conf
    sudo systemctl restart funeos

(use 270 if that was your rotation before). Settings, music and pairings are kept.
