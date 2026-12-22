package com.plumwellness.lunacycle

import android.Manifest
import android.app.Activity
import android.content.Intent
import android.content.pm.PackageManager
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.provider.Settings
import android.webkit.JavascriptInterface
import android.webkit.WebChromeClient
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Toast
import android.graphics.Color
import android.view.View

class MainActivity : Activity() {
    private lateinit var web: WebView
    private val notificationRequest = 4401

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        if (Build.VERSION.SDK_INT >= 30) window.setDecorFitsSystemWindows(true)
        window.statusBarColor = Color.rgb(81, 45, 76)
        window.navigationBarColor = Color.rgb(250, 248, 249)
        window.decorView.systemUiVisibility = View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR
        if (Build.VERSION.SDK_INT >= 29) window.isNavigationBarContrastEnforced = false
        web = WebView(this)
        web.settings.javaScriptEnabled = true
        web.settings.domStorageEnabled = true
        web.settings.allowFileAccess = true
        web.settings.allowContentAccess = true
        web.settings.setSupportZoom(false)
        web.webViewClient = object : WebViewClient() {
            override fun onPageFinished(view: WebView?, url: String?) {
                super.onPageFinished(view, url)
                view?.evaluateJavascript("(function(){var s=document.getElementById('splash');if(s)s.classList.add('splash-dismissed');try{var p=JSON.parse(localStorage.getItem('lunacycle.preferences.v1')||'{}');if(p&&typeof p.remind==='string'){LunaNative.syncReminderFromWeb(p.remind);}}catch(e){console.error('Flow Mate startup preference sync failed',e);}})();", null)
            }
        }
        web.webChromeClient = WebChromeClient()
        web.addJavascriptInterface(NativeBridge(), "LunaNative")
        setContentView(web)
        web.loadUrl("file:///android_asset/www/index.html")
        ReminderScheduler.scheduleSaved(this)
    }

    inner class NativeBridge {
        @JavascriptInterface fun setDailyReminder(time: String) {
            runOnUiThread {
                ReminderScheduler.saveAndSchedule(this@MainActivity, time)
                if (time.isNotBlank()) requestNotificationPermission()
                Toast.makeText(this@MainActivity, if (time.isBlank()) "Daily reminder disabled" else "Daily reminder saved", Toast.LENGTH_SHORT).show()
            }
        }

        @JavascriptInterface fun requestNotificationPermissionFromApp() {
            runOnUiThread { requestNotificationPermission() }
        }

        @JavascriptInterface fun syncReminderFromWeb(time: String) {
            runOnUiThread {
                if (time.matches(Regex("^(?:[01]\\d|2[0-3]):[0-5]\\d$"))) {
                    if (ReminderScheduler.savedTime(this@MainActivity) != time) {
                        ReminderScheduler.saveAndSchedule(this@MainActivity, time)
                    }
                } else if (time.isBlank() && ReminderScheduler.savedTime(this@MainActivity).isNotBlank()) {
                    ReminderScheduler.saveAndSchedule(this@MainActivity, "")
                }
            }
        }

        @JavascriptInterface fun setStatusBarColor(hexColor: String) {
            runOnUiThread {
                val parsed = try {
                    Color.parseColor(hexColor)
                } catch (_: IllegalArgumentException) {
                    Color.rgb(146, 91, 124)
                }
                window.statusBarColor = parsed
                if (Build.VERSION.SDK_INT >= 30) {
                    window.insetsController?.setSystemBarsAppearance(
                        0,
                        android.view.WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS
                    )
                } else {
                    @Suppress("DEPRECATION")
                    window.decorView.systemUiVisibility =
                        window.decorView.systemUiVisibility and View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR.inv()
                }
            }
        }

        @JavascriptInterface fun isNativeApp(): Boolean = true
    }

    private fun requestNotificationPermission() {
        if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), notificationRequest)
        } else {
            requestExactAlarmAccess()
        }
    }

    private fun requestExactAlarmAccess() {
        if (Build.VERSION.SDK_INT >= 31) {
            val alarm = getSystemService(ALARM_SERVICE) as android.app.AlarmManager
            if (!alarm.canScheduleExactAlarms()) {
                try {
                    startActivity(Intent(Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM, Uri.parse("package:$packageName")))
                } catch (_: Exception) {
                    Toast.makeText(this, "Allow alarms and reminders for reliable daily notifications.", Toast.LENGTH_LONG).show()
                }
            }
        }
    }

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode == notificationRequest) {
            if (grantResults.isNotEmpty() && grantResults[0] == PackageManager.PERMISSION_GRANTED) {
                requestExactAlarmAccess()
            } else {
                Toast.makeText(this, "Enable Flow Mate notifications in Android settings to receive reminders.", Toast.LENGTH_LONG).show()
            }
        }
    }

    override fun onResume() {
        super.onResume()
        if (::web.isInitialized) ReminderScheduler.scheduleSaved(this)
    }

    override fun onBackPressed() {
        if (::web.isInitialized && web.canGoBack()) web.goBack() else super.onBackPressed()
    }

    override fun onDestroy() {
        if (::web.isInitialized) web.destroy()
        super.onDestroy()
    }
}
