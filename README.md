# Openwork patterns

Historical patterns you can print, cut or carve, each drawn to hold together as one piece.

**[Browse them](https://trickl.github.io/openwork-patterns/)**, choose one, and give its name to your agent, which can
rebuild it at any size from the pattern's recipe. Every pattern also has a sample STL and SVG.

> This is a new resource, and many of these patterns haven't been printed and tested yet. Please be inspired, and try a small piece first.

<table>
<tr><td align="center"><a href="https://trickl.github.io/openwork-patterns/#roman-wheels"><img src="patterns/roman-wheels/sample.svg" width="120" alt="Wheel screen"></a><br><sub>Wheel screen</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#roman-guilloche"><img src="patterns/roman-guilloche/sample.svg" width="120" alt="Guilloche"></a><br><sub>Guilloche</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#gothic-rose"><img src="patterns/gothic-rose/sample.svg" width="120" alt="Little rose windows"></a><br><sub>Little rose windows</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#gothic-whirling-daggers"><img src="patterns/gothic-whirling-daggers/sample.svg" width="120" alt="Whirling mouchettes"></a><br><sub>Whirling mouchettes</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#greek-palmette"><img src="patterns/greek-palmette/sample.svg" width="120" alt="Palmette"></a><br><sub>Palmette</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#greek-spiral-net"><img src="patterns/greek-spiral-net/sample.svg" width="120" alt="Spiral net"></a><br><sub>Spiral net</sub></td></tr>
<tr><td align="center"><a href="https://trickl.github.io/openwork-patterns/#celtic-ribbon-knot"><img src="patterns/celtic-ribbon-knot/sample.svg" width="120" alt="Ribbon knot"></a><br><sub>Ribbon knot</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#celtic-triskele"><img src="patterns/celtic-triskele/sample.svg" width="120" alt="Triskele roundels"></a><br><sub>Triskele roundels</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#islamic-ten-point-star"><img src="patterns/islamic-ten-point-star/sample.svg" width="120" alt="Ten-point star"></a><br><sub>Ten-point star</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#islamic-nasrid-bird"><img src="patterns/islamic-nasrid-bird/sample.svg" width="120" alt="Nasrid bird"></a><br><sub>Nasrid bird</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#japanese-asanoha"><img src="patterns/japanese-asanoha/sample.svg" width="120" alt="Asanoha (hemp leaf)"></a><br><sub>Asanoha (hemp leaf)</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#japanese-seigaiha"><img src="patterns/japanese-seigaiha/sample.svg" width="120" alt="Seigaiha (sea waves)"></a><br><sub>Seigaiha (sea waves)</sub></td></tr>
<tr><td align="center"><a href="https://trickl.github.io/openwork-patterns/#chinese-ice-ray"><img src="patterns/chinese-ice-ray/sample.svg" width="120" alt="Cracked ice"></a><br><sub>Cracked ice</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#chinese-plum-and-ice"><img src="patterns/chinese-plum-and-ice/sample.svg" width="120" alt="Plum blossom on ice"></a><br><sub>Plum blossom on ice</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#ironwork-s-scrolls"><img src="patterns/ironwork-s-scrolls/sample.svg" width="120" alt="S-scroll grille"></a><br><sub>S-scroll grille</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#ironwork-bowed-rods"><img src="patterns/ironwork-bowed-rods/sample.svg" width="120" alt="Bowed rods"></a><br><sub>Bowed rods</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#modern-sunburst"><img src="patterns/modern-sunburst/sample.svg" width="120" alt="Sunburst"></a><br><sub>Sunburst</sub></td><td align="center"><a href="https://trickl.github.io/openwork-patterns/#modern-spade-and-fan"><img src="patterns/modern-spade-and-fan/sample.svg" width="120" alt="Spade and fan"></a><br><sub>Spade and fan</sub></td></tr>
</table>

A few from each tradition: Roman, Gothic, Greek, Celtic, Islamic, Japanese, Chinese, ironwork and modern.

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

Add an entry to its tradition's file in `designs/`, then run `python build.py` and `pytest -n 8`. A pattern belongs here if it:

- comes from a real tradition, with a source someone can check. Things that were made as openwork (stone screens,
  railings, joined wood) work best;
- is redrawn from the motif or from an out-of-copyright source, not copied from someone's modern drawing or file;
- comes out as one piece. If you add rails or ties to manage that, say so in `adapted`.

## Good to know

These are fresh drawings of traditional motifs, not surveys of particular objects, and the sources are background
reading. All are checked by software for being one connected, watertight piece at several sizes. Many have not
been printed yet, and none has been strength-tested.

Old pattern books, free to read, are a good place to look for more:
[Bourgoin on Arab interlacing](https://archive.org/details/gri_33125012261786),
[Wickersham's iron railings](https://archive.org/details/john-b.-wickersham-18570001),
[Kent on wrought iron](https://archive.org/details/architecturalwro00kentuoft) and
[Allen on Celtic art](https://www.gutenberg.org/ebooks/76733).

For many more kumiko patterns, see the excellent [Kumiko Pattern Generator](https://makerworld.com/models/1162373) on
MakerWorld. Nothing here is taken from it.

## Licence

The patterns (`patterns/` and `catalog.json`) are [CC0](patterns/LICENSE): use them for anything, no credit needed. The code is
[MIT](LICENSE).
