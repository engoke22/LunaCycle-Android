from pathlib import Path
import re

root = Path("app/src/main/assets/www")
icon = root / "icons" / "icon.svg"
icon.parent.mkdir(parents=True, exist_ok=True)
icon.write_text("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#94547f"/><stop offset="1" stop-color="#613653"/></linearGradient></defs>
<rect width="128" height="128" rx="30" fill="url(#bg)"/>
<path d="M23 119c3-23 17-36 41-36s38 13 41 36" fill="#f7dce8"/>
<path d="M37 57c0-25 11-40 28-40 17 0 29 15 29 39v12c0 20-13 35-29 35S37 88 37 68z" fill="#f2c5d7"/>
<path d="M34 58c-3-25 10-45 32-45 17 0 29 11 33 30-8-7-15-9-22-8-13 1-19 14-43 23z" fill="#392238"/>
<path d="M52 59c3-3 7-3 10 0M76 59c3-3 7-3 10 0" fill="none" stroke="#56354d" stroke-width="3" stroke-linecap="round"/>
<path d="M62 76c4 4 9 4 13 0" fill="none" stroke="#a45c7d" stroke-width="3" stroke-linecap="round"/>
<path d="M64 101c-6-6-15-9-15-17 0-6 5-10 10-10 3 0 5 2 5 5 1-3 4-5 7-5 6 0 10 4 10 10 0 8-10 12-17 17z" fill="#b45f8d"/>
</svg>""", encoding="utf-8")

# Remove the old lunar glyphs from all shipped text assets.
for p in root.rglob("*"):
    if not p.is_file() or p.suffix.lower() not in {".html", ".js", ".css", ".svg", ".json", ".webmanifest", ".txt"}:
        continue
    try:
        s = p.read_text(encoding="utf-8")
    except Exception:
        continue
    old = s
    for glyph in ["☾", "☽", "🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"]:
        s = s.replace(glyph, "✦")
    if s != old:
        p.write_text(s, encoding="utf-8")

# Always release the splash overlay after the local page has loaded, even if a
# later UI initialiser throws. A visible app/error is preferable to a frozen splash.
p = Path("app/src/main/java/com/plumwellness/lunacycle/MainActivity.kt")
s = p.read_text(encoding="utf-8")
old = """                super.onPageFinished(view, url)
                view?.evaluateJavascript("(function(){try{var p=JSON.parse(localStorage.getItem('lunacycle.preferences.v1')||'{}');if(p&&typeof p.remind==='string'){LunaNative.syncReminderFromWeb(p.remind);}}catch(e){}})();", null)
"""
new = """                super.onPageFinished(view, url)
                view?.evaluateJavascript("(function(){var s=document.getElementById('splash');if(s)s.classList.add('splash-dismissed');try{var p=JSON.parse(localStorage.getItem('lunacycle.preferences.v1')||'{}');if(p&&typeof p.remind==='string'){LunaNative.syncReminderFromWeb(p.remind);}}catch(e){console.error('Flow Mate startup preference sync failed',e);}})();", null)
"""
if old not in s:
    raise SystemExit("Expected MainActivity onPageFinished block not found; refusing unsafe patch.")
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")

# Ensure a JavaScript startup exception cannot leave the splash permanently covering the app.
p = root / "app.js"
s = p.read_text(encoding="utf-8")
if s.rstrip().endswith("init();\n})();"):
    s = s.replace("  init();\n})();", """  try {
    init();
  } catch (error) {
    console.error("Flow Mate initialisation failed:", error);
    const splash = document.getElementById("splash");
    if (splash) splash.classList.add("splash-dismissed");
    const notice = document.getElementById("startupNotice");
    if (notice) { notice.hidden = false; notice.textContent = "Flow Mate could not finish loading. Please close and reopen the app."; }
  }
})();""", 1)
elif "try {\n    init();\n  } catch (error)" not in s:
    raise SystemExit("Could not identify the app.js initialisation footer.")
p.write_text(s, encoding="utf-8")

# Add a compact, accessible startup message for any caught initialisation failure.
p = root / "index.html"
s = p.read_text(encoding="utf-8")
if 'id="startupNotice"' not in s:
    s = s.replace('<div class="app-shell">', '<p id="startupNotice" role="alert" hidden style="margin:12px;padding:12px;border-radius:10px;background:#fbe7ee;color:#51283f"></p>\n  <div class="app-shell">', 1)
p.write_text(s, encoding="utf-8")
print("Flow Mate startup and logo corrections applied.")
