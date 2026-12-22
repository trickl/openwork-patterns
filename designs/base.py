"""Shared by the pattern files: where things come from, and how an entry is written."""

WIKI = "https://en.wikipedia.org/wiki/"
ALLEN = ("J. Romilly Allen, Celtic Art in Pagan and Christian Times (1904), on plaitwork and knotwork", "https://www.gutenberg.org/ebooks/76733")
BOURGOIN = ("Jules Bourgoin, Les éléments de l'art arabe: le trait des entrelacs (1879)", "https://archive.org/details/gri_33125012261786")
WAGARA = ("Nippon.com, Traditional Japanese patterns", "https://www.nippon.com/en/japan-data/h00478/traditional-japanese-patterns.html")
KUMIKO = ("Kumiko woodworking", WIKI + "Kumiko_(woodworking)")
MAKER = ("Kumiko Pattern Generator on MakerWorld: a very good parametric generator for more of these", "https://makerworld.com/models/1162373")
TRACERY = ("Looking at Buildings: Gothic windows and tracery", "https://www.lookingatbuildings.org.uk/styles/medieval/walls-and-windows/gothic-windows-and-tracery.html")
JALI = ("Pierced window screen (jali), Mughal, 16th century, The Met", "https://www.metmuseum.org/art/collection/search/453343")
CIRCLES = ("Overlapping circles grid", WIKI + "Overlapping_circles_grid")
SCREEN = ("Marble transenna (openwork screen) found in Rome, 700s-800s, Cleveland Museum of Art", "https://www.clevelandart.org/art/1920.287")

OPENWORK = "openwork"  # the motif is at home in pierced stone, joined wood or metal
SURFACE = "surface"  # known chiefly as painted, carved or inlaid ornament; adapted here
MODERN = "modern"
RAILS = "Rails are part of the repeat, so stacked rows stay tied together."
FLAT = "Cords cross on one level instead of passing over and under."


def wiki(title, page=None):
    return title, WIKI + (page or title.replace(" ", "_"))


def d(id, name, tradition, period, strokes, kind, about, drawn, sources, tile=40, bar=2.0, tags=(), holes=None, adapted="", rails=False):
    if rails and RAILS not in drawn:
        drawn = f"{drawn} {RAILS}"
    return dict(id=id, name=name, tradition=tradition, period=period, strokes=strokes, holes=holes, kind=kind, about=about,
                drawn=drawn, sources=sources, tile=tile, bar=bar, tags=list(tags), adapted=adapted, rails=RAILS in drawn)
