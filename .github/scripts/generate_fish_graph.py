import json
import urllib.request

URL = "https://github-contributions-api.jogruber.de/v4/parikshit-thakur25?y=last"
req = urllib.request.Request(URL, headers={"User-Agent": "GitHub-Actions-Fish-Graph"})
with urllib.request.urlopen(req, timeout=20) as resp:
    data = json.loads(resp.read().decode("utf-8"))

days = data.get("contributions", [])[-371:]
colors = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]

rects = []
for i, d in enumerate(days):
    col, row = divmod(i, 7)
    x = 20 + col * 15
    y = 26 + row * 15
    lvl = min(max(int(d.get("level", 0)), 0), 4)
    fill = colors[lvl]
    rects.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2.5" fill="{fill}"/>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 832 156" width="100%">
  <rect width="832" height="156" rx="10" fill="#0d1117"/>
  <g>
    {"".join(rects)}
  </g>
  <!-- Animated Cyber Cyan Fish (all green contribution cells stay static & visible) -->
  <g>
    <animateTransform attributeName="transform" type="translate"
      values="-40,74; 180,52; 410,96; 650,58; 870,76"
      dur="16s" repeatCount="indefinite"/>
    <g>
      <polygon points="-14,0 -26,-8 -23,0 -26,8" fill="#06B6D4">
        <animateTransform attributeName="transform" type="rotate"
          values="-14 -14 0; 14 -14 0; -14 -14 0" dur="0.5s" repeatCount="indefinite"/>
      </polygon>
      <ellipse cx="0" cy="0" rx="15" ry="8.5" fill="#22D3EE"/>
      <polygon points="-3,-8 4,-14 7,-7" fill="#0891B2"/>
      <circle cx="8" cy="-2" r="2.2" fill="#000000"/>
      <circle cx="8.7" cy="-2.5" r="0.8" fill="#FFFFFF"/>
      <circle cx="20" cy="-6" r="2" fill="none" stroke="#67E8F9" stroke-width="1.2">
        <animate attributeName="cy" values="-4;-18;-4" dur="1.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.9;0;0.9" dur="1.8s" repeatCount="indefinite"/>
      </circle>
    </g>
  </g>
</svg>'''

with open("contribution-fish.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print(f"Generated contribution-fish.svg with {len(days)} days")
