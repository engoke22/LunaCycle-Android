from pathlib import Path
import re

root = Path("app/src/main/assets/www")
js_path = root / "app.js"
js = js_path.read_text(encoding="utf-8")

# Remove one orphaned closing brace left immediately after renderTrends.
# It prematurely closes the app wrapper and makes the entire JavaScript file fail parsing.
bad = "\n  }\n  let chat=[]"
if bad in js:
    js = js.replace(bad, "\n  let chat=[]", 1)
elif "  let chat=[]" not in js:
    raise SystemExit("Could not locate the chat section while checking the stray brace")

# querySelector returns one element. These two call sites iterate over every
# screen and navigation button, so they must use querySelectorAll (the $ helper).
js = js.replace('$(".view").forEach', '$$(".view").forEach')
js = js.replace('$(".nav-item").forEach', '$$(".nav-item").forEach')

# Ensure all sections can be switched and every navigation item receives a handler.
if '$$(".view").forEach(v=>v.classList.toggle("active",v.id===id));' not in js:
    raise SystemExit("Navigation screen selector repair did not apply")
if '$$(".nav-item").forEach(b=>b.classList.toggle("active",b.dataset.view===id));' not in js:
    raise SystemExit("Navigation active-button selector repair did not apply")
if '$$(".nav-item").forEach(b=>b.addEventListener("click"' not in js:
    raise SystemExit("Navigation click handlers are missing")

# The original home-cycle wheel is rendered by this existing function. Keep it;
# verify that init reaches its render call after event listeners are installed.
if "window.renderRing=function(){" not in js or "window.renderRing();" not in js:
    raise SystemExit("Original cycle wheel renderer or its initial render call is missing")

# Catch the exact runtime mistake before producing an APK.
if re.search(r'(?<!\\$)\\$\\("\\.(?:view|nav-item)"\\)\\.forEach', js):
    raise SystemExit("A single-element query is still being used as a collection")

js_path.write_text(js, encoding="utf-8")
print("Repaired screen switching and navigation listeners; preserved original cycle wheel.")
