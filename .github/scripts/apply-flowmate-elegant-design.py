from pathlib import Path
import re

root = Path("app/src/main/assets/www")
html_path = root / "index.html"
js_path = root / "app.js"
css_path = root / "styles.css"

html = html_path.read_text(encoding="utf-8")
js = js_path.read_text(encoding="utf-8")
css = css_path.read_text(encoding="utf-8")

# A real welcome: date, time-aware greeting and useful context.
welcome = '''<div class="welcome-row welcome-header">
          <div class="welcome-copy">
            <p class="eyebrow" id="todayLabel">YOUR PERSONAL CYCLE SPACE</p>
            <h1 id="welcomeGreeting">Good afternoon</h1>
            <p class="muted" id="welcomeMessage">Here’s your cycle at a glance.</p>
          </div>
        </div>'''
html, count = re.subn(
    r'<div class="welcome-row">.*?</div>\s*</div>',
    lambda _: welcome, html, count=1, flags=re.S
)
if count != 1:
    raise SystemExit("Could not locate the original Home welcome block.")

html = re.sub(r'(<button id="themeToggle"[^>]*>).*?(</button>)', r'\1Aa\2', html, count=1, flags=re.S)
html = re.sub(r'(<button id="privacyBtn"[^>]*>).*?(</button>)', r'\1i\2', html, count=1, flags=re.S)
html = re.sub(r'(<button id="askFab"[^>]*>).*?(</button>)', r'\1?\2', html, count=1, flags=re.S)

# Welcoming first-run introduction; all original profile controls stay in place.
html = html.replace("Meet your rhythm, gently.", "Welcome to Flow Mate")
html = html.replace(
    "Flow Mate helps you keep a private record of periods, symptoms and patterns. Your estimates are guides, not diagnoses.",
    "A private place to record your cycle, notice changes and understand your own patterns. Your estimates are guides, not diagnoses."
)
html = html.replace("Start with a recent period date.", "Record the first day of your most recent period.")
html = html.replace("Record only what feels useful.", "Add symptoms, mood or notes whenever it helps.")
html = html.replace("Export a backup to keep your history safe.", "Revisit your calendar and insights as your history grows.")
html = html.replace(">Get started</button>", ">Start tracking</button>")
html = html.replace("Control your data and experience.", "Make Flow Mate feel right for the way you track.")

# Remove the earlier temporary heading treatment before adding the final grouped cards.
for old_heading in [
    '          <div class="settings-section-label"><span class="settings-section-icon">A</span><div><strong>Cycle preferences</strong><small>Personalise your cycle estimates and appearance.</small></div></div>\\n',
    '          <div class="settings-section-label"><span class="settings-section-icon">♡</span><div><strong>Reminders &amp; privacy</strong><small>Protect your records and choose when to check in.</small></div></div>\\n',
    '          <div class="settings-section-label"><span class="settings-section-icon">✳</span><div><strong>Tracking options</strong><small>Choose which cycle details appear in the app.</small></div></div>\\n'
]:
    html = html.replace(old_heading, "")

# Divide the existing Settings controls into clear groups without changing any IDs.
if "settings-group-heading" not in html:
    markers = [
        ('          <div class="setting-row"><div><strong>Language / Lugha</strong>',
         '<div class="settings-group"><div class="settings-group-heading"><span class="group-index">01</span><div><strong>Cycle &amp; appearance</strong><small>Set the details Flow Mate uses for your cycle view.</small></div></div>\n'),
        ('          <div class="setting-row"><div><strong>Passcode &amp; encryption</strong>',
         '</div><div class="settings-group"><div class="settings-group-heading"><span class="group-index">02</span><div><strong>Privacy &amp; reminders</strong><small>Keep your information protected and choose a reminder time.</small></div></div>\n'),
        ('          <div class="setting-row"><div><strong>Fertility estimates</strong>',
         '</div><div class="settings-group"><div class="settings-group-heading"><span class="group-index">03</span><div><strong>Tracking options</strong><small>Choose which cycle information appears in your app.</small></div></div>\n'),
        ('          <button id="saveSettings" class="primary full">Save preferences</button>',
         '          </div>\n          <button id="saveSettings" class="primary full">Save preferences</button>')
    ]
    for marker, replacement in markers:
        if marker not in html:
            raise SystemExit("Could not organise Settings: missing " + marker[:70])
        html = html.replace(marker, replacement, 1)

html = html.replace("LunaCycle", "Flow Mate").replace("Lunar AI assistant", "Flow Mate assistant")
html = html.replace("Tell me a moon fact", "How does my cycle work?")
html = html.replace('id="moonLine"', 'id="assistantHint"')
html_path.write_text(html, encoding="utf-8")

# Time-aware greeting; cycle estimates and record calculations remain unchanged.
old_date = '$("#todayLabel").textContent=new Date().toLocaleDateString(undefined,{weekday:"long",month:"long",day:"numeric"}).toUpperCase();'
new_date = '''$("#todayLabel").textContent=new Intl.DateTimeFormat(undefined,{weekday:"long",day:"numeric",month:"long"}).format(new Date());
    const hour=new Date().getHours();
    const greeting=hour<12?"Good morning":hour<18?"Good afternoon":"Good evening";
    const preferredName=String(prefs.profileName||"").trim();
    $("#welcomeGreeting").textContent=preferredName?greeting+", "+preferredName:greeting;
    $("#welcomeMessage").textContent="Here’s your cycle at a glance.";'''
if old_date not in js:
    raise SystemExit("Could not locate renderHome date line.")
js = js.replace(old_date, new_date, 1)

# The heading now greets the user; the calendar strip no longer repeats the greeting.
js = re.sub(
    r'      const hr=new Date\(\)\.getHours\(\),greet=hr<12\?"Good morning":hr<18\?"Good afternoon":"Good evening";\s*',
    '', js, count=1
)
js = re.sub(
    r'box\.innerHTML=\x60<p class="greet">.*?</p><div class="wkstrip">\$\{strip\}</div>\x60;',
    'box.innerHTML=' + chr(96) + '<div class="wkstrip">' + chr(36) + '{strip}</div>' + chr(96) + ';',
    js, count=1, flags=re.S
)
ring_inner = '<div class="ring-mid"><small>' + chr(36) + '{label}</small><strong>' + chr(36) + '{big}</strong><span class="ring-caption">CURRENT CYCLE</span></div>'
js = re.sub(
    r'<div class="ring-mid"><small>\$\{label\}</small><strong>\$\{big\}</strong><em>.*?</em></div>',
    lambda _: ring_inner, js, count=1
)

# Simple typographic symbols for controls; no moon/sun icon switching.
js = re.sub(
    r'\$\("#themeToggle"\)\.textContent=prefs\.theme==="dark"\?"[^"]*":"[^"]*";',
    '$("#themeToggle").textContent="Aa";', js, count=1
)
js = js.replace('$("#askFab").textContent="✦"', '$("#askFab").textContent="?"')
js = js.replace('$("#askFab").textContent="◉"', '$("#askFab").textContent="?"')
js = js.replace('$("#assistantHint").textContent="Here to help you understand your cycle."; ', '$("#assistantHint").textContent="Ask about your cycle, symptoms or the app."; ')
js = js.replace("🌡️ BBT shift detected.", "BBT shift detected.")
js = js.replace("Please try again in a moment. 🌙", "Please try again in a moment.")
js = js.replace("Everything else in Flow Mate works offline. 🌙", "Everything else in Flow Mate works offline.")
js = js.replace("LunaCycle", "Flow Mate").replace("Lunar AI assistant", "Flow Mate assistant")
js = js.replace("Tell me a moon fact", "How does my cycle work?")

for glyph in ["☾", "☽", "🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘", "🌙", "🌡️", "🌡"]:
    js = js.replace(glyph, "")
if "function moon()" in js or "const MOONS" in js:
    raise SystemExit("A moon helper remained in the application script.")
if "moonLine" in js:
    js = js.replace("moonLine", "assistantHint")
js_path.write_text(js, encoding="utf-8")

# Restrained plum, dusty rose and sage: smaller cards, purposeful spacing and legible controls.
css += r"""
/* Flow Mate – refined, human-paced interface */
:root{--bg:#faf7f9;--surface:#fffdfd;--surface2:#f2eaf0;--text:#332536;--muted:#817481;--line:#e9dfe8;--primary:#714b68;--primary-dark:#57364f;--lav:#eee6f0;--rose:#f3e1e8;--peach:#f6e9df;--green:#dcece2;--shadow:0 5px 18px rgba(48,32,50,.045)}
body{font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;letter-spacing:0}
.app-shell{max-width:720px}
.topbar{height:66px;padding:0 16px;background:rgba(250,247,249,.96);backdrop-filter:blur(12px);box-shadow:none}
.brand{gap:9px}.brand-mark{width:42px;height:42px;border-radius:13px;overflow:hidden;background:#72516a}
.brand-mark img{width:100%;height:100%;object-fit:cover}
.brand strong{font-size:16px;font-weight:750;letter-spacing:-.35px}.brand small{font-size:8px;letter-spacing:1.3px}
.topbar .icon-btn{width:36px;height:36px;flex:0 0 36px;margin-left:5px;border-radius:12px;font-size:13px;font-weight:750;border:1px solid var(--line);background:var(--surface);box-shadow:none}
.topbar .icon-btn:hover{transform:none;background:var(--surface2)}
.view{padding:22px 16px 30px}
.welcome-header{display:block;margin:5px 2px 21px}
.welcome-copy .eyebrow{font-size:10px;letter-spacing:1.15px;font-weight:700;margin-bottom:8px;color:var(--muted)}
.welcome-copy h1{font-size:clamp(29px,7vw,35px);font-weight:720;line-height:1.14;letter-spacing:-1.2px;margin:0 0 7px;color:var(--text)}
.welcome-copy .muted{font-size:14px;line-height:1.45;color:var(--muted)}
.page-title{margin:3px 1px 19px}.page-title h1{font-size:29px;letter-spacing:-.9px;font-weight:720}
.page-title .eyebrow{letter-spacing:1.15px;font-size:10px}.page-title .muted{font-size:13px;line-height:1.5}
.panel{border-radius:17px;padding:16px;border:1px solid var(--line);box-shadow:none;background:var(--surface)}
.hero-card{border-radius:18px;padding:18px;color:#fff;background:#694763;box-shadow:none}
.hero-card:after{display:none}.hero-number{font-size:39px;letter-spacing:-1.4px;font-weight:720}
.hero-copy{font-size:13px;line-height:1.5}.hero-label{font-size:10px;letter-spacing:1.35px}
.pill{font-size:10px;letter-spacing:.1px;border-radius:8px}.hero-dots{display:none}.hero-track{height:4px}.hero-foot{font-size:11px}
#homeRing{margin-top:0}
#homeRing .wkstrip{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;padding:6px;background:var(--surface);border:1px solid var(--line);border-radius:15px;box-shadow:none}
#homeRing .wk{min-width:0;display:grid;gap:3px;align-content:center;padding:7px 2px;border:0;border-radius:10px;background:transparent;color:var(--muted)}
#homeRing .wk b{font-size:13px;font-weight:650}#homeRing .wk small{font-size:9px}
#homeRing .wk.on{background:#e4efe7;color:#3d7757}
#homeRing .ring-card{max-width:270px;margin:14px auto 5px}#homeRing .ring-card svg{width:100%;height:auto}
#homeRing .ring-mid{inset:20%;background:#674761;box-shadow:none;border:5px solid rgba(255,255,255,.12)}
#homeRing .ring-mid small{font-size:9px;letter-spacing:1.3px;font-weight:750}
#homeRing .ring-mid strong{font-size:clamp(26px,7vw,32px);font-weight:750;letter-spacing:-.8px}
#homeRing .ring-caption{font-size:8px;letter-spacing:1.25px;font-weight:650;opacity:.82;margin-top:4px}
#homeRing .dp{fill:#c87591}#homeRing .df{fill:#6eaa87}#homeRing .do{fill:#c59b59}#homeRing .dn{fill:#ded5df}
#homeRing .dt{fill:#fff;stroke:#674761;stroke-width:3}
#homeRing .ring-cta{min-height:43px;border-radius:12px;padding:0 23px;margin:7px auto 12px;background:var(--primary);font-size:13px;font-weight:700;box-shadow:none}
#homeRing .stat3{grid-template-columns:repeat(3,minmax(0,1fr));gap:0;padding:12px 3px;border:1px solid var(--line);border-radius:15px;box-shadow:none;background:var(--surface)}
#homeRing .stat3>div{padding:0 4px;min-width:0}#homeRing .stat3>div+div{border-left:1px solid var(--line)}
#homeRing .stat3 i{width:25px;height:25px;font-size:9px}#homeRing .stat3 small{font-size:10px;line-height:1.3;color:var(--muted)}
#homeRing .stat3 b{font-size:12px;color:var(--text);font-weight:700}
#homeRing .tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:13px 0 5px}
#homeRing .tile{display:flex;align-items:center;gap:9px;position:relative;min-height:74px;padding:11px 10px;border:1px solid var(--line);border-radius:15px;box-shadow:none}
#homeRing .tile.t1{background:#f1ebf4}#homeRing .tile.t2{background:#e9f2ec}
#homeRing .tile-icon{display:grid;place-items:center;flex:0 0 30px;width:30px;height:30px;border-radius:10px;background:rgba(255,255,255,.72);color:var(--primary);font-size:16px}
#homeRing .tile-copy{display:grid;gap:2px;min-width:0}
#homeRing .tile-copy b{font-size:12px;line-height:1.25;font-weight:720}
#homeRing .tile-copy small{font-size:9px;line-height:1.3;color:#756b78}
#homeRing .tile-arrow{font-size:12px;color:#8c7c8d;margin-left:auto}
.same-card{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:15px 0;padding:15px;border:1px solid var(--line);border-radius:16px;background:var(--surface)}
.same-card strong{font-size:13px}.same-card small{font-size:11px;line-height:1.4}
.same-card button{flex:0 0 auto;min-width:116px;min-height:38px;padding:8px 12px;border-radius:10px;font-size:11px}
.section-heading{margin:24px 1px 11px}.section-heading h2{font-size:19px;letter-spacing:-.45px}
.section-heading .eyebrow{font-size:10px;letter-spacing:1.25px}
.mini-checkin{padding:15px;border-radius:17px}.mini-checkin>label,.mini-checkin-foot>label{font-size:12px}
.mini-checkin select{border-radius:11px;background:#fff;color:var(--text);border-color:var(--line);font-size:12px}
.mini-symptoms{gap:7px}.mini-symptoms button{border-radius:10px;padding:8px 11px;font-size:11px}
.mini-checkin-foot{grid-template-columns:minmax(0,1fr) auto;gap:10px}.mini-checkin-foot .primary{min-width:118px}
.quick-grid{gap:9px}.quick-card{border-radius:15px;padding:13px 11px;box-shadow:none}
.quick-card strong{font-size:12px;font-weight:700}.quick-card small{font-size:10px}
.quick-icon{width:31px;height:31px;border-radius:10px;font-size:17px}
.insight-card{gap:11px;margin-top:16px;padding:14px;border:1px solid var(--line);border-radius:16px;background:#f2ebf2}
.insight-icon{width:30px;height:30px;border-radius:9px;font-size:15px}
.insight-card .eyebrow{font-size:10px;letter-spacing:1.2px}
.insight-card p:last-child{font-size:12px;line-height:1.5}
.disclaimer{font-size:11px;line-height:1.55}
.primary,.secondary,.danger{border-radius:11px;min-height:43px;font-size:12px;box-shadow:none}
.primary{background:var(--primary);box-shadow:none}
.secondary{background:#f1eaf1;border:1px solid #e6dbe6;color:var(--primary)}
.bottom-nav{width:100%;max-width:720px;padding:8px 8px calc(8px + env(safe-area-inset-bottom));background:rgba(255,253,253,.97);border-top:1px solid var(--line);box-shadow:0 -4px 16px rgba(48,32,50,.035);backdrop-filter:blur(14px)}
.nav-item{gap:3px;min-height:45px;color:#8d8290}.nav-item span{font-size:20px;line-height:1.1}
.nav-item small{font-size:9px;font-weight:650;letter-spacing:.1px}
.nav-item.active:not(.log-nav){background:#f2ebf2;border-radius:11px;color:var(--primary)}
.nav-item.log-nav span{width:35px;height:32px;border-radius:11px;background:var(--primary);font-size:22px;box-shadow:none;margin-top:-6px}
.fab{width:48px;height:48px;right:14px;bottom:calc(88px + env(safe-area-inset-bottom,0px));border-radius:15px;background:var(--primary);box-shadow:0 5px 14px rgba(75,48,72,.18);font-size:20px;color:#fff}
.chatbox{border-radius:17px;box-shadow:0 12px 38px rgba(40,25,42,.18)}
.settings-panel{display:grid;gap:11px;padding:0;border:0;background:transparent;box-shadow:none}
.settings-group{padding:14px 15px 7px;border:1px solid var(--line);border-radius:16px;background:var(--surface)}
.settings-group-heading{display:flex;align-items:center;gap:10px;padding:0 0 12px;border-bottom:1px solid var(--line);margin-bottom:2px}
.settings-group-heading>div{min-width:0;display:grid;gap:2px}
.settings-group-heading strong{font-size:13px;font-weight:720}
.settings-group-heading small{font-size:10px;color:var(--muted);line-height:1.4}
.group-index{width:29px;height:29px;flex:0 0 29px;display:grid;place-items:center;border-radius:9px;background:var(--lav);color:var(--primary);font-size:10px;font-weight:750}
.settings-group .setting-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(104px,34%);align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.settings-group .setting-row:last-child{border-bottom:0}
.settings-group .setting-row>div{min-width:0}
.settings-group .setting-row strong{font-size:12px;line-height:1.35}
.settings-group .setting-row small{font-size:10px;color:var(--muted);line-height:1.4;max-width:none;margin-top:4px}
.settings-group .setting-row select,.settings-group .setting-row input[type=time]{width:100%;min-width:0;max-width:none;min-height:41px;margin:0;padding:8px 9px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--text);font-size:11px}
.settings-group #enableNotifications{margin:13px 0 4px;min-height:41px}
.settings-group p.tiny{font-size:10px;line-height:1.45}
.settings-panel>#saveSettings{margin:0 0 1px;min-height:46px;border-radius:12px}
.profile-panel{padding:16px;border-radius:16px}
.profile-panel .profile-fields{grid-template-columns:1fr 1fr;gap:11px}
.profile-panel label{font-size:11px;font-weight:700}
.profile-panel input{display:block;width:100%;min-width:0;margin-top:6px;padding:10px 11px;min-height:41px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--text)}
.profile-panel .profile-email{margin-top:3px}
#settings>.panel{padding:16px;border-radius:16px;box-shadow:none}
#settings>.panel h2{font-size:16px;font-weight:720}
#settings .settings-buttons{gap:8px}
#settings .settings-buttons button,#settings .file-label{min-width:0}
#settings .danger{margin-top:6px}
.form-panel{padding:16px;border-radius:17px}
.form-panel>label,.two-fields>label{font-size:12px}
.form-panel input[type=date],.form-panel select,.form-panel textarea,.two-fields select,.setting-row select{border-radius:10px;background:#fff;border-color:var(--line);font-size:12px}
.form-panel .row2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:start;margin:14px 0}
.form-panel .row2>label{display:grid;grid-template-columns:minmax(0,1fr);gap:6px;min-width:0;margin:0;font-size:12px;font-weight:700}
.form-panel .row2 input{width:100%;min-width:0;margin-top:0;padding:10px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--text);min-height:42px}
.form-panel #meds{width:100%;min-height:42px;margin-top:6px;padding:10px 11px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--text)}
.form-panel textarea{min-height:90px}
.metric-card{border-radius:15px;box-shadow:none;padding:13px}.metric-card strong{font-size:24px}
@media(max-width:430px){
 .view{padding-left:13px;padding-right:13px}.topbar{padding-left:13px;padding-right:13px}
 .brand small{font-size:7px}.same-card{align-items:flex-start}
 .same-card button{min-width:108px;max-width:42%;white-space:normal}
 .profile-panel .profile-fields{grid-template-columns:1fr}
 .settings-group{padding-left:12px;padding-right:12px}
 .settings-group .setting-row{grid-template-columns:minmax(0,1fr) minmax(92px,36%);gap:9px}
 .settings-group .setting-row select,.settings-group .setting-row input[type=time]{padding-left:7px;padding-right:7px;font-size:10px}
 #homeRing .ring-card{max-width:255px}
 #homeRing .tile{gap:7px;padding:10px 8px;min-height:70px}
 #homeRing .tile-icon{flex-basis:27px;width:27px;height:27px;font-size:14px}
 #homeRing .tile-copy b{font-size:11px}#homeRing .tile-copy small{font-size:8.5px}
 .mini-checkin-foot{grid-template-columns:1fr}.mini-checkin-foot .primary{width:100%}
}
body.dark .topbar,body.dark .bottom-nav{background:rgba(33,24,37,.97)}
body.dark .secondary{background:#342a37;border-color:#4a3b4d}
body.dark .mini-checkin select,body.dark .settings-group .setting-row select,body.dark .profile-panel input,
body.dark .form-panel input,body.dark .form-panel select,body.dark .form-panel textarea,body.dark .form-panel #meds{background:#241c28;color:var(--text);border-color:var(--line)}
body.dark .settings-group{background:var(--surface)}
body.dark .settings-group .setting-row select,body.dark .settings-group .setting-row input[type=time]{background:#241c28;color:var(--text)}
body.dark .nav-item.active:not(.log-nav){background:#392c3d}
body.dark #homeRing .wk.on{background:#30483a;color:#c6e3cf}
body.dark #homeRing .tile.t1{background:#342a3d;border-color:#514054}
body.dark #homeRing .tile.t2{background:#263a32;border-color:#385445}
body.dark #homeRing .tile-copy small{color:#d0c3d1}
"""
css_path.write_text(css, encoding="utf-8")

# A quiet portrait mark for app, splash and launcher: no emoji, heart or moon.
svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
<rect width="128" height="128" rx="30" fill="#6b4964"/>
<circle cx="64" cy="58" r="48" fill="#866982"/>
<path d="M17 122c4-23 19-36 47-36s43 13 47 36H17z" fill="#ead8e3"/>
<path d="M50 78h28v18H50z" fill="#e9cedb"/>
<path d="M39 52c0-23 10-36 26-36 18 0 29 14 29 36v12c0 19-13 31-30 31-15 0-25-12-25-31z" fill="#f1dce4"/>
<path d="M35 60c-2-30 11-47 32-47 18 0 30 14 31 36-8-7-13-15-17-23-9 13-23 18-45 21z" fill="#342735"/>
<path d="M39 49c2-14 9-25 20-31-8 13-11 24-11 39 0 17 5 28 13 36-14-3-23-18-22-44z" fill="#342735"/>
<path d="M54 59c2-2 5-2 7 0M74 59c2-2 5-2 7 0" fill="none" stroke="#594354" stroke-width="2.8" stroke-linecap="round"/>
<path d="M65 62c-1 4-2 7-1 9 1 1 3 1 4 0" fill="none" stroke="#bd8b9f" stroke-width="1.8" stroke-linecap="round"/>
<path d="M59 78c4 3 9 3 13 0" fill="none" stroke="#9e647d" stroke-width="2.5" stroke-linecap="round"/>
<path d="M30 122c3-17 12-27 26-31 3 8 12 12 19 0 13 4 21 14 24 31" fill="#f5e8ee"/>
</svg>"""
(root / "icons" / "icon.svg").write_text(svg, encoding="utf-8")

drawable = Path("app/src/main/res/drawable/flow_mate_icon.xml")
drawable.parent.mkdir(parents=True, exist_ok=True)
drawable.write_text("""<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp" android:viewportWidth="128" android:viewportHeight="128">
    <path android:fillColor="#6B4964" android:pathData="M30,0h68c16.6,0 30,13.4 30,30v68c0,16.6 -13.4,30 -30,30h-68c-16.6,0 -30,-13.4 -30,-30v-68c0,-16.6 13.4,-30 30,-30z"/>
    <path android:fillColor="#866982" android:pathData="M64,10a48,48 0,1 0,0 96a48,48 0,1 0,0 -96"/>
    <path android:fillColor="#EAD8E3" android:pathData="M17,122c4,-23 19,-36 47,-36s43,13 47,36z"/>
    <path android:fillColor="#E9CEDB" android:pathData="M50,78h28v18h-28z"/>
    <path android:fillColor="#F1DCE4" android:pathData="M39,52c0,-23 10,-36 26,-36 18,0 29,14 29,36v12c0,19 -13,31 -30,31 -15,0 -25,-12 -25,-31z"/>
    <path android:fillColor="#342735" android:pathData="M35,60c-2,-30 11,-47 32,-47 18,0 30,14 31,36 -8,-7 -13,-15 -17,-23 -9,13 -23,18 -45,21z"/>
    <path android:fillColor="#342735" android:pathData="M39,49c2,-14 9,-25 20,-31 -8,13 -11,24 -11,39 0,17 5,28 13,36 -14,-3 -23,-18 -22,-44z"/>
    <path android:strokeColor="#594354" android:strokeWidth="2.8" android:strokeLineCap="round" android:fillColor="#00000000" android:pathData="M54,59c2,-2 5,-2 7,0 M74,59c2,-2 5,-2 7,0"/>
    <path android:strokeColor="#BD8B9F" android:strokeWidth="1.8" android:strokeLineCap="round" android:fillColor="#00000000" android:pathData="M65,62c-1,4 -2,7 -1,9 1,1 3,1 4,0"/>
    <path android:strokeColor="#9E647D" android:strokeWidth="2.5" android:strokeLineCap="round" android:fillColor="#00000000" android:pathData="M59,78c4,3 9,3 13,0"/>
    <path android:fillColor="#F5E8EE" android:pathData="M30,122c3,-17 12,-27 26,-31 3,8 12,12 19,0 13,4 21,14 24,31z"/>
</vector>
""", encoding="utf-8")

manifest = Path("app/src/main/AndroidManifest.xml")
if manifest.exists():
    m = manifest.read_text(encoding="utf-8")
    m = m.replace('android:label="LunaCycle"', 'android:label="Flow Mate"')
    m = m.replace('@drawable/lunacycle_icon', '@drawable/flow_mate_icon')
    manifest.write_text(m, encoding="utf-8")

web_manifest = root / "manifest.webmanifest"
if web_manifest.exists():
    web_manifest.write_text(web_manifest.read_text(encoding="utf-8").replace("LunaCycle", "Flow Mate"), encoding="utf-8")

# Sweep only known lunar/emoji glyphs; leave ordinary typographic symbols intact.
for p in root.rglob("*"):
    if not p.is_file() or p.suffix.lower() not in {".html", ".js", ".css", ".svg", ".json", ".webmanifest", ".txt"}:
        continue
    try:
        data = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    original = data
    for glyph in ["☾", "☽", "🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘", "🌙", "🌡️", "🌡"]:
        data = data.replace(glyph, "")
    if data != original:
        p.write_text(data, encoding="utf-8")

# Verify original features and controls have not been removed.
final_html = html_path.read_text(encoding="utf-8")
final_js = js_path.read_text(encoding="utf-8")
required_ids = [
    "homeRing", "calendar", "log", "insights", "settings", "logForm",
    "settingCycle", "settingPeriod", "settingTheme", "settingPalette",
    "settingLanguage", "settingFertile", "saveSettings", "sleep", "bbt",
    "meds", "saveQuickCheckin", "sameYesterday", "enableNotifications",
    "exportJson", "importFile", "deleteAll"
]
missing = [item for item in required_ids if f'id="{item}"' not in final_html]
if missing:
    raise SystemExit("Design pass removed required original controls: " + ", ".join(missing))
if "function renderRing(){" not in final_js or "window.renderRing();" not in final_js:
    raise SystemExit("The original cycle-day wheel was not preserved.")
if '$$(".view").forEach' not in final_js or '$$(".nav-item").forEach' not in final_js:
    raise SystemExit("The original multi-screen navigation was not preserved.")
if "function moon()" in final_js or "MOONS" in final_js:
    raise SystemExit("Old lunar logic was not fully removed.")
print("Elegant Flow Mate design applied; original cycle, logging, navigation and settings controls preserved.")
