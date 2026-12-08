# FFT Universal Controller Patcher v1.1.0

A free, unofficial quality-of-life modification for the original PlayStation release of Final Fantasy Tactics (USA). This utility updates in-game button prompts to match modern controller layouts while preserving the original gameplay.

## Download

[Latest release](https://github.com/PoppaOzz/Final-Fantasy-Tactics-Controller-Patcher/releases/latest)

- **Windows x64:** `FFT_Controller_Patcher.exe` (tested with a real game image).
- **Linux x64 / Steam Deck:** `FFT_Controller_Patcher_Linux_x64.tar.gz` (experimental; automated Linux patching and launch tests passed, SteamOS hardware testing pending). See [Linux and Steam Deck instructions](README_LINUX.md).

## Supported Controller Layouts

- **Nintendo (3DS/Switch):** A, B, X, Y, L, R, ZL, ZR
- **Xbox:** A, B, X, Y, LB, RB, LT, RT
- **Steam Deck:** A, B, X, Y, L1, R1, L2, R2
- **PlayStation:** Original PlayStation button prompt restoration

## Compatibility

- Standalone Windows x64 and Linux x64 applications, with no installation intended. Linux requires a graphical session and compatible system libraries.
- Original North American PlayStation release of Final Fantasy Tactics (USA).
- Raw BIN disc image format (2352 bytes per sector).
- Supports original game images and images previously modified by this patcher.

Other regional releases, compressed disc formats, and independently modified game images are not currently supported.

## Instructions

1. On Windows, launch `FFT_Controller_Patcher.exe`. On Linux, extract the archive and follow [these instructions](README_LINUX.md).
2. Select your compatible Final Fantasy Tactics (USA) BIN file.
3. Choose an output folder.
4. Select your preferred controller layout.
5. Click **Apply selected layout**.
6. Wait for the patching and verification process to complete.
7. Open the newly generated CUE file in your preferred PlayStation emulator.

## Features

- Updated in-game controller graphics and supported tutorial instructions.
- Switch between any supported controller layout.
- Restore original PlayStation button prompts.
- Automatic SHA-256 disc integrity verification.
- More efficient output handling when the filesystem permits it; safe copying fallback.
- Original game files are never overwritten.
- Preserves original gameplay, mechanics, story, and game balance.

## Controller Configuration

This utility modifies visual button prompts and supported instructional text only. Physical controller mappings must be configured separately through your emulator's input settings.

## File Integrity

The release includes `SHA256SUMS_WINDOWS.txt` and `SHA256SUMS_LINUX.txt` to verify the Windows executable and Linux archive respectively. The Linux archive also includes a checksum for its extracted executable.

## Disclaimer

No game, disc image, or BIOS is included. Users must supply their own lawfully obtained copy of Final Fantasy Tactics.

This is a free, unofficial, fan-made modification and is not affiliated with, sponsored by, or endorsed by Square Enix, Sony, Nintendo, Microsoft, or Valve.

All trademarks and copyrighted game content belong to their respective rights holders.

## Developer

**PoppaOzz**

Initial release: December 2026  
Version: 1.1.0
