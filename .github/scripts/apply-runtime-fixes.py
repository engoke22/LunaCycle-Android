from pathlib import Path
import re

app = Path("app/src/main/assets/www/app.js")
source = app.read_text()
pattern = re.compile(r'  function saveRecords\(\)\{.*?\n  function toast\(msg\)', re.S)
replacement = '''  function saveRecords(){
    if(locked)return Promise.resolve(false);
    const write=async()=>{
      if(locked)return false;
      if(!vault){localStorage.setItem(STORE_KEY,JSON.stringify(records));return true;}
      const snap=JSON.stringify(records),key=vault,iv=crypto.getRandomValues(new Uint8Array(12));
      const ct=new Uint8Array(await crypto.subtle.encrypt({name:"AES-GCM",iv},key,te.encode(snap)));
      localStorage.setItem(STORE_KEY,JSON.stringify({enc:1,iv:b64(iv),ct:b64(ct)}));return true;
    };
    // Recover the queue after a failed write so future saves can still succeed.
    const task=wq.catch(()=>{}).then(write);
    wq=task.catch(err=>{console.error("LunaCycle save failed",err);toast("Could not save your data. Export a backup and check device storage.");return false;});
    return wq;
  }
  function savePrefs(){
    try{localStorage.setItem(PREF_KEY,JSON.stringify(prefs));return true;}
    catch(err){console.error("LunaCycle preferences save failed",err);toast("Could not save preferences. Check device storage and export a backup.");return false;}
  }
  function toast(msg)'''
source, count = pattern.subn(lambda _: replacement, source, count=1)
if count != 1:
    raise SystemExit("Could not patch app.js save functions")
app.write_text(source)

main = Path("app/src/main/java/com/plumwellness/lunacycle/MainActivity.kt")
main.write_text(r'''package com.plumwellness.lunacycle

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

class MainActivity : Activity() {
    private lateinit var web: WebView
    private val notificationRequest = 4401

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        web = WebView(this)
        web.settings.javaScriptEnabled = true
        web.settings.domStorageEnabled = true
        web.settings.allowFileAccess = true
        web.settings.allowContentAccess = true
        web.settings.setSupportZoom(false)
        web.webViewClient = object : WebViewClient() {
            override fun onPageFinished(view: WebView?, url: String?) {
                super.onPageFinished(view, url)
                view?.evaluateJavascript("(function(){try{var p=JSON.parse(localStorage.getItem('lunacycle.preferences.v1')||'{}');if(p&&typeof p.remind==='string'){LunaNative.syncReminderFromWeb(p.remind);}}catch(e){}})();", null)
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
                Toast.makeText(this, "Enable LunaCycle notifications in Android settings to receive reminders.", Toast.LENGTH_LONG).show()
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
''')
print("Applied LunaCycle storage queue and Android reminder permission fixes.")
