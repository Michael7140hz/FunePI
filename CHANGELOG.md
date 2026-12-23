# Changelog

All notable changes to FunePI. FunePI is still under development, so your mileage may vary.

## landscape-15 (2026-12-23, `landscape` branch only)

### Added
- **Maintainer guide** (`docs/MAINTAINERS.md`, also `build/rpi/MAINTAINERS.md` in the source), with a section on the landscape layouts: the 540-unit threshold, the `*Land` tokens, the paged two-column queue, the settings side picker and the list-layer rules.
- **Software bill of materials** (`docs/SBOM.md` and `docs/sbom.spdx.json`, SPDX 2.3) with a CVE review of every component.
- **Code comments** throughout the web panel, Bluetooth helper, systemd units and FunePI's player changes, including the landscape layouts.

### Security
- CVE review (December 2026): no known exploitable open CVE in the shipped build. Install OS updates to get Samba's December 2026 fixes (trixie 2:4.22.11+dfsg-0+deb13u3). Watch list and details in `docs/SBOM.md`.
- No code behaviour changed; the package no longer carries a stray compiled-Python cache file.

## landscape-14 (2026-12-23, `landscape` branch only)

### Changed
- Hold menus (album, artist, song, playlist) lay their actions out in two columns, read down the left column then the right, so every action fits without scrolling. Menus with fewer than four actions, value pickers and dialogs keep one column.

### Security
- No new packages and no new inputs or network paths.

## landscape-13 (2026-12-23, `landscape` branch only)

### Fixed
- Bluetooth receiver: pairing a phone now works. Before accepting a phone, funeOS writes a "pairing in progress" record; on the Pi that write went to a folder that does not exist there (`/data`, as root on funeOS's handhelds), so every phone pairing was refused and the phone forgotten ("pairing record not written"). The record now lives in `/var/lib/funeos/con`, owned by the player.

### Security
- No new packages and no new inputs or network paths. The records folder is the player's own (mode 0700). The phone-app companion paths now also sit there instead of `/tmp` and `/etc`; the companion stays off on the Pi.

## landscape-12 (2026-12-23, `landscape` branch only)

### Changed
- Bluetooth receiver: pairing moved into the receiver tab as a "pair" row at the top (tap it so your phone can find the player; it counts down while pairing is open). The separate pairing tab is gone. A phone streaming to the Pi plays through the DAC as before.

### Security
- No new packages and no new inputs or network paths; the pair row opens the same pairing window as the old pairing tab.

## landscape-11 (2026-12-23, `landscape` branch only)

### Changed
- Bluetooth follows the mockup's split: "playing here" on the left half (the connected headset with its state and a disconnect action, or the DAC when nothing is connected), with search and the paired and found devices on the right half. Tapping a device works as before.

### Security
- No new packages and no new inputs or network paths; the disconnect action posts the same command as tapping the connected device.

## landscape-10 (2026-12-23, `landscape` branch only)

### Changed
- Settings now follow the approved mockup: the section tabs stay across the top as in portrait, the settings list sits on the left half, and tapping a setting shows its choices on the right half. Tap a choice to pick it; tap another setting or a tab to close. The accent colour, sleep timer and LED pickers keep the sheet.
- Replaces landscape-9's section column, which moved too far from how funeOS works.

### Security
- No new packages and no new inputs or network paths.

## landscape-9 (2026-12-23, `landscape` branch only)

### Changed
- Settings in a split view: the sections in a column on the left, the chosen section's settings on the right. Tap a section to switch; the swipe tabs across the top are gone in landscape.

### Security
- No new packages and no new inputs or network paths.

## landscape-8 (2026-12-23, `landscape` branch only)

### Changed
- Music > songs: back to the earlier layout (title, with artist and album below, grouped under # and A–Z), which reads better on this panel than the table from landscape-7. The artist page's songs-tab fix stays.

### Security
- No new packages and no new inputs or network paths.

## landscape-7 (2026-12-23, `landscape` branch only)

### Changed
- Music > songs: each song is one table line, with title, artist and album in columns.

### Fixed
- Artist page, songs tab: the songs were drawn behind the left column and could not be seen; they now show in the right column.

### Security
- No new packages and no new inputs or network paths.

## landscape-6 (2026-12-23, `landscape` branch only)

### Fixed
- Home: the play-all button is drawn next to "music", where it responds to touch (it was drawn over the quickplay pins).
- Home: the quickplay pins use their full landscape width instead of being cut off mid-tile.

### Changed
- Home: the menu sits centred on the right side of the screen.

### Security
- No new packages and no new inputs or network paths.

## landscape-5 (2026-12-23, `landscape` branch only)

### Fixed
- Queue: a long queue no longer scrolls blank. The two-column queue now skips the cached list layer used for smooth scrolling (it could not hold two rows per line) and redraws the screen as it scrolls.
- Queue: pages line up at the end of a long queue too (the last page started with a half-cut row).

### Security
- No new packages and no new inputs or network paths.

## landscape-4 (2026-12-23, `landscape` branch only)

### Fixed
- Artist page: play, add and shuffle now work (the taps went to the album list beside them). The album page's buttons got the same fix.
- Album page: the whole big "album" word goes back, not just its left part.
- Queue: the slowdowns, missing rows and blank screens when scrolling a very long queue (such as the whole library shuffled). Two columns need about twice as much text drawn, so the text caches are now 24 MB and 6 MB (were 9 and 2.25).

### Changed
- Queue pages: each screenful reads down the left column and carries on down the right; scrolling settles on the next screenful, so a moved song stays next to its neighbours.
- A knob or keyboard's next/previous key slides the art over on now playing as a swipe does, and opens the controls overlay with the new song on other screens.

### Security
- No new packages and no new inputs or network paths. The player may use about 64 MB more memory (text cache and the art cache raised in landscape-1).

## landscape-3 (2026-12-22, `landscape` branch only)

### Changed
- Landscape stage 2, so screens no longer bunch up on the left of the 1024×600 panel:
  - Now playing: large art on the left with the progress bar under it; song details, next songs and the shuffle/repeat/heart rings on the right.
  - Controls overlay (option A): volume number and song on the left, the +/previous/pause/next/− controls in the right half.
  - Queue in two columns. Tap plays the song; hold opens the same menu.
  - Artist and album pages in two columns: art and rings on the left, albums or tracks on the right.
  - Album grid 8 across.
- README screenshots updated.

### Security
- No new packages and no new inputs or network paths; layout changes only.

## landscape-2 (2026-12-22, `landscape` branch only)

### Changed
- The web panel's "get the latest release" now fetches this branch's landscape package instead of main's portrait one, which would have replaced the fork. Installing swaps the stock main link for the landscape one; a link set by hand is left alone. LANDSCAPE.md says how to point it back.
- README screenshots show the landscape build at 1024×600.

## landscape-1 (2026-12-22, `landscape` branch only)

### Added
- Landscape test fork, stage 1: the 1024×600 panel in landscape (rotation 0 or 180), with funeOS's own landscape layout sized for the panel. Separate package, `funeos-rpi-landscape-prebuilt.tar.gz`; the main build is unchanged. See LANDSCAPE.md.

### Security
- No new packages. The art cache may use up to 128 MB (was 83 MB) for the landscape thumbnail sizes.

## 0.7.0 (2026-12-22)

### Added
- **Media keys**: a USB keyboard's media keys, a USB volume knob or a media remote now control the player from any page, alongside the touch screen: play/pause, next, previous, and volume up/down (with the volume overlay). Mute and stop pause the music (funeOS has no separate mute). A key press counts as activity for the screen timeout and wakes a black screen. Other keys are ignored. With `FUNEOS_LOG_INFO=1` the log shows each key's code, which helps when setting up a programmable knob.

### Security
- No new packages. Only the media key codes listed above are acted on; the keyboard layout the compositor offers is not read, and switching to a text console with Ctrl+Alt+F-keys stays off.

## 0.6.4 (2026-12-21)

### Changed
- If music starts while the screen is black (from a Bluetooth headset's play button, for example), the screen now wakes by itself to show the player, followed by the now-playing screensaver after its usual delay.

## 0.6.3 (2026-12-21)

### Changed
- **Slideshow removed.** The screen-off slideshow caused more problems than it solved (among them, music paused when it appeared), so it is gone: the **screen off shows** setting, the web panel's **pictures** button, and the `swayimg` and `swayidle` packages from new installs. Updating removes the old slideshow script and the `FUNEOS_SLIDE_SECONDS` setting. Pictures you uploaded stay in the Music share's `Pictures` folder. To remove the two packages from a Pi that already has them: `sudo apt remove swayimg swayidle`.

### Fixed
- The screen timeout went black while music was playing, hiding the now-playing screensaver. It now only counts while the player is left alone: nothing playing and no touches. It starts counting from the last touch or from when the music stopped, whichever came later.

## 0.6.2 (2026-12-21)

### Fixed
- The slideshow flashed and closed straight away. The screen (cage) counts the slideshow window taking focus as activity, and that "activity" ran the stop. The slideshow now has its own watcher that waits until the window has settled, so only a real touch stops it.

## 0.6.1 (2026-12-21)

### Fixed
- The slideshow never appeared: its viewer (`imv`) started but, drawing with the GPU, never got a window on the Pi's screen. It now uses `swayimg`, which draws in software and does. This also drops imv's FreeImage library from the picture path.
- With no pictures the slideshow had no black image to show: the installer removed it right after copying it.
- The slideshow's errors now go to the journal instead of being discarded.

## 0.6.0 (2026-12-21)

### Added
- **Screen-off settings in settings > display**: **screen off after** (moved from power) and **screen off shows**, black or slideshow.
- **Slideshow**: when the screen times out it shows the pictures in the music library's **Pictures** folder full screen, in a random order (30 seconds each, `FUNEOS_SLIDE_SECONDS` in `/etc/funeos/funeos.conf`). A tap closes it and goes nowhere else. Only JPEG and PNG files are shown; with none, the screen goes black.
- **Pictures in the web panel**: the music page has a **pictures** button that opens that folder for uploads; the Music share reaches it too, as `Pictures`.

### Security
- New Debian packages `imv` and `swayidle` (no CVEs listed for trixie's versions). Pictures are checked by their first bytes and decoded by libjpeg-turbo or libpng; imv also links FreeImage (unfixed CVEs), which is only tried for a file those two reject, and runs inside the player's sandbox. (0.6.1 replaces imv with swayimg.)

## 0.5.0 (2026-12-21)

### Added
- **Screen timeout against burn-in.** The always-on panel now goes black after **settings > power > screen off after** (5 minutes without a touch by default; 10 seconds to 30 minutes, or never), and a tap wakes it without pressing anything underneath. While music plays, funeOS's moving now-playing screensaver shows first. funeOS's desktop build leaves this to a desktop, so the Pi had none.

## 0.4.6 (2026-12-21)

### Fixed
- Unplugging the HDMI cable (or switching the panel off) and plugging it back in left the screen unrotated. The panel comes back at its defaults, and FunePI only set it up when the player started. A small watcher now notices within about 2 seconds and sets the rotation and display mode again.

## 0.4.5 (2026-12-21)

### Fixed
- The display mode setting (for a shimmering screen) only reached the text console. The player's compositor picks the panel's own mode and ignores the kernel's `video=` setting, so the shimmer could come back after a reboot or an update. The setting now also sets the player's screen (`FUNEOS_MODE` in `/etc/funeos/funeos.conf`), and the player's log names the mode actually in use (`funeos-session: screen …`).

## 0.4.4 (2026-12-21)

### Changed
- When Bluetooth headphones or a speaker drop out mid-song, the song now carries on through the DAC after a 2 second wait (in case they come straight back), at a safe volume. Before, funeOS paused the song the way a handheld does, and the play button could stay out of step until it was paused and played again.

## 0.4.3 (2026-12-21)

### Fixed
- Bluetooth headphones and speakers connected but stayed silent. funeOS's desktop build sends audio straight to the sound server and has no switch between the DAC and Bluetooth (its players have one), so the Bluetooth link had nothing to move. The Pi build now has that switch: music goes to the headset while it's connected and back to the DAC when it disconnects.

### Added
- `FUNEOS_LOG_INFO` in `/etc/funeos/funeos.conf`: set it to 1 and restart the player for funeOS's detailed log (Bluetooth role, routing and output) in the journal.

## 0.4.2 (2026-12-21)

### Fixed
- Connected Bluetooth headphones still got no sound. funeOS's Bluetooth starts in receiver mode by default (the player as a speaker a phone streams to), where a headset can connect but nothing is sent to it. FunePI now starts in transmitter mode, which sends music out to headphones and speakers. Receiver mode is still on the bluetooth page until the next start.

## 0.4.1 (2026-12-21)

### Fixed
- Music kept playing through the DAC with Bluetooth headphones connected, and the Bluetooth on/off switch was missing. funeOS's desktop build compiles those parts of its screens out (they don't apply to a PC's read-only Bluetooth); they now come back whenever FunePI's full Bluetooth stack is running. With Bluetooth on and headphones or a speaker connected, music goes to them; when they disconnect, or Bluetooth is off, it goes back to the DAC.

### Added
- **bluetooth > settings** has the on/off switch again. Off powers the radio down, so nothing reconnects by itself.
- **settings > priority**: Bluetooth first (the default on the Pi, where the DAC has no plug to sense) or the DAC first.

## 0.4.0 (2026-12-21)

### Added
- **Bluetooth headphones and speakers.** Pair from funeOS's own **settings > bluetooth**; music plays through them with AAC, aptX, aptX HD or LDAC. The desktop build funeOS ships had Bluetooth in a read-only mode (it never switched the radio on or sent audio), so FunePI now runs funeOS's full Bluetooth stack, the one its players use: BlueZ 5.87 and bluez-alsa 5.0.0, as sandboxed root services on a private bus. The player stays unprivileged and asks a small helper, which checks who's asking and what, to start the stack or switch its role.

### Security
- BlueZ 5.87 plus 28 fixes from 5.88: CVE-2026-80186 (stack overflow parsing a device name during a scan, reachable by any device in range), CVE-2026-80185, CVE-2026-75032 and CVE-2026-85218, and the other 5.88 memory-safety and crash fixes in the parts this build compiles. Raspberry Pi OS's own BlueZ (5.82, with these CVEs unpatched in trixie) is masked.

## 0.3.2 (2026-12-21)

### Fixed
- Updating funeOS from the web panel left the screen black. The installer stopped the player to replace its files and left starting it again to a reboot. It now starts the player again whenever it was running before (an update from the web panel or by hand), and the page shows the new version when it's done. A first install still asks for a reboot.
- Every install made another backup copy of `config.txt`, even when nothing in it changed. The boot config is now only rewritten, and backed up, when the sound card setting changes; then the panel shows the restart banner.

## 0.3.1 (2026-12-21)

### Fixed
- Touch could end up turned the wrong way after reinstalling: running the installer again without `--rotate` reset the screen to 90° while touch stayed at whatever it was. The installer now keeps the rotation you already had, and the player sets touch to match the screen every time it starts.

### Added
- **player > settings > display mode** in the web panel. Picking the panel's own size (for example 1024x600 at 60 hz) fixes a shimmering or sideways-shifting picture; it adds `video=HDMI-A-1:1024x600@60` to `/boot/firmware/cmdline.txt` (keeping it on one line, with a backup) and asks for a restart. The command to do the same by hand is in the guide's troubleshooting table.
- **player > settings > touch**: "same as the screen" (the default), or a fixed rotation if taps land in the wrong place (`FUNEOS_TOUCH_ROTATE`).

## 0.3.0 (2026-12-21)

### Fixed
- Every song failed with "Can't play". funeOS's hosted build only plays through a sound server (an ALSA plugin device, as upstream's PC build does with PipeWire) and refused the direct hardware device FunePI gave it. funeOS now plays through PipeWire, running in the player account's own session. FunePI points PipeWire at the DAC HAT and lets it switch the DAC to each track's sample rate, so music isn't resampled.

### Changed
- Installs `pipewire`, `pipewire-alsa`, `wireplumber` and `dbus-user-session` (not `pipewire-pulse`, whose PulseAudio layer has open CVEs in trixie).
- Volume is PipeWire's, so the web panel's "volume control" setting is gone.

## 0.2.2 (2026-12-21)

### Fixed
- Uploading music (and funeOS packages) in the web panel dropped the whole session with "Server has closed the connection". Uploads were sent in 1 MiB messages, and Cockpit closes the connection on any message of 128 KiB or more. They now go in 64 KiB messages.

## 0.2.1 (2026-12-21)

### Fixed
- funeOS crashed at every start (`status=6/ABRT`) once the console switch was fixed. The service's `ProtectHome=yes` also hides `/run/user`, so cage couldn't create its Wayland socket there. The unit now hides `/home` and `/root` directly instead. Found on a Pi 4 with Raspberry Pi's cage 0.3.1 and wlroots 0.20, which were also tested against.
- The security notes said the service blocks IP traffic with `IPAddressDeny`. That limit doesn't follow the player into its login session; the actual block is `RestrictAddressFamilies`, which stops it opening internet sockets at all. The docs now say so.
- The troubleshooting docs now show where the player's own log messages are (under its login session, not the service).

## 0.2.0 (2026-12-21)

### Added
- Web panel at `https://<hostname>.local:9090`: Cockpit (from trixie-backports) with FunePI pages styled after the Zune HD (black, Selawik type, pivot headers, magenta and orange accents).
  - **setup**: first-time walkthrough for the DAC, screen rotation and display, music storage and the share password. Opens by itself on the first visit; run it again from system.
  - **music**: browse the library with album art; add songs or whole album folders by button or drag and drop; new folder, rename, delete.
  - **player**: status and restart; rotation, display output, sound card and volume control, without editing config files.
  - **updates**: download the latest package from GitHub or upload one, verify its SHA-256 and install it as a background job; check for and install Raspberry Pi OS updates.
  - **system**: device, temperature, memory, storage and address; share password; music storage; links to Cockpit's logs, services, terminal and accounts; restart and shut down.
- Optional USB drive for big libraries (ext4, exFAT, FAT32 or NTFS, used as it is). It's mounted over the music folder, so the player and share follow it with no settings to change. It can get a copy of the music already on the SD card, and adding music is refused while it's unplugged.
- `Music` network share (Samba, SMB3 only) for dragging albums in from Windows or a Mac.
- Home-network firewall for the web panel and the share (`funepi-firewall`), refreshed when the network changes.
- `--no-admin` install option to leave all of the above out.

### Fixed
- funeOS showed only the text console and restarted every 10 seconds on Pi OS Lite. The display server waits 10 seconds for its console (tty7) to come to the front, and nothing switched to it. The service now switches first.
- A library path containing spaces was split when the player started.
- Uninstall `--purge` unmounts a USB music drive before deleting anything, and stops if it can't.

### Security
- Every web panel action goes through one helper. It keeps paths inside the library (no `..`, links or hidden names), accepts only music, art and lyrics uploads, whitelists setting values, and handles music as your own account, never as root.
- Update packages are copied into a root-only folder before their checksum and contents are checked. Links, absolute paths and files outside `funeos-rpi/` are refused.
- Cockpit 372 from trixie-backports avoids trixie 337's unauthenticated denial-of-service CVEs (CVE-2026-91149, CVE-2026-91150). Logins are HTTPS only, with a 15-minute idle timeout, no root login, and no logging in to other machines.
- Samba: no guest or anonymous access, signing required, NetBIOS and the AD domain controller masked, links not followed.

## 0.1.0 (2026-12-20)

First release: [funeOS](https://github.com/seilent/funeos) by seilent, ported to the Raspberry Pi 4 and 5.

### Added
- `rpi` board for funeOS: a 600×1024 portrait window, hosted under the `cage` kiosk compositor on Raspberry Pi OS Lite 64-bit (Debian 13 "trixie").
- Allo Boss and Allo Katana DAC HAT support: the installer enables the right overlay, and volume uses the DAC's own hardware control (`FUNEOS_VOLUME_CTL`).
- Portrait rotation for 1024×600 HDMI and DSI panels, with matching touch rotation (`funeos-touch-rotate`).
- Touch-only operation: the compositor's mouse pointer is hidden with a blank cursor theme.
- `install.sh` and `uninstall.sh`, which install funeOS as a sandboxed systemd service with no network access, running as a locked `funeos` account.
- `build-on-pi.sh`, which builds funeOS natively on the Pi with GCC 14.
- Prebuilt package `release/funeos-rpi-prebuilt.tar.gz`, with its SHA-256 checksum.
- SD card setup guide (`docs/setup-guide.md`) and a PowerShell script that downloads the build dependencies (`tools/get-funeos-deps.ps1`).

### Changed (patches against funeOS 229b8817)
- Fixed a build error so funeOS compiles with GCC 13 and 14 (upstream needs GCC 15).
- Updated the bundled dr_wav WAV reader to a newer upstream version with stricter file parsing.

### Known limitations
- Tested in builds and rendered screenshots only. Panel rotation, touch alignment and DAC detection still need checking on real hardware.
- funeOS pins Mbed TLS 3.6.7. Version 3.6.8 has security fixes, but this build only uses it to verify signatures.
