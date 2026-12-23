# FunePI-landscape landscape-15: software bill of materials

Generated 2026-12-23 from the `landscape` branch. The machine-readable copy is `sbom.spdx.json` (SPDX 2.3) beside this file; both come from one table in `build/rpi/tools/sbom.py` (run `python3 build/rpi/tools/sbom.py main|landscape VERSION build/rpi`). Licence texts ship in `/usr/share/doc/funeos/licenses/` and `/usr/lib/funeos/bt/licenses/`; funeOS's own list is `THIRD_PARTY.md`.

FunePI's own code and its changes to funeOS are GPL-3.0-or-later, the same as funeOS.

## Security status (checked 2026-12-23)

- **Act now on the Pi:** `sudo apt update && sudo apt full-upgrade`. That brings Samba to the December 2026 fixes (2:4.22.11+dfsg-0+deb13u3) and Cockpit to the newest trixie-backports build. The web panel's updates tab ("install updates") runs the same full upgrade. The FunePI package update (new tarball) does not update apt packages, and apt does not update the bundled code below.
- **Bundled (statically linked) code** does not get apt fixes. It is listed below with the CVE review for each part. No known exploitable CVE is open in the shipped build.
- **Watch list:** Mbed TLS 3.6.8 (minimal exposure here), the static glibc 2.39 in the Bluetooth binaries (resolver/loader CVEs that these binaries do not reach), Cockpit CVE-2026-155065 (unfixed upstream; limited by LAN-only firewall).

## Statically linked into the player (`/usr/bin/funeos`)

| Component | Version | Licence | Source SHA-256 | Security notes |
|---|---|---|---|---|
| [libmad (Debian patches md_size.diff, length-check.patch)](https://deb.debian.org/debian/pool/main/libm/libmad/) | 0.15.1b-11 | GPL-2.0-or-later | `bbfac3ed6bfbc282…` | Upstream is unmaintained. CVE-2017-8372/8373/8374 are fixed by the two Debian patches applied. CVE-2017-11552 and CVE-2018-7263 (crafted MP3, mad_decoder_run) do not apply: funeOS calls the low-level frame/synth API, not mad_decoder_run. |
| [FDK AAC](https://github.com/mstorsjo/fdk-aac/archive/refs/tags/v2.0.3.tar.gz) | 2.0.3 | LicenseRef-FDK-AAC | `e25671cd96b10bad…` | No open CVE against 2.0.3; it carries the AOSP fuzzing fixes. Decoder input is local music files and AAC over A2DP. |
| [ALAC](https://github.com/macosforge/alac) | c38887c5 | Apache-2.0 | `98635ece42fb1c3f…` | None known. |
| [libogg](https://xiph.org/ogg/) | 1.3.5 | BSD-3-Clause | `0eb4b4b9420a0f51…` | None known. |
| [Tremor (patched)](https://gitlab.xiph.org/xiph/tremor) | 820fb323 | BSD-3-Clause | `3974455fe776a416…` | None known for this revision. |
| [Opus](https://opus-codec.org/) | 1.5.2 | BSD-3-Clause | `65c1d2f78b9f2fb2…` | None known. |
| [opusfile](https://opus-codec.org/) | 0.12 | BSD-3-Clause | `118d8601c12dd6a4…` | None known. |
| [WavPack](https://github.com/dbry/WavPack) | 5.9.0 | BSD-3-Clause | `b5291bc4e6d69ebb…` | Current release. CVE-2026-53705 is in GStreamer's WavPack element, not in libwavpack. |
| [libdemac (Rockbox, patched)](https://github.com/Rockbox/rockbox) | a6b7321d | GPL-2.0-or-later | — | None known. |
| [tinyalsa (patched)](https://github.com/tinyalsa/tinyalsa) | 2.0.0 | BSD-3-Clause | `573ae0b2d3480851…` | None known. |
| [dr_flac (patched)](https://github.com/mackron/dr_libs) | dfe83776 | Unlicense OR MIT-0 | `111144e778f55738…` | None known. |
| [dr_wav](https://github.com/mackron/dr_libs) | 0.14.7 | Unlicense OR MIT-0 | `b5e762adf507b1d7…` | FunePI pins this newer copy for its stricter file parsing. |
| [libjpeg-turbo (8-bit only)](https://github.com/libjpeg-turbo/libjpeg-turbo/archive/refs/tags/2.1.5.1.tar.gz) | 2.1.5.1 | IJG AND BSD-3-Clause | `61846251941e5791…` | CVE-2023-2804 (12-bit lossless) does not apply: built without 12-bit support. Older CVEs are fixed before 2.1.5.1. Only the decoder is linked; input is album art. |
| [libspng](https://github.com/randy408/libspng) | 0.7.4 | BSD-2-Clause | `47ec02be6c0a6323…` | None known. |
| [zlib](https://zlib.net/) | 1.3.1 | Zlib | `9a93b2b7dfdac77c…` | None known. |
| [Mbed TLS (ECDSA P-256 + SHA-256 subset only)](https://github.com/Mbed-TLS/mbedtls/releases/download/mbedtls-3.6.7/mbedtls-3.6.7.tar.bz2) | 3.6.7 | Apache-2.0 OR GPL-2.0-or-later | `a7e8bcbec0e6f761…` | 3.6.7 fixes the July 2026 advisories (incl. CVE-2026-54435 ECC side channel). 3.6.8 lists further CVEs (e.g. CVE-2026-90469); this build has no TLS, X.509 or private keys (FD_NET=0, signature verify only), so exposure is minimal. Track 3.6.8 for the next funeOS sync. |
| [stb_truetype (patched)](https://github.com/nothings/stb) | 6e9f34d5 | MIT OR Unlicense | `ecd30b05e0dd4fea…` | Parses bundled fonts only. |
| [GNU FriBidi](https://github.com/fribidi/fribidi) | 1.0.16 | LGPL-2.1-or-later | `1b1cde5b235d4047…` | None known. |
| [HarfBuzz](https://github.com/harfbuzz/harfbuzz) | 14.3.0 | MIT | `16070d77cfc4ba1f…` | None known. |
| [QR Code generator (C)](https://github.com/nayuki/QR-Code-generator) | 1.8.0 | MIT | `300eff07ee25baaa…` | None known. |
| [bs2b (ported)](https://sourceforge.net/projects/bs2b/) | 3.1.0 | MIT | `6aaafd81aae3898e…` | None known. |
| [libstdc++ / libgcc (GCC)](https://gcc.gnu.org/) | 14.2.0 | GPL-3.0-or-later WITH GCC-exception-3.1 | — | Runtime library exception; statically linked. |

## Linked dynamically from the Pi's own Debian packages

| Component | Version | Licence | Source SHA-256 | Security notes |
|---|---|---|---|---|
| [glibc (dynamic, from Pi OS)](https://packages.debian.org/trixie/libc6) | 2.41 (trixie) | LGPL-2.1-or-later | — | Patched by Debian; keep the Pi updated with apt. |
| [libasound2 / alsa-lib (dynamic)](https://packages.debian.org/trixie/libasound2t64) | trixie | LGPL-2.1-or-later | — | Debian-maintained. |
| [libwayland-client (dynamic)](https://packages.debian.org/trixie/libwayland-client0) | trixie | MIT | — | Debian-maintained. |
| [libdbus-1 (dynamic)](https://packages.debian.org/trixie/libdbus-1-3) | trixie | AFL-2.1 OR GPL-2.0-or-later | — | Debian-maintained. |

## Bluetooth stack (`/usr/lib/funeos/bt`, statically linked)

| Component | Version | Licence | Source SHA-256 | Security notes |
|---|---|---|---|---|
| [BlueZ (+28 upstream security patches 90-01..90-28)](https://www.kernel.org/pub/linux/bluetooth/bluez-5.87.tar.xz) | 5.87 | GPL-2.0-or-later | `26bdcf2cebd7310c…` | 5.87 contains the CVE-2026-19774 (A2DP) fix. The 2026 CVEs CVE-2026-80186 (EIR name), CVE-2026-80185 (sdp-xml), CVE-2026-75032 and CVE-2026-85218 (AVRCP) are covered by patches 90-01, 90-02/10/11, 90-03/16 and 90-05. CVE-2026-105460 is in btmon, which is not installed. Older AVRCP CVE-2023-44431/51580/51589 are fixed upstream before 5.87. Debian trixie's own BlueZ 5.82 is masked, not used. |
| [bluez-alsa (BlueALSA)](https://github.com/arkq/bluez-alsa/archive/refs/tags/v5.0.0.tar.gz) | 5.0.0 | MIT | `e1249cbebd24925c…` | CVE-2026-101887 (LC3plus decoder divide-by-zero) does not apply: LC3plus is not built. |
| [GLib](https://download.gnome.org/sources/glib/2.88/glib-2.88.4.tar.xz) | 2.88.4 | LGPL-2.1-or-later | `25fd169f3b2f91fe…` | Current stable. |
| [PCRE2](https://github.com/PCRE2Project/pcre2) | 10.49 | BSD-3-Clause WITH PCRE2-exception | `53c156e1ba416a20…` | None known. |
| [libffi](https://github.com/libffi/libffi) | 3.8.0 | MIT | `7da3e2d9a171eb0a…` | None known. |
| [D-Bus (libdbus + private bus daemon)](https://dbus.freedesktop.org/releases/dbus/dbus-1.16.2.tar.xz) | 1.16.2 | AFL-2.1 OR GPL-2.0-or-later | `0ba2a1a4b16afe7b…` | None known. |
| [Expat](https://github.com/libexpat/libexpat) | 2.9.0 | MIT | `1e6371862cc31999…` | Current release. |
| [SBC](https://www.kernel.org/pub/linux/bluetooth/sbc-2.2.tar.xz) | 2.2 | LGPL-2.1-or-later | `a1ada76ef35e5af9…` | None known. |
| [alsa-lib](https://www.alsa-project.org/files/pub/lib/alsa-lib-1.2.16.1.tar.bz2) | 1.2.16.1 | LGPL-2.1-or-later | `f740db7f48825594…` | None known. |
| [alsa-utils (aplay only)](https://www.alsa-project.org/files/pub/utils/alsa-utils-1.2.16.tar.bz2) | 1.2.16 | GPL-2.0-or-later | `092399d5e8749a1d…` | None known. |
| [libopenaptx](https://github.com/pali/libopenaptx) | 0.2.1 | LGPL-2.1-or-later | `a19b3b642def6f86…` | None known. |
| [ldacBT](https://github.com/EHfive/ldacBT) | 6579bd58 | Apache-2.0 | — | None known. |
| [libldac](https://android.googlesource.com/platform/external/libldac) | 82b6a1ab | Apache-2.0 | — | None known. |
| [libldac decoder (open-vela)](https://github.com/open-vela/external_libldac) | 6e0474c9 | Apache-2.0 | — | None known. |
| [ncurses](https://ftp.gnu.org/gnu/ncurses/ncurses-6.6.tar.gz) | 6.6 | X11 | `355b4cbbed880b03…` | None known. |
| [GNU Readline](https://ftp.gnu.org/gnu/readline/readline-8.3.tar.gz) | 8.3 | GPL-3.0-or-later | `fe5383204467828c…` | None known. |
| [glibc (static, Ubuntu 24.04 sysroot)](https://packages.ubuntu.com/noble/libc6-dev) | 2.39 | LGPL-2.1-or-later | — | Static copy: does not get apt updates. 2026 glibc CVEs (CVE-2026-4437/4438, -5435, -6238) are in the DNS resolver; the BT daemons never resolve host names, and CVE-2026-86805/95818 are in the dynamic loader, which static binaries do not use. Rebuild against a patched sysroot when convenient. |

## Fonts and data

| Component | Version | Licence | Source SHA-256 | Security notes |
|---|---|---|---|---|
| [Gabarito font](https://github.com/naipefoundry/gabarito) | 1f3fb39d | OFL-1.1 | — | n/a |
| [Selawik font](https://github.com/microsoft/Selawik) | 1.01 | OFL-1.1 | `3f62c51e05e3b5a1…` | n/a |
| [Noto Sans Arabic / Hebrew, Noto Serif JP, Noto Sans CJK subset](https://github.com/notofonts) | pinned | OFL-1.1 | — | n/a |
| [Nanum Gothic (Korean fallback)](https://sources.debian.org/data/main/f/fonts-nanum/20140930-1/) | 20140930 | OFL-1.1 | `9a83877e343381d0…` | n/a |
| [Unicode data (ICU)](https://github.com/unicode-org/icu) | ddc6b669 | Unicode-3.0 | — | n/a |

## Debian packages the installers add (updated by apt)

| Component | Version | Licence | Source SHA-256 | Security notes |
|---|---|---|---|---|
| [cage](https://packages.debian.org/trixie/cage) | trixie | MIT | — | Kiosk compositor; Debian-maintained. |
| [wlr-randr, alsa-utils, kbd, python3, dbus-user-session, dbus-daemon](https://packages.debian.org/trixie/) | trixie | various | — | Debian-maintained. |
| [PipeWire, pipewire-alsa, WirePlumber](https://packages.debian.org/trixie/pipewire) | trixie | MIT | — | trixie's 1.4.2: CVE-2026-14330 and CVE-2026-5674 are in pipewire-pulse and CVE-2026-14324 in the RAOP module, neither installed nor loaded. CVE-2026-133004 has no details yet; PipeWire only listens on a local socket for the funeos account. |
| [Cockpit (cockpit-ws, cockpit-bridge, cockpit-system)](https://packages.debian.org/trixie-backports/cockpit) | 372 (trixie-backports) | LGPL-2.1-or-later | — | Installed from trixie-backports because trixie's 337 has open no-login DoS CVEs (CVE-2026-91147/91149/91150). CVE-2026-155065 (cookie-name XSS needing a sibling host on the same domain) is unfixed upstream; FunePI is reached by LAN IP/hostname with no shared parent domain, and the firewall limits port 9090 to the LAN. |
| [Samba (smbd only, standalone)](https://packages.debian.org/trixie/samba) | 2:4.22.11+dfsg-0+deb13u3 or later | GPL-3.0-or-later | — | December 2026 releases: trixie security 2:4.22.11+dfsg-0+deb13u3 fixes CVE-2026-120972 (session reauth) and CVE-2026-125632 (svcctl leak); run apt upgrade. CVE-2026-135107 (named-pipe memory) needs a logged-in user. AD DC CVEs do not apply (standalone server). smb.conf sets restrict anonymous = 2, map to guest = never, SMB3 with signing, no nmbd. |
| [nftables, sudo](https://packages.debian.org/trixie/nftables) | trixie | GPL-2.0-only | — | Debian-maintained. |

## Build tools (not shipped)

| Component | Version | Licence | Source SHA-256 | Security notes |
|---|---|---|---|---|
| [GCC (cross, Ubuntu 24.04 host) / gcc-14 on Pi](https://gcc.gnu.org/) | 14.2.0 | GPL-3.0-or-later | — | Not shipped. |
| [fontTools](https://pypi.org/project/fonttools/) | 4.63.0 | MIT | `445af2eab030a16b…` | Not shipped. |
