# Openwork patterns

Historical patterns you can print, cut or carve, each drawn to hold together as one piece.

**[Browse them](https://trickl.github.io/openwork-patterns/)**, choose one, and give its name to your agent, which can
rebuild it at any size from the pattern's recipe. Every pattern also has a sample STL and SVG.

<table>
<tr><td align="center"><a href="https://trickl.github.io/openwork-patterns/#roman-crossed-railing"><img src="patterns/roman-crossed-railing/sample.svg" width="130" alt="Crossed railing"></a><br><sub>Crossed railing</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#roman-scale-screen"><img src="patterns/roman-scale-screen/sample.svg" width="130" alt="Scale screen"></a><br><sub>Scale screen</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#roman-interlaced-circles"><img src="patterns/roman-interlaced-circles/sample.svg" width="130" alt="Interlaced circles"></a><br><sub>Interlaced circles</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#gothic-quatrefoil"><img src="patterns/gothic-quatrefoil/sample.svg" width="130" alt="Quatrefoil in circles"></a><br><sub>Quatrefoil in circles</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#gothic-reticulated"><img src="patterns/gothic-reticulated/sample.svg" width="130" alt="Reticulated tracery"></a><br><sub>Reticulated tracery</sub></td></tr>
<tr><td align="center"><a href="https://trickl.github.io/openwork-patterns/#gothic-intersecting-arches"><img src="patterns/gothic-intersecting-arches/sample.svg" width="130" alt="Intersecting arches"></a><br><sub>Intersecting arches</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#greek-meander"><img src="patterns/greek-meander/sample.svg" width="130" alt="Greek key"></a><br><sub>Greek key</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#greek-running-scroll"><img src="patterns/greek-running-scroll/sample.svg" width="130" alt="Running scroll"></a><br><sub>Running scroll</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#greek-key-and-box"><img src="patterns/greek-key-and-box/sample.svg" width="130" alt="Key and box"></a><br><sub>Key and box</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#celtic-plait"><img src="patterns/celtic-plait/sample.svg" width="130" alt="Three-cord plait"></a><br><sub>Three-cord plait</sub></td></tr>
<tr><td align="center"><a href="https://trickl.github.io/openwork-patterns/#celtic-triquetra"><img src="patterns/celtic-triquetra/sample.svg" width="130" alt="Triquetra roundels"></a><br><sub>Triquetra roundels</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#celtic-linked-loops"><img src="patterns/celtic-linked-loops/sample.svg" width="130" alt="Linked loops"></a><br><sub>Linked loops</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#islamic-star-and-cross"><img src="patterns/islamic-star-and-cross/sample.svg" width="130" alt="Star and cross"></a><br><sub>Star and cross</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#islamic-octagon-star"><img src="patterns/islamic-octagon-star/sample.svg" width="130" alt="Octagon star"></a><br><sub>Octagon star</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#islamic-twelve-point-star"><img src="patterns/islamic-twelve-point-star/sample.svg" width="130" alt="Twelve-point star"></a><br><sub>Twelve-point star</sub></td></tr>
<tr><td align="center"><a href="https://trickl.github.io/openwork-patterns/#japanese-asanoha"><img src="patterns/japanese-asanoha/sample.svg" width="130" alt="Asanoha (hemp leaf)"></a><br><sub>Asanoha (hemp leaf)</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#japanese-kagome"><img src="patterns/japanese-kagome/sample.svg" width="130" alt="Kagome (basket weave)"></a><br><sub>Kagome (basket weave)</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#japanese-kikko"><img src="patterns/japanese-kikko/sample.svg" width="130" alt="Nested kikko (tortoiseshell)"></a><br><sub>Nested kikko (tortoiseshell)</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#modern-spade-and-fan"><img src="patterns/modern-spade-and-fan/sample.svg" width="130" alt="Spade and fan"></a><br><sub>Spade and fan</sub></td></tr>
</table>

## What each pattern has

| File | What it is |
|---|---|
| `recipe.json` | One repeat as centre-lines, with its default size, history, sources and measurements |
| `sample.svg`, `sample.stl` | A framed panel, 100 x 100 mm, 3 mm thick in the STL |

An STL is fixed at one size: scale it and the bars get thicker or thinner too. The recipe is what lets you change
the size of the pattern and the width of its bars separately.

## Make one

    pip install -r requirements.txt
    python openwork.py list
    python openwork.py render gothic-quatrefoil --width 150 --height 60 --bar 2.4 -o panel.stl

Agents: see [AGENTS.md](AGENTS.md).

## Add a pattern

Add an entry to `designs.py`, then run `python build.py` and `pytest`. A pattern belongs here if it:

- comes from a real tradition, with a source someone can check. Things that were made as openwork (stone screens,
  railings, joined wood) work best;
- is redrawn from the motif or from an out-of-copyright source, not copied from someone's modern drawing or file;
- comes out as one piece. If you add rails or ties to manage that, say so in `adapted`.

## Good to know

These are fresh drawings of traditional motifs, not surveys of particular objects, and the sources are background
reading. All are checked by software for being one connected, watertight piece at several sizes. They have not all
been printed, and none has been strength-tested.

For many more kumiko patterns, see the excellent [Kumiko Pattern Generator](https://makerworld.com/models/1162373) on
MakerWorld. Nothing here is taken from it.

## Licence

The patterns (`patterns/` and `catalog.json`) are [CC0](patterns/LICENSE): use them for anything, no credit needed. The code is
[MIT](LICENSE).
