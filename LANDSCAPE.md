# FunePI landscape fork (test build)

This package is the **landscape fork** of FunePI, kept apart from the main (portrait) build
so it can be tried on hardware and thrown away if it goes wrong. It is built from the
`landscape` branch; the main build is unchanged.

## What this stage has

Stage 2 of the landscape work:

- The panel runs in landscape at 1024×600. Rotation is **0** or **180** (web panel:
  player > settings > screen, or `FUNEOS_ROTATE` in `/etc/funeos/funeos.conf`).
  Touch follows the rotation at each start.
- **Now playing** fills the screen: large art on the left with the progress bar under it;
  artist, album, song, the next songs and the shuffle/repeat/heart rings on the right.
  Tapping the art opens the controls overlay as in portrait.
- **Controls overlay** (option A): the volume number and the song on the left half;
  +, previous, pause, next and − on the right half.
- **Queue** in two columns, a screenful at a time: each page reads down the left column and
  carries on down the right, and scrolling settles on the next page. Tap a song to play it,
  hold it for the same menu as before.
- **Knob/keyboard next and previous**: on now playing the art slides over as after a swipe;
  on other screens the controls overlay opens with the new song.
- **Artist and album pages** in two columns: name, art and the play/add/shuffle rings on
  the left; albums or tracks on the right.
- **Home**: the quickplay pins on the left at full width; the menu centred on the right,
  with the play-all button next to "music" (drawn where it responds to touch).
- **Settings**: the section tabs across the top as in portrait; the settings list on the left
  half; tap a setting and its choices show on the right half (tap one to pick it, tap another
  setting or a tab to close). Accent colour, sleep timer and LED pickers keep the sheet.
- **Bluetooth**: "playing here" on the left half (the connected headset, its state and a
  disconnect action, or the DAC when nothing is connected); search and the devices on the right.
- **Bluetooth receiver**: pairing is a "pair" row at the top of the receiver tab (the separate
  pairing tab is gone). A phone streaming to the Pi plays through the DAC.
- **Hold menus** (album, artist, song, playlist): the actions in two columns, so they all fit
  without scrolling. Short menus and value pickers keep one column.
- Wider album grid (8 across). The other music lists, menus and the screensaver
  are funeOS's own landscape layout, sized for the panel.
- Everything else is the same as the main build (Bluetooth, DAC, screen timeout,
  media keys, web panel, music share).

All screens in the landscape mockups are now done; further changes come from testing.

## Install

Same as the main build: copy `funeos-rpi-landscape-prebuilt.tar.gz` to the Pi and run the
installer, or upload it in the web panel's update page ("choose file"). After that, the
update page's "get the latest release" fetches the landscape branch's package. An install over the portrait
build moves the rotation from 90/270 to 0. If the picture is upside down, pick
"landscape, 180°" in the web panel.

## Going back to the main build

Install the main `funeos-rpi-prebuilt.tar.gz` again, then set the portrait rotation:

    sudo sed -i 's/^FUNEOS_ROTATE=.*/FUNEOS_ROTATE=90/' /etc/funeos/funeos.conf
    sudo systemctl restart funeos

(use 270 if that was your rotation before). Settings, music and pairings are kept.

This build also points the web panel's "get the latest release" at the landscape branch.
To point it back at the main build:

    sudo sed -i 's#raw/landscape/release/funeos-rpi-landscape-prebuilt#raw/main/release/funeos-rpi-prebuilt#' /etc/funepi/update.conf
