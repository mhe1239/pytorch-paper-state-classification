# Data Directory Rules

- **NEVER read or open image files directly** (`.jpg`, `.jpeg`, `.png`, `.webp`, etc.) using file-reading or vision tools. Reading raw images consumes massive vision tokens.
- To inspect dataset counts, image resolutions, RGB channels, or corrupted files, **always write and run a lightweight Python script** instead of opening files directly.
- You may freely reference the directory paths (`custom/train`, `custom/val`, `external/train`, `external/val`) in PyTorch `ImageFolder` or training scripts.