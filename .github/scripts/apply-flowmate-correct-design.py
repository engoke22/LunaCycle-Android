from pathlib import Path
import re

root = Path("app/src/main/assets/www")
hp, jp, cp = root / "index.html", root / "app.js", root / "styles.css"
html, js, css = hp.read_text(encoding="utf-8"), jp.read_text(encoding="utf-8"), cp.read_text(encoding="utf-8")

welcome = '''<div class="welcome-row welcome-header">
          <div>
            <p class="eyebrow" id="todayLabel">YOUR CYCLE SPACE</p>
            <h1 id="welcomeGreeting">Welcome back</h1>
            <p class="muted" id="welcomeMessage">Your cycle, at a glance.</p>
          </div>
        </div>'''
html, n = re.subn(r'<div class="welcome-row">.*?</div>\s*</div>', lambda _: welcome, html, count=1, flags=re.S)
if n != 1:
    raise SystemExit("Home welcome block not found.")

html = re.sub(r'<span class="hero-dots">.*?</span>', '', html, count=1, flags=re.S)
html = re.sub(r'<div class="insight-icon">.*?</div>', '<div class="insight-icon" aria-hidden="true">i</div>', html, count=1, flags=re.S)
html = html.replace('<span class="quick-icon lilac">✧</span>', '<span class="quick-icon lilac" aria-hidden="true">＋</span>')
html = html.replace('<span class="quick-icon peach">☷</span>', '<span class="quick-icon peach" aria-hidden="true">≡</span>')
html = html.replace('aria-label="Open Lunar AI assistant">☾</button>', 'aria-label="Open Flow Mate assistant">?</button>')
html = html.replace('aria-label="Open wellness assistant">✦</button>', 'aria-label="Open Flow Mate assistant">?</button>')
html = html.replace('<button type="button">Tell me a moon fact</button>', '')
html = html.replace('Meet your rhythm, gently.', 'Welcome to Flow Mate')
html = html.replace('LunaCycle helps you keep a private record of periods, symptoms and patterns. Your estimates are guides, not diagnoses.', 'A private place to keep track of your period, symptoms and how you feel. Over time, your entries can help you notice your own patterns. Estimates are guides, not diagnoses.')
html = html.replace('Start with a recent period date.', 'Add the first day of your most recent period.')
html = html.replace('Record only what feels useful.', 'Note symptoms, mood or anything you want to remember.')
html = html.replace('Export a backup to keep your history safe.', 'Return to your calendar and insights as your history grows.')
html = html.replace('>Get started</button>', '>Start tracking</button>')
html = html.replace('id="moonLine"', 'id="assistantHint"')
html = html.replace('Lunar AI assistant', 'Flow Mate assistant')
html = html.replace('Ask Lunar AI assistant…', 'Ask Flow Mate…')
html = html.replace('LunaCycle is a tracking and education tool', 'Flow Mate is a tracking and education tool')
html = html.replace('Reminders appear only while LunaCycle is open', 'Reminders appear only while Flow Mate is open')
html = html.replace('<h2>LunaCycle</h2>', '<h2>Flow Mate</h2>')
html = html.replace('>LunaCycle<', '>Flow Mate<')

# Reorganise existing settings controls; retain every ID and event binding.
a = html.find('<article class="panel settings-panel">')
b = html.find('</article>', a)
if a < 0 or b < 0:
    raise SystemExit("Settings panel not found.")
settings = html[a:b + 10]
settings = re.sub(r'<div class="settings-section-label">.*?</div></div>\s*', "", settings, flags=re.S)
if 'settings-group-heading' not in settings:
    def take_row(label, next_marker):
        label_pos = settings.find("<strong>" + label + "</strong>")
        if label_pos < 0:
            raise SystemExit("Settings row missing: " + label)
        row_start = settings.rfind('<div class="setting-row">', 0, label_pos)
        marker_pos = settings.find(next_marker, label_pos)
        if row_start < 0 or marker_pos < 0:
            raise SystemExit("Could not delimit Settings row: " + label)
        row_end = settings.rfind("</div>", row_start, marker_pos) + len("</div>")
        if row_end < len("</div>"):
            raise SystemExit("Could not close Settings row: " + label)
        return settings[row_start:row_end]

    rows = [
        take_row("Language / Lugha", '<div class="setting-row">'),
        take_row("Typical cycle length", '<div class="setting-row">'),
        take_row("Typical period length", '<div class="setting-row">'),
        take_row("Theme", '<div class="setting-row">'),
        take_row("Colour palette", '<div class="setting-row">'),
        take_row("Passcode &amp; encryption", '<div class="setting-row">'),
        take_row("Daily reminder", '<button type="button" id="enableNotifications"'),
        take_row("Fertility estimates", '<button id="saveSettings"')
    ]
    for row in rows:
        settings = settings.replace(row, "", 1)
    notify_start = settings.find('<button type="button" id="enableNotifications"')
    notify_note = settings.find('<p id="notificationNote"', notify_start)
    notify_end = settings.find('</p>', notify_note) + len('</p>')
    if notify_start < 0 or notify_note < 0 or notify_end < len('</p>'):
        raise SystemExit("Notification controls could not be grouped safely.")
    notification_block = settings[notify_start:notify_end]
    settings = settings.replace(notification_block, "", 1)
    groups = [
      '<section class="settings-group"><header class="settings-group-heading"><span class="settings-symbol" aria-hidden="true">◷</span><div><strong>Cycle settings</strong><small>Set the usual timing used for your estimates.</small></div></header>' + rows[1] + rows[2] + '</section>',
      '<section class="settings-group"><header class="settings-group-heading"><span class="settings-symbol" aria-hidden="true">Aa</span><div><strong>App preferences</strong><small>Choose the language and appearance you prefer.</small></div></header>' + rows[0] + rows[3] + rows[4] + '</section>',
      '<section class="settings-group"><header class="settings-group-heading"><span class="settings-symbol" aria-hidden="true">⌑</span><div><strong>Privacy &amp; reminders</strong><small>Protect your records and choose when to be reminded.</small></div></header>' + rows[5] + rows[6] + notification_block + '</section>',
      '<section class="settings-group"><header class="settings-group-heading"><span class="settings-symbol" aria-hidden="true">◉</span><div><strong>Tracking options</strong><small>Choose which estimates appear in your cycle view.</small></div></header>' + rows[7] + '</section>'
    ]
    settings = settings.replace('<button id="saveSettings"', ''.join(groups) + '<button id="saveSettings"', 1)
    html = html[:a] + settings + html[b + 10:]
hp.write_text(html, encoding="utf-8")

# Personal greeting in the existing home header.
date_line = '    $("#todayLabel").textContent=new Date().toLocaleDateString(undefined,{weekday:"long",month:"long",day:"numeric"}).toUpperCase();'
if date_line not in js:
    raise SystemExit("Home date renderer not found.")
greeting = '''    const now=new Date(),hour=now.getHours();
    const hello=hour<12?"Good morning":hour<18?"Good afternoon":"Good evening";
    const firstName=String(prefs.profileName||"").trim().split(/\s+/)[0];
    $("#todayLabel").textContent=now.toLocaleDateString(undefined,{weekday:"long",month:"long",day:"numeric"}).toUpperCase();
    $("#welcomeGreeting").textContent=firstName?hello+", "+firstName:hello;
    $("#welcomeMessage").textContent="Your cycle, at a glance.";'''
js = js.replace(date_line, greeting, 1)

# Keep original cycle calculations. Remove duplicate greeting and moon decoration only.
js = re.sub(r'      const hr=new Date\(\)\.getHours\(\),greet=hr<12\?"Good morning":hr<18\?"Good afternoon":"Good evening";\s*', '', js, count=1)
tick, dollar = chr(96), chr(36)
old_start = 'box.innerHTML=' + tick + '<p class="greet">' + dollar + '{greet} <span>✦</span></p><div class="wkstrip">' + dollar + '{strip}</div>'
new_start = 'box.innerHTML=' + tick + '<div class="wkstrip">' + dollar + '{strip}</div>'
js = js.replace(old_start, new_start)
js = js.replace('<em>☾ ♡</em>', '<em>CYCLE DAY</em>')
js = js.replace('<em>✦ ♡</em>', '<em>CYCLE DAY</em>')
js = js.replace('<em>♡</em>', '<em>CYCLE DAY</em>')
js = js.replace('$("#assistantHint").textContent="Here to help you understand your cycle."; ', '$("#assistantHint").textContent="Ask about your cycle, symptoms or the app."; ')
js = js.replace('$("#askFab").textContent="✦"', '$("#askFab").textContent="?"')
js = js.replace('$("#askFab").textContent="☾"', '$("#askFab").textContent="?"')
js = re.sub(r'  const MOONS=\[.*?function moon\(\)\{.*?\};\s*', '', js, count=1, flags=re.S)
moonline = 'const m=moon();$("#assistantHint").textContent=' + tick + dollar + '{m.e} ' + dollar + '{m.n} · ' + dollar + '{m.lit}% lit' + tick + ';'
js = js.replace(moonline, '$("#assistantHint").textContent="Ask about your cycle, symptoms or the app.";')
for glyph in ["☾", "☽", "🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘", "🌙"]:
    js = js.replace(glyph, "")
if 'moon()' in js or 'MOONS' in js:
    raise SystemExit("Moon helper still referenced.")
jp.write_text(js, encoding="utf-8")

# Remove previous experimental overrides; add restrained, responsive styling.
marker = '/* Flow Mate – refined, human-paced interface */'
if marker in css:
    css = css[:css.index(marker)].rstrip() + '\n'
css += r"""
/* Flow Mate — quiet, considered finishing details */
.welcome-header{display:block;margin:4px 1px 17px}
.welcome-header h1{font-size:clamp(27px,6.5vw,33px);font-weight:680;letter-spacing:-.85px;line-height:1.16;margin:0 0 6px}
.welcome-header .eyebrow{font-size:9px;letter-spacing:1.25px;margin-bottom:7px}
.welcome-header .muted{font-size:13px;line-height:1.45}
#homeRing .wkstrip{border-radius:15px;padding:7px 8px;gap:3px;box-shadow:none}
#homeRing .wk{border-radius:10px;min-width:0;padding:7px 2px}
#homeRing .wk.on{background:#dcece2;color:#3d7658}
#homeRing .ring-card{max-width:318px;margin:16px auto 7px}
#homeRing .ring-mid{background:#70466a;box-shadow:none;border:5px solid rgba(255,255,255,.13)}
#homeRing .ring-mid small{font-size:10px;letter-spacing:1.35px}
#homeRing .ring-mid strong{font-size:29px;letter-spacing:-.6px}
#homeRing .ring-mid em{font-size:8px;letter-spacing:1.25px;font-style:normal;margin-top:5px;opacity:.8}
#homeRing .dp{fill:#d87998}
#homeRing .df{fill:#75ae8b}
#homeRing .do{fill:#d4a75c}
#homeRing .dn{fill:#d9d2dc}
#homeRing .dt{fill:#fff;stroke:#70466a;stroke-width:3}
#homeRing .ring-cta{min-height:43px;border-radius:12px;font-size:13px;box-shadow:none}
#homeRing .stat3{border-radius:15px;padding:12px 5px;box-shadow:none}
#homeRing .stat3 i{width:27px;height:27px;font-size:10px}
#homeRing .stat3 small{font-size:10px}
#homeRing .stat3 b{font-size:12px}
#homeRing .tiles{gap:10px;margin:14px 0}
#homeRing .tile{min-height:94px;border-radius:17px;padding:14px 13px;display:flex;align-items:center;gap:9px}
#homeRing .tile b{font-size:14px;line-height:1.25}
#homeRing .tile small{font-size:10px;line-height:1.35}
#homeRing .tile-icon{width:31px;height:31px;flex:0 0 31px;border-radius:10px;background:rgba(255,255,255,.65);display:grid;place-items:center;color:var(--primary);font-size:15px}
#homeRing .tile-copy{display:grid;gap:3px;min-width:0}
#homeRing .tile-arrow{margin-left:auto;color:var(--primary);font-size:14px}
.insight-card{border:1px solid var(--line);border-radius:16px;box-shadow:none;align-items:flex-start}
.insight-icon{font-family:Georgia,serif;font-size:16px}
.quick-card{border-radius:15px;box-shadow:none}
.panel,.hero-card{box-shadow:none}
.row2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));align-items:start;gap:13px}
.row2>label{display:flex;flex-direction:column;align-items:stretch;gap:6px;min-width:0}
.row2 input,.row2 select{box-sizing:border-box;width:100%;min-width:0;max-width:100%;margin:0}
.form-panel .row2{margin:14px 0}
.settings-panel{display:grid;gap:12px;padding:14px;background:transparent;border:0;box-shadow:none}
.settings-group{min-width:0;padding:5px 14px 7px;border:1px solid var(--line);border-radius:16px;background:var(--surface)}
.settings-group-heading{display:flex;align-items:center;gap:10px;padding:11px 0 12px;border-bottom:1px solid var(--line);margin-bottom:1px}
.settings-group-heading>div{display:grid;gap:2px;min-width:0}
.settings-group-heading strong{font-size:13px;line-height:1.3;font-weight:700}
.settings-group-heading small{font-size:10px;line-height:1.4;color:var(--muted)}
.settings-symbol{display:grid;place-items:center;width:31px;height:31px;flex:0 0 31px;border-radius:10px;background:var(--surface2);color:var(--primary);font-size:14px;font-weight:700}
.settings-group .setting-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(104px,34%);align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.settings-group .setting-row:last-child{border-bottom:0}
.settings-group .setting-row>div{min-width:0}
.settings-group .setting-row strong{font-size:12px;line-height:1.35}
.settings-group .setting-row small{display:block;max-width:none;margin-top:3px;font-size:10px;line-height:1.4;color:var(--muted)}
.settings-group .setting-row select,.settings-group .setting-row input[type=time]{width:100%;min-width:0;max-width:100%;min-height:40px;margin:0;padding:8px 9px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--text);font-size:11px}
.settings-group .setting-row button{justify-self:end;min-width:96px}
.settings-panel>#enableNotifications{margin:0;min-height:42px}
.settings-panel>#notificationNote,.settings-panel>p.tiny{margin:0 2px 2px;font-size:10px;line-height:1.5}
.settings-panel>#saveSettings{margin:0;min-height:45px;border-radius:12px}
.profile-panel{padding:16px;border-radius:17px}
.profile-panel h2{font-size:16px;margin:3px 0 6px}
.profile-panel .profile-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:11px}
.profile-panel label{min-width:0;font-size:11px;font-weight:650}
.profile-panel input{display:block;box-sizing:border-box;width:100%;min-width:0;margin-top:5px;padding:10px 11px;min-height:41px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--text)}
.profile-panel .profile-email{display:block;margin-top:10px}
@media(max-width:420px){
 .view{padding-left:14px;padding-right:14px}
 .settings-panel{padding:10px 0}
 .settings-group{padding-left:11px;padding-right:11px}
 .settings-group .setting-row{grid-template-columns:minmax(0,1fr) minmax(94px,36%);gap:9px}
 .settings-group .setting-row select,.settings-group .setting-row input[type=time]{padding-left:6px;padding-right:6px;font-size:10px}
 .profile-panel .profile-fields{grid-template-columns:1fr}
 #homeRing .ring-card{max-width:285px}
 #homeRing .tile{min-height:88px;padding:11px 9px;gap:7px}
 #homeRing .tile b{font-size:12px}
 #homeRing .tile small{font-size:9px}
}
body.dark .settings-group{background:var(--surface)}
body.dark .settings-group .setting-row select,body.dark .settings-group .setting-row input[type=time],body.dark .profile-panel input{background:var(--bg);color:var(--text)}
body.dark #homeRing .wk.on{background:#294637;color:#c7e5d0}
"""
cp.write_text(css, encoding="utf-8")

h, j = hp.read_text(encoding="utf-8"), jp.read_text(encoding="utf-8")
required = ['id="homeRing"','id="cycleWheel"','id="wheelProgress"','id="calendarGrid"','id="logForm"','id="insights"','id="settings"','id="quickFlow"','id="saveQuickCheckin"','id="sameYesterday"','id="settingCycle"','id="settingPeriod"','id="settingTheme"','id="settingPalette"','id="settingLanguage"','id="settingFertile"','id="pinSet"','id="remindTime"','id="enableNotifications"','id="saveSettings"','id="importFile"','id="deleteAll"','id="syncNow"','id="syncOff"','id="exportPdf"','id="exportJson"','id="chatSend"','id="welcomeStart"']
missing = [x for x in required if x not in h]
if missing:
    raise SystemExit("Original controls missing: " + ", ".join(missing))
settings_ids = ["settingCycle","settingPeriod","settingLanguage","settingTheme","settingPalette","pinSet","remindTime","enableNotifications","notificationNote","settingFertile"]
if h.count('<section class="settings-group">') != 4:
    raise SystemExit("Settings should contain exactly four organised groups.")
for control_id in settings_ids:
    pos = h.find('id="' + control_id + '"')
    group_start = h.rfind('<section class="settings-group">', 0, pos)
    group_end = h.find('</section>', pos)
    if pos < 0 or group_start < 0 or group_end < pos:
        raise SystemExit("Settings control is outside its intended group: " + control_id)
for fn in ['function renderHome(){','function renderCalendar(){','function renderInsights(){','function renderSettings(){','window.renderRing();']:
    if fn not in j:
        raise SystemExit("Original logic missing: " + fn)
if 'function moon()' in j or 'const MOONS' in j:
    raise SystemExit("Moon helper remains.")
print("Flow Mate design pass complete. Original features and control IDs preserved.")
