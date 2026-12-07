"""Generates the #betteronblackcomb canvas artboards, standalone print/mockup pages."""
import sys, pathlib

BADGE_BLOB = "/_blob/93deae81b7720ba608799e48ae699dfe"
D1, D2, D3 = (pathlib.Path(__file__).parent / "scribble.txt").read_text().split("\n")[:3]

RED = "#e0102a"
ICE = "#7fc4ef"
BONE = "#f4efe4"
INK = "#141413"


def scribble():
    return (
        '<svg aria-hidden="true" viewBox="0 0 232 20" preserveAspectRatio="none" '
        'style="position:absolute; left:48.8%; top:67.1%; width:34.8%; height:8.7%; overflow:visible">'
        f'<g style="fill:none; stroke:{RED}; stroke-linecap:round; stroke-linejoin:round">'
        f'<path d="{D1}" style="stroke-width:3.8px; opacity:.95"></path>'
        f'<path d="{D2}" style="stroke-width:2.1px; opacity:.85"></path>'
        f'<path d="{D3}" style="stroke-width:3.2px; opacity:.93"></path>'
        "</g></svg>"
    )


def front_block(k, badge_src):
    bw = 280 * k
    return f"""<div style="display:flex; flex-direction:column; align-items:center; gap:{14*k:.1f}px">
  <div style="position:relative; width:{bw:.1f}px; line-height:0">
    <img src="{badge_src}" alt="Blackcomb at Whistler badge with Whistler scribbled out in red marker" style="width:{bw:.1f}px; height:auto; display:block">
    {scribble()}
  </div>
  <div style="font-family:'Bebas Neue', sans-serif; font-size:{19*k:.1f}px; letter-spacing:{2.4*k:.2f}px; line-height:1; color:{BONE}; white-space:nowrap">EST. 1980 <span style="color:{ICE}">&middot;</span> THE BETTER MOUNTAIN</div>
</div>"""


def back_block(k):
    def px(v):
        return f"{v*k:.1f}px"
    items = ["POWDER", "TERRAIN PARK", "TREES", "SNACKS", "ATHLETES", "FLOW"]
    rows = "\n".join(
        f'    <div style="font-family:\'Bebas Neue\', sans-serif; font-size:{px(34)}; line-height:1; letter-spacing:{px(1)}">{t}</div>'
        for t in items
    )
    rule = f'<div style="flex:1 1 0; height:{max(1, 1.5*k):.1f}px; background:{ICE}; opacity:.7"></div>'
    return f"""<div style="display:flex; flex-direction:column; align-items:center; text-align:center; color:{BONE}; width:{px(250)}">
  <div style="font-family:'Bebas Neue', sans-serif; font-size:{px(58)}; line-height:.9; letter-spacing:{px(1.5)}">BLACKCOMB</div>
  <div style="font-family:'Bebas Neue', sans-serif; font-size:{px(29)}; line-height:1; letter-spacing:{px(7)}; margin-top:{px(4)}; padding-left:{px(7)}">MOUNTAIN&hellip;</div>
  <div style="display:flex; align-items:center; gap:{px(10)}; width:100%; margin-top:{px(16)}">
    {rule}
    <div style="font-family:Oswald, sans-serif; font-weight:600; font-size:{px(14)}; letter-spacing:{px(5)}; padding-left:{px(5)}; color:{ICE}; line-height:1">BETTER:</div>
    {rule}
  </div>
  <div style="display:flex; flex-direction:column; align-items:center; gap:{px(3)}; margin-top:{px(14)}">
{rows}
  </div>
  <div style="font-family:'Bebas Neue', sans-serif; font-size:{px(30)}; letter-spacing:{px(2)}; line-height:1; color:{RED}; margin-top:{px(18)}">&hellip;SINCE 1980</div>
  <div style="font-family:'Bebas Neue', sans-serif; font-size:{px(27)}; letter-spacing:{px(1.5)}; line-height:1; color:#111; background:{ICE}; padding:{px(5)} {px(10)} {px(3)}; margin-top:{px(12)}; border-radius:{px(3)}">#BETTERONBLACKCOMB</div>
</div>"""


def shading_defs(gid):
    return (
        f'<defs><linearGradient id="{gid}s" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" style="stop-color:#000; stop-opacity:.55"></stop>'
        '<stop offset=".2" style="stop-color:#000; stop-opacity:0"></stop>'
        '<stop offset=".8" style="stop-color:#000; stop-opacity:0"></stop>'
        '<stop offset="1" style="stop-color:#000; stop-opacity:.55"></stop>'
        f'</linearGradient><radialGradient id="{gid}h" cx=".5" cy=".38" r=".55">'
        '<stop offset="0" style="stop-color:#fff; stop-opacity:.07"></stop>'
        '<stop offset="1" style="stop-color:#fff; stop-opacity:0"></stop>'
        "</radialGradient></defs>"
    )


def garment_svg(kind, view, gid):
    if kind == "tee":
        vb = "0 0 500 560"
        dip = 70 if view == "front" else 34
        body = (f"M188,16 Q250,{dip} 312,16 L352,26 L482,108 L440,206 L392,180 "
                f"L398,548 Q250,556 102,548 L108,180 L60,206 L18,108 L148,26 Z")
        collar = f"M188,16 Q250,{dip} 312,16"
        hems = ("M66,192 L106,170 M434,192 L394,170 M104,532 Q250,540 396,532")
        folds = "M150,300 Q160,420 140,520 M352,320 Q340,430 362,520 M108,180 Q140,230 128,270 M392,180 Q360,230 372,270"
    else:
        vb = "0 0 440 560"
        dip = 150 if view == "front" else 62
        body = (f"M160,12 Q220,{dip} 280,12 L314,12 C316,118 352,186 386,224 "
                f"C370,330 366,420 380,498 Q220,600 60,498 "
                f"C74,420 70,330 54,224 C88,186 124,118 126,12 Z")
        collar = f"M160,12 Q220,{dip} 280,12"
        hems = ("M66,486 Q220,582 374,486 M131,16 C129,116 96,180 64,214 M309,16 C311,116 344,180 376,214")
        folds = "M118,300 Q132,400 112,470 M322,300 Q308,400 328,470"
    return f"""<svg aria-hidden="true" viewBox="{vb}" style="position:absolute; inset:0; width:100%; height:100%; overflow:visible">
  {shading_defs(gid)}
  <path d="{body}" style="fill:#151515; stroke:#000; stroke-width:2px; stroke-linejoin:round"></path>
  <path d="{body}" style="fill:url(#{gid}s)"></path>
  <path d="{body}" style="fill:url(#{gid}h)"></path>
  <path d="{folds}" style="fill:none; stroke:#fff; stroke-opacity:.028; stroke-width:6px; stroke-linecap:round"></path>
  <path d="{hems}" style="fill:none; stroke:#fff; stroke-opacity:.12; stroke-width:1px; stroke-dasharray:3 3"></path>
  <path d="{collar}" style="fill:none; stroke:#242424; stroke-width:11px; stroke-linecap:round"></path>
  <path d="{collar}" style="fill:none; stroke:#fff; stroke-opacity:.12; stroke-width:1px; stroke-dasharray:3 3; transform:translateY(7px)"></path>
</svg>"""


def garment(kind, view, badge_src, gid):
    if kind == "tee":
        w, h = 500, 560
        if view == "front":
            art, top = front_block(1, badge_src), 118
        else:
            art, top = back_block(1), 66
    else:
        w, h = 440, 560
        if view == "front":
            art, top = front_block(0.92, badge_src), 178
        else:
            art, top = back_block(0.8), 132
    return f"""<div style="display:flex; flex-direction:column; align-items:center; gap:14px">
  <div style="font-family:Oswald, sans-serif; font-weight:500; font-size:13px; letter-spacing:5px; color:#5c574d">{view.upper()}</div>
  <div style="position:relative; width:{w}px; height:{h}px">
    {garment_svg(kind, view, gid)}
    <div style="position:absolute; left:0; right:0; top:{top}px; display:flex; justify-content:center">
{art}
    </div>
  </div>
</div>"""


def board(kind, badge_src):
    label = "TEE" if kind == "tee" else "ATHLETIC TANK"
    return f"""<div style="width:1280px; height:820px; box-sizing:border-box; padding:34px 56px 24px; background:#efe9dc; display:flex; flex-direction:column; gap:16px; font-family:Oswald, sans-serif; color:{INK}">
  <div style="display:flex; justify-content:space-between; align-items:flex-end; border-bottom:2px solid {INK}; padding-bottom:14px">
    <div style="display:flex; align-items:baseline; gap:18px">
      <h1 style="margin:0; font-family:'Bebas Neue', sans-serif; font-weight:400; font-size:46px; letter-spacing:1.5px; line-height:1">#BETTERONBLACKCOMB</h1>
      <div style="font-weight:600; font-size:15px; letter-spacing:4px">{label} &middot; BLACK</div>
    </div>
    <div style="font-size:13px; letter-spacing:1px; color:#5c574d">Inks: photo badge (CMYK) &middot; red #E0102A &middot; ice #7FC4EF &middot; bone #F4EFE4</div>
  </div>
  <div style="display:flex; gap:72px; justify-content:center; align-items:flex-start">
{garment(kind, "front", badge_src, kind + "f")}
{garment(kind, "back", badge_src, kind + "b")}
  </div>
  <div style="margin-top:auto; display:flex; justify-content:space-between; align-items:center; border-top:1px solid #c9c1b0; padding-top:12px; font-size:14px; letter-spacing:.5px">
    <div style="display:flex; flex-direction:column; gap:5px">
      <div><span style="font-weight:600; letter-spacing:2px; color:{RED}">PROPOSED FUNDRAISER</span> &nbsp;for the Whistler Mountain Ski Patrol Society</div>
      <div style="font-size:12.5px; color:#5c574d">The Blackcomb logo is one of the &#39;vintage&#39; designs. We&#39;d gladly acknowledge the logo&#39;s creator if we ever find out who it is (!!!)</div>
    </div>
    <a href="https://www.whistlerpatrolsociety.ca/" style="color:{INK}; font-weight:500">whistlerpatrolsociety.ca</a>
  </div>
</div>"""


def print_board(badge_src):
    k_front, k_back = 1.95, 1.7
    panel = "position:relative; background:#111; display:flex; justify-content:center; align-items:center; outline:1px dashed #8a8475; outline-offset:6px"
    cap = f"font-family:Oswald, sans-serif; font-weight:500; font-size:13px; letter-spacing:3px; color:#5c574d"
    return f"""<div style="width:1280px; height:1040px; box-sizing:border-box; padding:44px 56px; background:#efe9dc; display:flex; flex-direction:column; gap:30px; font-family:Oswald, sans-serif; color:{INK}">
  <div style="display:flex; justify-content:space-between; align-items:flex-end; border-bottom:2px solid {INK}; padding-bottom:14px">
    <div style="display:flex; align-items:baseline; gap:18px">
      <h1 style="margin:0; font-family:'Bebas Neue', sans-serif; font-weight:400; font-size:46px; letter-spacing:1.5px; line-height:1">PRINT ART</h1>
      <div style="font-weight:600; font-size:15px; letter-spacing:4px">TEE + TANK &middot; SCREEN OR DTG</div>
    </div>
    <div style="font-size:13px; letter-spacing:1px; color:#5c574d">Shown at 50 px per inch &middot; exported at 300 dpi, transparent</div>
  </div>
  <div style="display:flex; gap:64px; justify-content:center; align-items:flex-start">
    <div style="display:flex; flex-direction:column; gap:16px">
      <div style="{cap}">FRONT &middot; 12 &times; 8 IN</div>
      <div style="{panel}; width:600px; height:400px">
{front_block(k_front, badge_src)}
      </div>
    </div>
    <div style="display:flex; flex-direction:column; gap:16px">
      <div style="{cap}">BACK &middot; 12 &times; 16 IN</div>
      <div style="{panel}; width:600px; height:800px">
{back_block(k_back)}
      </div>
    </div>
  </div>
</div>"""


GFONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&amp;family=Oswald:wght@500;600;700&amp;display=swap">'


def dc_page(title, body, w, h):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{GFONTS}
<style>
body{{margin:0}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
"""


def standalone(title, body, font_dir, bg="transparent"):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
@font-face{{font-family:'Bebas Neue'; src:url('{font_dir}/BebasNeue-Regular.ttf')}}
@font-face{{font-family:'Oswald'; src:url('{font_dir}/Oswald[wght].ttf'); font-weight:200 700}}
html,body{{margin:0; background:{bg}}}
</style>
</head>
<body>
{body}
</body>
</html>
"""


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    proj = out / "project"
    proj.mkdir(parents=True, exist_ok=True)
    (proj / "Main.dc.html").write_text(dc_page("Tee", board("tee", BADGE_BLOB), 1280, 820))
    (proj / "Tank.dc.html").write_text(dc_page("Tank", board("tank", BADGE_BLOB), 1280, 820))
    (proj / "Print.dc.html").write_text(dc_page("Print art", print_board(BADGE_BLOB), 1280, 1040))

    # standalone pages for rendering (repo)
    rnd = out / "render"
    rnd.mkdir(exist_ok=True)
    fonts = (pathlib.Path(__file__).parent / "fonts").resolve().as_uri()
    badge = (pathlib.Path(__file__).parent / "badge-clean.png").resolve().as_uri()
    (rnd / "front-print.html").write_text(standalone("Front print", f'<div style="width:600px; height:400px; display:flex; justify-content:center; align-items:center">{front_block(1.95, badge)}</div>', fonts))
    (rnd / "back-print.html").write_text(standalone("Back print", f'<div style="width:600px; height:800px; display:flex; justify-content:center; align-items:center">{back_block(1.7)}</div>', fonts))
    (rnd / "tee-mockup.html").write_text(standalone("Tee mockup", board("tee", badge), fonts, "#efe9dc"))
    (rnd / "tank-mockup.html").write_text(standalone("Tank mockup", board("tank", badge), fonts, "#efe9dc"))
    (rnd / "print-sheet.html").write_text(standalone("Print sheet", print_board(badge), fonts, "#efe9dc"))
    print("ok")
