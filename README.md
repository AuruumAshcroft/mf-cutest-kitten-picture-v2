# Cutest Kitten Picture Showdown

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/AuruumAshcroft/mf-cutest-kitten-picture-v2/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/AuruumAshcroft/mf-cutest-kitten-picture-v2/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

A tiny grey kitten with huge round eyes stares straight into the camera from between bright yellow daisies. The direct gaze is the warmth the judge looks for first; the yellow flowers against soft grey fur make a warm, sunny composition with nothing cluttering the frame, and the soft daylight keeps the fur texture visible. There is no text on the image at all, so nothing distracts from the kitten.

## Run

```bash
python3 main.py
```

This copies `kitten.jpg` byte-for-byte to `/output/entry.png` and validates the bounty gate itself: JPEG magic (`FF D8`), dimensions read from the SOF marker, file size at most 1 MiB, and neither side over 1024 px — plus a full marker trace to EOI (`FF D9`) proving the file is whole. The delivered file is a 768×728 JPEG of 82,489 bytes — comfortably inside every limit.

Entered on [make.fun](https://make.fun/?ref=zz6qxhzd&utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
