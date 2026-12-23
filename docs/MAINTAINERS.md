# FunePI landscape fork: maintainer guide

This file is for whoever has to fix, extend or rebuild FunePI, a person or another AI model.
It explains how the pieces fit, where each one lives, how to build and release, and which
rules the code depends on. User-facing setup is in `README.md`; every bundled component,
its version, licence, source checksum and CVE review is in `SBOM.md` and `sbom.spdx.json`.

## 1. What this is

* **funeOS** (https://github.com/seilent/funeos, GPL-3.0-or-later) is firmware for a
  Zune HD-style music player. Its player is C++ (`player/`), drawn by its own renderer,
  with its own decoders and its own Bluetooth stack.
* **FunePI** adds a Raspberry Pi 4/5 target to it: a board called `rpi`, an installer for
  Raspberry Pi OS Lite 64-bit (Debian 13 trixie), a Cockpit web panel, a Samba share and
  a firewall. It is kept as patches against funeOS commit `229b8817` (2026-12-17).
* **Hardware**: a 1024×600 HDMI or DSI touch panel and an Allo Boss (PCM5122) or Katana
  (ES9038Q2M) DAC HAT. This branch draws 1024×600 landscape.
* **Repository** https://github.com/Michael7140hz/FunePI, branch `landscape`:
  `patches/` (the git format-patch series), `release/` (prebuilt tarball and `.sha256`),
  `docs/`, `CHANGELOG.md`. The `main` branch is the portrait build; this landscape fork
  differs only in the UI layout, the rotation choices and the update URL.
* In the funeOS working tree the series lives on branch `landscape`
  (`git format-patch 229b8817..landscape` regenerates `patches/`).

## 2. How it runs on the Pi

```
systemd
 ├─ funeos.service            User=funeos, tty7, PAM session "funeos-cage"
 │    └─ cage -d              kiosk Wayland compositor, one app, invisible cursor
 │         └─ funeos-session  rotates the output (wlr-randr), picks mode, finds the DAC,
 │              │             writes ~/.asoundrc (ALSA "funeos" → PipeWire) and PipeWire's DAC/rate config
 │              └─ /opt/funeos/bin/funeos   the player (BOARD=rpi, hosted "pb" family, FD_NET=0)
 ├─ funeos-bt-bus.service     private D-Bus (dbus-daemon) at /run/funeos-bt/bus
 ├─ funeos-bt.service         bluetoothd 5.87 (root, CAP_NET_ADMIN/NET_BIND_SERVICE only)
 ├─ funeos-bt-alsa.service    bluealsad (root, CAP_SYS_NICE only)
 ├─ funeos-btctl.socket       → funeos-btctl@.service → funeos-btctl-server (checks caller is funeos)
 ├─ cockpit.socket            web panel on :9090 (HTTPS), FunePI pages in /usr/share/cockpit/funepi
 ├─ smbd                      Samba "Music" share, SMB3 + signing
 └─ funepi-firewall.service   nftables table "inet funepi": 9090 and 445 only from the LAN
```

* The player is unprivileged (no capabilities, no internet sockets via seccomp,
  read-only system, writes only `/var/lib/funeos` and its `/run/user` folder).
* Bluetooth: the player never talks to root directly. It sends a one-line request
  (start, stop, role) to `funeos-btctl.socket`; `funeos-btctl-server` accepts only the
  exact options funeOS uses. Raspberry Pi OS's own `bluetooth.service` is masked.
  Inspect with
  `sudo env DBUS_SYSTEM_BUS_ADDRESS=unix:path=/run/funeos-bt/bus /usr/libexec/funeos-bt/bluetoothctl`.
* Receiver mode (a phone plays through the Pi): funeOS keeps pairing records under
  `/var/lib/funeos/con` (owned by `funeos`, mode 0700). `player/app/main.cpp` points
  `con_root` there when the system Bluetooth stack is in use.
* Web panel: every button in `funepi.js` calls one command of
  `/usr/libexec/funepi/funepi-helper` (Python, documented per function). Root commands run
  through Cockpit's administrative access (sudo). Music changes run as the logged-in user.

## 3. Where things are installed

| Path | What | Written by |
|---|---|---|
| `/opt/funeos/bin/funeos`, `funeos-ctl`, `funeos-session`, `funeos-btctl` | player, its control tool, launcher, BT request client | install.sh, install-bt.sh |
| `/opt/funeos/share`, `/opt/funeos/licenses` | fonts, data, the blank cursor theme, licence texts | install.sh |
| `/etc/funeos/funeos.conf` | player settings (`FUNEOS_ROTATE` 0|180, `FUNEOS_OUTPUT`, `FUNEOS_CARD`, `FUNEOS_MODE`, `FUNEOS_LIBRARY`, `FUNEOS_LOG_INFO`…) | install.sh, web panel |
| `/etc/funeos/install.conf` | install choices (DAC, USER, ROTATE, ADMIN) reused by self-updates | install.sh |
| `/etc/systemd/system/funeos.service`, `/etc/pam.d/funeos-cage` | player unit and its PAM session | install.sh |
| `/usr/local/sbin/funeos-touch-rotate`, `/etc/udev/rules.d/99-funeos-touch.rules` | touch calibration matrix to match rotation | install.sh |
| `/boot/firmware/config.txt` | one marked funeOS block (DAC overlay); backup kept beside it | install.sh, web panel setup |
| `/var/lib/funeos/music`, `/var/lib/funeos/data`, `/var/lib/funeos/con` | library, player state, BT pairing records | install.sh, player |
| `/usr/libexec/funeos-bt/*`, `/etc/funeos-bt/*`, `/var/lib/funeos-bt` | BlueZ, bluez-alsa, bus config, pairings | install-bt.sh |
| `/usr/libexec/funepi/funepi-helper` | the web panel's only back end | install-admin.sh |
| `/usr/share/cockpit/funepi/` | `index.html`, `funepi.js`, `funepi.css`, `manifest.json` | install-admin.sh |
| `/etc/cockpit/cockpit.conf`, `/etc/samba/smb.conf` | hardened Cockpit and Samba config | install-admin.sh |
| `/usr/local/sbin/funepi-firewall`, NetworkManager dispatcher `90-funepi-firewall` | LAN-only rules, refreshed on network change | install-admin.sh |
| `/etc/funepi/update.conf` | optional `URL=` for "get latest" (default: this branch's `release/funeos-rpi-landscape-prebuilt.tar.gz`) | admin |
| `/var/lib/funepi/uploads`, `/var/lib/funepi/staging` | uploaded packages; root-only verified copies (newest three kept) | helper |

`uninstall.sh` reverses install.sh (`--purge` also removes the music folder and user);
`uninstall-admin.sh` and `uninstall-bt.sh` handle their parts.

## 4. Source map (what FunePI changes in funeOS)

| Path | Purpose |
|---|---|
| `player/board/rpi.h`, `boards.txt`, `configs.txt`, `values-rpi.txt` | the `rpi` board: canvas, family `pb`, defines `FD_BOARD_PB FD_BOARD_RPI FD_NET=0` |
| `player/ui/tokens-rpi.txt` → `tokens-rpi.h` | layout tokens for this board (generated, do not hand-edit the .h) |
| `player/app/main.cpp` | Pi start-up: system Bluetooth, `con_root`, library and mount from env |
| `player/ui/app.cpp`, `btpage.*`, `btstate.*`, `settings.cpp` | Bluetooth page (receiver "pair" row merged into the receiver pivot), screen timeout, host notes |
| `player/audio/build.sh`, `audio/src/alsalib.cpp` | dr_wav 0.14.7 pin; volume through PipeWire's Master control |
| `player/bt/build.sh`, `player/bt/bluez/90-01…90-28-*.patch`, `bt/link.cpp` | BT stack build for `BOARD=rpi` (glibc static), 28 upstream BlueZ security/crash fixes |
| `player/gfx/hostpresent.cpp`, `ui/mvmanuscript.cpp`, `ui/tokens.h`, `board/board.h` | GCC 14 build fix and small hosted-display fixes |
| `player/tools/*.txt` | lint allow-lists updated for the board |
| `build/rpi/` | `build-on-pi.sh`, `install*.sh`, `uninstall*.sh`, `files/` (units, session, configs, BT files), `admin/` (helper, Cockpit page, Samba, firewall), `README.md`, this file, SBOM |
| `player/ui/detail.*`, `nowplaying.*`, `overlay.*`, `hud.*`, `quickplay.cpp`, `rows.*`, `settings.*` (landscape) | two-column artist/album/queue pages, paged queue, split settings with side picker, split Bluetooth page, two-column hold menus, landscape now playing |
| `build/rpi/LANDSCAPE.md` | what the landscape fork changes and how to go back to main |

Every non-generated change carries a comment saying why. Python and shell files have a
docstring or header comment per function and per unit file.

## 5. Building

Two ways. Both download pinned third-party sources and check each against a SHA-256 in
the build scripts (`player/build.sh`, `player/pins.sh`, `player/audio/build.sh`,
`player/bt/build.sh`); a mismatch stops the build.

**On a Pi** (4 GB+): `git am` the patches onto `229b8817`, then
`BOARD=rpi player/bt/build.sh all` (Bluetooth) and `build/rpi/build-on-pi.sh`. Output:
`build/rpi/stage/`. Log: `build/rpi/build.log`.

**Cross-build on a PC** (Ubuntu 24.04 host, GCC 14, an arm64 sysroot of Ubuntu 24.04 with
libasound2-dev, libwayland-dev, libdbus-1-dev):

```sh
cd player
BOARD=rpi bash build.sh host                       # native build for tests and lints
FUNEOS_SHOT_ONLY="home nowplaying" BOARD=rpi bash build.sh shots   # PNG screens in out/rpi/shots
FUNEOS_SYSROOT=/path/to/rpi-sysroot FUNEOS_SYSTEM_TC=1 BOARD=rpi bash build.sh a64g   # Pi binary
BOARD=rpi bash bt/build.sh all                     # Bluetooth stack
```

After changing `tokens-rpi.txt` run `bash tools/tokens.sh`. After changing board values,
regenerate `board/values-rpi.txt` with `build/lib/values.sh rpi -DFD_BOARD_PB -DFD_BOARD_RPI -DFD_NET=0`.

**Lints run by the build** (a failure stops it):

* `palcheck`: every colour use (`kWhite`, `tok::color_*`) must have a line in
  `player/tools/palcheck.txt` of the form `path|exact line|count`. Change a drawing line
  and you must update its entry.
* `drawpath` / `boardifs`: no `#ifdef FD_BOARD_*` in UI code. Use runtime checks such as
  `board::kHosted && !bt_hosted()`.
* `tokens`: `tokens-rpi.h` must match `tokens-rpi.txt`.

## 6. UI rules the code depends on

* Layout units are fixed-point (`fx`, `kFxBits`). `to64(fx)` converts layout units to
  1/64 px. For a plain pixel integer use `x * 64`, never `to64(x)`; mixing them made text
  invisible once.
* Touch coordinates to screen px: `((int64_t)to_px(x) >> 10) >> 6`; compare with `kept_u()`.
* The GPU compositor draws list pages as layers (`list_geom`, `list_paint` → `draw_content`).
  Anything a list page draws outside rows must be drawn at the end of `draw_content`
  (after `page_ground`), and a page that needs whole redraws must be left out of
  `list_geom`.
* The hold/context menu sheet is shared by every page (`ui/overlay.cpp`).
* Keep to funeOS's own look: pivots, big lower-case headers, the Zune HD rhythm. New
  screens are checked against the mockups and shown before large layout changes.

## 7. Landscape specifics

* `landscape()` is true when `tok::canvasW > ((fx)540 << kFxBits)`; the rpi canvas is
  614.4 units wide. Landscape tokens end in `Land` (for example `homeFirstBaselineLand`,
  `homePitchLand`) and live in `tokens-rpi.txt`.
* Now playing uses the `kLay` layout table throughout; the volume overlay is centred with
  `vol_cx()`; next/previous slide the key with `NowPlaying::key_slide`.
* Artist and album pages are two columns (`kArtist.list_x`, `ring_clip`, `ring_top_u`).
* The queue is two columns and paged: `QueueRows::per`, `slot_at`, `row_of`;
  `QueuePage::step` snaps to whole pages. The list layer is off for the queue (it can't
  hold two-column rows), so the queue redraws whole pages; the list is exactly one page tall.
* Settings (mockup page 11): rows on the left half (`kSettingsRowsRight`), and a picker on
  the right half (`side_pick_ok`, `open_side_pick`, `draw_side_pick`, `side_pick_hit`,
  app `take_picked()`); accent, sleep and LED keep the sheet. While the picker is open,
  settings is excluded from `list_geom`.
* Bluetooth: `bt_half()` splits the page; "playing here" and disconnect on the left, the
  device list at `kBtListX`.
* Hold menus lay actions out in two columns (`Menu::two_col_`, `Menu::hit(x, y)`).
* Glyph caches are 24 MB / 6 MB; the memory gate total is 333568 KB.
* Rotation choices are 0 and 180 (the panel is already landscape).

## 8. Releasing

1. Commit on `landscape`. Run the host build (lints) and the `a64g` cross-build.
2. `git format-patch -q 229b8817..landscape -o <FunePI>/patches` (clear the folder
   first). Check the series: clone funeOS, `git checkout 229b8817`, `git am` all patches,
   and compare the tree hash with `landscape`.
3. Stage `funeos-rpi/`: the scripts and files from `build/rpi/`, `stage/bin/funeos`,
   `stage/bt/`, `stage/VERSION`. `stage/VERSION` reads `v0.6.0-135-gfaa1c58d-rpi-landscape-N`; releases are named landscape-N. No `__pycache__` or other build leftovers.
4. `tar --owner=0 --group=0 --sort=name -czf funeos-rpi-landscape-prebuilt.tar.gz funeos-rpi`, then
   `sha256sum funeos-rpi-landscape-prebuilt.tar.gz > funeos-rpi-landscape-prebuilt.tar.gz.sha256`.
5. Run the helper's own `check_package()` on the tarball (it must return None). Load the
   helper with `sys.dont_write_bytecode = True` so no `.pyc` appears in the tree.
6. Update `CHANGELOG.md`, the patch count in the repo README, `SBOM.md` /
   `sbom.spdx.json` if a component changed, and commit `release/` on `landscape`.

Self-update on the Pi (web panel > updates): `funeos-fetch` downloads the tarball and its
`.sha256` over HTTPS only (from `/etc/funepi/update.conf` `URL=` or the default), then
`funeos-update FILE SHA256` copies it into root-only staging, checks the checksum and that
every entry is a plain file or folder under `funeos-rpi/` (no links, no `..`, no absolute
paths), unpacks it with tarfile's `data` filter and runs its `install.sh` as a background
systemd job with the saved install choices. OS updates are separate (`os-check`,
`os-upgrade` → `apt-get full-upgrade`).

## 9. Security model and keeping it current

* Treat every music file and image as hostile input: the player parses them. Decoders are
  pinned and listed in `SBOM.md`; they change only when funeOS's pins change.
* The web panel trusts nothing from the page: the helper whitelists each setting's values
  (`SETTINGS`), keeps music paths inside the library (no `..`, links or hidden names),
  limits upload types (`AUDIO`, `IMAGES`, `EXTRAS`) and sizes, and refuses anything else
  with a `Refused` message shown to the user.
* Network exposure: only 9090 (Cockpit, HTTPS) and 445 (SMB3) listen, and the firewall
  limits both to private ranges and directly attached networks. The player has no network.
* Apt-managed parts (Cockpit from trixie-backports, Samba, PipeWire, cage, glibc…) are
  patched by `apt full-upgrade`. Statically linked parts (player decoders, the Bluetooth
  stack and its static glibc 2.39) only change with a rebuild; re-check their CVEs
  (see `SBOM.md`, "Watch list") before each release.
* When adding a component: pin its version and SHA-256 in the build script, ship its
  licence in `licenses/`, add it to `build/rpi/tools/sbom.py` and regenerate the SBOM.

## 10. Troubleshooting quick reference

| Symptom | Look at |
|---|---|
| Black screen / console only | `journalctl -b _UID=$(id -u funeos) \| grep -E 'ERROR\|cage:\|funeos-session'`, `systemctl status funeos` |
| No sound | `aplay -l`, the funeOS block at the end of `/boot/firmware/config.txt`, `funeos-session` lines in the journal |
| Bluetooth unavailable | `systemctl status funeos-btctl.socket funeos-bt funeos-bt-alsa`, `journalctl -b -u funeos-bt -u 'funeos-btctl@*'`, `ls /sys/class/bluetooth` |
| Receiver pairing fails | `ls -ld /var/lib/funeos/con` (owner funeos, 0700); `FUNEOS_LOG_INFO=1` then `journalctl -b _UID=$(id -u funeos) \| grep -i bluetooth` |
| Web panel unreachable | `systemctl status cockpit.socket funepi-firewall`, `sudo nft list table inet funepi` |
| Update fails | `journalctl -u funepi-funeos-update`, `/var/lib/funepi/staging/*/SHA256` |
| Wrong rotation or touch | `FUNEOS_ROTATE`, `FUNEOS_TOUCH_ROTATE` in `/etc/funeos/funeos.conf`, then `sudo systemctl restart funeos` |

More detail per symptom is in `README.md`, "Troubleshooting".
