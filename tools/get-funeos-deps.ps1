<#
  get-funeos-deps.ps1
  Downloads the third-party files the funeOS Raspberry Pi build needs, checks each
  one against the SHA-256 pinned in funeOS's build scripts, and zips them up.

  Run in PowerShell (Windows PowerShell 5.1 or PowerShell 7):
      powershell -ExecutionPolicy Bypass -File .\get-funeos-deps.ps1

  Output: funeos-deps.zip next to this script, plus a report on screen.
  Only downloads; it installs and runs nothing.
#>
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'   # makes Invoke-WebRequest much faster on 5.1
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$dir  = Join-Path $here 'funeos-deps'
$zip  = Join-Path $here 'funeos-deps.zip'
New-Item -ItemType Directory -Force -Path $dir | Out-Null

# file name, URL, expected SHA-256 ('' = no single pinned hash; checked per file later)
$files = @(
  # audio decoders
  @('tinyalsa-2.0.0.tar.gz',  'https://github.com/tinyalsa/tinyalsa/archive/refs/tags/v2.0.0.tar.gz', '573ae0b2d3480851c1d2a12503ead2beea27f92d44ed47b74b553ba947994ef1'),
  @('fdk-aac-2.0.3.tar.gz',   'https://github.com/mstorsjo/fdk-aac/archive/refs/tags/v2.0.3.tar.gz', 'e25671cd96b10bad896aa42ab91a695a9e573395262baed4e4a2ff178d6a3a78'),
  @('alac-c38887c5c5e64a4b31108733bd79ca9b2496d987.tar.gz', 'https://github.com/macosforge/alac/archive/c38887c5c5e64a4b31108733bd79ca9b2496d987.tar.gz', '98635ece42fb1c3fceb75eaa4b5164d866e09f0195b3e7ec4085f1123c5e272f'),
  @('wavpack-5.9.0.tar.xz',   'https://github.com/dbry/WavPack/releases/download/5.9.0/wavpack-5.9.0.tar.xz', 'b5291bc4e6d69ebbd3da3800c5bf4a70f19bb92679b23e09b3b612c1e648d1ff'),
  @('libmad_0.15.1b.orig.tar.gz', 'https://deb.debian.org/debian/pool/main/libm/libmad/libmad_0.15.1b.orig.tar.gz', 'bbfac3ed6bfbc2823d3775ebb931087371e142bb0e9bb1bee51a76a6e0078690'),
  @('libmad_0.15.1b-11.debian.tar.xz', 'https://deb.debian.org/debian/pool/main/libm/libmad/libmad_0.15.1b-11.debian.tar.xz', 'be94f0bcce7efddef02c876d9a49d47004f1f78c5428fb020c8ab491ddc881f3'),
  @('libogg-1.3.5.tar.gz',    'https://downloads.xiph.org/releases/ogg/libogg-1.3.5.tar.gz', '0eb4b4b9420a0f51db142ba3f9c64b333f826532dc0f48c6410ae51f4799b664'),
  @('opus-1.5.2.tar.gz',      'https://downloads.xiph.org/releases/opus/opus-1.5.2.tar.gz', '65c1d2f78b9f2fb20082c38cbe47c951ad5839345876e46941612ee87f9a7ce1'),
  @('opusfile-0.12.tar.gz',   'https://downloads.xiph.org/releases/opus/opusfile-0.12.tar.gz', '118d8601c12dd6a44f52423e68ca9083cc9f2bfe72da7a8c1acb22a80ae3550b'),
  @('tremor-820fb3237ea81af44c9cc468c8b4e20128e3e5ad.tar.gz', 'https://gitlab.xiph.org/xiph/tremor/-/archive/820fb3237ea81af44c9cc468c8b4e20128e3e5ad/tremor-820fb3237ea81af44c9cc468c8b4e20128e3e5ad.tar.gz', '3974455fe776a41615f60e05c85733c1bb78bff310794cbb0236f8af4b44f583'),
  # graphics, text, crypto
  @('libjpeg-turbo-2.1.5.1.tar.gz', 'https://github.com/libjpeg-turbo/libjpeg-turbo/archive/refs/tags/2.1.5.1.tar.gz', '61846251941e5791005fb7face196eec24541fce04f12570c308557529e92c75'),
  @('libspng-0.7.4.tar.gz',   'https://github.com/randy408/libspng/archive/refs/tags/v0.7.4.tar.gz', '47ec02be6c0a6323044600a9221b049f63e1953faf816903e7383d4dc4234487'),
  @('zlib-1.3.1.tar.gz',      'https://github.com/madler/zlib/releases/download/v1.3.1/zlib-1.3.1.tar.gz', '9a93b2b7dfdac77ceba5a558a580e74667dd6fede4585b91eefb60f03b72df23'),
  @('fribidi-1.0.16.tar.xz',  'https://github.com/fribidi/fribidi/releases/download/v1.0.16/fribidi-1.0.16.tar.xz', '1b1cde5b235d40479e91be2f0e88a309e3214c8ab470ec8a2744d82a5a9ea05c'),
  @('harfbuzz-14.3.0.tar.xz', 'https://github.com/harfbuzz/harfbuzz/releases/download/14.3.0/harfbuzz-14.3.0.tar.xz', '16070d77cfc4ba1f1e7327e83bf9b3f55898081cabdb94e56a33e04fc8874eae'),
  @('mbedtls-3.6.7.tar.bz2',  'https://github.com/Mbed-TLS/mbedtls/releases/download/mbedtls-3.6.7/mbedtls-3.6.7.tar.bz2', 'a7e8bcbec0e6f761b4af24f25677626b35f762f68eef79c08677a363212d11f6'),
  @('pixman-0.46.4.tar.gz',   'https://cairographics.org/releases/pixman-0.46.4.tar.gz', 'd09c44ebc3bd5bee7021c79f922fe8fb2fb57f7320f55e97ff9914d2346a591c'),
  @('libbs2b-3.1.0.tar.gz',   'https://downloads.sourceforge.net/project/bs2b/libbs2b/3.1.0/libbs2b-3.1.0.tar.gz', '6aaafd81aae3898ee40148dd1349aab348db9bfae9767d0e66e0b07ddd4b2528'),
  # wayland (the build takes single files out of these; each is checked on my side)
  @('wayland-1.23.1.tar.xz',  'https://gitlab.freedesktop.org/wayland/wayland/-/releases/1.23.1/downloads/wayland-1.23.1.tar.xz', ''),
  @('wayland-protocols-1.41.tar.xz', 'https://gitlab.freedesktop.org/wayland/wayland-protocols/-/releases/1.41/downloads/wayland-protocols-1.41.tar.xz', ''),
  @('wlr-layer-shell-unstable-v1.xml', 'https://gitlab.freedesktop.org/wlroots/wlr-protocols/-/raw/1106a4a1c57562ddd438c547da4c0d6dc150d624/unstable/wlr-layer-shell-unstable-v1.xml', '87e0b9c837aecd6977f76f3c47d73088b7159871f5d979dc1840f6cadb5e2ed8'),
  @('expat-2.9.0.tar.xz',     'https://github.com/libexpat/libexpat/releases/download/R_2_9_0/expat-2.9.0.tar.xz', '1e6371862cc31999b368c3b89b49994f0677e1bab5f1b2b85ae3741f5d803051'),
  # fonts
  @('Selawik_Release.zip',    'https://github.com/microsoft/Selawik/releases/download/1.01/Selawik_Release.zip', '3f62c51e05e3b5a1e6241cf92a371f0be2ea1183aa87b30718bbd40832a8d423'),
  @('NotoSansArabic-v2.013.zip', 'https://github.com/notofonts/arabic/releases/download/NotoSansArabic-v2.013/NotoSansArabic-v2.013.zip', '1301aceaea84c501cf2e6dcfb3182e2328c8eae5725817fcb239672bda7154f1'),
  @('NotoSansHebrew-v3.001.zip', 'https://github.com/notofonts/hebrew/releases/download/NotoSansHebrew-v3.001/NotoSansHebrew-v3.001.zip', 'df0a71814b4e63644cf40fcc4529111b61266b7a2dafbe95068b29a7520cc3cb'),
  @('12_NotoSerifJP.zip',     'https://github.com/notofonts/noto-cjk/releases/download/Serif2.003/12_NotoSerifJP.zip', '53bdd2a6e4eb63bf24f7890e018dddb94366e3555d0814c72b74fbb128f328f0'),
  @('NanumGothicBold.ttf',    'https://sources.debian.org/data/main/f/fonts-nanum/20140930-1/NanumGothicBold.ttf', '9a83877e343381d01b0b39a83be28fa4ece1309e73583663feb656a3da2a0ad2'),
  # license texts
  @('MPL-2.0.txt',            'https://www.mozilla.org/media/MPL/2.0/index.txt', '3f3d9e0024b1921b067d6f7f88deb4a60cbe7a78e76c64e3f1d7fc3b779b9d04'),
  @('fonts-nanum-20140930-1-copyright', 'https://sources.debian.org/data/main/f/fonts-nanum/20140930-1/debian/copyright', '22fec9ba9c9eee012d05bfe0ea0c8f75ad5fec4a557e3506e94cacde04b4dba0'),
  @('musl-1.2.6-COPYRIGHT',   'https://git.musl-libc.org/cgit/musl/plain/COPYRIGHT?h=v1.2.6', 'b870108ec5e7790e9f9919064f1b9421d62d5f9b0e6c230c6adf7ea2da62e97b')
)

$ok = 0; $bad = @(); $unchecked = @()
foreach ($f in $files) {
  $name, $url, $want = $f
  $dst = Join-Path $dir $name
  if ((Test-Path $dst) -and $want -and ((Get-FileHash $dst -Algorithm SHA256).Hash -eq $want.ToUpper())) {
    Write-Host "have   $name"; $ok++; continue
  }
  Write-Host "fetch  $name"
  try {
    # a plain user agent makes SourceForge hand over the file instead of a web page
    Invoke-WebRequest -Uri $url -OutFile $dst -UseBasicParsing -UserAgent 'Wget/1.21' -MaximumRedirection 10
  } catch {
    Write-Host "  FAILED: $($_.Exception.Message)" -ForegroundColor Red
    $bad += $name; continue
  }
  if (-not $want) { $unchecked += $name; $ok++; continue }
  $got = (Get-FileHash $dst -Algorithm SHA256).Hash
  if ($got -eq $want.ToUpper()) { $ok++ }
  else {
    Write-Host "  HASH MISMATCH (got $got)" -ForegroundColor Red
    $bad += $name
  }
}

if (Test-Path $zip) { Remove-Item $zip }
Compress-Archive -Path (Join-Path $dir '*') -DestinationPath $zip -CompressionLevel Optimal

Write-Host ""
Write-Host "$ok of $($files.Count) files OK -> $zip ($([math]::Round((Get-Item $zip).Length / 1MB, 1)) MB)"
if ($unchecked) { Write-Host "Checked on Claude's side instead: $($unchecked -join ', ')" }
if ($bad) {
  Write-Host "Problems (still zipped if downloaded; tell Claude which): $($bad -join ', ')" -ForegroundColor Yellow
}
