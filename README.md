# MIDNIGHT 64 · Ultimate Edition

**A five-minute New Year’s demo for the Commodore 64 Ultimate**  
[Breadbin Runner](https://www.youtube.com/@breadbin-runner) · PAL · 1 MHz · 16 MiB REU · Dual SID stereo

[**Download the C64 Ultimate demo (ZIP, 4 MB)**](https://github.com/breadbin-runner/midnight-64/releases/download/v1.0/Midnight64-Ultimate.zip) · [Start guide](#start-on-a-c64-ultimate) · [Video, music and source](#video-music-and-source)

<p align="center">
  <img src="images/intro.png" width="32%" alt="Midnight 64 above a snowy village">
  <img src="images/ultimate.png" width="32%" alt="The Commodore 64 Ultimate with a rainbow keyboard and SID level meters">
  <img src="images/drive.png" width="32%" alt="A car with a 64 number plate racing towards a neon sun">
</p>

At **23:58:56**, there are exactly **64 seconds** left in 2026.

The evening starts in a snow-covered village. Step inside the clock tower, follow the gears through a tunnel of colour and take a midnight drive past the city lights. For the last ten seconds, watch the windows. The whole skyline counts down with you.

Listen for the four notes of the opening bells. When the fireworks go up, the tune comes back with a single change. An F becomes an F♯, and the new year begins in D major.

To my subscribers and everyone who just stopped by, this is my New Year’s gift to you. Thank you for keeping the C64 alive. **Happy 2027!**

## Start on a C64 Ultimate

You need a Commodore 64 Ultimate, a USB drive and the [demo ZIP](https://github.com/breadbin-runner/midnight-64/releases/download/v1.0/Midnight64-Ultimate.zip). Both sound versions use the built-in UltiSIDs. No physical SID chips, disk drive or assembler are required.

> [!WARNING]
> Loading `MID64.REU` overwrites all 16 MiB of expansion memory. Save any REU data you want to keep **before** applying the demo profile. A configuration backup only saves settings.
>
> The show contains flashing colours and fireworks.

### 1. Prepare the USB drive

Extract the ZIP on your computer. Copy the entire `MID64` folder to the USB drive. Keep the two `.CFG` files, both `.PRG` files and `MID64.REU` together. The folder also contains a short offline guide, `START.txt`.

### 2. Open the file browser and save your settings

1. Plug in the USB drive and switch on the C64 Ultimate.
2. Hold the **Commodore key (C=)** and tap **RESTORE**, or briefly push the power switch upwards.
3. Choose **Disk File Browser** and press **RETURN**. Select your USB drive. Use **W** and **S** to move, **D** to enter a folder and **A** to go back.
4. In a writable folder, press **F1** → **Configuration** → **Save to File**. Enter a fresh name such as `MY64` and press **RETURN**.
5. If you have existing REU data to keep, use **F1** → **C64 Machine** → **Save REU Memory**. Give the backup a different name, such as `MYREU`.

### 3. Load the profile, then the REU image, then the program

Open the `MID64` folder. Choose **one column** and follow it from top to bottom. For each row, highlight the file, press **RETURN**, select the action and press **RETURN** again.

| Step | Stereo · recommended | Mono · one SID |
| --- | --- | --- |
| 1 · Apply settings | `MID64.CFG` → **Load Settings** | `MONO.CFG` → **Load Settings** |
| 2 · Load the show | `MID64.REU` → **Load into REU** | `MID64.REU` → **Load into REU** |
| 3 · Start playback | `MID64.PRG` → **Run** | `MONO.PRG` → **Run** |

Wait for the REU transfer to finish before starting the program. The demo starts automatically and runs for five minutes. The countdown follows the music, so you can watch it at any time.

**Why load the CFG first?** Firmware 1.2.0 introduced automatic matching of profiles and programs. Loading the profile manually first sets the REU to 16 MB before you transfer the image. The profile itself leaves the image on the USB drive. Choose **Load into REU** for this session. You can leave **Preload on Startup** alone.

### 4. Replay or restore your setup

- **Replay** — When the music ends and the screen goes black, press **SPACE**.
- **Exit** — Open the Ultimate menu and choose **Reset C64**.
- **Restore** — In the file browser, select your saved `MY64.CFG` and choose **Load Settings**. If you backed up the REU, load your own `.REU` file with **Load into REU** afterwards. Reset alone does not restore your previous settings.

## If something goes wrong

| What you see or hear | What to do |
| --- | --- |
| `PLEASE SELECT PAL VIDEO MODE.` | Set **System Mode** to **PAL** and **Turbo Control** to **Off**. Reset and repeat the three launch steps. |
| `LOAD MID64.REU INTO A 16 MIB REU.` | Check **RAM Expansion Unit** is **Enabled** and **REU Size** is **16 MB**. The extracted file must be **16,777,216 bytes**. Reload it, then run the matching PRG. |
| Music sounds incomplete | Use stereo headphones or speakers. Check that UltiSID 1 is at `$D400` and UltiSID 2 at `$D420`. For one SID, follow the mono column with the same REU file. |
| No sound | Check master volume and the selected audio output. The profiles leave these settings unchanged. |

<details>
<summary><strong>Profile settings and firmware references</strong></summary>

Both profiles use PAL timing, disable Turbo and enable the 16 MB RAM Expansion Unit. They unmap the two physical SID sockets while leaving their electrical settings unchanged. Automatic address mirroring and UltiSID range splitting are disabled.

| Profile | UltiSID 1 | UltiSID 2 |
| --- | --- | --- |
| [MID64.CFG](profiles/MID64.CFG) | `$D400` · Left 1 · −3 dB | `$D420` · Right 2 · −5 dB |
| [MONO.CFG](profiles/MONO.CFG) | `$D400` · Center · −3 dB | Unmapped |

Active UltiSIDs use the 8580 Lo filter curve, low resonance and 8580 combined waveforms.

See the [C64 Ultimate user guide](https://downloads.commodore.net/documentation/C64U/c64cu-user-guide-1.2.pdf), [Commodore’s backup instructions](https://checkout.commodore.net/post/commodore-64-ultimate-firmware-version-1-1-0), [firmware release notes](https://downloads.commodore-international.com/documentation/changelog-1.2.1.txt) and [Ultimate SID addressing guide](https://1541u-documentation.readthedocs.io/en/latest/config/multi_sid.html).

</details>

## From winter lights to midnight

| 00:20 · Winter Lights | 00:48 · Clockwork | 02:24 · Vector Dreams |
| :---: | :---: | :---: |
| ![Moonlight and snow reflected in the river](images/winter.png) | ![Golden clock face surrounded by gears](images/clock.png) | ![A rotating Commodore cube above a chequered floor](images/cube.png) |
| **02:52 · 64 Seconds to Midnight** | **03:56 · Midnight Fireworks** | **04:18 · Hello 2027** |
| ![A clock reading 23:58:56 above the city](images/city.png) | ![Fireworks above the village clock tower](images/fireworks.png) | ![Golden 2027 lettering and a Happy New Year greeting](images/newyear.png) |

### Inside the demo

The [6510 assembly player](src/release/show.asm) prepares the next picture while the VIC-II displays the current one. It fetches five independently animated bitmap strips from the REU, positions eight hardware sprites and draws the waving greetings into sprite memory. The clock, skyline and water can all move at different speeds.

[**The Last Second**](src/music.py) runs for 150 bars at 120 BPM. The first SID plays a complete three-voice arrangement. The second answers the melody and adds keyboards and percussion. Both versions use the same picture and music data.

### Video, music and source

- [**Watch the full demo offline**](https://github.com/breadbin-runner/midnight-64/releases/download/v1.0/Midnight64-Ultimate-Edition.mp4) · MP4 · 05:00 · 50 fps
- [**Listen to The Last Second**](https://github.com/breadbin-runner/midnight-64/releases/download/v1.0/The-Last-Second.flac) · lossless stereo FLAC
- [**Download the source with precomputed graphics**](https://github.com/breadbin-runner/midnight-64/releases/download/v1.0/Midnight64-Source.zip) · [Build instructions](BUILD.md)
- [**Browse all release files**](https://github.com/breadbin-runner/midnight-64/releases/tag/v1.0) · cover art and SHA-256 checksums

**Testing.** Both versions completed all 15,037 PAL frames in VICE x64sc with a 16 MiB REU. The SID writes matched the score. The profiles were checked with the Ultimate firmware’s configuration parser. Testing on a physical C64 Ultimate is still open. If you try it, please [share your firmware version and sound setup](https://github.com/breadbin-runner/midnight-64/issues).

The screenshots and video come from VICE. The recording uses the demo’s SID register data rendered with two emulated 8580s in reSIDfp.

---

**[Breadbin Runner](https://www.youtube.com/@breadbin-runner)** · *64 Kilobytes. Endless Stories.*  
Concept and direction by Breadbin Runner. Code, graphics and original SID music created with OpenAI Codex.
