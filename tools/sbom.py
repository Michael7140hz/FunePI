#!/usr/bin/env python3
"""Write FunePI's SBOM: an SPDX 2.3 JSON file and a Markdown summary.

Usage: sbom.py <variant: main|landscape> <version> <out-dir>
The component list below is the single source; both files are generated from it.
"""
import json, sys, uuid, datetime

variant, version, out = sys.argv[1], sys.argv[2], sys.argv[3]
created = "2026-12-23T00:00:00Z"
pkg_name = "FunePI" if variant == "main" else "FunePI-landscape"
branch = "rpi3" if variant == "main" else "landscape"

# (group, name, version, license, download URL, sha256 or "", where it ends up, CVE note)
P = "player binary /usr/bin/funeos (static)"
B = "Bluetooth stack /usr/lib/funeos/bt (static)"
C = [
 # --- the player, statically linked into funeos ---
 ("player", "libmad (Debian patches md_size.diff, length-check.patch)", "0.15.1b-11", "GPL-2.0-or-later",
  "https://deb.debian.org/debian/pool/main/libm/libmad/", "bbfac3ed6bfbc2823d3775ebb931087371e142bb0e9bb1bee51a76a6e0078690", P,
  "Upstream is unmaintained. CVE-2017-8372/8373/8374 are fixed by the two Debian patches applied. CVE-2017-11552 and CVE-2018-7263 (crafted MP3, mad_decoder_run) do not apply: funeOS calls the low-level frame/synth API, not mad_decoder_run."),
 ("player", "FDK AAC", "2.0.3", "LicenseRef-FDK-AAC", "https://github.com/mstorsjo/fdk-aac/archive/refs/tags/v2.0.3.tar.gz",
  "e25671cd96b10bad896aa42ab91a695a9e573395262baed4e4a2ff178d6a3a78", P + " and bluealsad",
  "No open CVE against 2.0.3; it carries the AOSP fuzzing fixes. Decoder input is local music files and AAC over A2DP."),
 ("player", "ALAC", "c38887c5", "Apache-2.0", "https://github.com/macosforge/alac", "98635ece42fb1c3fceb75eaa4b5164d866e09f0195b3e7ec4085f1123c5e272f", P, "None known."),
 ("player", "libogg", "1.3.5", "BSD-3-Clause", "https://xiph.org/ogg/", "0eb4b4b9420a0f51db142ba3f9c64b333f826532dc0f48c6410ae51f4799b664", P, "None known."),
 ("player", "Tremor (patched)", "820fb323", "BSD-3-Clause", "https://gitlab.xiph.org/xiph/tremor", "3974455fe776a41615f60e05c85733c1bb78bff310794cbb0236f8af4b44f583", P, "None known for this revision."),
 ("player", "Opus", "1.5.2", "BSD-3-Clause", "https://opus-codec.org/", "65c1d2f78b9f2fb20082c38cbe47c951ad5839345876e46941612ee87f9a7ce1", P, "None known."),
 ("player", "opusfile", "0.12", "BSD-3-Clause", "https://opus-codec.org/", "118d8601c12dd6a44f52423e68ca9083cc9f2bfe72da7a8c1acb22a80ae3550b", P, "None known."),
 ("player", "WavPack", "5.9.0", "BSD-3-Clause", "https://github.com/dbry/WavPack", "b5291bc4e6d69ebbd3da3800c5bf4a70f19bb92679b23e09b3b612c1e648d1ff", P,
  "Current release. CVE-2026-53705 is in GStreamer's WavPack element, not in libwavpack."),
 ("player", "libdemac (Rockbox, patched)", "a6b7321d", "GPL-2.0-or-later", "https://github.com/Rockbox/rockbox", "", P, "None known."),
 ("player", "tinyalsa (patched)", "2.0.0", "BSD-3-Clause", "https://github.com/tinyalsa/tinyalsa", "573ae0b2d3480851c1d2a12503ead2beea27f92d44ed47b74b553ba947994ef1", P, "None known."),
 ("player", "dr_flac (patched)", "dfe83776", "Unlicense OR MIT-0", "https://github.com/mackron/dr_libs", "111144e778f55738db6851cb226015c419e00d04b916a09506d4856d9cff945c", P, "None known."),
 ("player", "dr_wav", "0.14.7", "Unlicense OR MIT-0", "https://github.com/mackron/dr_libs", "b5e762adf507b1d7ed02bc479475b5520a80522f32fa8e25701c4279e50f5969", P, "FunePI pins this newer copy for its stricter file parsing."),
 ("player", "libjpeg-turbo (8-bit only)", "2.1.5.1", "IJG AND BSD-3-Clause", "https://github.com/libjpeg-turbo/libjpeg-turbo/archive/refs/tags/2.1.5.1.tar.gz",
  "61846251941e5791005fb7face196eec24541fce04f12570c308557529e92c75", P,
  "CVE-2023-2804 (12-bit lossless) does not apply: built without 12-bit support. Older CVEs are fixed before 2.1.5.1. Only the decoder is linked; input is album art."),
 ("player", "libspng", "0.7.4", "BSD-2-Clause", "https://github.com/randy408/libspng", "47ec02be6c0a6323044600a9221b049f63e1953faf816903e7383d4dc4234487", P, "None known."),
 ("player", "zlib", "1.3.1", "Zlib", "https://zlib.net/", "9a93b2b7dfdac77ceba5a558a580e74667dd6fede4585b91eefb60f03b72df23", P + " and Bluetooth stack", "None known."),
 ("player", "Mbed TLS (ECDSA P-256 + SHA-256 subset only)", "3.6.7", "Apache-2.0 OR GPL-2.0-or-later",
  "https://github.com/Mbed-TLS/mbedtls/releases/download/mbedtls-3.6.7/mbedtls-3.6.7.tar.bz2", "a7e8bcbec0e6f761b4af24f25677626b35f762f68eef79c08677a363212d11f6", P,
  "3.6.7 fixes the July 2026 advisories (incl. CVE-2026-54435 ECC side channel). 3.6.8 lists further CVEs (e.g. CVE-2026-90469); this build has no TLS, X.509 or private keys (FD_NET=0, signature verify only), so exposure is minimal. Track 3.6.8 for the next funeOS sync."),
 ("player", "stb_truetype (patched)", "6e9f34d5", "MIT OR Unlicense", "https://github.com/nothings/stb", "ecd30b05e0dd4fea3a13c26810dd9e1992dc379049482c393d5a19e6b5090aab", P, "Parses bundled fonts only."),
 ("player", "GNU FriBidi", "1.0.16", "LGPL-2.1-or-later", "https://github.com/fribidi/fribidi", "1b1cde5b235d40479e91be2f0e88a309e3214c8ab470ec8a2744d82a5a9ea05c", P, "None known."),
 ("player", "HarfBuzz", "14.3.0", "MIT", "https://github.com/harfbuzz/harfbuzz", "16070d77cfc4ba1f1e7327e83bf9b3f55898081cabdb94e56a33e04fc8874eae", P, "None known."),
 ("player", "QR Code generator (C)", "1.8.0", "MIT", "https://github.com/nayuki/QR-Code-generator", "300eff07ee25baaa7578f20284411638154716379437391e7e689c0e6ce81403", P, "None known."),
 ("player", "bs2b (ported)", "3.1.0", "MIT", "https://sourceforge.net/projects/bs2b/", "6aaafd81aae3898ee40148dd1349aab348db9bfae9767d0e66e0b07ddd4b2528", P, "None known."),
 ("player", "libstdc++ / libgcc (GCC)", "14.2.0", "GPL-3.0-or-later WITH GCC-exception-3.1", "https://gcc.gnu.org/", "", P, "Runtime library exception; statically linked."),
 # --- system libraries the player links dynamically (from the Pi's Trixie install) ---
 ("system", "glibc (dynamic, from Pi OS)", "2.41 (trixie)", "LGPL-2.1-or-later", "https://packages.debian.org/trixie/libc6", "", "player (dynamic)", "Patched by Debian; keep the Pi updated with apt."),
 ("system", "libasound2 / alsa-lib (dynamic)", "trixie", "LGPL-2.1-or-later", "https://packages.debian.org/trixie/libasound2t64", "", "player (dynamic)", "Debian-maintained."),
 ("system", "libwayland-client (dynamic)", "trixie", "MIT", "https://packages.debian.org/trixie/libwayland-client0", "", "player (dynamic)", "Debian-maintained."),
 ("system", "libdbus-1 (dynamic)", "trixie", "AFL-2.1 OR GPL-2.0-or-later", "https://packages.debian.org/trixie/libdbus-1-3", "", "player (dynamic)", "Debian-maintained."),
 # --- Bluetooth stack, statically linked with glibc 2.39 ---
 ("bt", "BlueZ (+28 upstream security patches 90-01..90-28)", "5.87", "GPL-2.0-or-later", "https://www.kernel.org/pub/linux/bluetooth/bluez-5.87.tar.xz",
  "26bdcf2cebd7310c6f598850606b037ef0c515fe6608ebc54d22c50c4c32b35f", B,
  "5.87 contains the CVE-2026-19774 (A2DP) fix. The 2026 CVEs CVE-2026-80186 (EIR name), CVE-2026-80185 (sdp-xml), CVE-2026-75032 and CVE-2026-85218 (AVRCP) are covered by patches 90-01, 90-02/10/11, 90-03/16 and 90-05. CVE-2026-105460 is in btmon, which is not installed. Older AVRCP CVE-2023-44431/51580/51589 are fixed upstream before 5.87. Debian trixie's own BlueZ 5.82 is masked, not used."),
 ("bt", "bluez-alsa (BlueALSA)", "5.0.0", "MIT", "https://github.com/arkq/bluez-alsa/archive/refs/tags/v5.0.0.tar.gz", "e1249cbebd24925c977814f62adab71f2ebd771e28e6a4ac58bb1ac97ce3beb5", B,
  "CVE-2026-101887 (LC3plus decoder divide-by-zero) does not apply: LC3plus is not built."),
 ("bt", "GLib", "2.88.4", "LGPL-2.1-or-later", "https://download.gnome.org/sources/glib/2.88/glib-2.88.4.tar.xz", "25fd169f3b2f91fe2391ad297883ce0fcf30c69fc789ffd1c9672d1332b1c5a8", B, "Current stable."),
 ("bt", "PCRE2", "10.49", "BSD-3-Clause WITH PCRE2-exception", "https://github.com/PCRE2Project/pcre2", "53c156e1ba416a20da8e65395daa132da0d80e76910424caca3fcdae7831d384", B, "None known."),
 ("bt", "libffi", "3.8.0", "MIT", "https://github.com/libffi/libffi", "7da3e2d9a171eb0a038f592ecad3ff2bb2550f3496d87b3b29ad0cf4430c0db4", B, "None known."),
 ("bt", "D-Bus (libdbus + private bus daemon)", "1.16.2", "AFL-2.1 OR GPL-2.0-or-later", "https://dbus.freedesktop.org/releases/dbus/dbus-1.16.2.tar.xz", "0ba2a1a4b16afe7bceb2c07e9ce99a8c2c3508e5dec290dbb643384bd6beb7e2", B, "None known."),
 ("bt", "Expat", "2.9.0", "MIT", "https://github.com/libexpat/libexpat", "1e6371862cc31999b368c3b89b49994f0677e1bab5f1b2b85ae3741f5d803051", B, "Current release."),
 ("bt", "SBC", "2.2", "LGPL-2.1-or-later", "https://www.kernel.org/pub/linux/bluetooth/sbc-2.2.tar.xz", "a1ada76ef35e5af9c2fbd063754dc9e37a8d989417c6eb1ecebb089b1383ae9e", B, "None known."),
 ("bt", "alsa-lib", "1.2.16.1", "LGPL-2.1-or-later", "https://www.alsa-project.org/files/pub/lib/alsa-lib-1.2.16.1.tar.bz2", "f740db7f488255944ffd4428416ee3390a96742856916433df468c281436480e", B, "None known."),
 ("bt", "alsa-utils (aplay only)", "1.2.16", "GPL-2.0-or-later", "https://www.alsa-project.org/files/pub/utils/alsa-utils-1.2.16.tar.bz2", "092399d5e8749a1d5e188e393157521cec4b75693b60ebb79bbce728cff2232c", B, "None known."),
 ("bt", "libopenaptx", "0.2.1", "LGPL-2.1-or-later", "https://github.com/pali/libopenaptx", "a19b3b642def6f86441b73dd4efda6e6f13d49e7e2d6e5e91cc7eb464ebb505a", B, "None known."),
 ("bt", "ldacBT", "6579bd58", "Apache-2.0", "https://github.com/EHfive/ldacBT", "", B, "None known."),
 ("bt", "libldac", "82b6a1ab", "Apache-2.0", "https://android.googlesource.com/platform/external/libldac", "", B, "None known."),
 ("bt", "libldac decoder (open-vela)", "6e0474c9", "Apache-2.0", "https://github.com/open-vela/external_libldac", "", B, "None known."),
 ("bt", "ncurses", "6.6", "X11", "https://ftp.gnu.org/gnu/ncurses/ncurses-6.6.tar.gz", "355b4cbbed880b0381a04c46617b7656e362585d52e9cf84a67e2009b749ff11", B + " (bluetoothctl)", "None known."),
 ("bt", "GNU Readline", "8.3", "GPL-3.0-or-later", "https://ftp.gnu.org/gnu/readline/readline-8.3.tar.gz", "fe5383204467828cd495ee8d1d3c037a7eba1389c22bc6a041f627976f9061cc", B + " (bluetoothctl)", "None known."),
 ("bt", "glibc (static, Ubuntu 24.04 sysroot)", "2.39", "LGPL-2.1-or-later", "https://packages.ubuntu.com/noble/libc6-dev", "", B,
  "Static copy: does not get apt updates. 2026 glibc CVEs (CVE-2026-4437/4438, -5435, -6238) are in the DNS resolver; the BT daemons never resolve host names, and CVE-2026-86805/95818 are in the dynamic loader, which static binaries do not use. Rebuild against a patched sysroot when convenient."),
 # --- fonts and data ---
 ("data", "Gabarito font", "1f3fb39d", "OFL-1.1", "https://github.com/naipefoundry/gabarito", "", "/usr/share/funeos", "n/a"),
 ("data", "Selawik font", "1.01", "OFL-1.1", "https://github.com/microsoft/Selawik", "3f62c51e05e3b5a1e6241cf92a371f0be2ea1183aa87b30718bbd40832a8d423", "/usr/share/funeos", "n/a"),
 ("data", "Noto Sans Arabic / Hebrew, Noto Serif JP, Noto Sans CJK subset", "pinned", "OFL-1.1", "https://github.com/notofonts", "", "/usr/share/funeos", "n/a"),
 ("data", "Nanum Gothic (Korean fallback)", "20140930", "OFL-1.1", "https://sources.debian.org/data/main/f/fonts-nanum/20140930-1/", "9a83877e343381d01b0b39a83be28fa4ece1309e73583663feb656a3da2a0ad2", "/usr/share/funeos", "n/a"),
 ("data", "Unicode data (ICU)", "ddc6b669", "Unicode-3.0", "https://github.com/unicode-org/icu", "", P, "n/a"),
 # --- Debian packages installed by the installers (apt, kept current by the OS) ---
 ("apt", "cage", "trixie", "MIT", "https://packages.debian.org/trixie/cage", "", "install.sh", "Kiosk compositor; Debian-maintained."),
 ("apt", "wlr-randr, alsa-utils, kbd, python3, dbus-user-session, dbus-daemon", "trixie", "various", "https://packages.debian.org/trixie/", "", "install.sh", "Debian-maintained."),
 ("apt", "PipeWire, pipewire-alsa, WirePlumber", "trixie", "MIT", "https://packages.debian.org/trixie/pipewire", "", "install.sh", "trixie's 1.4.2: CVE-2026-14330 and CVE-2026-5674 are in pipewire-pulse and CVE-2026-14324 in the RAOP module, neither installed nor loaded. CVE-2026-133004 has no details yet; PipeWire only listens on a local socket for the funeos account."),
 ("apt", "Cockpit (cockpit-ws, cockpit-bridge, cockpit-system)", "372 (trixie-backports)", "LGPL-2.1-or-later", "https://packages.debian.org/trixie-backports/cockpit", "", "install-admin.sh",
  "Installed from trixie-backports because trixie's 337 has open no-login DoS CVEs (CVE-2026-91147/91149/91150). CVE-2026-155065 (cookie-name XSS needing a sibling host on the same domain) is unfixed upstream; FunePI is reached by LAN IP/hostname with no shared parent domain, and the firewall limits port 9090 to the LAN."),
 ("apt", "Samba (smbd only, standalone)", "2:4.22.11+dfsg-0+deb13u3 or later", "GPL-3.0-or-later", "https://packages.debian.org/trixie/samba", "", "install-admin.sh",
  "December 2026 releases: trixie security 2:4.22.11+dfsg-0+deb13u3 fixes CVE-2026-120972 (session reauth) and CVE-2026-125632 (svcctl leak); run apt upgrade. CVE-2026-135107 (named-pipe memory) needs a logged-in user. AD DC CVEs do not apply (standalone server). smb.conf sets restrict anonymous = 2, map to guest = never, SMB3 with signing, no nmbd."),
 ("apt", "nftables, sudo", "trixie", "GPL-2.0-only", "https://packages.debian.org/trixie/nftables", "", "install-admin.sh", "Debian-maintained."),
 # --- build tools (not shipped) ---
 ("build", "GCC (cross, Ubuntu 24.04 host) / gcc-14 on Pi", "14.2.0", "GPL-3.0-or-later", "https://gcc.gnu.org/", "", "build only", "Not shipped."),
 ("build", "fontTools", "4.63.0", "MIT", "https://pypi.org/project/fonttools/", "445af2eab030a16b9171ea8bdda7ebf7d96bda2df88ee182a464252f6e05e20d", "build only (font subsetting)", "Not shipped."),
]

def spdx_id(i): return f"SPDXRef-Pkg-{i}"
root_id = "SPDXRef-FunePI"
pkgs = [{
    "SPDXID": root_id, "name": pkg_name, "versionInfo": version,
    "supplier": "Person: Michael7140hz (FunePI)", "originator": "Organization: funeOS (seilent)",
    "downloadLocation": f"https://github.com/Michael7140hz/FunePI/tree/{'main' if variant=='main' else 'landscape'}",
    "filesAnalyzed": False, "licenseConcluded": "GPL-3.0-or-later", "licenseDeclared": "GPL-3.0-or-later",
    "copyrightText": "NOASSERTION", "primaryPackagePurpose": "APPLICATION",
    "description": "Raspberry Pi 4/5 port of funeOS (Zune HD-style music player) with Bluetooth stack, Cockpit web panel, Samba share and nftables firewall.",
    "externalRefs": [{"referenceCategory": "PACKAGE-MANAGER", "referenceType": "purl",
                      "referenceLocator": f"pkg:github/Michael7140hz/FunePI@{version}"}],
}]
rels = [{"spdxElementId": "SPDXRef-DOCUMENT", "relationshipType": "DESCRIBES", "relatedSpdxElement": root_id}]
for i, (grp, name, ver, lic, url, sha, where, cve) in enumerate(C, 1):
    p = {"SPDXID": spdx_id(i), "name": name, "versionInfo": ver, "downloadLocation": url or "NOASSERTION",
         "filesAnalyzed": False, "licenseConcluded": lic if "LicenseRef" in lic or lic not in ("various",) else "NOASSERTION",
         "licenseDeclared": lic if lic != "various" else "NOASSERTION", "copyrightText": "NOASSERTION",
         "comment": f"group={grp}; location={where}; security={cve}"}
    if sha:
        p["checksums"] = [{"algorithm": "SHA256", "checksumValue": sha}]
    pkgs.append(p)
    rt = {"player": "STATIC_LINK", "bt": "STATIC_LINK", "system": "DYNAMIC_LINK", "data": "CONTAINS",
          "apt": "DEPENDS_ON", "build": "BUILD_TOOL_OF"}[grp]
    if rt == "BUILD_TOOL_OF":
        rels.append({"spdxElementId": spdx_id(i), "relationshipType": rt, "relatedSpdxElement": root_id})
    else:
        rels.append({"spdxElementId": root_id, "relationshipType": rt, "relatedSpdxElement": spdx_id(i)})

doc = {
    "spdxVersion": "SPDX-2.3", "dataLicense": "CC0-1.0", "SPDXID": "SPDXRef-DOCUMENT",
    "name": f"{pkg_name}-{version}",
    "documentNamespace": f"https://github.com/Michael7140hz/FunePI/sbom/{pkg_name}-{version}-{uuid.uuid5(uuid.NAMESPACE_URL, pkg_name+version)}",
    "creationInfo": {"created": created, "creators": ["Tool: FunePI sbom.py", "Person: Michael7140hz"],
                     "licenseListVersion": "3.25"},
    "hasExtractedLicensingInfos": [{"licenseId": "LicenseRef-FDK-AAC", "name": "Software License for The Fraunhofer FDK AAC Codec Library for Android",
                                    "extractedText": "See /usr/share/doc/funeos/licenses/fdk-aac.txt in the package."}],
    "packages": pkgs, "relationships": rels,
}
with open(f"{out}/sbom.spdx.json", "w") as f:
    json.dump(doc, f, indent=1); f.write("\n")

titles = {"player": "Statically linked into the player (`/usr/bin/funeos`)",
          "system": "Linked dynamically from the Pi's own Debian packages",
          "bt": "Bluetooth stack (`/usr/lib/funeos/bt`, statically linked)",
          "data": "Fonts and data", "apt": "Debian packages the installers add (updated by apt)",
          "build": "Build tools (not shipped)"}
md = [f"# {pkg_name} {version}: software bill of materials", "",
      f"Generated {created[:10]} from the `{branch}` branch. The machine-readable copy is `sbom.spdx.json` (SPDX 2.3) beside this file; "
      "both come from one table in `build/rpi/tools/sbom.py` (run `python3 build/rpi/tools/sbom.py main|landscape VERSION build/rpi`). Licence texts ship in `/usr/share/doc/funeos/licenses/` "
      "and `/usr/lib/funeos/bt/licenses/`; funeOS's own list is `THIRD_PARTY.md`.", "",
      "FunePI's own code and its changes to funeOS are GPL-3.0-or-later, the same as funeOS.", "",
      "## Security status (checked 2026-12-23)", "",
      "- **Act now on the Pi:** `sudo apt update && sudo apt full-upgrade`. That brings Samba to the December 2026 fixes (2:4.22.11+dfsg-0+deb13u3) and Cockpit to the newest trixie-backports build. The web panel's updates tab (\"install updates\") runs the same full upgrade. The FunePI package update (new tarball) does not update apt packages, and apt does not update the bundled code below.",
      "- **Bundled (statically linked) code** does not get apt fixes. It is listed below with the CVE review for each part. No known exploitable CVE is open in the shipped build.",
      "- **Watch list:** Mbed TLS 3.6.8 (minimal exposure here), the static glibc 2.39 in the Bluetooth binaries (resolver/loader CVEs that these binaries do not reach), Cockpit CVE-2026-155065 (unfixed upstream; limited by LAN-only firewall).", ""]
for grp in ["player", "system", "bt", "data", "apt", "build"]:
    md += [f"## {titles[grp]}", "", "| Component | Version | Licence | Source SHA-256 | Security notes |", "|---|---|---|---|---|"]
    for (g, name, ver, lic, url, sha, where, cve) in C:
        if g != grp: continue
        md.append(f"| [{name}]({url}) | {ver} | {lic} | {('`'+sha[:16]+'…`') if sha else '—'} | {cve} |")
    md.append("")
with open(f"{out}/SBOM.md", "w") as f:
    f.write("\n".join(md))
print(len(C), "components")
