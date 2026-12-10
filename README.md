# Final Fantasy Tactics Controller Patcher

Current version: **v1.1.1**

## Important corrective update

Version 1.1.0 contained unintended executable changes in the
Nintendo and Xbox patches. These changes could cause gameplay
failures, including at Orbonne Monastery.

Users of affected versions should regenerate their patched images
from a verified original USA BIN using v1.1.1.

## Supported layouts

- PlayStation
- Nintendo
- Xbox
- Steam Deck

The patcher verifies complete image hashes, preserves the original
BIN, creates separate BIN/CUE output files, and supports reversible
conversions between recognized corrected layouts.

## Windows

Download and launch FFT_Controller_Patcher.exe from Releases.
Select your original USA BIN, desired controller layout, and
output destination.

## Linux and Steam Deck

See README_LINUX.md for instructions.

## Validation

- Windows application and Nintendo patch generation verified.
- Corrected Nintendo output hash verified.
- Nintendo gameplay tested beyond Orbonne in DuckStation.
- Nintendo and Xbox executable corruption removed.
- Modified sector integrity corrected.
- Steam Deck output digest unchanged.

Full Xbox gameplay and physical Steam Deck validation remain pending.
Some Nintendo and Xbox tutorial or menu prompts may retain their
original PlayStation labels.

## Requirements

A legally obtained, supported USA Final Fantasy Tactics disc image.
No game image or BIOS is included.

## License

See LICENSE.
