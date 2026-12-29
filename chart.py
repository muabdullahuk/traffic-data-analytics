"""Generate a self-contained, offline traffic viewer."""
import json
import sys
from pathlib import Path
from datetime import date

parts = []
if "--source" in sys.argv:
    from traffic import surveys
    records = surveys()
    if not records:
        sys.exit("Missing private surveys in data/")
else:
    records = json.loads(Path(__file__).with_name("hourly.json").read_text())
for row, elm, hanley in records:
    day = date.fromisoformat(row['date']).strftime('%d June')
    bars = []
    for h, (a,b) in enumerate(zip(elm,hanley)):
        x = 30 + 36*h
        bars.append(f'<g><title>{h:02}:00 • Elm {a} • Hanley {b}</title><rect x="{x}" y="{170-2*a}" width="13" height="{2*a}" fill="#008478"/><rect x="{x+14}" y="{170-2*b}" width="13" height="{2*b}" fill="#2654a3"/><text x="{x+13}" y="191" text-anchor="middle">{h:02}</text></g>')
    grid = ''.join(f'<text x="2" y="{174-2*k}">{k}</text><path stroke="#dfe5eb" d="M28 {170-2*k}H895"/>' for k in range(0,81,20))
    parts.append(f"""<section><h2>{day} <span>{row['records']:,} observations</span></h2>
    <svg viewBox="0 0 900 200" role="img" aria-label="Hourly traffic on {day}. Peak Hanley count {row['hanley_peak']} at {row['peak_hours']}.">{grid}{''.join(bars)}</svg>
    <p>Hanley peak <b>{row['hanley_peak']} at {row['peak_hours']}</b> &nbsp; · &nbsp; Hours with rain recorded <b>{row['rain_hours']}</b> &nbsp; · &nbsp; Above speed limit <b>{row['speeding']}</b></p></section>""")
Path(__file__).with_name('traffic.html').write_text("""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>June traffic surveys</title><style>
body{background:#f4f6f8;color:#182d43;margin:4% auto;width:92%;max-width:950px;font:16px/1.5 system-ui}section{background:white;padding:2% 3%;border-radius:14px;margin:20px 0}h1,h2{line-height:1.2;margin:8px 0}h1{font-size:clamp(28px,5vw,42px)}small{letter-spacing:.13em;font-weight:700}span{font-size:16px;font-weight:450;margin-left:10px}svg{width:100%;margin-top:12px;font:13px system-ui;fill:#415568}p{margin:8px 0}i{display:inline-block;width:12px;height:12px;margin-right:6px}section{break-inside:avoid}</style>
<small>TRAFFIC SURVEYS &nbsp; / &nbsp; JUNE 2024</small>
<h1>Hourly traffic at two junctions</h1>
<p>Hanley Highway peaked at 18:00 on both 15 and 21 June. Only 101 observations were recorded on 16 June. Check survey coverage before drawing conclusions about demand.</p>
<strong><i style="background:#008478"></i>Elm Avenue / Rabbit Road &nbsp; <i style="background:#2654a3"></i>Hanley Highway / Westway</strong>
<p>Each bar counts vehicle records during the hour shown. Hover for exact counts.</p>"""+''.join(parts)+"""<p>Source · Three coursework CSVs. A wet hour contains at least one observation of rain at either junction. The survey cannot establish rainfall duration or day-of-week effects.</p></html>""",encoding='utf-8')
