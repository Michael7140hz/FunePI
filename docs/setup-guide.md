# funeOS on Raspberry Pi: SD card setup guide

There is no single funeOS image to flash. You flash standard Raspberry Pi OS Lite, install the funeOS package on top, then finish in a web panel from your browser. It takes about 20 minutes in total.

This guide is part of [FunePI](https://github.com/Michael7140hz/FunePI), a Raspberry Pi port of [funeOS](https://github.com/seilent/funeos) by seilent, which created the Zune HD-style player.

## What you need

| Item | Notes |
| --- | --- |
| Raspberry Pi 4 or 5 | 2 GB RAM or more |
| microSD card | 16 GB or larger, A1 or A2 rated |
| Power supply | Official supply: 5 V 3 A USB-C for a Pi 4, 27 W USB-C for a Pi 5 |
| DAC HAT | Allo Boss or Allo Katana, fitted to the GPIO header |
| Touchscreen | 1024×600 HDMI or DSI panel; HDMI panels also need their USB cable for touch |
| Network | Wi-Fi or Ethernet, for setup, the web panel and adding music |
| USB drive (optional) | Only if your library won't fit on the SD card: ext4, exFAT, FAT32 or NTFS |
| A computer with an SD card reader | Windows, macOS or Linux |
| `funeos-rpi-prebuilt.tar.gz` | The funeOS package, in the FunePI repo's `release` folder ([direct download](https://github.com/Michael7140hz/FunePI/raw/main/release/funeos-rpi-prebuilt.tar.gz)) |
| Raspberry Pi Imager | Free, from [raspberrypi.com/software](https://www.raspberrypi.com/software/) |

## Step 1: Flash Raspberry Pi OS Lite to the SD card

Imager 2.0 is a wizard: it walks you through device, operating system, storage, then a customisation stage that sets up the Pi before its first boot ([Raspberry Pi](https://www.raspberrypi.com/news/a-new-raspberry-pi-imager/)).

1. Put the microSD card in your computer and open Raspberry Pi Imager.
2. **Device:** pick your model, Raspberry Pi 4 or Raspberry Pi 5.
3. **Operating system:** choose **Raspberry Pi OS (other)** → **Raspberry Pi OS Lite (64-bit)**. It must be Lite (no desktop) and 64-bit, based on Debian 13 "trixie".
4. **Storage:** pick the SD card. Double-check it is the card, not another drive: everything on it is erased.
5. **Customisation**, fill in each sub-step:
    1. **Hostname:** `funeos` (you will reach the Pi as `funeos.local`).
    2. **Localisation:** your city, which sets the time zone, keyboard and Wi-Fi country.
    3. **User:** a username and password you will remember, for example `pi`. This is your admin account, separate from the locked account funeOS runs as.
    4. **Wi-Fi:** your network name and password. Skip this if you will plug in Ethernet.
    5. **Remote access:** turn on **SSH** with password authentication.
6. Write the card and wait for Imager to finish verifying, then eject it.

## Step 2: First boot and connect

The first boot takes 2–3 minutes while the Pi expands the file system and applies your settings; the panel shows a text console, which is normal.

1. With the Pi unplugged, fit the DAC HAT, connect the panel (and its USB touch cable for HDMI panels), and insert the SD card.
2. Plug in power last, then wait about 3 minutes.
3. On your computer, open a terminal (PowerShell on Windows) and connect, using the username you set:

    ```powershell
    ssh pi@funeos.local
    ```

    Type `yes` at the fingerprint question, then your password. If `funeos.local` is not found, look up the Pi's IP address in your router's device list and use `ssh pi@192.168.x.x` instead.

4. Update the system, then reboot:

    ```sh
    sudo apt update && sudo apt full-upgrade -y
    sudo reboot
    ```

5. Wait a minute and connect again with the same `ssh` command.

## Step 3: Install funeOS

The installer adds the kiosk software, sets up the DAC, starts funeOS at every boot, and adds the FunePI web panel and the Music share.

1. In a **second** terminal window on your computer (not the SSH one), go to the folder holding the package and copy it over:

    ```powershell
    cd $HOME\Downloads
    scp .\funeos-rpi-prebuilt.tar.gz pi@funeos.local:~/
    ```

2. Back in the SSH window, unpack and install. Use `--dac boss` for the Allo Boss or `--dac katana` for the Katana (you can change it later in the web panel):

    ```sh
    tar xzf funeos-rpi-prebuilt.tar.gz
    cd funeos-rpi
    sudo ./install.sh --dac boss
    ```

3. Near the end it asks for a **Music share password** for your account. This is the password your computer uses to copy music onto the Pi. Type one twice, or press Enter to skip and set it in the web panel later.

4. When it prints `install: done`, reboot:

    ```sh
    sudo reboot
    ```

After the reboot the panel shows funeOS in landscape instead of the text console. What the installer changes is listed at the top of `install.sh`; it keeps a dated backup of `/boot/firmware/config.txt` before editing it. To install without the web panel and share, add `--no-admin`.

## Step 4: Finish in the web panel

1. On a computer or phone on the same network, open **https://funeos.local:9090** (use your hostname if you picked another).
2. Your browser warns that the connection isn't private. That's expected: the Pi made its own certificate. Choose **Advanced**, then continue to the site. You'll see this warning once per browser.
3. Log in with your Pi username and password.
4. At the top of the page, turn on **administrative access** and enter your password again. Without it you can browse music but not change settings.
5. Open **FunePI** in the menu. The first time, it opens **setup**:
    - **Sound:** pick the DAC HAT that's fitted. Changing it means a restart at the end.
    - **Screen:** pick landscape or landscape, 180°. The panel switches as you pick, so choose the one that's upright. Touch is turned to match.
    - **Music storage:** keep the **SD card** (the default, fine for most libraries). If your library won't fit, plug in a USB drive and choose it instead. Drives formatted ext4, exFAT, FAT32 or NTFS work as they are, nothing is erased, and you can copy over the music already on the card. Keep the drive plugged in: while it's unplugged, the panel won't add music, so nothing lands on the card by mistake.
    - **Music share:** set (or change) the share password.
    - **Finish setup**, then **restart now** if it asks.

You can run setup again any time from **system > music storage > run setup again**.

## Step 5: Add music

funeOS plays FLAC, MP3, WAV, AIFF, M4A (AAC and ALAC), Ogg Vorbis, Opus and WavPack. It shows album art from `cover.jpg`, `folder.jpg` or `front.jpg` in the album folder and reads `.lrc` lyrics kept beside the tracks. Pick whichever way suits you:

- **Music share (best for big libraries).** In Windows File Explorer, type `\\funeos.local\Music` in the address bar and press Enter. Sign in with your Pi username and the share password, and tick **Remember my credentials**. Then drag album folders in. On a Mac, use **Go > Connect to Server** with `smb://funeos.local/Music`. To keep it handy, right-click **Music** and choose **Map network drive**.
- **Web panel.** In **FunePI > music**, use **add folder** or **add music**, or drag folders straight onto the page. Uploads skip files that are already there.
- **Over SSH.** `scp -r "C:\Users\you\Music\Some Album" pi@funeos.local:/var/lib/funeos/music/`

funeOS picks up new music on its own.

## Step 6: First-run checks

These need the real panel and DAC. Everything here is in the web panel's **player** section (or setup); no config files to edit.

- [ ] **Screen upright.** If funeOS is upside down, switch between landscape and landscape, 180° in **player > settings**, then **save and restart**.
- [ ] **Touch lines up.** Tap a tile and check the right one opens. Touch follows the screen rotation each time the player starts. If it's still rotated or mirrored, pick a rotation under **player > settings > touch** and save. If touch now looks rotated twice, pick **not rotated**.
- [ ] **Sound from the DAC.** Play a track. If it's silent, check **player > sound card** lists your DAC (BossDAC for the Boss). If it doesn't, check the DAC choice in setup and that the Pi was restarted after it.
- [ ] **Volume works.** Turn your amplifier or speakers down before the first song. funeOS's volume is PipeWire's, so it should move as you change it on screen.
- [ ] **Screen timeout.** In funeOS, **settings > display > screen off after** sets how long the player must be left alone (nothing playing, no touches) before the screen goes black. While music plays you get the now-playing screensaver instead. A tap wakes the screen, and so does music starting.
- [ ] **Media keys (optional).** Plug in a USB keyboard with media keys, a USB volume knob or a media remote: play/pause, next, previous and volume work from any page. Mute pauses.
- [ ] **Bluetooth (optional).** In funeOS, open **settings > bluetooth**, switch it on, put your headphones or speaker in pairing mode and pick them from the list. Music moves to them while they're connected and back to the DAC when they disconnect. To keep music on the DAC, switch Bluetooth off in **bluetooth > settings** (nothing reconnects while it's off), or set **settings > priority** to headphones.
- [ ] **No sound, or "Can't play" on every song.** Check **player > sound card** lists your DAC, then over SSH run `journalctl -b _UID=$(id -u funeos) | grep -E 'funeos-session|output'`. The `funeos-session` line names the card PipeWire was pointed at.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Bluetooth shows unavailable | Over SSH: `systemctl status funeos-btctl.socket funeos-bt` and `journalctl -b -u funeos-bt -u 'funeos-btctl@*'`. "no Bluetooth adapter (hci0)" means the radio is off: remove any `dtoverlay=disable-bt` line from `/boot/firmware/config.txt` and restart. A package built without the Bluetooth stack says "Bluetooth skipped" when it installs. |
| Text console instead of funeOS, and `journalctl -u funeos -b` shows `status=1/FAILURE` every ~10 seconds | The display server waits only 10 seconds for its console to come to the front. Current packages handle this. On an older install, run: `sudo sed -i '/^ExecStart=/i ExecStartPre=+-/usr/bin/chvt 7' /etc/systemd/system/funeos.service` then `sudo systemctl daemon-reload && sudo systemctl reset-failed funeos && sudo systemctl restart funeos` |
| funeOS keeps restarting with `status=6/ABRT`, and cage's log says `Unable to open Wayland socket: Invalid argument` | Fixed in current packages. On an older install: `printf '%s\n' '[Service]' 'ProtectHome=no' 'InaccessiblePaths=-/home -/root' \| sudo tee /etc/systemd/system/funeos.service.d/runtime-dir.conf` then `sudo systemctl daemon-reload && sudo systemctl reset-failed funeos && sudo systemctl restart funeos` |
| Screen shimmers or shifts a pixel or two sideways (console too) | That's the HDMI timing, not funeOS. Force the panel's native mode: in the web panel pick **player > settings > display mode > 1024x600 at 60 hz**, save, and restart the Pi. Over SSH instead: `sudo sed -i '1 s/$/ video=HDMI-A-1:1024x600@60/' /boot/firmware/cmdline.txt && sudo reboot` (run it once; the file must stay one line). If it still shimmers, try `@50`. The web panel sets the mode for the player's screen too (`FUNEOS_MODE`); check what is in use with `journalctl -b _UID=$(id -u funeos) \| grep "funeos-session: screen"`, which names the current mode. |
| Panel stays black or shows a wrong size (HDMI) | Run `sudo nano /boot/firmware/cmdline.txt` and add ` video=HDMI-A-1:1024x600@60` to the end of its single line, then reboot |
| Web panel doesn't open | Use the Pi's IP address from your router (`https://192.168.x.x:9090`) if `funeos.local` isn't found. The panel only answers devices on your home network, so check you're on the same Wi-Fi |
| Can't sign in to the Music share | Set the share password in **system > music share** (it's separate from your login password), then sign in as your Pi username |
| A USB music drive isn't seen | Plug it straight into the Pi (or a powered hub), then press **look again** in setup's music storage step |
| Need to leave the kiosk | Over SSH, `sudo systemctl stop funeos`; start it again with `sudo systemctl start funeos`. Ctrl+Alt+F1 is turned off on purpose |

FunePI is still under development, so your mileage may vary with your panel and DAC. If something goes wrong, start with `journalctl -u funeos -b` for the service, and `journalctl -b _UID=$(id -u funeos) | grep -E 'ERROR|cage:|funeos-session'` for messages from the player itself (they're logged under its login session, not the service). **system > logs** in the web panel shows both.

## Updating

- **Pi OS:** in **FunePI > updates > raspberry pi os**, press **check**, then **install updates**. Do this every few weeks: the display server, ALSA, Bluetooth, Cockpit and Samba get Debian's security fixes this way. If a banner asks, restart.
- **funeOS:** in **FunePI > updates > funeos**, press **download** to fetch the latest package from GitHub, check the checksum matches, then **verify and install**. Or choose a package you downloaded and paste the checksum from its `.sha256` file. It keeps your settings, setup choices and music.
- By hand, over SSH: `sudo apt update && sudo apt full-upgrade -y` for the OS, or unpack a newer package and run `sudo ./install.sh --dac boss` again.

## Uninstalling

From the `funeos-rpi` folder:

```sh
sudo ./uninstall.sh            # removes funeOS and the web panel, keeps /var/lib/funeos and your music
sudo ./uninstall.sh --purge    # also deletes the music folder on the SD card and the funeos account
```

Both remove the funeOS block from `config.txt` and keep a backup of it, and put back your original Samba and Cockpit settings. A USB music drive is unmounted first and never touched. Reflashing the SD card in Imager also returns it to a clean state.
