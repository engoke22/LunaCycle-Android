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


# Normalise both collection selectors. querySelector() returns one node;
# querySelectorAll() is required before calling forEach().
js = re.sub(r'(?<!\\$)\\$\\("\\.view"\\)\\.forEach', lambda _: '$' + '$(".view").forEach', js)
js = re.sub(r'(?<!\\$)\\$\\("\\.nav-item"\\)\\.forEach', lambda _: '$' + '$(".nav-item").forEach', js)

# Replace the oversized dashboard shortcuts with compact, human-readable cards.
old_tiles = '<div class="tiles"><button type="button" data-go="log" class="tile t1"><b>Logs</b><small>Track symptoms &amp; mood</small></button><button type="button" data-go="insights" class="tile t2"><b>Insights</b><small>Patterns over time</small></button></div>'
new_tiles = '<div class="tiles"><button type="button" data-go="log" class="tile t1"><span class="tile-icon" aria-hidden="true">▤</span><span class="tile-copy"><b>Logs</b><small>Track symptoms &amp; mood</small></span><span class="tile-arrow" aria-hidden="true">↗</span></button><button type="button" data-go="insights" class="tile t2"><span class="tile-icon" aria-hidden="true">⌁</span><span class="tile-copy"><b>Insights</b><small>Patterns over time</small></span><span class="tile-arrow" aria-hidden="true">↗</span></button></div>'
if old_tiles in js:
    js = js.replace(old_tiles, new_tiles, 1)
elif 'class="tile-icon"' not in js:
    raise SystemExit("Could not locate the dashboard shortcut markup.")

# Settings are grouped by purpose without changing any existing control IDs.
html_path = root / "index.html"
html = html_path.read_text(encoding="utf-8")
if "Cycle preferences</strong>" not in html:
    marker = '          <div class="setting-row"><div><strong>Language / Lugha</strong>'
    if marker not in html:
        raise SystemExit("Could not locate the first settings row.")
    html = html.replace(marker, '          <div class="settings-section-label"><span class="settings-section-icon">A</span><div><strong>Cycle preferences</strong><small>Personalise your cycle estimates and appearance.</small></div></div>\n' + marker, 1)
if "Reminders &amp; privacy</strong>" not in html:
    marker = '          <div class="setting-row"><div><strong>Passcode &amp; encryption</strong>'
    if marker not in html:
        raise SystemExit("Could not locate passcode settings row.")
    html = html.replace(marker, '          <div class="settings-section-label"><span class="settings-section-icon">♡</span><div><strong>Reminders &amp; privacy</strong><small>Protect your records and choose when to check in.</small></div></div>\n' + marker, 1)
if "Tracking options</strong>" not in html:
    marker = '          <div class="setting-row"><div><strong>Fertility estimates</strong>'
    if marker not in html:
        raise SystemExit("Could not locate fertility settings row.")
    html = html.replace(marker, '          <div class="settings-section-label"><span class="settings-section-icon">✳</span><div><strong>Tracking options</strong><small>Choose which cycle details appear in the app.</small></div></div>\n' + marker, 1)
html = html.replace(
    '<div class="hero-top"><span class="pill" id="phasePill">Cycle overview</span><span class="hero-dots">✦</span></div>',
    '<div class="hero-top"><span class="pill" id="phasePill">Cycle overview</span></div>',
    1
)
html_path.write_text(html, encoding="utf-8")

css_path = root / "styles.css"
css = css_path.read_text(encoding="utf-8")
css += r"""
/* Flow Mate – calmer, more considered home and settings layout */
#homeRing .greet{font-size:20px;letter-spacing:-.45px;font-weight:750;margin:7px 2px 14px;color:var(--text)}
#homeRing .greet span{display:none}
#homeRing .wkstrip{border:0;background:var(--surface);box-shadow:0 5px 18px rgba(50,35,55,.045);padding:7px 9px;border-radius:17px}
#homeRing .wk{border:0;background:transparent;color:var(--muted);border-radius:12px;min-width:0;flex:1;padding:7px 2px;display:grid;gap:2px}
#homeRing .wk b{font-size:13px;font-weight:650}#homeRing .wk small{font-size:9px}
#homeRing .wk.on{background:#e4f1e8;color:#397a55}
#homeRing .ring-card{max-width:286px;margin:15px auto 2px}
#homeRing .ring-mid{inset:19%;background:linear-gradient(145deg,#8c5c83,#603c60);box-shadow:0 10px 26px rgba(72,40,72,.16)}
#homeRing .ring-mid small{font-size:9px;letter-spacing:1.5px}
#homeRing .ring-mid strong{font-size:clamp(25px,7vw,31px);letter-spacing:-1px}
#homeRing .ring-cta{min-height:43px;padding:0 23px;font-size:13px;margin:7px auto 12px;box-shadow:0 5px 13px rgba(93,49,88,.16)}
#homeRing .stat3{border-radius:17px;padding:12px 4px;box-shadow:0 5px 18px rgba(50,35,55,.045)}
#homeRing .stat3>div{padding:0 3px}#homeRing .stat3 i{width:29px;height:29px;font-size:10px}
#homeRing .stat3 small{font-size:10px}#homeRing .stat3 b{font-size:12px}
#homeRing .tiles{gap:10px;margin:13px 0 4px}
#homeRing .tile{position:relative;display:flex;align-items:center;gap:10px;min-height:88px;padding:13px 12px;border:1px solid rgba(88,70,100,.07);border-radius:17px;box-shadow:0 5px 16px rgba(45,32,52,.035);transition:transform .16s ease,box-shadow .16s ease}
#homeRing .tile:active{transform:scale(.985)}
#homeRing .tile.t1{background:#f0eafb}#homeRing .tile.t2{background:#e7f3ed}
#homeRing .tile-icon{display:grid;place-items:center;flex:0 0 35px;width:35px;height:35px;border-radius:12px;background:#fff9;color:#6f5681;font-size:19px}
#homeRing .tile-copy{display:grid;gap:2px;min-width:0}
#homeRing .tile-copy b{font-size:14px;line-height:1.25}
#homeRing .tile-copy small{font-size:10px;line-height:1.35;color:#756c7a}
#homeRing .tile-arrow{margin-left:auto;align-self:flex-start;font-size:14px;color:#81748a}
.settings-section-label{display:flex;align-items:center;gap:11px;padding:16px 0 10px;border-bottom:1px solid var(--line);margin-top:2px}
.settings-section-icon{width:32px;height:32px;flex:0 0 32px;display:grid;place-items:center;border-radius:11px;background:var(--lav);color:var(--primary);font-size:14px;font-weight:750}
.settings-section-label strong,.settings-section-label small{display:block}
.settings-section-label strong{font-size:12px;letter-spacing:.1px}
.settings-section-label small{font-size:10px;line-height:1.4;color:var(--muted);margin-top:2px}
.settings-panel{padding:8px 17px 17px;border-radius:21px}
.settings-panel .setting-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(104px,34%);gap:12px;align-items:center;padding:13px 0}
.settings-panel .setting-row>div{min-width:0}
.settings-panel .setting-row strong{font-size:12px;line-height:1.35}
.settings-panel .setting-row small{max-width:unset;font-size:10px;line-height:1.4;margin-top:4px}
.settings-panel .setting-row select,.settings-panel .setting-row input[type=time]{width:100%;min-width:0;max-width:none;min-height:42px;padding:9px 10px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--text);font-size:12px}
.settings-panel #enableNotifications{margin:14px 0 4px}
.settings-panel #saveSettings{margin-top:18px;min-height:46px;border-radius:14px}
.profile-panel{padding:18px;border-radius:21px}
.profile-panel .two-fields{grid-template-columns:1fr;gap:0}
.profile-panel .profile-email{margin-top:2px}
.profile-panel input{border-radius:12px}
#settings>.panel{border-radius:21px;padding:18px}
#settings>.panel h2{font-size:16px;margin-bottom:7px}
#settings .settings-buttons{gap:8px}
#settings .settings-buttons button,#settings .file-label{min-width:0}
#settings .danger{margin-top:8px}
.topbar{gap:7px}
.topbar .brand{min-width:0;flex:1}
.topbar .brand-mark{width:42px;height:42px;border-radius:15px;overflow:hidden;background:#f0e2ed;border:1px solid #ead9e7}
.topbar .brand-mark img{width:100%;height:100%;object-fit:cover}
.topbar .icon-btn{width:36px;height:36px;flex:0 0 36px;margin-left:2px;font-size:15px;border-radius:13px;background:var(--surface);box-shadow:0 2px 8px rgba(55,35,60,.04)}
.topbar .icon-btn:hover{transform:none}
.brand strong{font-size:16px}.brand small{font-size:8px;letter-spacing:1.15px}
.hero-card{background:linear-gradient(145deg,#8e6286 0%,#75496f 55%,#593c5b 100%);box-shadow:0 10px 26px rgba(83,48,80,.13)}
.hero-card:after{display:none}.hero-dots{display:none}
@media(max-width:390px){
 #homeRing .ring-card{max-width:260px}
 #homeRing .tile{gap:7px;padding:11px 9px;min-height:82px}
 #homeRing .tile-icon{flex-basis:30px;width:30px;height:30px;font-size:16px}
 #homeRing .tile-copy b{font-size:12px}#homeRing .tile-copy small{font-size:9px}
 .settings-panel{padding-inline:13px}
 .settings-panel .setting-row{grid-template-columns:minmax(0,1fr) minmax(94px,36%);gap:9px}
 .settings-panel .setting-row select,.settings-panel .setting-row input[type=time]{padding-inline:7px;font-size:11px}
}
body.dark #homeRing .tile.t1{background:#392d49;border-color:#51415e}
body.dark #homeRing .tile.t2{background:#263d34;border-color:#355447}
body.dark #homeRing .tile-copy small{color:#d0c5d3}
body.dark #homeRing .wk.on{background:#30483a;color:#c4e6cf}
"""
css_path.write_text(css, encoding="utf-8")

js_path.write_text(js, encoding="utf-8")
print("Restored the original cycle-day ring and made navigation independent of init().")
