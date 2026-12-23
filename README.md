# FunePI: funeOS for Raspberry Pi

> **This is the `landscape` branch**, a test fork that runs the panel in landscape. The
> main portrait build is on `main`. See [LANDSCAPE.md](LANDSCAPE.md) for what this build
> has, how to install it (`release/funeos-rpi-landscape-prebuilt.tar.gz`) and how to go back.

An unofficial port of [funeOS](https://github.com/seilent/funeos), the Zune HD-style music player firmware, to a Raspberry Pi 4 or 5 built as a desktop player: a 1024×600 touchscreen in landscape (this branch) and an Allo Boss or Katana DAC HAT.

This project is not made or supported by the funeOS developer. It is a set of patches against funeOS plus a Pi installer.

> **Status: still under development.** It builds and runs in testing, but it has not been tried on every panel and DAC combination yet, so your mileage may vary. See [CHANGELOG.md](CHANGELOG.md) for what has changed.

![funeOS rendered at 1024×600 in landscape](docs/screens.png)

*Screens rendered from the landscape build (landscape-14) at 1024×600: home, albums, artist, album, now playing, queue (two columns, paged), settings (list on the left, choices on the right) and Bluetooth (playing here on the left, devices on the right). Album art and device names are test fixtures.*

## Web panel

![The FunePI web panel](docs/webpanel.png)

*The FunePI pages in Cockpit, shown with sample data: the music library, first-time setup, updates, and system.*

Open `https://funeos.local:9090` from any computer or phone on your home network to:

- **Set up** the player the first time: DAC, screen rotation and display, music on the SD card or (optionally) a USB drive for big libraries, and the Music share password.
- **Add music**: upload songs or whole album folders, or drag them onto the page; make, rename and delete folders.
- **Run the player**: see whether it's running, restart it, and change rotation, display and sound card without editing config files.
- **Update**: install the latest FunePI package (checked against its SHA-256) and Raspberry Pi OS updates.
- **Look after the Pi**: temperature, memory, storage, logs, services, a terminal, restart and shut down.

The Pi also shares its music folder as `\\funeos.local\Music`, so you can drag albums onto it from Windows Explorer or a Mac's Finder.

## Install

Follow the **[SD card setup guide](docs/setup-guide.md)**. In short: flash Raspberry Pi OS Lite (64-bit, trixie) with Raspberry Pi Imager, copy [`release/funeos-rpi-prebuilt.tar.gz`](https://github.com/Michael7140hz/FunePI/raw/main/release/funeos-rpi-prebuilt.tar.gz) to the Pi, and run `sudo ./install.sh --dac boss` (or `--dac katana`). After a reboot, finish setup in the web panel at `https://funeos.local:9090`.

## Hardware

| Part | Supported |
| --- | --- |
| Board | Raspberry Pi 4 or 5, 2 GB RAM or more |
| OS | Raspberry Pi OS Lite 64-bit, Debian 13 "trixie" |
| Screen | 1024×600 HDMI or DSI touch panel, mounted landscape |
| DAC | Allo Boss (PCM5122) or Allo Katana (ES9038Q2M) |

## How it works

At boot, systemd starts `cage` (a minimal Wayland compositor for one app) as a locked `funeos` user. A launcher sets the panel to landscape (0° or 180°) with `wlr-randr`, finds the DAC, and starts funeOS. Audio goes through PipeWire to the DAC, the same way funeOS's own PC build plays; PipeWire switches the DAC to each track's own sample rate instead of resampling. It is touch-first: funeOS only takes touch input, and the installer hides the compositor's mouse pointer so nothing but the player is ever on screen. funeOS is built without networking, and the service is sandboxed with no IP access.

Bluetooth headphones and speakers work the way they do on funeOS's own players: pair them from funeOS's Bluetooth page and music plays through them while they're connected (back to the DAC when they disconnect or Bluetooth is off), with AAC, aptX, aptX HD and LDAC. FunePI runs funeOS's own Bluetooth stack (BlueZ 5.87 plus the 5.88 security fixes, and bluez-alsa 5.0.0) as root services on a private bus. The player stays unprivileged and asks a small checked helper to start the stack or switch its role.

The web panel is [Cockpit](https://cockpit-project.org/), Debian's admin console, with FunePI's own pages added in the Zune HD style. Every action on those pages goes through one small helper that checks paths, names and values before anything changes. Music is managed with your own account, never as root. The Music share is Samba, set to SMB3 only.

## Repository layout

| Path | Contents |
| --- | --- |
| `CHANGELOG.md` | What changed in each release |
| `docs/setup-guide.md` | Step-by-step SD card setup |
| `docs/MAINTAINERS.md` | How FunePI is built, installed and released, for maintainers and for loading into another AI model |
| `docs/SBOM.md`, `docs/sbom.spdx.json` | Software bill of materials: every component with version, licence, source checksum and CVE review (SPDX 2.3 JSON for tools) |
| `release/` | `funeos-rpi-prebuilt.tar.gz`, the ready-built package for the Pi (arm64), and its SHA-256 checksum |
| `patches/` | 50 patches against funeOS `229b8817` (2026-12-17): the `rpi` board, a GCC 14 fix, the volume-control patch, a dr_wav hardening bump, `build/rpi/` (build, install and uninstall scripts), the touch-only cursor fix, the web panel with its setup, Music share and firewall, the display-mode and touch settings, BlueZ security fixes, Bluetooth, the landscape layouts, and code comments, maintainer guide and SBOM |
| `tools/sbom.py` | Regenerates the SBOM files (`python3 tools/sbom.py landscape VERSION docs`) |
| `tools/get-funeos-deps.ps1` | Downloads and hash-checks the third-party sources the build needs, for building where those sites are blocked |

## Build from source

On a Pi running 64-bit Pi OS trixie (4 GB RAM or more recommended):

```sh
sudo apt install -y git
git clone https://github.com/Michael7140hz/FunePI.git
git clone https://github.com/seilent/funeos.git
cd funeos
git checkout 229b8817
git am ../FunePI/patches/*.patch
build/rpi/build-on-pi.sh
sudo build/rpi/install.sh --dac boss
```

`build-on-pi.sh` installs the build packages, uses the Pi's own GCC 14, and runs `BOARD=rpi player/build.sh dev`. Every third-party download is checked against a SHA-256 pinned in funeOS's build scripts. Expect 20–40 minutes on a Pi 5 and over an hour on a Pi 4. The output lands in `build/rpi/stage/`.

For Bluetooth, also build funeOS's Bluetooth stack before `build-on-pi.sh`: `BOARD=rpi player/bt/build.sh all` (it downloads BlueZ, bluez-alsa and their libraries, each checked against a pinned SHA-256). Without it the package installs without Bluetooth. The prebuilt package in `release/` includes it.

The patches apply to the commit above. funeOS moves quickly, so newer commits may need the patches rebased.

## Security notes

- funeOS runs as an unprivileged account with no password or login shell, under systemd sandboxing: no new privileges, no capabilities, read-only system directories, no IP sockets, and write access only to `/var/lib/funeos`.
- funeOS parses every audio file and image in the library, so add only files you trust.
- Keep the OS patched (web panel > updates, or `sudo apt full-upgrade`). The decoders and fonts inside funeOS are pinned and change only when you rebuild. funeOS currently pins Mbed TLS 3.6.7; 3.6.8 has fixes, but this build only uses it to verify signatures.
- The web panel and Music share answer only devices on your home network: a firewall drops anything else on ports 9090 and 445. Don't forward those ports on your router.
- Cockpit is installed from trixie-backports (version 372), because trixie's own 337 still has denial-of-service flaws that need no login (CVE-2026-91149, CVE-2026-91150). Samba runs only its file server: the AD domain controller and NetBIOS service, where most of trixie's open Samba CVEs are, stay off. PackageKit isn't installed; OS updates go straight through apt.
- Bluetooth uses funeOS's own BlueZ 5.87, not Pi OS's 5.82. Trixie's 5.82 has six 2026 CVEs Debian won't patch, including one any device in range can trigger during a scan (CVE-2026-80186). FunePI adds that fix and the other 5.88 memory-safety fixes for the parts it compiles, and masks Pi OS's `bluetooth.service`. `bluetoothd` and `bluealsad` run sandboxed with one or two capabilities each, on a bus only they and the player can join.
- PipeWire runs only for the player's account and only listens on the Pi itself. Its PulseAudio layer, where most of trixie's open PipeWire CVEs are, isn't installed.
- Pi OS gives its first account password-free sudo, so whoever logs in to the web panel as that account can administer the Pi. Use a strong password.
- Full details are in the package's `README.md`, under Security notes.

## Credits

The Zune HD-style interface, and all of the player itself, comes from **[funeOS](https://github.com/seilent/funeos)** by seilent, the source and inspiration for this project. FunePI only adds the Raspberry Pi board support, build scripts and installer on top of it. If you like the player, star and support the original project.

## License

GPL-3.0-or-later, the same as funeOS (see [LICENSE](LICENSE) and funeOS's own notes on its additional permissions). The release package includes the licenses of the bundled fonts and libraries in `stage/licenses/`. Zune is a trademark of Microsoft; this project is not affiliated with Microsoft.
