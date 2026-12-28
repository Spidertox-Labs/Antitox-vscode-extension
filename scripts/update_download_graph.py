#!/usr/bin/env python3
"""Regenerate docs/readme/downloads.svg and the README download total for Antitox Code for VS Code.

Counts come from the GitHub Releases API. The hero total includes every
release asset; each stacked bar counts VSIX + standalone web bundle
downloads per release (showing the most recent 14 releases).
"""
import datetime as dt
import json
import math
import os
import re
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "Spidertox-Labs/Antitox-vscode-extension")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_BARS = 14


def fetch_releases():
    releases, page = [], 1
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}",
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "Antitox-VSCode-Download-Graph/1.0",
                **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}
                   if os.environ.get("GITHUB_TOKEN") else {}),
            },
        )
        batch = json.load(urllib.request.urlopen(req))
        releases += batch
        if len(batch) < 100:
            return releases
        page += 1


def split_tag(tag):
    m = re.match(r"v?(\d+\.\d+\.\d+)(?:-(.+))?", tag)
    if not m:
        return tag, ""
    return m.group(1), (m.group(2) or "")


def collect(releases):
    total_all = 0
    total_vsix = 0
    total_web = 0
    rows = []
    for rel in sorted(releases, key=lambda r: r.get("published_at") or ""):
        vsix = 0
        web = 0
        for asset in rel.get("assets", []):
            name = (asset.get("name") or "").lower()
            count = int(asset.get("download_count") or 0)
            total_all += count
            if name.endswith(".vsix"):
                vsix += count
            elif "web" in name or name.endswith((".tar.gz", ".zip")):
                web += count
        total_vsix += vsix
        total_web += web
        ver, sha = split_tag(rel.get("tag_name") or "")
        rows.append({
            "tag": rel.get("tag_name") or "",
            "ver": ver,
            "sha": sha[:7],
            "vsix": vsix,
            "web": web,
            "sum": vsix + web,
            "pub": (rel.get("published_at") or "")[:10],
        })
    return total_all, total_vsix, total_web, rows[-MAX_BARS:]


def _nice_ceiling(value):
    padded = value * 1.12
    if padded <= 20:
        return 20
    if padded <= 40:
        return int(math.ceil(padded / 10) * 10)
    if padded <= 100:
        return int(math.ceil(padded / 20) * 20)
    step = 10 ** (len(str(int(padded))) - 2) * 5
    return int(math.ceil(padded / step) * step)


def _rounded_top_path(x, y, w, h, r=6):
    r = min(r, w / 2, h)
    bottom = y + h
    return (
        f"M{x:.1f},{bottom:.1f} L{x:.1f},{y + r:.1f} "
        f"Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} "
        f"L{x + w - r:.1f},{y:.1f} "
        f"Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f} "
        f"L{x + w:.1f},{bottom:.1f} Z"
    )


def _smooth_path(pts):
    if len(pts) < 2:
        return ""
    d = [f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]
        x1, y1 = pts[i]
        cx = (x0 + x1) / 2
        d.append(f"C{cx:.1f},{y0:.1f} {cx:.1f},{y1:.1f} {x1:.1f},{y1:.1f}")
    return " ".join(d)


def svg(total_all, total_vsix, total_web, rows):
    if not rows:
        rows = [{"tag": "none", "ver": "0.0.0", "sha": "", "vsix": 0, "web": 0, "sum": 0, "pub": ""}]
    peak_idx = max(range(len(rows)), key=lambda i: rows[i]["sum"])
    latest_idx = len(rows) - 1
    peak_row = rows[peak_idx]
    ceil_val = _nice_ceiling(peak_row["sum"] or 1)
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")

    n = len(rows)
    left, right, top, chart_h = 56, 28, 134, 174
    bw = 58 if n <= 10 else 46
    gap = 24 if n <= 10 else 16
    plot_w = n * bw + (n - 1) * gap
    width = max(920, left + right + plot_w)
    extra = width - (left + right + plot_w)
    plot_left = left + extra / 2
    base_y = top + chart_h
    height = 408

    # KPI Cards right-aligned
    card_h, card_y = 56, 26
    c3_w, c2_w, c1_w, c_gap = 152, 124, 124, 10
    c3_x = width - right - c3_w
    c2_x = c3_x - c_gap - c2_w
    c1_x = c2_x - c_gap - c1_w

    bars = []
    trend_pts = []
    for i, r in enumerate(rows):
        x = plot_left + i * (bw + gap)
        h_total = max(4.0, chart_h * r["sum"] / ceil_val) if r["sum"] > 0 else 0.0
        y_top = base_y - h_total
        h_vsix = (h_total * r["vsix"] / r["sum"]) if r["sum"] > 0 else 0.0
        h_web = h_total - h_vsix
        cx = x + bw / 2
        bars.append((i, r, x, y_top, h_total, h_vsix, h_web, cx))
        trend_pts.append((cx, y_top))

    trend_line = _smooth_path(trend_pts)
    area_line = (
        f"M{trend_pts[0][0]:.1f},{base_y:.1f} "
        f"L{trend_pts[0][0]:.1f},{trend_pts[0][1]:.1f} "
        + trend_line.split(" ", 1)[1]
        + f" L{trend_pts[-1][0]:.1f},{base_y:.1f} Z"
    ) if len(trend_pts) >= 2 else ""

    peak_disp = peak_row["sha"] or f"v{peak_row['ver']}"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        f'aria-label="Antitox Code for VS Code downloads by release, {total_all:,} total downloads, {total_vsix:,} VSIX, {total_web:,} web bundles">',
        '<defs>',
        f'  <clipPath id="cardClip"><rect width="{width}" height="{height}" rx="18"/></clipPath>',
        '  <linearGradient id="accentTop" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0%" stop-color="#38BDF8"/>'
        '<stop offset="48%" stop-color="#7C3AED"/>'
        '<stop offset="100%" stop-color="#B6FF3B"/></linearGradient>',
        '  <radialGradient id="glowViolet" cx="82%" cy="10%" r="48%">'
        '<stop offset="0%" stop-color="#7C3AED" stop-opacity="0.28"/>'
        '<stop offset="100%" stop-color="#0A0810" stop-opacity="0"/></radialGradient>',
        '  <radialGradient id="glowCyan" cx="14%" cy="94%" r="44%">'
        '<stop offset="0%" stop-color="#38BDF8" stop-opacity="0.11"/>'
        '<stop offset="100%" stop-color="#0A0810" stop-opacity="0"/></radialGradient>',
        '  <linearGradient id="barVsix" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#8B5CF6"/>'
        '<stop offset="55%" stop-color="#5B21B6"/>'
        '<stop offset="100%" stop-color="#2E1065" stop-opacity="0.90"/></linearGradient>',
        '  <linearGradient id="barPeak" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#B6FF3B"/>'
        '<stop offset="42%" stop-color="#22C55E"/>'
        '<stop offset="100%" stop-color="#4C1D95"/></linearGradient>',
        '  <linearGradient id="barWeb" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#38BDF8"/>'
        '<stop offset="100%" stop-color="#0284C7" stop-opacity="0.92"/></linearGradient>',
        '  <linearGradient id="areaFill" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0%" stop-color="#38BDF8" stop-opacity="0.14"/>'
        '<stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/></linearGradient>',
        '  <pattern id="webHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<line x1="0" y1="0" x2="0" y2="8" stroke="#E0F2FE" stroke-width="1.4" stroke-opacity="0.22"/></pattern>',
        '  <pattern id="dotGrid" width="18" height="18" patternUnits="userSpaceOnUse">'
        '<circle cx="1.5" cy="1.5" r="0.9" fill="#9A94B8" fill-opacity="0.13"/></pattern>',
        '  <filter id="peakGlow" x="-40%" y="-25%" width="180%" height="150%">'
        '<feGaussianBlur stdDeviation="8"/></filter>',
        '</defs>',
        '<style>'
        'text{font-family:Inter,ui-sans-serif,system-ui,-apple-system,sans-serif}'
        '.eyebrow{font-size:9.5px;font-weight:700;letter-spacing:1.4px;fill:#9A94B8}'
        '.hero{font-size:35px;font-weight:800;fill:#F5F3FF;letter-spacing:-0.8px}'
        '.heroSub{font-size:13.5px;font-weight:500;fill:#9A94B8;letter-spacing:0}'
        '.sub{font-size:11px;fill:#827BA3}'
        '.kpiLbl{font-size:8.5px;font-weight:700;letter-spacing:1.1px;fill:#8C85AA}'
        '.kpiVal{font-size:15.5px;font-weight:800}'
        '.tick{font-size:9.5px;fill:#6E678C}'
        '.val{font-size:10.5px;font-weight:700;fill:#EDE9FE}'
        '.valPeak{font-size:11.5px;font-weight:800;fill:#B6FF3B}'
        '.valLatest{font-size:10.5px;font-weight:700;fill:#7DD3FC}'
        '.ver{font-size:9.8px;font-weight:700;fill:#C4B5FD}'
        '.verPeak{font-size:9.8px;font-weight:800;fill:#B6FF3B}'
        '.verLatest{font-size:9.8px;font-weight:700;fill:#7DD3FC}'
        '.sha{font-size:8.8px;font-weight:500;fill:#7C749E}'
        '.badgeTxt{font-size:7.6px;font-weight:800;letter-spacing:0.6px}'
        '.leg{font-size:10px;fill:#9A94B8}'
        '.foot{font-size:9.8px;fill:#6E678C}'
        '</style>',
        '<g clip-path="url(#cardClip)">',
        f'  <rect width="{width}" height="{height}" fill="#0A0810"/>',
        f'  <rect width="{width}" height="{height}" fill="url(#glowViolet)"/>',
        f'  <rect width="{width}" height="{height}" fill="url(#glowCyan)"/>',
        f'  <rect x="{plot_left - 8:.1f}" y="{top}" width="{plot_w + 16:.1f}" height="{chart_h}" fill="url(#dotGrid)"/>',
        f'  <rect width="{width}" height="3" fill="url(#accentTop)"/>',
        '</g>',
        f'<rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="17.25" fill="none" stroke="#2D224E" stroke-width="1.2"/>',
        # Header left
        '<circle cx="31" cy="27" r="3.4" fill="#38BDF8"/>',
        '<text x="41" y="30" class="eyebrow">ANTITOX CODE FOR VS CODE · RELEASE TELEMETRY</text>',
        f'<text x="27" y="69" class="hero">{total_all:,}<tspan class="heroSub" dx="10">total downloads</tspan></text>',
        f'<text x="28" y="88" class="sub">VSIX &amp; standalone web bundle downloads across {n} releases</text>',
        # KPI Cards
        f'<rect x="{c1_x}" y="{card_y}" width="{c1_w}" height="{card_h}" rx="11" fill="#141024" fill-opacity="0.9" stroke="#2F2452" stroke-width="1"/>',
        f'<text x="{c1_x + 14}" y="{card_y + 20}" class="kpiLbl">VSIX PACKAGES</text>',
        f'<text x="{c1_x + 14}" y="{card_y + 42}" class="kpiVal" fill="#F5F3FF">{total_vsix:,}</text>',
        f'<rect x="{c2_x}" y="{card_y}" width="{c2_w}" height="{card_h}" rx="11" fill="#121629" fill-opacity="0.92" stroke="#2C426B" stroke-width="1"/>',
        f'<text x="{c2_x + 14}" y="{card_y + 20}" class="kpiLbl" fill="#7FB4D9">WEB BUNDLES</text>',
        f'<text x="{c2_x + 14}" y="{card_y + 42}" class="kpiVal" fill="#7DD3FC">{total_web:,}</text>',
        f'<rect x="{c3_x}" y="{card_y}" width="{c3_w}" height="{card_h}" rx="11" fill="#141820" fill-opacity="0.92" stroke="#3F5A2B" stroke-width="1"/>',
        f'<text x="{c3_x + 14}" y="{card_y + 20}" class="kpiLbl" fill="#A3C76B">PEAK RELEASE</text>',
        f'<text x="{c3_x + 14}" y="{card_y + 42}" class="kpiVal" fill="#B6FF3B">{peak_disp} · {peak_row["sum"]}</text>',
        f'<line x1="28" y1="100" x2="{width - 28}" y2="100" stroke="#1E1734" stroke-width="1"/>',
    ]

    # Gridlines + Y-axis labels
    for step in range(5):
        frac = step / 4
        gy = base_y - chart_h * frac
        gval = round(ceil_val * frac)
        if step == 0:
            parts.append(
                f'<line x1="{plot_left - 8:.1f}" y1="{gy:.1f}" x2="{plot_left + plot_w + 8:.1f}" y2="{gy:.1f}" '
                f'stroke="#3B2E63" stroke-width="1.2"/>'
            )
        else:
            parts.append(
                f'<line x1="{plot_left - 8:.1f}" y1="{gy:.1f}" x2="{plot_left + plot_w + 8:.1f}" y2="{gy:.1f}" '
                f'stroke="#241B3E" stroke-width="1" stroke-dasharray="4 5"/>'
            )
        parts.append(
            f'<text x="{plot_left - 15:.1f}" y="{gy + 3.5:.1f}" text-anchor="end" class="tick">{gval}</text>'
        )

    if area_line:
        parts.append(f'<path d="{area_line}" fill="url(#areaFill)"/>')

    # Peak aura glow
    for i, r, x, y_top, h_total, h_vsix, h_web, cx in bars:
        if i == peak_idx and r["sum"] > 0:
            parts.append(
                f'<rect x="{x - 2:.1f}" y="{y_top + 4:.1f}" width="{bw + 4}" height="{max(8, h_total - 4):.1f}" '
                f'rx="8" fill="#B6FF3B" opacity="0.20" filter="url(#peakGlow)"/>'
            )

    # Stacked bars + labels
    for i, r, x, y_top, h_total, h_vsix, h_web, cx in bars:
        is_peak = i == peak_idx and r["sum"] > 0
        is_latest = i == latest_idx and i != peak_idx
        vsix_y = base_y - h_vsix
        vsix_fill = "url(#barPeak)" if is_peak else "url(#barVsix)"

        if h_web > 0.5:
            # Flat-topped bottom VSIX segment + rounded-top Web Bundle segment
            parts.append(f'<rect x="{x:.1f}" y="{vsix_y:.1f}" width="{bw}" height="{h_vsix:.1f}" fill="{vsix_fill}"/>')
            web_path = _rounded_top_path(x, y_top, bw, max(2.0, h_web), r=6)
            parts.append(f'<path d="{web_path}" fill="url(#barWeb)"/>')
            parts.append(f'<path d="{web_path}" fill="url(#webHatch)"/>')
            parts.append(
                f'<line x1="{x + 1:.1f}" y1="{vsix_y:.1f}" x2="{x + bw - 1:.1f}" y2="{vsix_y:.1f}" '
                f'stroke="#0A0810" stroke-width="1.4"/>'
            )
            parts.append(
                f'<line x1="{x + 6:.1f}" y1="{y_top + 1.5:.1f}" x2="{x + bw - 6:.1f}" y2="{y_top + 1.5:.1f}" '
                f'stroke="#BAE6FD" stroke-width="2" stroke-linecap="round"/>'
            )
        elif h_vsix > 0:
            vsix_path = _rounded_top_path(x, y_top, bw, h_vsix, r=6)
            parts.append(f'<path d="{vsix_path}" fill="{vsix_fill}"/>')
            cap_fill = "#E9FFB3" if is_peak else "#B6FF3B"
            parts.append(
                f'<rect x="{x + 6:.1f}" y="{y_top:.1f}" width="{bw - 12}" height="2.8" rx="1.4" fill="{cap_fill}" opacity="0.95"/>'
            )

        val_cls = "valPeak" if is_peak else ("valLatest" if is_latest else "val")
        ver_cls = "verPeak" if is_peak else ("verLatest" if is_latest else "ver")
        parts.append(f'<text x="{cx:.1f}" y="{y_top - 7:.1f}" text-anchor="middle" class="{val_cls}">{r["sum"]}</text>')

        if is_peak:
            pw, ph = 46, 14
            parts.append(
                f'<rect x="{cx - pw / 2:.1f}" y="{y_top - 36:.1f}" width="{pw}" height="{ph}" '
                f'rx="7" fill="#1C2912" stroke="#B6FF3B" stroke-opacity="0.7" stroke-width="0.9"/>'
            )
            parts.append(
                f'<text x="{cx:.1f}" y="{y_top - 26.3:.1f}" text-anchor="middle" class="badgeTxt" fill="#B6FF3B">★ PEAK</text>'
            )

        parts.append(f'<text x="{cx:.1f}" y="{base_y + 17}" text-anchor="middle" class="{ver_cls}">v{r["ver"]}</text>')
        if r["sha"]:
            parts.append(f'<text x="{cx:.1f}" y="{base_y + 29}" text-anchor="middle" class="sha">{r["sha"]}</text>')
        if is_latest:
            lw, lh = 42, 12
            parts.append(
                f'<rect x="{cx - lw / 2:.1f}" y="{base_y + 34}" width="{lw}" height="{lh}" '
                f'rx="6" fill="#0F2537" stroke="#38BDF8" stroke-opacity="0.65" stroke-width="0.8"/>'
            )
            parts.append(
                f'<text x="{cx:.1f}" y="{base_y + 42.8:.1f}" text-anchor="middle" class="badgeTxt" fill="#7DD3FC">LATEST</text>'
            )

    # Trend curve + dots
    if trend_line:
        parts.append(
            f'<path d="{trend_line}" fill="none" stroke="#B6FF3B" stroke-width="1.5" stroke-opacity="0.34" stroke-linecap="round"/>'
        )
        for cx, y_top in trend_pts:
            parts.append(
                f'<circle cx="{cx:.1f}" cy="{y_top:.1f}" r="2.2" fill="#0A0810" stroke="#B6FF3B" stroke-opacity="0.7" stroke-width="1.2"/>'
            )

    # Footer legend
    parts += [
        f'<line x1="28" y1="366" x2="{width - 28}" y2="366" stroke="#1E1734" stroke-width="1"/>',
        '<rect x="28" y="381" width="10" height="10" rx="3" fill="#7C3AED"/>',
        '<text x="43" y="389.5" class="leg">VSIX extension</text>',
        '<rect x="132" y="381" width="10" height="10" rx="3" fill="#38BDF8"/>',
        '<text x="147" y="389.5" class="leg">Web bundle</text>',
        '<rect x="224" y="381" width="10" height="10" rx="3" fill="#B6FF3B"/>',
        '<text x="239" y="389.5" class="leg">Peak release</text>',
        '<line x1="322" y1="386" x2="340" y2="386" stroke="#B6FF3B" stroke-width="2" stroke-opacity="0.65" stroke-linecap="round"/>',
        '<circle cx="331" cy="386" r="2.2" fill="#0A0810" stroke="#B6FF3B" stroke-width="1.2"/>',
        '<text x="346" y="389.5" class="leg">Trend</text>',
        f'<text x="{width - 28}" y="389.5" text-anchor="end" class="foot">Updated {updated} UTC · SpiderTox Labs · GitHub Releases API</text>',
        '</svg>',
    ]
    return "\n".join(parts) + "\n"


def main():
    total_all, total_vsix, total_web, rows = collect(fetch_releases())
    out = os.path.join(ROOT, "docs/readme/downloads.svg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(svg(total_all, total_vsix, total_web, rows))
    readme = os.path.join(ROOT, "README.md")
    text = open(readme).read()
    text = re.sub(r"(<!-- downloads-total -->).*?(<!-- /downloads-total -->)",
                  rf"\g<1>{total_all:,}\g<2>", text, flags=re.S)
    open(readme, "w").write(text)
    print(f"total_all={total_all} vsix={total_vsix} web={total_web} releases={len(rows)}")


if __name__ == "__main__":
    main()
