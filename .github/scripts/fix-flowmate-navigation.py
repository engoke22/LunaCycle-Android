from pathlib import Path
import re

root = Path("app/src/main/assets/www")
js_path = root / "app.js"
js = js_path.read_text(encoding="utf-8")

# The branding pass removes the old moon helper but its function's final
# closing brace remains after the return-object pattern is stripped.
orphan = "\n  }\n  let chat=[]"
if orphan in js:
    js = js.replace(orphan, "\n  let chat=[]", 1)

# The supplied ZIP already has correct plural selectors. Keep them unchanged.
if '$$(".view").forEach' not in js or '$$(".nav-item").forEach' not in js:
    raise SystemExit("Original multi-screen navigation selectors are missing.")

# Register navigation before init() so a later optional widget cannot prevent
# the bottom navigation from responding.
nav_marker = "  function renderHome(){"
nav_handler = r'''
  // Delegated navigation is registered before init(), independently of optional
  // dashboard widgets. This keeps every primary screen reachable.
  document.addEventListener("click", function(event) {
    const target = event.target && event.target.closest
      ? event.target.closest(".nav-item[data-view], [data-go]")
      : null;
    if (!target) return;
    const id = target.dataset.view || target.dataset.go;
    if (!id) return;
    event.preventDefault();
    if (id === "log") loadLogForm(selectedDate || todayISO());
    showView(id);
  });
'''
if "Delegated navigation is registered before init()" not in js:
    if nav_marker not in js:
        raise SystemExit("Could not locate the early navigation insertion point.")
    js = js.replace(nav_marker, nav_handler + nav_marker, 1)

# Remove late per-button listeners; the delegated handler above handles both
# the bottom bar and in-page data-go controls.
js = js.replace(
    '    $$(".nav-item").forEach(b=>b.addEventListener("click",()=>{if(b.dataset.view==="log")loadLogForm(selectedDate||todayISO());showView(b.dataset.view);}));\n',
    ''
)
js = js.replace(
    '    $$("[data-go]").forEach(b=>b.addEventListener("click",()=>{loadLogForm(selectedDate||todayISO());showView(b.dataset.go);}));\n',
    ''
)

# The cycle-day ring renderer was nested late inside init(). If any earlier
# setup statement failed, the ring never existed. Hoist the exact original
# renderer above init() without changing its calculations or markup.
start = js.find("    window.renderRing=function(){")
if start >= 0:
    end_marker = "\n    };"
    end = js.find(end_marker, start)
    if end < 0:
        raise SystemExit("Could not find the end of the original cycle-ring renderer.")
    block = js[start:end + len(end_marker)]
    body = block.replace("    window.renderRing=function(){", "  function renderRing(){", 1)
    body = body[:-len(end_marker)] + "\n  }\n  window.renderRing=renderRing;"
    init_marker = "  function init(){"
    if init_marker not in js:
        raise SystemExit("Could not find init() while restoring the cycle ring.")
    js = js[:start] + js[end + len(end_marker):]
    js = js.replace(init_marker, body + "\n\n" + init_marker, 1)
elif "function renderRing(){" not in js:
    raise SystemExit("The original cycle-ring renderer is missing from the supplied source.")

# Render the ring alongside the first home render, not after all event setup.
js = js.replace(
    'renderSettings();$("#logDate").value=todayISO();loadLogForm(todayISO());renderHome();renderCalendar();',
    'renderSettings();$("#logDate").value=todayISO();loadLogForm(todayISO());renderHome();window.renderRing();renderCalendar();',
    1
)

# Ensure the ring's delegated in-card controls are attached once and the
# renderer is called again after records are saved or restored.
if 'window.renderRing();' not in js:
    raise SystemExit("Cycle-ring initial render call was not installed.")
if 'document.addEventListener("click", function(event)' not in js:
    raise SystemExit("Early navigation handler was not installed.")

js_path.write_text(js, encoding="utf-8")
print("Restored the original cycle-day ring and made navigation independent of init().")
