# Building MIDNIGHT 64

To play the demo, use the [USB package and launch guide](README.md#start-on-a-c64-ultimate). The tools below run on your development computer. Only the 6510 program and the REU image run on the C64.

## Build from a checkout

The release was built with Python 3.9, Pillow 11.3.0 and 64tass 1.59.3120. Install 64tass and place it on your PATH. From the project root, run these commands in a shell with Python 3 and pip available.

```sh
python3 -m pip install Pillow==11.3.0
python3 src/build.py --graphics
```

If needed, supply the assembler path with `--tass /absolute/path/to/64tass`. The first run generates the indexed animation frames, compiles the SID score and builds both executables and the REU image. It overwrites previously generated files.

## Build from the release source ZIP

[Midnight64-Source.zip](https://github.com/breadbin-runner/midnight-64/releases/download/v1.0/Midnight64-Source.zip) includes the indexed animation frames in `src/frames/`. Extract it and run this command from the folder containing this file.

```sh
python3 src/build.py
```

This also works after a full build from a checkout. Reuse the supplied frame banks for reproducible results. Regenerating them with another version of Pillow or a different maths library can change individual pixels.

## Copy the results

Take `MID64.PRG`, `MONO.PRG` and `MID64.REU` from `src/release/`. Place them together with both files from `profiles/` in one folder on the USB drive. Follow the [start guide](README.md#start-on-a-c64-ultimate).

To rebuild just the PRGs from the included assembler tables, run `python3 src/build.py --asm-only`. You will still need the matching REU image. With only 64tass installed you can do the same from the project root.

```sh
cd src/release
64tass -a -B --cbm-prg -D stereo=1 -o MID64.PRG show.asm
64tass -a -B --cbm-prg -D stereo=0 -o MONO.PRG show.asm
```

## Source map

| File | What to change |
| --- | --- |
| [show.asm](src/release/show.asm) | BASIC entry, PAL and REU checks, DMA transfers, bank switching, sprite setup, scrolling and SID output |
| [music.py](src/music.py) | Notes, instrumentation, envelopes and the 150-bar arrangement |
| [show.py](src/show.py) and [packgfx.py](src/packgfx.py) | Scene timing, transitions and playback speeds |
| [effects.py](src/effects.py) | Scroll messages, sprite shapes and movement |
| [graphics.py](src/graphics.py), [times.py](src/times.py) and [bonus.py](src/bonus.py) | Animation generation and scene rendering |
| [blocks.py](src/blocks.py) | VIC-II strip encoding, deduplication and REU layout |

## What the 6510 reads

The BASIC entry is `10 SYS2061`. The player checks for PAL and verifies both eight-byte signatures of the 16,777,216-byte image. The image begins with `MID64U02` and ends with `ULT2027!`. The data stream starts at offset `$100` and holds 15,037 packets of 128 bytes each, one for each PAL frame.

| Bytes | Meaning |
| --- | --- |
| 0–49 | Two sets of 25 SID register values. The mono program uses the first set. |
| 50–94 | Five groups of three little-endian 24-bit REU pointers. Each group selects 1,600 bitmap bytes, 200 screen bytes and 200 colour bytes. |
| 95–126 | Eight sprite records, or scroll text and positioning data. |
| 127 | Sprite mask. The player reserves `$FE` for all sprites and `$FF` for the scroller. |

The five strips cover 40 raster lines each. The 6510 builds the next frame in the inactive VIC bank, switches banks on the raster clock and updates shared colour RAM during the border. Repeated strips reuse the same data. The demo only reads from the REU.

## Validation

Both programs completed in PAL VICE x64sc with a 16 MiB REU. The recorded writes matched all 751,850 stereo and 375,925 mono register values. Consecutive SID writes within each packet were eight CPU cycles apart. The program did not skip a PAL frame in either run.

The video and FLAC are separate exports. The build reproduces the C64 programs and image. It does not require VICE, ROMs or any video tools.
