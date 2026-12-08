# FFT Controller Patcher v1.1.0 — Linux x86-64

Native Linux build, intended for modern x86-64 desktop Linux and Steam Deck Desktop Mode.
SteamOS hardware compatibility still needs an in-device test.

## Use on Steam Deck

1. Enter Desktop Mode (Steam > Power > Switch to Desktop).
2. Download and extract `FFT_Controller_Patcher_Linux_x64.tar.gz` into a folder on the internal drive.
3. In Dolphin, right-click the extracted executable, choose Properties > Permissions, and enable execution if necessary.
4. Open `FFT_Controller_Patcher_Linux_x64`. If double-clicking does not launch it, open Konsole in its folder and run:

   ```sh
   chmod +x FFT_Controller_Patcher_Linux_x64
   ./FFT_Controller_Patcher_Linux_x64
   ```

5. Select your compatible, user-supplied FFT USA raw 2352-byte-sector BIN. Select the output folder, choose a layout, and apply.
6. Open the generated CUE file in your emulator. Configure physical controller mappings separately.

No root access, installation, Windows compatibility layer or system modification is intended.
Requires a graphical Linux session with compatible system libraries and an executable filesystem.
If an SD card prevents application execution, launch from the internal drive and choose the SD card for output instead.
If a filesystem cannot create hard links, the patcher safely falls back to copying.

To verify an extracted executable, run `sha256sum -c SHA256SUMS.txt` in its folder.

Supports Nintendo, Xbox, Steam Deck and original PlayStation restoration.
Game image size, patch bytes and expected disc hashes are unchanged from v1.0.0.
The utility does not include a game disc or BIOS.

Unofficial fan-made utility developed by PoppaOzz. All game content belongs to its respective rights holders.
