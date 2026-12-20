# LunaCycle Android (native APK project)

This is an Android application project based on the supplied LunaCycle Plum Wellness v1.6 web app. It packages the app's HTML/CSS/JavaScript locally inside an Android APK (it does not open Chrome and does not require a website/PWA install). The Android host is Kotlin and provides Android notification scheduling through `AlarmManager`, a notification channel, Android 13+ runtime notification permission, and rescheduling after device restart or app update.

## Daily notifications
1. Install and open LunaCycle.
2. Open **Settings** and choose a time under **Daily reminder**.
3. Tap **Save preferences**.
4. Allow the Android notification permission when prompted (Android 13+).
5. Android schedules the reminder even after the app is closed. Delivery time can be delayed by Android battery policies, especially if exact-alarm access is not granted; the app falls back to an inexact idle alarm.

The daily reminder is a general journal check-in. It does not infer medical events and does not send health records to a server. It is scheduled daily until the time is cleared and settings are saved.

## Build APK with GitHub Actions (phone-friendly)
1. Create/open a GitHub repository and upload the **contents** of this folder.
2. Open the repository's **Actions** tab.
3. Select **Build LunaCycle Android APK** and tap **Run workflow** (or push to `main` / `master`).
4. Open the completed workflow run and download **LunaCycle-debug-apk** under Artifacts.
5. Extract the artifact ZIP and install `app-debug.apk` on Android. Allow installation from the app you used to download it if Android asks.

The workflow builds a debug APK for testing. A Play Store release needs a signed release build and a private signing key; do not share that key.

## Important notes
- App data is stored locally in the Android WebView app profile. Uninstalling the app or clearing its data can remove records; export a backup first.
- The existing optional AI/cloud-sync Worker code is included, but local `file://` packaging does not make those hosted Worker endpoints available automatically. The core tracker, calendar, logs, insights, settings and local records are packaged.
- This is a native Android container with a locally bundled interface, not a PWA or browser shortcut. Notifications are native Android notifications, not browser notifications.
- Cycle and fertility estimates remain estimates only and are not contraception or diagnosis.
