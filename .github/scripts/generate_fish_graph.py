import json
import urllib.request

URL = "https://github-contributions-api.jogruber.de/v4/parikshit-thakur25?y=last"
req = urllib.request.Request(URL, headers={"User-Agent": "GitHub-Actions-Fish-Graph"})
with urllib.request.urlopen(req, timeout=20) as resp:
    data = json.loads(resp.read().decode("utf-8"))

days = data.get("contributions", [])[-371:]
total = (data.get("total") or {}).get("lastYear") or sum(d.get("count", 0) for d in days)
first_date = days[0]["date"] if days else ""
last_date = days[-1]["date"] if days else ""
colors = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]

rects = []
for i, d in enumerate(days):
    col, row = divmod(i, 7)
    x = 20 + col * 15
    y = 34 + row * 15
    count = int(d.get("count", 0))
    date_str = d.get("date", "")
    lvl = min(max(int(d.get("level", 0)), 0), 4)
    fill = colors[lvl]
    tip = f"<title>{count} contribution{'' if count == 1 else 's'} on {date_str}</title>"
    if lvl == 0:
        t_hit = max(0.02, min(0.92, (x - 20) / 775.0))
        t_gone = min(0.95, t_hit + 0.025)
        rects.append(
            f'<rect x="{x}" y="{y}" width="11" height="11" rx="2.5" fill="{fill}">'
            f'{tip}'
            f'<animate attributeName="opacity" values="1;1;0;0;1" '
            f'keyTimes="0;{t_hit:.3f};{t_gone:.3f};0.98;1" dur="16s" repeatCount="indefinite"/>'
            f'</rect>'
        )
    else:
        rects.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2.5" fill="{fill}">{tip}</rect>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 832 172" width="100%">
  <defs>
    <clipPath id="gridClip">
      <rect x="20" y="32" width="792" height="112" rx="4"/>
    </clipPath>
  </defs>
  <rect width="832" height="172" rx="10" fill="#0d1117"/>
  <text x="20" y="22" fill="#e6edf3" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="13" font-weight="600">{total:,} contributions in the last year</text>
  <text x="812" y="22" text-anchor="end" fill="#8b949e" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11">{first_date} to {last_date}</text>
  <g>
    {"".join(rects)}
  </g>
  <!-- Animated Cyber Cyan Fish swimming strictly inside the contribution grid -->
  <g clip-path="url(#gridClip)">
    <g>
      <animateTransform attributeName="transform" type="translate"
        values="30,84; 210,62; 415,106; 620,68; 795,86"
        dur="16s" repeatCount="indefinite"/>
      <g>
        <polygon points="-14,0 -26,-8 -23,0 -26,8" fill="#06B6D4">
          <animateTransform attributeName="transform" type="rotate"
            values="-14 -14 0; 14 -14 0; -14 -14 0" dur="0.5s" repeatCount="indefinite"/>
        </polygon>
        <ellipse cx="0" cy="0" rx="14" ry="8" fill="#22D3EE"/>
        <polygon points="-3,-7 4,-13 7,-6" fill="#0891B2"/>
        <circle cx="8" cy="-2" r="2.1" fill="#000000"/>
        <circle cx="8.6" cy="-2.4" r="0.8" fill="#FFFFFF"/>
        <circle cx="18" cy="-5" r="1.8" fill="none" stroke="#67E8F9" stroke-width="1.1">
          <animate attributeName="cy" values="-4;-16;-4" dur="1.8s" repeatCount="indefinite"/>
          <animate attributeName="opacity" values="0.9;0;0.9" dur="1.8s" repeatCount="indefinite"/>
        </circle>
      </g>
    </g>
  </g>
  <text x="20" y="160" fill="#8b949e" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="10">Live sync every 30 min • @parikshit-thakur25</text>
</svg>'''

with open("contribution-fish.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print(f"Synced contribution-fish.svg: {total} contributions ({first_date} to {last_date})")
