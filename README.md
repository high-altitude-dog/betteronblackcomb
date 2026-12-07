# #betteronblackcomb

A parody tee and tank for people who know which side of the valley is better.

**Proposed fundraiser** for the [Whistler Mountain Ski Patrol Society](https://www.whistlerpatrolsociety.ca/), which educates the public about ski patrol and raises support for mountain safety in Whistler, BC.

![Tee mockup](mockups/tee.png)

![Tank mockup](mockups/tank.png)

## The design

**Front:** a retro "Blackcomb at Whistler" pin with "Whistler" scribbled out in red marker. Enough of the word shows through that everyone gets the joke. Below it: *EST. 1980 · THE BETTER MOUNTAIN*.

**Back:**

> BLACKCOMB MOUNTAIN…
> BETTER:
> POWDER · TERRAIN PARK · TREES · SNACKS · ATHLETES · FLOW
> …SINCE 1980
> #BETTERONBLACKCOMB

Garments: a black tee, and a black athletic-fit tank with a tapered body and a curved hem. The #BETTERONBLACKCOMB hashtag sits on an ice-blue bar on the back so it reads from across the lift line.

## Print files

| File | Size | Use |
| --- | --- | --- |
| [`print/front-12x8in-300dpi.png`](print/front-12x8in-300dpi.png) | 3600 × 2400 px, 12 × 8 in | Front chest print |
| [`print/back-12x16in-300dpi.png`](print/back-12x16in-300dpi.png) | 3600 × 4800 px, 12 × 16 in | Full back print |

Both have transparent backgrounds and are made for printing on black fabric (DTG or screen print).

Inks for screen printing:

| Colour | Hex |
| --- | --- |
| Red (scribble, "…SINCE 1980") | `#E0102A` |
| Ice blue ("BETTER:", hashtag bar) | `#7FC4EF` |
| Bone (main text) | `#F4EFE4` |
| Badge | full-colour photo (CMYK / DTG) |

![Print sheet](mockups/print-sheet.png)

**About the badge:** it comes from a photo of an old enamel pin, upscaled 4×. It holds up at chest size, but a higher-resolution scan of the pin would print sharper.

## Rebuilding

All the art is generated from [`source/gen.py`](source/gen.py), so text, sizes and colours are easy to change.

```bash
pip install playwright && playwright install chromium
mkdir -p source/fonts
# Put BebasNeue-Regular.ttf and Oswald[wght].ttf (Google Fonts, OFL) in source/fonts/
python3 source/gen.py build
python3 source/render.py build   # writes PNGs to build/render/
```

- `source/badge-original.jpg`: the original pin photo
- `source/badge-clean.png`: the pin cut out of its background and upscaled
- `source/scribble.txt`: the marker scribble paths (SVG)
- `design/canvas/`: the Claude design-canvas source files

## About the logo

The Blackcomb logo is one of the 'vintage' designs. We'd gladly acknowledge the logo's creator if we ever find out who it is (!!!)

## Disclaimer

This is fan parody. It is not affiliated with or endorsed by Whistler Blackcomb or Vail Resorts. The Blackcomb and Whistler names and marks belong to their owners. Check the trademark rules before selling these.
