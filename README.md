# FunePI: funeOS for Raspberry Pi

An unofficial port of [funeOS](https://github.com/seilent/funeos), the Zune HD-style music player firmware, to a Raspberry Pi 4 or 5 built as a desktop player: a 1024×600 touchscreen turned to portrait and an Allo Boss or Katana DAC HAT.

This project is not made or supported by the funeOS developer. It is a set of patches against funeOS plus a Pi installer.

> **Status: still under development.** It builds and runs in testing, but it has not been tried on every panel and DAC combination yet, so your mileage may vary. See [CHANGELOG.md](CHANGELOG.md) for what has changed.

![funeOS rendered at 600×1024](docs/screens.png)

*Screens rendered from the Pi build at 600×1024: home, albums, artist, album, now playing, settings. Album art is test fixtures.*

## Install

Follow the **[SD card setup guide](docs/setup-guide.md)**. In short: flash Raspberry Pi OS Lite (64-bit, trixie) with Raspberry Pi Imager, copy [`release/funeos-rpi-prebuilt.tar.gz`](https://github.com/Michael7140hz/FunePI/raw/main/release/funeos-rpi-prebuilt.tar.gz) to the Pi, and run `sudo ./install.sh --dac boss` (or `--dac katana`).

## Hardware

| Part | Supported |
| --- | --- |
| Board | Raspberry Pi 4 or 5, 2 GB RAM or more |
| OS | Raspberry Pi OS Lite 64-bit, Debian 13 "trixie" |
| Screen | 1024×600 HDMI or DSI touch panel, mounted portrait |
| DAC | Allo Boss (PCM5122) or Allo Katana (ES9038Q2M) |

## How it works

At boot, systemd starts `cage` (a minimal Wayland compositor for one app) as a locked `funeos` user. A launcher turns the panel to portrait with `wlr-randr`, finds the DAC, and starts funeOS. Audio goes straight to the DAC through ALSA, passing through unaltered when the DAC supports the track's format, and volume uses the DAC's hardware control. It is touch-first: funeOS only takes touch input, and the installer hides the compositor's mouse pointer so nothing but the player is ever on screen. funeOS is built without networking, and the service is sandboxed with no IP access.

## Repository layout

| Path | Contents |
| --- | --- |
| `CHANGELOG.md` | What changed in each release |
| `docs/setup-guide.md` | Step-by-step SD card setup |
| `release/` | `funeos-rpi-prebuilt.tar.gz`, the ready-built package for the Pi (arm64), and its SHA-256 checksum |
| `patches/` | 8 patches against funeOS `229b8817` (2026-12-17): the `rpi` board, a GCC 14 fix, the volume-control patch, a dr_wav hardening bump, `build/rpi/` (build, install and uninstall scripts), and the touch-only cursor fix |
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

The patches apply to the commit above. funeOS moves quickly, so newer commits may need the patches rebased.

## Security notes

- funeOS runs as an unprivileged account with no password or login shell, under systemd sandboxing: no new privileges, no capabilities, read-only system directories, no IP sockets, and write access only to `/var/lib/funeos`.
- funeOS parses every audio file and image in the library, so add only files you trust.
- Keep the OS patched with `sudo apt full-upgrade`. The decoders and fonts inside funeOS are pinned and change only when you rebuild. funeOS currently pins Mbed TLS 3.6.7; 3.6.8 has fixes, but this build only uses it to verify signatures.

## Credits

The Zune HD-style interface, and all of the player itself, comes from **[funeOS](https://github.com/seilent/funeos)** by seilent, the source and inspiration for this project. FunePI only adds the Raspberry Pi board support, build scripts and installer on top of it. If you like the player, star and support the original project.

## License

GPL-3.0-or-later, the same as funeOS (see [LICENSE](LICENSE) and funeOS's own notes on its additional permissions). The release package includes the licenses of the bundled fonts and libraries in `stage/licenses/`. Zune is a trademark of Microsoft; this project is not affiliated with Microsoft.
