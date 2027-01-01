"""Builds the Makine Live panel: a game screen whose English subtitle is framed, read by a passing scan line and shown
in Turkish above it, next to what the website's Live page says about it. The scene and its lines are our own.

Run: python profile/src/make_live.py  -> writes profile/assets/live.svg
"""
import random

from common import BORDER_LIGHT, GOLD, MUTED, SRC, TEAL, TEXT, brand_gradient, card, text_width, wrap, write

W, H = 1000, 404
SX, SY, SW, SH = 458, 60, 502, 284  # the game screen
EASE = "cubic-bezier(.16,1,.3,1)"
CYCLE = 11.0  # seconds for the two lines
LEAD = ("Türkçe yaması olmayan oyunlarda bile ekrandaki İngilizce altyazıyı okur, Türkçesini oyunun üstünde gösterir.")
FACTS = ["Windows 10 ve 11", "PS5 ve Xbox için konsol modu", "Makine Launcher'ın içinde, ücretsiz"]
LINES = [("The storm is close. We should leave now.", "Fırtına yaklaştı. Hemen yola çıkmalıyız."),
         ("I left the key under the old bridge.", "Anahtarı eski köprünün altına bıraktım.")]


def ridge(rng, base, height, step):
    """One mountain ridge across the screen as a closed path."""
    x, pts = SX - 20, []
    while x < SX + SW + 40:
        pts.append(f"{x:.0f} {base - rng.uniform(.15, 1) * height:.0f}")
        x += rng.uniform(.6, 1.3) * step
    return f"M{SX - 20} {SY + SH}L" + "L".join(pts) + f"L{SX + SW + 40} {SY + SH}z"


def scene():
    """Dusk over a mountain pass: two ridges, a keep with lit windows, drifting mist and rain."""
    rng = random.Random(12)
    rain = "".join(f'<path class="rain" d="M{rng.uniform(SX, SX + SW + 60):.0f} {SY - 30}l-7 24" '
                   f'style="animation-duration:{rng.uniform(.8, 1.5):.2f}s;animation-delay:-{rng.uniform(0, 1.5):.2f}s"/>' for _ in range(34))
    kx, ky = SX + 348, SY + 150
    keep = (f'<path d="M{kx} {ky + 90}v-62h-5v-12h6v5h6v-5h6v5h6v-5h6v12h-4v18h22v-52h-5v-13h7v6h7v-6h7v6h7v-6h7v13h-5v52h20v-10l11 -18 11 18v54z" fill="#0c0f16"/>'
            + "".join(f'<rect class="window" x="{kx + dx}" y="{ky + dy}" width="4" height="7" fill="{GOLD}" style="animation-delay:-{i * 1.7}s"/>'
                      for i, (dx, dy) in enumerate([(10, 40), (52, 2), (60, 24), (91, 44)])))
    return f"""<rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" fill="url(#dusk)"/>
    <circle cx="{SX + 130}" cy="{SY + 72}" r="80" fill="url(#moon-glow)"/><circle cx="{SX + 130}" cy="{SY + 72}" r="17" fill="#f3e6cf"/>
    <path d="{ridge(rng, SY + 190, 90, 62)}" fill="#2b3350"/>
    <ellipse class="mist" cx="{SX + 200}" cy="{SY + 180}" rx="300" ry="30" fill="url(#mist)"/>
    <path d="{ridge(rng, SY + 236, 62, 80)}" fill="#171c2c"/>
    {keep}
    <rect x="{SX}" y="{SY + 200}" width="{SW}" height="{SH - 200}" fill="url(#ground)"/>
    {rain}"""


def line(i, en, tr):
    """One subtitle: it appears, its frame closes round it, the scan line crosses it, the Turkish box lands above."""
    cx, ey = SX + SW / 2, SY + SH - 34
    ew, tw = text_width(en, 15, 500) + 28, text_width(tr, 18, 700) + 40
    x0, y0, half = cx - ew / 2, ey - 21, 100 / len(LINES)
    a = i * half
    k = lambda p: f"{a + p * half / 100:.2f}%"
    frames = f"""@keyframes en{i} {{ 0%, {k(0)} {{ opacity: 0; }} {k(5)}, {k(93)} {{ opacity: 1; }} {k(99)}, 100% {{ opacity: 0; }} }}
  @keyframes fr{i} {{ 0%, {k(9)} {{ opacity: 0; }} {k(15)}, {k(90)} {{ opacity: 1; }} {k(96)}, 100% {{ opacity: 0; }} }}
  @keyframes sc{i} {{ 0%, {k(14)} {{ transform: translateX(0px); opacity: 0; }} {k(16)} {{ opacity: 1; }}
    {k(33)} {{ transform: translateX({ew:.0f}px); opacity: 1; }} {k(35)}, 100% {{ transform: translateX({ew:.0f}px); opacity: 0; }} }}
  @keyframes tr{i} {{ 0%, {k(33)} {{ opacity: 0; transform: translateY(10px); }} {k(39)}, {k(92)} {{ opacity: 1; transform: translateY(0px); }}
    {k(98)}, 100% {{ opacity: 0; transform: translateY(0px); }} }}"""
    c = 9  # corner brackets of the reading frame
    x1, y1 = x0 + ew, y0 + 31
    corners = (f"M{x0:.0f} {y0 + c}v-{c}h{c}M{x1 - c:.0f} {y0}h{c}v{c}M{x1:.0f} {y1 - c}v{c}h-{c}M{x0 + c:.0f} {y1}h-{c}v-{c}")
    rest = "" if i == 0 else ";opacity:0"  # with animations off, the first line stays and the others stay hidden
    body = f"""<g class="cyc" style="animation-name:en{i}{rest}"><text x="{cx}" y="{ey}" text-anchor="middle" class="en">{en}</text></g>
    <g class="cyc" style="animation-name:fr{i}{rest}"><path d="{corners}" class="frame"/></g>
    <rect class="cyc" x="{x0 - 1:.0f}" y="{y0 - 3}" width="2" height="37" fill="{TEAL}" style="animation-name:sc{i};opacity:0"/>
    <g class="cyc" style="animation-name:tr{i}{rest}"><rect x="{cx - tw / 2:.0f}" y="{ey - 72}" width="{tw:.0f}" height="40" rx="8" class="box"/>
      <text x="{cx}" y="{ey - 46}" text-anchor="middle" class="tr">{tr}</text></g>"""
    return body, frames


def svg():
    lines, frames = zip(*(line(i, *pair) for i, pair in enumerate(LINES)))
    lead = wrap(LEAD, 372, 16)
    facts_y = 240 + len(lead) * 25
    defs = brand_gradient("brand", 40, 620) + f"""<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2140"/>
    <stop offset=".5" stop-color="#5b4a6e"/><stop offset=".78" stop-color="#b3706a"/></linearGradient>
  <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0d13" stop-opacity="0"/><stop offset=".6" stop-color="#0b0d13" stop-opacity=".92"/></linearGradient>
  <radialGradient id="moon-glow"><stop offset="0" stop-color="#f3e6cf" stop-opacity=".5"/><stop offset="1" stop-color="#f3e6cf" stop-opacity="0"/></radialGradient>
  <radialGradient id="mist"><stop offset="0" stop-color="#d9c7d6" stop-opacity=".34"/><stop offset="1" stop-color="#d9c7d6" stop-opacity="0"/></radialGradient>
  <clipPath id="screen"><rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="12"/></clipPath>"""
    css = f"""  .fade {{ animation: fade 1s {EASE} both; }}
  .cyc {{ animation-duration: {CYCLE}s; animation-iteration-count: infinite; animation-timing-function: ease-out; }}
  .mist {{ animation: drift 14s ease-in-out infinite alternate; }}
  .rain {{ stroke: #cfd8ee; stroke-opacity: .28; stroke-width: 1; animation: rain linear infinite; }}
  .window {{ animation: flicker 3.4s ease-in-out infinite alternate; }}
  .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2.4s ease-out infinite; }}
  .name {{ font-size: 17px; font-weight: 700; }}
  .chip {{ fill: rgba(119,219,200,.12); stroke: rgba(119,219,200,.45); }}
  .chip-t {{ font-size: 12px; font-weight: 600; fill: {TEAL}; }}
  .h1 {{ font-size: 40px; font-weight: 800; letter-spacing: -.032em; }}
  .lead {{ font-size: 16px; fill: {MUTED}; }}
  .fact {{ font-size: 14px; font-weight: 500; fill: {TEXT}; }}
  .en {{ font-size: 15px; font-weight: 500; fill: #fff; }}
  .tr {{ font-size: 18px; font-weight: 700; fill: #fff; }}
  .box {{ fill: rgba(13,13,17,.88); stroke: rgba(252,205,102,.55); }}
  .frame {{ fill: none; stroke: {TEAL}; stroke-width: 1.8; }}
  .key {{ font-size: 12px; font-weight: 700; fill: {TEXT}; }}
  @keyframes fade {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: translateY(0); }} }}
  @keyframes drift {{ from {{ transform: translateX(-60px); }} to {{ transform: translateX(90px); }} }}
  @keyframes rain {{ to {{ transform: translate(-92px, {SH + 50}px); }} }}
  @keyframes flicker {{ from {{ opacity: .55; }} to {{ opacity: 1; }} }}
  @keyframes ping {{ from {{ transform: scale(.5); opacity: .9; }} to {{ transform: scale(1.9); opacity: 0; }} }}
  {chr(10).join(frames)}"""
    name_w = text_width("Makine Live", 17, 700)
    body = f"""  <g class="fade" style="animation-delay:.05s">
    <text x="40" y="76" class="name">Makine Live</text>
    <rect x="{52 + name_w:.0f}" y="59" width="46" height="23" rx="4" class="chip"/><text x="{75 + name_w:.0f}" y="75" text-anchor="middle" class="chip-t">Beta</text>
  </g>
  <g class="fade" style="animation-delay:.15s">
    <text x="38" y="136" class="h1">Oyundaki altyazı,</text>
    <text x="38" y="182" class="h1" style="fill:url(#brand)">anında Türkçe.</text>
  </g>
  <g class="fade" style="animation-delay:.3s">
    {"".join(f'<text x="40" y="{226 + k * 25}" class="lead">{t}</text>' for k, t in enumerate(lead))}
    {"".join(f'<circle cx="44" cy="{facts_y + k * 25 - 5}" r="3" fill="{GOLD}"/><text x="58" y="{facts_y + k * 25}" class="fact">{t}</text>' for k, t in enumerate(FACTS))}
  </g>
  <g clip-path="url(#screen)">
    {scene()}
    {"".join(lines)}
    <g><rect x="{SX + 14}" y="{SY + 14}" width="64" height="26" rx="6" fill="rgba(13,13,17,.72)"/>
      <circle class="ping" cx="{SX + 29}" cy="{SY + 27}" r="6" fill="none" stroke="{TEAL}"/><circle cx="{SX + 29}" cy="{SY + 27}" r="3.5" fill="{TEAL}"/>
      <text x="{SX + 42}" y="{SY + 31.5}" class="key">Live</text></g>
  </g>
  <rect x="{SX + .5}" y="{SY + .5}" width="{SW - 1}" height="{SH - 1}" rx="11.5" fill="none" stroke="{BORDER_LIGHT}"/>"""
    label = f"Makine Live, beta. Oyundaki altyazı, anında Türkçe. {LEAD} {'. '.join(FACTS)}."
    return card(W, H, body, label=label, defs=defs, css=css, weights=[400, 500, 600, 700, 800])


if __name__ == "__main__":
    write(SRC.parent / "assets", "live.svg", svg())
