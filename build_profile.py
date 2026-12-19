#!/usr/bin/env python3
"""Builds the profile card SVGs next to this script and embeds the GitHub avatar.

usage: python build_profile.py [--user crispiyan] [--avatar local.png]
"""
import argparse
import base64
import math
import pathlib
import urllib.request
from xml.sax.saxutils import escape

CARD = "#111113"
ROW = "#1A1A1E"
TEAL = "#F2F2F2"      # primary accent (now near-white)
CYAN = "#2B2B31"      # shape fill
LAVENDER = "#1F1F24"
CHIP = "#26262C"
INK = "#F2F2F2"
MUTED = "#8E8E98"
LINE = "#2E2E35"
FONT = "Consolas, Menlo, 'SF Mono', 'Courier New', monospace"
W = 840

PROFILE = {
    "name": "crispiyan",
    "tagline": "I make websites and code Roblox hacks/scripts.",
    "chips": ["Websites", "Roblox scripts"],
    "about": [
        "I make websites",
        "I code Roblox hacks/scripts",
        ".txt expert (joke)",
    ],
    "stack": [
        ("MAIN", ["Python", "Java (lil bit)"]),
        ("ALSO", ["Websites", "Roblox scripting", ".txt (joke)"]),
    ],
    "contact_note": "find me here",
    "buttons": [
        ("btn_crisps.svg", "crisps.men", "web"),
        ("btn_bypass.svg", "crispybypass.xyz", "web"),
        ("btn_discord.svg", "spsircc", "chat"),
    ],
}


def fetch_avatar(user: str) -> tuple[bytes, str]:
    req = urllib.request.Request(
        f"https://github.com/{user}.png?size=256",
        headers={"User-Agent": "profile-builder"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = resp.read()
        mime = resp.headers.get_content_type()
    if not data or not mime.startswith("image/"):
        raise RuntimeError(f"avatar fetch for {user!r} returned {mime!r}, {len(data)} bytes")
    return data, mime


def chip_width(label: str) -> int:
    return int(len(label) * 7.4 + 30)


def chips(labels, x, y, fill=CHIP, ink=TEAL, size=13):
    out, cx = [], x
    for label in labels:
        w = chip_width(label)
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="28" rx="14" fill="{fill}"/>')
        out.append(
            f'<text x="{cx + w / 2}" y="{y + 19}" text-anchor="middle" font-size="{size}" '
            f'font-weight="600" fill="{ink}">{escape(label)}</text>'
        )
        cx += w + 10
    return "\n".join(out)


def svg(width, height, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="{FONT}">\n{body}\n</svg>\n'
    )


def banner(avatar: bytes, mime: str) -> str:
    cx, cy = 140, 120
    b64 = base64.b64encode(avatar).decode("ascii")
    p = PROFILE
    tag = p["tagline"]
    tw = int(len(tag) * 9.0)

    def drift(dx, dy, dur):
        return (f'<animateTransform attributeName="transform" type="translate" '
                f'values="0 0;{dx} {dy};0 0" dur="{dur}s" repeatCount="indefinite" '
                f'calcMode="spline" keySplines="0.4 0 0.6 1;0.4 0 0.6 1"/>')

    body = f"""
<defs>
  <clipPath id="av"><circle cx="{cx}" cy="{cy}" r="64"/></clipPath>
  <clipPath id="type"><rect x="260" y="150" width="0" height="30">
    <animate attributeName="width" values="0;{tw};{tw};0" keyTimes="0;0.45;0.9;1" dur="9s" repeatCount="indefinite"/>
  </rect></clipPath>
  <linearGradient id="fade" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.10"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
</defs>
<rect width="{W}" height="240" rx="22" fill="{CARD}" stroke="{LINE}"/>
<rect width="{W}" height="240" rx="22" fill="url(#fade)"/>
<g>{drift(-22, 14, 7)}<circle cx="700" cy="70" r="70" fill="none" stroke="{LINE}" stroke-width="2"/></g>
<g>{drift(18, -16, 9)}<rect x="640" y="140" width="70" height="70" rx="16" fill="{CYAN}" transform="rotate(18 675 175)"/></g>
<g>{drift(-14, -12, 6)}<circle cx="780" cy="190" r="22" fill="{LAVENDER}" stroke="{LINE}"/></g>
<g>{drift(10, 10, 8)}<path d="M560 40 l14 24 h-28z" fill="none" stroke="{MUTED}" stroke-width="2"/></g>
<g>
  <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="14s" repeatCount="indefinite"/>
  <circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="4 14" stroke-linecap="round"/>
</g>
<g>
  <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="22s" repeatCount="indefinite"/>
  <circle cx="{cx}" cy="{cy}" r="73" fill="none" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="26 10 3 10"/>
</g>
<circle cx="{cx}" cy="{cy}" r="67" fill="#000000"/>
<image href="data:{mime};base64,{b64}" x="{cx - 64}" y="{cy - 64}" width="128" height="128"
       preserveAspectRatio="xMidYMid slice" clip-path="url(#av)"/>
<text x="260" y="70" font-size="14" fill="{MUTED}">&gt; whoami</text>
<text x="258" y="130" font-size="50" font-weight="700" fill="{INK}">{escape(p["name"])}</text>
<g clip-path="url(#type)"><text x="260" y="168" font-size="15" fill="{INK}">{escape(tag)}</text></g>
<rect x="260" y="154" width="8" height="18" fill="{TEAL}">
  <animate attributeName="x" values="260;{260 + tw};{260 + tw};260" keyTimes="0;0.45;0.9;1" dur="9s" repeatCount="indefinite"/>
  <animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/>
</rect>
{chips(p["chips"], 260, 190)}
"""
    return svg(W, 240, body)


def divider(moon: bool = False) -> str:
    start = 44 if moon else 0
    d = f"M{start} 12 L" + " L".join(
        f"{x} {4 if (x // 20) % 2 else 20}" for x in range(start + 20, W + 1, 20)
    )
    crescent = (
        f'<path d="M18 3 A10 10 0 1 0 18 21 A9 9 0 0 1 18 3Z" fill="{TEAL}">'
        f'<animate attributeName="opacity" values="1;0.45;1" dur="3s" repeatCount="indefinite"/></path>'
        if moon else ""
    )
    return svg(W, 24, (
        f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="2"/>'
        f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="40 200" stroke-linecap="round">'
        f'<animate attributeName="stroke-dashoffset" from="240" to="0" dur="3s" repeatCount="indefinite"/></path>'
        + crescent
    ))


def about() -> str:
    rows, y = [], 68
    for line in PROFILE["about"]:
        rows.append(f'<rect x="24" y="{y}" width="{W - 48}" height="34" rx="8" fill="{ROW}"/>')
        rows.append(f'<text x="48" y="{y + 22}" font-size="14" fill="{INK}">&gt; {escape(line)}</text>')
        y += 42
    height = y + 16
    body = (
        f'<rect width="{W}" height="{height}" rx="20" fill="{CARD}" stroke="{LINE}"/>'
        f'<rect x="30" y="26" width="14" height="14" rx="3" fill="{TEAL}"><animate attributeName="opacity" values="1;0.25;1" dur="2.4s" repeatCount="indefinite"/></rect>'
        f'<text x="56" y="39" font-size="17" font-weight="700" fill="{INK}">// about</text>'
        + "\n".join(rows)
    )
    return svg(W, height, body)


def stack() -> str:
    parts, y = [], 76
    for label, items in PROFILE["stack"]:
        parts.append(f'<text x="28" y="{y}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{MUTED}">{label}</text>')
        parts.append(chips(items, 24, y + 10, fill="#202026", ink=INK))
        y += 70
    height = y
    body = (
        f'<rect width="{W}" height="{height}" rx="20" fill="{CARD}" stroke="{LINE}"/>'
        f'<rect x="30" y="26" width="14" height="14" rx="3" fill="{TEAL}"><animate attributeName="opacity" values="1;0.25;1" dur="2.4s" begin="0.8s" repeatCount="indefinite"/></rect>'
        f'<text x="56" y="39" font-size="17" font-weight="700" fill="{INK}">// stack</text>'
        + "\n".join(parts)
    )
    return svg(W, height, body)


def contact() -> str:
    y = 68
    row = (
        f'<rect x="24" y="{y}" width="{W - 48}" height="34" rx="8" fill="{ROW}"/>'
        f'<text x="48" y="{y + 22}" font-size="14" fill="{INK}">&gt; {escape(PROFILE["contact_note"])}</text>'
    )
    height = y + 34 + 16
    body = (
        f'<rect width="{W}" height="{height}" rx="20" fill="{CARD}" stroke="{LINE}"/>'
        f'<rect x="30" y="26" width="14" height="14" rx="3" fill="{TEAL}"><animate attributeName="opacity" values="1;0.25;1" dur="2.4s" begin="1.6s" repeatCount="indefinite"/></rect>'
        f'<text x="56" y="39" font-size="17" font-weight="700" fill="{INK}">// contact</text>'
        + row
    )
    return svg(W, height, body)


def button(label: str, kind: str) -> str:
    h = 44
    w = int(len(label) * 8.4 + 88)
    per = 2 * (w + h)
    if kind == "chat":
        icon = (f'<path d="M17 14 h18 a3 3 0 0 1 3 3 v8 a3 3 0 0 1 -3 3 h-9 l-5 4 v-4 h-4 a3 3 0 0 1 -3 -3 v-8 a3 3 0 0 1 3 -3z" '
                f'fill="none" stroke="{TEAL}" stroke-width="2" stroke-linejoin="round"/>')
    else:
        icon = (f'<g fill="none" stroke="{TEAL}" stroke-width="2"><circle cx="26" cy="22" r="10"/>'
                f'<ellipse cx="26" cy="22" rx="4.5" ry="10"/><path d="M16 22 H36"/></g>')
    arrow = (f'<path d="M{w - 32} 28 L{w - 19} 15 M{w - 28} 15 H{w - 19} V24" fill="none" '
             f'stroke="{MUTED}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    body = (
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="21" fill="{ROW}" stroke="{LINE}" stroke-width="2"/>'
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="21" fill="none" stroke="{TEAL}" stroke-width="2" '
        f'stroke-linecap="round" stroke-dasharray="40 {per}">'
        f'<animate attributeName="stroke-dashoffset" from="0" to="-{per + 40}" dur="4s" repeatCount="indefinite"/></rect>'
        f'{icon}'
        f'<text x="52" y="27" font-size="14" font-weight="600" fill="{INK}">{escape(label)}</text>'
        f'{arrow}'
    )
    return svg(w, h, body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default="crispiyan")
    ap.add_argument("--avatar", help="local image instead of fetching from GitHub")
    args = ap.parse_args()

    if args.avatar:
        path = pathlib.Path(args.avatar)
        data = path.read_bytes()
        mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    else:
        data, mime = fetch_avatar(args.user)

    out = pathlib.Path(__file__).resolve().parent
    (out / "banner.svg").write_text(banner(data, mime), encoding="utf-8")
    (out / "divider.svg").write_text(divider(), encoding="utf-8")
    (out / "divider_moon.svg").write_text(divider(moon=True), encoding="utf-8")
    (out / "about.svg").write_text(about(), encoding="utf-8")
    (out / "stack.svg").write_text(stack(), encoding="utf-8")
    (out / "contact.svg").write_text(contact(), encoding="utf-8")
    for fname, label, kind in PROFILE["buttons"]:
        (out / fname).write_text(button(label, kind), encoding="utf-8")
    print(f"wrote {6 + len(PROFILE['buttons'])} svgs to {out}")


if __name__ == "__main__":
    main()
