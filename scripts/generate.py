"""Regenerate the profile README and its SVG assets (light + dark).

Edit the content below, then run:  python3 scripts/generate.py
Stdlib only. Writes assets/*.svg and README.md.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BASE = "https://raw.githubusercontent.com/harryjaxx/harryjaxx/main/assets/"

# ---------------------------------------------------------------- content
NAME = "Harry Otuechere"
ROLE = "Acquisition & Conversion Lead at Trust Electric Heating"
EYEBROW = "MARKETING ENGINEER"
PIPELINE = ["Ad click", "CRM lead", "Sale"]

BACKGROUND = (
    "I came to engineering from the media side. I spent five years running paid media and growth: "
    "more than $400k of programmatic and paid social at **Anakle** in Lagos, a £500k annual budget at "
    "**Intense Group** in the UK, then growth roles for US brands, including Head of Marketing at "
    "**Harde Business School** (40,000+ new learners in five months) and Digital Marketing Lead at "
    "**Elegant Living** (39.5% D2C sales growth). After an MA in Digital Media Management at Sheffield "
    "Hallam, I joined **Trust Electric Heating**, where I now write the code behind the marketing."
)

REPO_URL = "https://github.com/harryjaxx/onrecord"
OPEN_SOURCE = (
    "onrecord",
    "Voice-of-customer insights from sales calls, reviews and interviews, with every quote "
    "checked word for word against its source.",
    "PYTHON · MCP SERVER · AGENT SKILL",
)
TRY_IT = ["$ pip install onrecord", "$ onrecord demo", "# Claude Code", "/plugin marketplace add harryjaxx/onrecord"]

BUILDS = [
    ("Closed-loop attribution",
     "CRM leads and sales flow back into Google Ads and Microsoft Ads as offline conversions, "
     "so bidding learns from revenue, not form fills.",
     "GOOGLE ADS API · MICROSOFT ADS · BIGQUERY"),
    ("Self-hosted analytics",
     "OpenPanel on Oracle Cloud with a ClickHouse back end, synced from the sales warehouse "
     "and Search Console.",
     "OPENPANEL · CLICKHOUSE · ORACLE CLOUD"),
    ("Conversion landing pages",
     "Astro + Keystatic on Cloudflare Pages. No page goes live until a test lead has landed "
     "in the CRM.",
     "ASTRO · KEYSTATIC · CLOUDFLARE"),
    ("AI call insights",
     "Sales calls transcribed locally with Whisper, then LLM extraction behind a gate that "
     "rejects any quote it cannot trace to the transcript.",
     "WHISPER · CLAUDE · PYTHON"),
    ("Automated reporting",
     "Ads, SEO and site-speed audits that run on a schedule and report what changed.",
     "GOOGLE ADS · SEARCH CONSOLE · LIGHTHOUSE"),
    ("AI product imagery",
     "Photoreal room scenes from FLUX, with the real product placed from its CAD model "
     "so the AI never redraws it.",
     "FLUX · THREE.JS · OPENCV"),
]

TOOLS = [
    ("Languages & data", ["Python", "JavaScript", "TypeScript", "SQL", "BigQuery", "ClickHouse"]),
    ("Ads & CRM", ["Google Ads API", "Microsoft Ads API", "Meta Ads", "SharpSpring", "Search Console"]),
    ("Analytics & tracking", ["GA4", "Tag Manager", "OpenPanel", "PostHog", "Clarity", "VWO"]),
    ("Web & infrastructure", ["Astro", "Keystatic", "Cloudflare", "GitHub Actions", "Oracle Cloud", "Docker"]),
    ("Testing & quality", ["Playwright", "Lighthouse", "Hypothesis", "mutmut"]),
    ("AI & creative", ["Claude Code", "OpenAI Codex", "Whisper", "FLUX", "Figma", "Paper", "AFFiNE"]),
]

# ---------------------------------------------------------------- design tokens
THEMES = {
    "dark": dict(bg="#08090A", card="#0E0F13", line="#FFFFFF", line_op=.10, text="#F7F8F8",
                 muted="#8A8F98", violet="#7C5CFF", cyan="#22D3EE", tag="#B4B9FF",
                 chip="#FFFFFF", chip_op=.05, chip_line_op=.13, chip_text="#D6D9DF",
                 grid_op=.06, glow_a=.60, glow_b=.38, card_glow=.16,
                 name_from="#FFFFFF", name_to="#B4B9FF", sale="#A5F3FC"),
    "light": dict(bg="#FBFBFC", card="#FFFFFF", line="#0B0B10", line_op=.10, text="#0F1015",
                  muted="#5B616E", violet="#6D4AFF", cyan="#0891B2", tag="#5B47E0",
                  chip="#0B0B10", chip_op=.035, chip_line_op=.11, chip_text="#2A2D35",
                  grid_op=.05, glow_a=.22, glow_b=.16, card_glow=.09,
                  name_from="#0B0B10", name_to="#5B47E0", sale="#0E7490"),
}
FONTS = ("<style>.s{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif}"
         ".m{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace}</style>")


def width(text, size, weight=400):
    """Rough rendered width of sans text (system UI fonts), in px."""
    w = 0.0
    for ch in text:
        if ch in "il.,:;'|!·": w += .27
        elif ch in "fjtrI -/": w += .35
        elif ch in "mwMW": w += .86
        elif ch.isupper() or ch in "&": w += .66
        elif ch.isdigit() or ch == "+": w += .58
        else: w += .54
    return w * size * (1.04 if weight >= 500 else 1)


def wrap(text, size, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and width(trial, size) > max_w:
            lines.append(cur); cur = word
        else:
            cur = trial
    return lines + [cur]


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}">{FONTS}{body}</svg>\n')


# ---------------------------------------------------------------- components
def header(t):
    W, H = 1200, 440
    x0, pw, gap = 64, 150, 140
    pills = [x0 + i * (pw + gap) for i in range(3)]
    b = f'''<defs>
<clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
<radialGradient id="a" cx="12%" cy="0%" r="75%"><stop offset="0" stop-color="{t['violet']}" stop-opacity="{t['glow_a']}"/><stop offset="1" stop-color="{t['violet']}" stop-opacity="0"/></radialGradient>
<radialGradient id="b" cx="96%" cy="110%" r="65%"><stop offset="0" stop-color="{t['cyan']}" stop-opacity="{t['glow_b']}"/><stop offset="1" stop-color="{t['cyan']}" stop-opacity="0"/></radialGradient>
<linearGradient id="t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['name_from']}"/><stop offset="1" stop-color="{t['name_to']}"/></linearGradient>
<linearGradient id="p" gradientUnits="userSpaceOnUse" x1="{x0}" y1="0" x2="{pills[2] + pw}" y2="0"><stop offset="0" stop-color="{t['violet']}"/><stop offset="1" stop-color="{t['cyan']}"/></linearGradient>
<pattern id="g" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" fill="none" stroke="{t['line']}" stroke-opacity="{t['grid_op']}"/></pattern>
</defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{t['bg']}"/><rect width="{W}" height="{H}" fill="url(#g)"/>
<rect width="{W}" height="{H}" fill="url(#a)"><animate attributeName="opacity" values="1;.55;1" dur="8s" repeatCount="indefinite"/></rect>
<rect width="{W}" height="{H}" fill="url(#b)"/>
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="19.5" fill="none" stroke="{t['line']}" stroke-opacity="{t['line_op']}"/>'''
    ew = 52 + width(EYEBROW, 15, 600) + len(EYEBROW) * 1.6
    b += f'''<rect x="64" y="62" width="{ew:.0f}" height="38" rx="19" fill="{t['chip']}" fill-opacity="{t['chip_op']}" stroke="{t['line']}" stroke-opacity="{t['chip_line_op']}"/>
<circle cx="86" cy="81" r="4.5" fill="{t['cyan']}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>
<text class="s" x="101" y="86.5" font-size="15" font-weight="600" letter-spacing="1.6" fill="{t['chip_text']}">{EYEBROW}</text>
<text class="s" x="60" y="204" font-size="88" font-weight="700" letter-spacing="-2" fill="url(#t)">{escape(NAME)}</text>
<text class="s" x="64" y="256" font-size="28" fill="{t['muted']}">{escape(ROLE)}</text>'''
    for i in range(2):
        x1, x2 = pills[i] + pw, pills[i + 1]
        col = t['tag'] if i == 0 else t['cyan']
        b += (f'<line x1="{x1}" y1="345" x2="{x2}" y2="345" stroke="url(#p)" stroke-width="2"/>'
              f'<circle r="5" cy="345" fill="{col}"><animate attributeName="cx" values="{x1};{x2}" dur="1.6s" begin="{i * .8}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;1;1;0" dur="1.6s" begin="{i * .8}s" repeatCount="indefinite"/></circle>')
    for i, (x, label) in enumerate(zip(pills, PIPELINE)):
        last = i == 2
        fill, fop = (t['cyan'], .12) if last else (t['chip'], t['chip_op'])
        stroke, sop = (t['cyan'], .6) if last else (t['line'], .16)
        b += (f'<rect x="{x}" y="323" width="{pw}" height="44" rx="22" fill="{fill}" fill-opacity="{fop}" stroke="{stroke}" stroke-opacity="{sop}"/>'
              f'<text class="s" x="{x + pw / 2}" y="351.5" font-size="18" font-weight="500" text-anchor="middle" fill="{t["sale"] if last else t["chip_text"]}">{label}</text>')
    return svg(W, H, b, f"{NAME}, {ROLE}. {EYEBROW.title()}.")


def eyebrow(text, t):
    w = round(50 + width(text, 13, 600) + len(text) * 1.6)
    b = (f'<rect x=".5" y=".5" width="{w - 1}" height="33" rx="16.5" fill="{t["chip"]}" fill-opacity="{t["chip_op"]}" stroke="{t["line"]}" stroke-opacity="{t["chip_line_op"]}"/>'
         f'<circle cx="19" cy="17" r="4" fill="{t["violet"]}"/>'
         f'<text class="s" x="32" y="21.5" font-size="13" font-weight="600" letter-spacing="1.6" fill="{t["chip_text"]}">{escape(text)}</text>')
    return svg(w, 34, b, text.title()), w


def card_frame(w, h, t, accent, uid):
    return (f'<defs><clipPath id="k{uid}"><rect width="{w}" height="{h}" rx="16"/></clipPath>'
            f'<radialGradient id="r{uid}" cx="0%" cy="0%" r="90%"><stop offset="0" stop-color="{accent}" stop-opacity="{t["card_glow"]}"/>'
            f'<stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient></defs>'
            f'<g clip-path="url(#k{uid})"><rect width="{w}" height="{h}" fill="{t["card"]}"/><rect width="{w}" height="{h}" fill="url(#r{uid})"/></g>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{t["line"]}" stroke-opacity="{t["line_op"]}"/>')


CARD_W = 404


def build_card(i, title, body, tags, t, label=None):
    h = 214
    accent = t['violet'] if i % 2 == 0 else t['cyan']
    b = card_frame(CARD_W, h, t, accent, i)
    b += (f'<circle cx="28" cy="33" r="4" fill="{accent}"/>'
          f'<text class="m" x="40" y="37.5" font-size="12" letter-spacing="1" fill="{t["muted"]}">{escape(label or f"{i + 1:02d}")}</text>'
          f'<text class="s" x="24" y="76" font-size="19" font-weight="650" fill="{t["text"]}">{escape(title)}</text>')
    for j, line in enumerate(wrap(body, 14, CARD_W - 48)):
        b += f'<text class="s" x="24" y="{106 + j * 21}" font-size="14" fill="{t["muted"]}">{escape(line)}</text>'
    b += f'<text class="m" x="24" y="{h - 24}" font-size="11.5" letter-spacing=".6" fill="{t["tag"]}">{escape(tags)}</text>'
    return svg(CARD_W, h, b, f"{title}. {body} Tools: {tags.title()}.")


def code_card(i, title, lines, footer, t):
    h = 214
    accent = t['violet'] if i % 2 == 0 else t['cyan']
    b = card_frame(CARD_W, h, t, accent, f"c{i}")
    b += (f'<circle cx="28" cy="33" r="4" fill="{accent}"/>'
          f'<text class="m" x="40" y="37.5" font-size="12" letter-spacing="1" fill="{t["muted"]}">TRY IT</text>'
          f'<text class="s" x="24" y="76" font-size="19" font-weight="650" fill="{t["text"]}">{escape(title)}</text>')
    for j, line in enumerate(lines):
        colour = t["muted"] if line.startswith("#") else t["chip_text"]
        b += f'<text class="m" x="24" y="{102 + j * 19}" font-size="12.5" fill="{colour}">{escape(line)}</text>'
    b += f'<text class="m" x="24" y="{h - 24}" font-size="11.5" letter-spacing=".6" fill="{t["tag"]}">{escape(footer)}</text>'
    return svg(CARD_W, h, b, f"{title}: " + "; ".join(lines))


def chip_rows(items):
    rows, cur, x = [], [], 0
    for it in items:
        w = width(it, 13, 500) + 26
        if cur and x + w > CARD_W - 48:
            rows.append(cur); cur, x = [], 0
        cur.append((it, x, w)); x += w + 8
    return rows + [cur]


def tool_card(i, title, items, t, h):
    accent = t['violet'] if i % 2 == 0 else t['cyan']
    b = card_frame(CARD_W, h, t, accent, i)
    b += (f'<circle cx="28" cy="33" r="4" fill="{accent}"/>'
          f'<text class="s" x="40" y="38" font-size="15" font-weight="600" fill="{t["text"]}">{escape(title)}</text>')
    for r, row in enumerate(chip_rows(items)):
        y = 60 + r * 38
        for it, x, w in row:
            b += (f'<rect x="{24 + x:.1f}" y="{y}" width="{w:.1f}" height="28" rx="14" fill="{t["chip"]}" fill-opacity="{t["chip_op"]}" stroke="{t["line"]}" stroke-opacity="{t["chip_line_op"]}"/>'
                  f'<text class="s" x="{24 + x + w / 2:.1f}" y="{y + 18.5}" font-size="13" font-weight="500" text-anchor="middle" fill="{t["chip_text"]}">{escape(it)}</text>')
    return svg(CARD_W, h, b, f"{title}: {', '.join(items)}")


# ---------------------------------------------------------------- README
def picture(stem, alt, w):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{BASE}{stem}-dark.svg">'
            f'<source media="(prefers-color-scheme: light)" srcset="{BASE}{stem}-light.svg">'
            f'<img src="{BASE}{stem}-light.svg" width="{w}" alt="{escape(alt)}"></picture>')


def main():
    ASSETS.mkdir(exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    tool_h = 60 + max(len(chip_rows(items)) for _, items in TOOLS) * 38 + 14
    widths = {}
    for name, t in THEMES.items():
        (ASSETS / f"header-{name}.svg").write_text(header(t))
        for key, text in (("background", "BACKGROUND"), ("oss", "OPEN SOURCE"), ("build", "WHAT I BUILD"),
                          ("toolkit", "TOOLKIT")):
            out, widths[key] = eyebrow(text, t)
            (ASSETS / f"label-{key}-{name}.svg").write_text(out)
        name_, body_, tags_ = OPEN_SOURCE
        (ASSETS / f"oss-1-{name}.svg").write_text(build_card(0, name_, body_, tags_, t, label="OPEN SOURCE · PYPI"))
        (ASSETS / f"oss-2-{name}.svg").write_text(
            code_card(1, "Try it in one line", TRY_IT, "GITHUB.COM/HARRYJAXX/ONRECORD", t))
        for i, (title, body, tags) in enumerate(BUILDS):
            (ASSETS / f"build-{i + 1}-{name}.svg").write_text(build_card(i, title, body, tags, t))
        for i, (title, items) in enumerate(TOOLS):
            (ASSETS / f"tools-{i + 1}-{name}.svg").write_text(tool_card(i, title, items, t, tool_h))

    md = [picture("header", f"{NAME}, {ROLE}. Marketing engineer.", CARD_W * 2 + 4), "",
          picture("label-background", "Background", widths["background"]), "", BACKGROUND, "", "<br>", "",
          picture("label-oss", "Open source", widths["oss"]), "", "<p>",
          f'<a href="{REPO_URL}">{picture("oss-1", f"{OPEN_SOURCE[0]}: {OPEN_SOURCE[1]}", CARD_W)}</a>',
          f'<a href="{REPO_URL}">{picture("oss-2", "Try it: pip install onrecord, then onrecord demo", CARD_W)}</a>',
          "</p>", "",
          picture("label-build", "What I build", widths["build"]), "", "<p>"]
    md += [picture(f"build-{i + 1}", f"{t}. {b}", CARD_W) for i, (t, b, _) in enumerate(BUILDS)]
    md += ["</p>", "", picture("label-toolkit", "Toolkit", widths["toolkit"]), "", "<p>"]
    md += [picture(f"tools-{i + 1}", f"{t}: {', '.join(items)}", CARD_W) for i, (t, items) in enumerate(TOOLS)]
    md += ["</p>", ""]
    (ROOT / "README.md").write_text("\n".join(md))


if __name__ == "__main__":
    main()
