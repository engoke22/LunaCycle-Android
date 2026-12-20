from pathlib import Path
import re

root = Path("app/src/main/assets/www")
html_path = root / "index.html"
js_path = root / "app.js"
css_path = root / "styles.css"
worker_path = root / "_worker.js"

html = html_path.read_text()
html = html.replace("LunaCycle", "Flow Mate").replace("Lunar AI assistant", "Flow Mate assistant")
html = html.replace('id="moonLine"', 'id="assistantHint"')
html = html.replace('class="moon-badge" aria-hidden="true">☾</div>', 'class="brand-illustration" aria-hidden="true">✦</div>')
html = html.replace('title="Switch theme">☾</button>', 'title="Switch theme">◉</button>')
html = html.replace('aria-label="Open Lunar AI assistant">☾</button>', 'aria-label="Open wellness assistant">✦</button>')
html = html.replace("Tell me a moon fact", "Help me understand my cycle")
html = html.replace("Ask Lunar AI assistant…", "Ask Flow Mate assistant…")
html_path.write_text(html)

js = js_path.read_text()
js = js.replace("LunaCycle", "Flow Mate").replace("Lunar AI assistant", "Flow Mate assistant")
js = re.sub(r'const MOONS=.*?function moon\(\)\{.*?lit:Math\.round\(\(1-Math\.cos\(2\*Math\.PI\*a/P\)\)/2\*100\)\};\s*', '', js, count=1, flags=re.S)
js = re.sub(r'const m=moon\(\);\$\("#moonLine"\)\.textContent=`.*?`;', '$("#assistantHint").textContent="Here to help you understand your cycle."; ', js, count=1, flags=re.S)
js = js.replace('$("#moonLine")', '$("#assistantHint")')
js = js.replace('"☾"', '"◉"').replace('"☀"', '"◉"').replace('textContent="☾"', 'textContent="✦"')
js = js.replace('<span>☾</span>', '<span>✦</span>').replace('<em>☾ ♡</em>', '<em>♡</em>')
for symbol in ["☾", "☽", "🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"]:
    js = js.replace(symbol, "✦")
js_path.write_text(js)

worker = worker_path.read_text()
worker = worker.replace("Lunar AI assistant", "Flow Mate assistant").replace("Lunar AI", "Flow Mate")
worker = worker.replace("moon-themed touch", "warm, supportive tone")
worker_path.write_text(worker)

css = css_path.read_text()
css += """
/* Flow Mate: balanced daily log fields and clearer settings */
.row2{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start;gap:14px}
.row2>label{min-width:0;display:flex;flex-direction:column;gap:7px}
.row2 input,.row2 select,.form-panel input,.form-panel textarea{box-sizing:border-box;width:100%;min-width:0}
.form-panel>label{display:block;margin-top:13px}
.form-panel .row2{margin-top:14px}
.settings-panel{padding:12px 18px 18px;display:grid;gap:2px}
.setting-row{align-items:center;padding:15px 0;gap:16px}
.setting-row>div{flex:1;min-width:0}
.setting-row strong{font-size:13px;line-height:1.35}
.setting-row small{font-size:11px;line-height:1.45;max-width:240px;margin-top:4px}
.setting-row select{flex:0 0 118px;width:118px;max-width:42%;margin:0;min-height:42px}
.profile-panel,.settings-panel{box-shadow:0 8px 28px rgba(65,35,65,.045)}
.profile-panel h2{margin:4px 0 7px}
.profile-panel .eyebrow{letter-spacing:1.3px}
@media(max-width:390px){.row2{gap:10px}.setting-row{align-items:flex-start;gap:10px}.setting-row select{flex-basis:108px;width:108px}.setting-row small{max-width:none}}
"""
css_path.write_text(css)

manifest_path = Path("app/src/main/AndroidManifest.xml")
manifest = manifest_path.read_text().replace('android:label="LunaCycle"', 'android:label="Flow Mate"')
manifest = manifest.replace('@drawable/lunacycle_icon', '@drawable/flow_mate_icon')
manifest_path.write_text(manifest)

# Simple human-centred portrait mark; the existing plum/pink palette is retained.
drawable = Path("app/src/main/res/drawable/flow_mate_icon.xml")
drawable.write_text('''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#874B7F" android:pathData="M0,0h108v108h-108z"/>
    <path android:fillColor="#F7DCE8" android:pathData="M20,100c2,-20 13,-31 34,-31s32,11 34,31z"/>
    <path android:fillColor="#60345F" android:pathData="M31,46c-2,-21 8,-35 24,-35 19,0 29,14 24,37 -2,12 -8,20 -14,24 -2,-10 -8,-15 -16,-15 -7,0 -13,4 -17,10 -4,-5 -1,-13 -1,-21z"/>
    <path android:fillColor="#F5C9D7" android:pathData="M39,46c0,-13 6,-22 16,-22 11,0 17,10 17,23 0,15 -7,25 -17,25 -9,0 -16,-11 -16,-26z"/>
    <path android:fillColor="#60345F" android:pathData="M38,43c2,-17 11,-27 24,-27 10,0 18,6 22,16 -9,-3 -16,-2 -23,2 -7,5 -14,9 -23,9z"/>
    <path android:fillColor="#B45D8E" android:pathData="M54,91c-5,-5 -13,-8 -13,-15 0,-5 4,-8 8,-8 3,0 5,2 5,4 1,-2 3,-4 6,-4 4,0 8,3 8,8 0,7 -8,10 -14,15z"/>
</vector>''')

# Update the browser/PWA labels while preserving the existing app storage keys and Android ID.
web_manifest = root / "manifest.webmanifest"
if web_manifest.exists():
    s = web_manifest.read_text().replace("LunaCycle", "Flow Mate")
    web_manifest.write_text(s)

print("Flow Mate branding and layout refinements applied.")
