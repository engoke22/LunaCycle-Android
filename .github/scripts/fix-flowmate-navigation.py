from pathlib import Path

root = Path("app/src/main/assets/www")
js_path = root / "app.js"
js = js_path.read_text(encoding="utf-8")

anchor = """  function showView(id){
    if(!$("#"+id))id="home";
    $$(".view").forEach(v=>v.classList.toggle("active",v.id===id));
    $$(".nav-item").forEach(b=>b.classList.toggle("active",b.dataset.view===id));
    if(id==="calendar")renderCalendar();
    if(id==="insights")renderInsights();
    if(id==="home")renderHome();
    if(id==="settings")renderSettings();
    if(id==="home")syncQuickCheckin();
    if(id==="log" && !$("#logDate").value)$("#logDate").value=selectedDate||todayISO();
    window.scrollTo({top:0,behavior:"smooth"});
    location.hash=id;
  }"""
replacement = anchor + """
  // Keep navigation available even if an optional startup widget fails.
  window.flowMateNavigate = showView;
  document.addEventListener("click", function(event) {
    const target = event.target && event.target.closest
      ? event.target.closest(".nav-item[data-view], [data-go]")
      : null;
    if (!target || window.__flowMateNavBound) return;
    const id = target.dataset.view || target.dataset.go;
    if (!id) return;
    event.preventDefault();
    if (id === "log") loadLogForm(selectedDate || todayISO());
    showView(id);
  }, true);"""
if "window.flowMateNavigate = showView;" not in js:
    if anchor not in js:
        raise SystemExit("showView block not found; stopping rather than applying a blind patch")
    js = js.replace(anchor, replacement, 1)

nav = '$$(".nav-item").forEach(b=>b.addEventListener("click",()=>{if(b.dataset.view==="log")loadLogForm(selectedDate||todayISO());showView(b.dataset.view);}));'
if "window.__flowMateNavBound = true;" not in js:
    if nav not in js:
        raise SystemExit("navigation binding block not found")
    js = js.replace(nav, 'window.__flowMateNavBound = true;\n    ' + nav, 1)
js_path.write_text(js, encoding="utf-8")

css_path = root / "styles.css"
css = css_path.read_text(encoding="utf-8")
css += """
/* Flow Mate polish: restore the green cycle marker and improve compact layouts */
.df{fill:#65a982!important}
.ring-card svg .df{fill:#65a982!important}
#homeRing{display:block!important;visibility:visible!important;min-height:1px}
#homeRing .ring-card{max-width:330px;margin:18px auto 8px}
#homeRing .ring-mid{background:radial-gradient(circle at 35% 25%,#8b6388,#55304f)}
#homeRing .stat3>div:first-child i{background:#e1f0e5!important;color:#397a50}
#homeRing .stat3>div:nth-child(2) i{background:#fdeccb!important;color:#986b19}
#homeRing .stat3>div:nth-child(3) i{background:#e3dbfb!important;color:#62529b}
#homeRing .wk.on{background:#e2f1e7;color:#397a50}
#homeRing .ring-cta{background:linear-gradient(135deg,#8b5a83,#60365b)}
#homeRing .tiles{grid-template-columns:repeat(2,minmax(0,1fr))}
#homeRing .tile{min-width:0;padding:48px 14px 15px}
#homeRing .tile.t2{background:#e2f1e7}
.settings-panel{display:grid;gap:0;padding:14px 18px 18px}
.settings-panel .setting-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(105px,34%);align-items:center;padding:14px 0;border-bottom:1px solid var(--line)}
.settings-panel .setting-row:last-child{border-bottom:0}
.settings-panel .setting-row>div{min-width:0}
.settings-panel .setting-row select,.settings-panel .setting-row input{width:100%;max-width:100%;min-width:0}
.profile-panel{padding:18px}
.form-panel .row2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.form-panel .row2 label{display:grid;grid-template-columns:minmax(0,1fr);gap:7px;min-width:0}
.form-panel .row2 input{width:100%;min-width:0}
@media(max-width:390px){
  #homeRing .ring-card{max-width:290px}
  .settings-panel .setting-row{grid-template-columns:minmax(0,1fr) minmax(95px,38%);gap:10px}
  .form-panel .row2{gap:9px}
}
"""
css_path.write_text(css, encoding="utf-8")
print("Navigation fallback and UI refinements applied.")
