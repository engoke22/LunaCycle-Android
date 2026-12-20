plugins { id("com.android.application"); id("org.jetbrains.kotlin.android") }

android {
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    namespace = "com.plumwellness.lunacycle"
    compileSdk = 35
    defaultConfig {
        applicationId = "com.plumwellness.lunacycle"
        minSdk = 23
        targetSdk = 35
        versionCode = 17
        versionName = "1.7.0"
    }
}
