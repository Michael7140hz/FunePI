# Changelog

All notable changes to FunePI. FunePI is still under development, so your mileage may vary.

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
