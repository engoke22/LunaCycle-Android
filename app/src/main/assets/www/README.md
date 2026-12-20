# LunaCycle PWA — Plum Wellness v1.5

A mobile-first, installable menstrual-cycle journal and personal wellness tracker. The project uses plain HTML, CSS and JavaScript; no build step is required for static hosting. The visual identity is premium plum with a redesigned crescent-and-blossom icon, light/dark themes, compact screens, fixed bottom navigation and subtle motion.

## Included improvements

### Visual design and navigation
- Refined plum-and-mauve palette with polished card surfaces, gradients, shadows, spacing and responsive typography.
- Light/dark theme toggle available directly in the top bar, plus the theme selector in Settings.
- English / Kiswahili language preference for key navigation, tracking and settings labels; stored health records and their original values are not rewritten.
- Fixed bottom navigation for Home, Calendar, Log, Insights and Settings.
- Redesigned app icon and branded splash screen; subtle transitions respect reduced-motion preferences.
- Compact, mobile-first layout and improved touch targets.

### Tracking and insights
- Cycle-progress wheel showing the current estimated cycle day; tap it to open the calendar.
- One-screen daily check-in for flow, common symptoms and mood. It merges with today's record and retains other recorded fields.
- Period calendar with recorded starts, estimated dates and recent cycle history.
- Cycle statistics, symptom summaries, trend visualizations and cautious personalized health notes.
- Fertility-window estimates are clearly identified as uncertain and must not be used as contraception.

### Reports, reminders and education
- Date-range health report with cycle observations, symptom counts and daily records. Choose **Create health report · PDF**, then select **Save as PDF** in the browser print dialog.
- Reminder time setting and explicit notification permission control. The app checks the selected reminder every minute while visible and when returning to the foreground; background delivery is not guaranteed on all devices.
- Health learning centre covering menstrual cycles, symptoms, fertility-estimate limitations, privacy and when to seek care.
- First-launch introduction with optional preferred name and email.

### Profile and privacy
- Optional preferred name, phone and email fields are stored in the existing browser preferences. They are not account credentials and are not verified; this app does not provide server authentication.
- Existing record and preference storage keys are preserved: `lunacycle.records.v1` and `lunacycle.preferences.v1`. New profile fields are additive preference values; no intentional record migration or deletion occurs.
- Local-first record storage, JSON backup/restore, optional passcode encryption, and optional encrypted cloud-sync / AI Worker code remain in the package.
- Ordinary backups omit device-specific encryption credentials. Encrypted backups use a separate backup passphrase. Keep exported JSON and PDF files private.

## Deploy to Cloudflare Pages (static PWA)

1. Download and extract this ZIP.
2. Upload the **contents** of the extracted folder (not an extra enclosing folder) to the static asset root. `index.html` must be at the published root.
3. No build command is required for the static PWA.
4. Open the HTTPS URL and test Home, Calendar, Log, Insights, theme toggle, profile settings, backup/restore, report printing and install behavior.
5. If an older version is still shown, fully close the installed app/browser tab and reopen the HTTPS URL. The service-worker cache version was incremented to `lunacycle-plum-v15`; if needed, clear that site's cached data and reload. Export a backup before replacing any existing deployment.
6. Install from the browser's **Install app** or **Add to Home Screen** action.

## Optional Worker features

Static hosting alone does not enable AI chat or cloud sync. `_worker.js` is included for a Cloudflare Pages advanced-mode/Worker setup. Configure `GEMINI_API_KEY` and the `LUNA_KV` KV binding as required, and test the routes separately before enabling them. Never put provider API keys in browser JavaScript. Cloud sync and AI chat are optional and may not work on a static-only deployment.

## Validation performed for this package

- `node --check` passed for `app.js`, `sw.js`, and `_worker.js`.
- HTML parser check passed with no duplicate IDs.
- Static JavaScript-to-HTML ID reference scan found no missing literal ID references.
- Required local assets and manifest icon paths exist.
- ZIP integrity check is performed on the final archive.

## Version 1.4 changes

- Strengthened offline shell caching with an explicit cached `index.html`, a navigation fallback, and a versioned cache refresh.
- Added an English / Kiswahili setting and a broad in-place translation layer for key interface text; date formatting follows the selected locale. This is a first bilingual pass, not a claim that every generated insight or educational paragraph is fully translated.
- Reminder checks now repeat every minute while the page is visible, in addition to checking on startup and when returning to the app. Browser operating-system policies still govern background delivery.
- Health report now includes recorded pain-rating coverage/average and the most frequently recorded mood when those data exist.
- Preserved existing local record and preference storage keys and existing JSON backup format versions.

## Manual tests still required

- Actual Android Chrome and iOS Safari testing, installation, safe areas and screen sizes.
- Verify visual refresh after service-worker caching and theme switching on the deployed HTTPS site.
- Check quick check-in merging with an existing record and with encryption enabled.
- Test report printing to PDF with long tables, backup export/import, wrong passphrases, and recovery on a second device.
- Confirm notification behavior under each target browser's background restrictions.
- Test Cloudflare Worker deployment, KV bindings, AI provider secrets, sync conflicts and abuse/rate limits.
- Independent security review and clinical review of educational content are not included.

## Health disclaimer

LunaCycle is a personal tracking and education tool, not a medical device. Cycle and fertility dates are estimates only; they cannot diagnose a condition, confirm ovulation, establish that pregnancy is impossible, or prevent pregnancy. Seek qualified medical care for concerning symptoms.

## Version 1.5 changes
- Seven colour palettes (Plum, Rose blush, Lavender dream, Sage garden, Ocean mist, Peach sunset, Mocha cream), each with light and night modes; live preview in Settings.
- "Same as yesterday" quick log, undo after deleting a day, calendar legend, offline indicator, install prompt, "new version ready" banner, monthly backup reminder.
- Persistent-storage request, stale-while-revalidate service worker, CSP and security headers (`_headers`), `<html lang>` follows language, 44px touch targets.
- Honest reminder note in Settings; removed the AI-reply keyword rewrite in the Worker.
- Still to do: sync write-token redesign, custom symptoms/medication tracking, charts in the PDF report, module split and unit tests.

## Version 1.6
- New Home: greeting, 7-day strip, cycle ring, stat card and shortcut tiles; round calendar days. Layout inspired by common tracker patterns, drawn in LunaCycle style.
