# funeOS on Raspberry Pi: SD card setup guide

There is no single funeOS image to flash. You flash standard Raspberry Pi OS Lite, then install the funeOS package on top, which takes about 15 minutes in total.

This guide is part of [FunePI](https://github.com/Michael7140hz/FunePI), a Raspberry Pi port of [funeOS](https://github.com/seilent/funeos) by seilent, which created the Zune HD-style player.

## What you need

| Item | Notes |
| --- | --- |
| Raspberry Pi 4 or 5 | 2 GB RAM or more |
| microSD card | 16 GB or larger, A1 or A2 rated |
| Power supply | Official supply: 5 V 3 A USB-C for a Pi 4, 27 W USB-C for a Pi 5 |
| DAC HAT | Allo Boss or Allo Katana, fitted to the GPIO header |
| Touchscreen | 1024×600 HDMI or DSI panel; HDMI panels also need their USB cable for touch |
| Network | Wi-Fi or Ethernet, only for setup |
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

The installer adds the kiosk software, sets up the DAC, and starts funeOS at every boot.

1. In a **second** terminal window on your computer (not the SSH one), go to the folder holding the package and copy it over:

    ```powershell
    cd $HOME\Downloads
    scp .\funeos-rpi-prebuilt.tar.gz pi@funeos.local:~/
    ```

2. Back in the SSH window, unpack and install. Use `--dac boss` for the Allo Boss or `--dac katana` for the Katana:

    ```sh
    tar xzf funeos-rpi-prebuilt.tar.gz
    cd funeos-rpi
    sudo ./install.sh --dac boss
    ```

3. When it prints `install: done`, reboot:

    ```sh
    sudo reboot
    ```

After the reboot the panel shows funeOS in portrait instead of the text console. What the installer changes is listed at the top of `install.sh`; it keeps a dated backup of `/boot/firmware/config.txt` before editing it.

## Step 4: Add music

funeOS reads music from `/var/lib/funeos/music` on the SD card and picks up new files on its own. After the reboot, your account can copy into that folder.

From your computer, copy a whole folder of albums (`-r` copies folders):

```powershell
scp -r "C:\Users\you\Music\Some Album" pi@funeos.local:/var/lib/funeos/music/
```

For a large library, use a USB drive instead:

1. Plug the drive into the Pi and find it with `lsblk`.
2. Mount it at boot by adding a line to `/etc/fstab`, for example for an exFAT drive: `UUID=<from sudo blkid>  /media/music  exfat  ro,nofail,uid=funeos,gid=funeos  0 0`
3. Run `sudo mkdir -p /media/music && sudo mount -a`.
4. In `/etc/funeos/funeos.conf`, set `FUNEOS_LIBRARY=/media/music` and `FUNEOS_MOUNT=/media/music`, then `sudo systemctl restart funeos`.

## Step 5: First-run checks

These checks need the real panel and DAC. Settings live in `/etc/funeos/funeos.conf`; edit it with `sudo nano /etc/funeos/funeos.conf` and apply changes with `sudo systemctl restart funeos`.

- [ ] **Screen upright.** If funeOS shows upside down, change `FUNEOS_ROTATE=90` to `FUNEOS_ROTATE=270`, run `sudo funeos-touch-rotate 270`, then restart funeOS.
- [ ] **Touch lines up.** Tap a tile and check the right one opens. If touch is rotated or mirrored, run `sudo funeos-touch-rotate 270` (or `90`) and restart funeOS. If touch now looks rotated twice, run `sudo funeos-touch-rotate 0`.
- [ ] **Sound from the DAC.** Play a track. If it is silent, run `aplay -l` and confirm `BossDAC` (Boss) or the Katana is listed, then check `journalctl -u funeos -b | grep audio` for the card funeOS picked. To force a card, set `FUNEOS_CARD=` to the name in brackets from `cat /proc/asound/cards`.
- [ ] **Volume works.** funeOS changes the DAC's own volume control. Check it moves with `alsamixer -c BossDAC` (Boss) while you change volume on screen.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| Panel stays black or shows a wrong size (HDMI) | Run `sudo nano /boot/firmware/cmdline.txt` and add ` video=HDMI-A-1:1024x600@60` to the end of its single line, then reboot |
| Text console instead of funeOS | Run `journalctl -u funeos -b` over SSH and look at the last lines |
| `funeos.local` not found | Use the Pi's IP address from your router instead |
| Need to leave the kiosk | Over SSH, `sudo systemctl stop funeos`; start it again with `sudo systemctl start funeos`. Ctrl+Alt+F1 is turned off on purpose |

FunePI is still under development, so your mileage may vary with your panel and DAC. If something goes wrong, the output of `journalctl -u funeos -b` is the best place to start looking.

## Updating

- **Pi OS:** run `sudo apt update && sudo apt full-upgrade -y` every few weeks; the display server, ALSA and Bluetooth get Debian's security fixes this way.
- **funeOS:** copy a newer `funeos-rpi-prebuilt.tar.gz` over, unpack it, and run `sudo ./install.sh --dac boss` again. It keeps your `/etc/funeos/funeos.conf` and your music.

## Uninstalling

From the `funeos-rpi` folder:

```sh
sudo ./uninstall.sh            # removes funeOS, keeps /var/lib/funeos and your music
sudo ./uninstall.sh --purge    # also deletes the music folder and the funeos account
```

Both remove the funeOS block from `config.txt` and keep a backup of it. Reflashing the SD card in Imager also returns it to a clean state.
