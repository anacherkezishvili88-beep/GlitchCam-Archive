# GlitchCam: Technical Documentation Archive

A hand-soldered digital camera that keeps its glitches. Live 240x240 preview,
four color modes, and BMP photos saved to the board.

## Contents
| Folder | What's inside |
| --- | --- |
| `firmware/` | `code.py` (main program), `boot.py` (camera mode / edit mode), `lib/` (required libraries) |
| `schematic/` | `glitchcam_schematic.svg` / `.png`: every pin, the power path, and the buttons |
| `mechanical/` | Notes on the hand-cut grid-ruler panels; Milestone 3 laser-cut design drawings |
| `bom/` | `glitchcam_bom.csv`: parts, vendors, approximate costs, dimensions |

## Pin map (Feather ESP32-S3 <- device)
| Camera (OV5640) | Feather | | Screen (ST7789) | Feather |
| --- | --- | --- | --- | --- |
| 3V / G | 3V / GND | | V+ (jumpered to RT) | 3V |
| SDA / SCL | SDA / SCL | | G | GND |
| XC (clock) | D5 | | CK | SCK |
| PC / HS / VS | D11 / D12 / TX | | SI | MOSI |
| D2-D7 | A0-A5 | | TC (chip select) | D10 |
| D8 / D9 | MISO / RX | | DC | D9 |

Buttons (each between pin and GND): Shutter -> D13; Mode and On/Off -> D6 (tap = mode, hold 1.5 s = screen on/off).
Unused: camera PD and RT; screen TE, BL, CC, SO, 3V. Power: 18650 Li-ion on the Feather's JST BAT port.

## Loading the firmware
1. Install CircuitPython 10.x for "Adafruit Feather ESP32-S3 4MB Flash 2MB PSRAM".
2. Copy `firmware/code.py`, `firmware/boot.py`, and `firmware/lib/` onto the CIRCUITPY drive.
3. Unplug and replug. The screen shows the live view.

## Using it
- Shutter: save a photo (`/photos/img_001.bmp`, ...). Don't unplug while "Saving..." is shown.
- Mode (tap): Normal -> Negative -> Black and white -> Sepia.
- On/Off (hold 1.5 s): blanks the screen. Unplug the battery to fully power down.
- Edit mode: hold the shutter while plugging in USB, so the computer can edit files and delete photos.

## Known limitations
- No camera reset line: if the camera freezes, unplug USB and battery for 10 s.
- About 5-10 photos fit in flash.
- Part of the glitch look comes from the hand-wired data lines, so every build will look different.
