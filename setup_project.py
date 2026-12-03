import os

FILES = {}

# ==============================================================================
# 1. GRADLE CONFIGURATION (v1.5)
# ==============================================================================
FILES["settings.gradle.kts"] = r"""pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
rootProject.name = "RaspisanieUrokov"
include(":app")
"""

FILES["gradle.properties"] = r"""org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
"""

FILES["build.gradle.kts"] = r"""plugins {
    id("com.android.application") version "8.5.2" apply false
    id("org.jetbrains.kotlin.android") version "1.9.24" apply false
}
"""

FILES["app/build.gradle.kts"] = r"""plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.uroki.widget"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.uroki.widget"
        minSdk = 24
        targetSdk = 34
        versionCode = 7
        versionName = "1.5"
    }

    signingConfigs {
        create("release") {
            storeFile = file("release.keystore")
            storePassword = System.getenv("KEYSTORE_PASS") ?: "uroki123456"
            keyAlias = "uroki"
            keyPassword = System.getenv("KEYSTORE_PASS") ?: "uroki123456"
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = if (file("release.keystore").exists()) {
                signingConfigs.getByName("release")
            } else {
                signingConfigs.getByName("debug")
            }
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.appcompat:appcompat:1.7.0")
}
"""

# ==============================================================================
# 2. ANDROID MANIFEST & RESOURCES
# ==============================================================================
FILES["app/src/main/AndroidManifest.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM" />
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />

    <application
        android:name=".UrokiApp"
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/AppTheme">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:windowSoftInputMode="adjustResize">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <receiver
            android:name=".ScheduleWidgetProvider"
            android:exported="true">
            <intent-filter>
                <action android:name="android.appwidget.action.APPWIDGET_UPDATE" />
                <action android:name="com.uroki.widget.ACTION_REFRESH_WIDGET" />
                <action android:name="com.uroki.widget.ACTION_LESSON_NOTIFY" />
            </intent-filter>
            <meta-data
                android:name="android.appwidget.provider"
                android:resource="@xml/widget_info" />
        </receiver>

        <service
            android:name=".NextLessonsWidgetService"
            android:exported="true"
            android:permission="android.permission.BIND_REMOTEVIEWS" />

        <receiver
            android:name=".BootReceiver"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED" />
                <action android:name="android.intent.action.TIME_SET" />
                <action android:name="android.intent.action.TIMEZONE_CHANGED" />
                <action android:name="android.intent.action.DATE_CHANGED" />
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED" />
            </intent-filter>
        </receiver>
    </application>
</manifest>
"""

FILES["app/src/main/res/values/strings.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">Расписание уроков</string>
    <string name="widget_description">Текущий и следующий урок с живым таймером до звонка</string>
</resources>
"""

FILES["app/src/main/res/values/styles.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="Theme.AppCompat.NoActionBar">
        <item name="android:windowBackground">#0B1120</item>
        <item name="android:statusBarColor">#0B1120</item>
        <item name="android:navigationBarColor">#0B1120</item>
        <item name="colorAccent">#F59E0B</item>
    </style>

    <style name="DarkDialogTheme" parent="Theme.AppCompat.Dialog.Alert">
        <item name="android:background">#141D2F</item>
        <item name="colorAccent">#F59E0B</item>
        <item name="android:textColorPrimary">#FFFFFF</item>
        <item name="android:textColorSecondary">#94A3B8</item>
    </style>
</resources>
"""

# App Icons + Notification Status Bar Icon
FILES["app/src/main/res/drawable/ic_launcher_bg.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="315"
        android:centerColor="#B45309"
        android:endColor="#5C2D0C"
        android:startColor="#F59E0B"
        android:type="linear" />
</shape>
"""

FILES["app/src/main/res/drawable/ic_launcher_fg.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path
        android:fillColor="#26FFFFFF"
        android:pathData="M30,32 L78,32 A6,6 0 0,1 84,38 L84,74 A6,6 0 0,1 78,80 L30,80 A6,6 0 0,1 24,74 L24,38 A6,6 0 0,1 30,32 Z" />
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M30,32 L78,32 A6,6 0 0,1 84,38 L84,44 L24,44 L24,38 A6,6 0 0,1 30,32 Z" />
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M37,26 L41,26 A2,2 0 0,1 43,28 L43,35 L35,35 L35,28 A2,2 0 0,1 37,26 Z" />
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M67,26 L71,26 A2,2 0 0,1 73,28 L73,35 L65,35 L65,28 A2,2 0 0,1 67,26 Z" />
    <path
        android:fillColor="#E6FFFFFF"
        android:pathData="M32,53 L52,53 A2,2 0 0,1 54,55 L54,56 A2,2 0 0,1 52,58 L32,58 A2,2 0 0,1 30,56 L30,55 A2,2 0 0,1 32,53 Z" />
    <path
        android:fillColor="#B3FFFFFF"
        android:pathData="M32,64 L46,64 A2,2 0 0,1 48,66 L48,67 A2,2 0 0,1 46,69 L32,69 A2,2 0 0,1 30,67 L30,66 A2,2 0 0,1 32,64 Z" />
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M67,52 A12,12 0 1,1 66.99,52 Z" />
    <path
        android:fillColor="#92400E"
        android:pathData="M67,55 A9,9 0 1,1 66.99,55 Z" />
    <path
        android:strokeColor="#FFFFFF"
        android:strokeWidth="2.4"
        android:strokeLineCap="round"
        android:pathData="M67,58.5 L67,64 L71.5,66.5" />
</vector>
"""

FILES["app/src/main/res/drawable/ic_stat_bell.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#FFFFFF"
        android:pathData="M12,22c1.1,0 2,-0.9 2,-2h-4c0,1.1 0.9,2 2,2zM18,16v-5c0,-3.07 -1.63,-5.64 -4.5,-6.32V4c0,-0.83 -0.67,-1.5 -1.5,-1.5S10.5,3.17 10.5,4v0.68C7.64,5.36 6,7.92 6,11v5l-2,2v1h16v-1l-2,-2z" />
</vector>
"""

FILES["app/src/main/res/mipmap-anydpi-v24/ic_launcher.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@drawable/ic_launcher_bg" />
    <item android:drawable="@drawable/ic_launcher_fg" />
</layer-list>
"""

FILES["app/src/main/res/mipmap-anydpi-v24/ic_launcher_round.xml"] = FILES["app/src/main/res/mipmap-anydpi-v24/ic_launcher.xml"]

FILES["app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_bg" />
    <foreground android:drawable="@drawable/ic_launcher_fg" />
</adaptive-icon>
"""

FILES["app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml"] = FILES["app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml"]

# Widget info (API 24+ and API 31+ with live preview)
FILES["app/src/main/res/xml/widget_info.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@string/widget_description"
    android:initialLayout="@layout/widget_schedule"
    android:minHeight="110dp"
    android:minResizeHeight="96dp"
    android:minResizeWidth="220dp"
    android:minWidth="250dp"
    android:resizeMode="horizontal|vertical"
    android:updatePeriodMillis="1800000"
    android:widgetCategory="home_screen" />
"""

FILES["app/src/main/res/xml-v31/widget_info.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@string/widget_description"
    android:initialLayout="@layout/widget_schedule"
    android:minHeight="110dp"
    android:minResizeHeight="96dp"
    android:minResizeWidth="220dp"
    android:minWidth="250dp"
    android:previewLayout="@layout/widget_schedule"
    android:resizeMode="horizontal|vertical"
    android:targetCellHeight="2"
    android:targetCellWidth="4"
    android:updatePeriodMillis="1800000"
    android:widgetCategory="home_screen" />
"""

# 14 Rich Gradient Drawables + matching Emoji Accent Tiles (for Glass & Dark themes)
GRADIENTS = [
    ("#C2924A", "#8A6026", "#5C3D15"),  # 0: Amber/Gold (История)
    ("#3B82F6", "#1D4ED8", "#1E3A8A"),  # 1: Blue (Алгебра)
    ("#6366F1", "#4338CA", "#312E81"),  # 2: Indigo (Геометрия)
    ("#0EA5E9", "#0369A1", "#0C4A6E"),  # 3: Sky (Физика)
    ("#EC4899", "#BE185D", "#831843"),  # 4: Pink (ИЗО)
    ("#D97706", "#92400E", "#451A03"),  # 5: Warm Bronze (Труд)
    ("#D946EF", "#A21CAF", "#701A75"),  # 6: Fuchsia (Музыка)
    ("#06B6D4", "#0E7490", "#164E63"),  # 7: Cyan (ФГ)
    ("#EF4444", "#B91C1C", "#7F1D1D"),  # 8: Red (Английский)
    ("#F97316", "#C2410C", "#7C2D12"),  # 9: Orange (Русский)
    ("#A855F7", "#7E22CE", "#581C87"),  # 10: Purple (Литература)
    ("#22C55E", "#15803D", "#14532D"),  # 11: Green (Биология)
    ("#14B8A6", "#0F766E", "#134E4A"),  # 12: Teal (География)
    ("#475569", "#1E293B", "#0F172A"),  # 13: Slate (По умолчанию)
]

for idx, (c1, c2, c3) in enumerate(GRADIENTS):
    FILES[f"app/src/main/res/drawable/bg_grad_{idx}.xml"] = f"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="315"
        android:centerColor="{c2}"
        android:endColor="{c3}"
        android:startColor="{c1}"
        android:type="linear" />
    <corners android:radius="24dp" />
    <stroke android:width="1dp" android:color="#26FFFFFF" />
</shape>
"""
    FILES[f"app/src/main/res/drawable/bg_emoji_grad_{idx}.xml"] = f"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="315"
        android:endColor="{c3}"
        android:startColor="{c1}"
        android:type="linear" />
    <corners android:radius="14dp" />
    <stroke android:width="1dp" android:color="#38FFFFFF" />
</shape>
"""

# Glass & Dark Widget Theme Backgrounds
FILES["app/src/main/res/drawable/bg_theme_glass.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#780F172A" />
    <corners android:radius="24dp" />
    <stroke android:width="1dp" android:color="#4DFFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/bg_theme_dark.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <gradient
        android:angle="315"
        android:endColor="#F5090E1A"
        android:startColor="#F5162033"
        android:type="linear" />
    <corners android:radius="24dp" />
    <stroke android:width="1dp" android:color="#28FFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/bg_emoji_box.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#26FFFFFF" />
    <corners android:radius="14dp" />
    <stroke android:width="1dp" android:color="#2EFFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/bg_room_pill.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#38000000" />
    <corners android:radius="99dp" />
</shape>
"""

FILES["app/src/main/res/drawable/bg_override_badge.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#38FFFFFF" />
    <corners android:radius="6dp" />
</shape>
"""

FILES["app/src/main/res/drawable/bg_next_panel.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#36000000" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#1CFFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/bg_next_panel_glass.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#40000000" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#30FFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/bg_next_panel_dark.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
    <solid android:color="#CC1A263D" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#1EFFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/progress_lesson.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<layer-list xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@android:id/background">
        <shape android:shape="rectangle">
            <corners android:radius="99dp" />
            <solid android:color="#38FFFFFF" />
        </shape>
    </item>
    <item android:id="@android:id/progress">
        <clip>
            <shape android:shape="rectangle">
                <corners android:radius="99dp" />
                <solid android:color="#FFFFFF" />
            </shape>
        </clip>
    </item>
</layer-list>
"""

FILES["app/src/main/res/drawable/dot_active.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="7dp" android:height="7dp" />
    <solid android:color="#FFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/dot_past.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="5dp" android:height="5dp" />
    <solid android:color="#99FFFFFF" />
</shape>
"""

FILES["app/src/main/res/drawable/dot_future.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <size android:width="5dp" android:height="5dp" />
    <solid android:color="#40FFFFFF" />
</shape>
"""

# Single scrollable row layout for the widget's ДАЛЬШЕ ListView
FILES["app/src/main/res/layout/widget_next_item.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_item_root"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="vertical"
    android:paddingTop="3dp"
    android:paddingBottom="3dp">

    <TextView
        android:id="@+id/widget_item_title"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:ellipsize="end"
        android:maxLines="1"
        android:text="📐 Геометрия"
        android:textColor="#FFFFFF"
        android:textSize="11.5sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/widget_item_meta"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="1dp"
        android:ellipsize="end"
        android:maxLines="1"
        android:text="14:00 • 2 ур."
        android:textColor="#BFFFFFFF"
        android:textSize="9sp" />
</LinearLayout>
"""

# Native Home Screen Widget Layout (RelativeLayout right panel fixes Redmi/MIUI ListView clipping)
FILES["app/src/main/res/layout/widget_schedule.xml"] = r"""<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:id="@+id/widget_root"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg_grad_0"
    android:orientation="horizontal"
    android:padding="14dp">

    <!-- Left side: current / next lesson -->
    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="match_parent"
        android:layout_weight="58"
        android:orientation="vertical">

        <!-- Status line + override/shortened badge -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:gravity="center_vertical"
            android:orientation="horizontal">

            <TextView
                android:id="@+id/widget_status_label"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:ellipsize="end"
                android:letterSpacing="0.06"
                android:maxLines="1"
                android:text="СЛЕДУЮЩИЙ УРОК"
                android:textColor="#D9FFFFFF"
                android:textSize="9.5sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/widget_override_badge"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginStart="6dp"
                android:background="@drawable/bg_override_badge"
                android:paddingStart="5dp"
                android:paddingTop="1dp"
                android:paddingEnd="5dp"
                android:paddingBottom="1dp"
                android:text="ИЗМ."
                android:textColor="#FFFFFF"
                android:textSize="8sp"
                android:textStyle="bold"
                android:visibility="gone" />
        </LinearLayout>

        <!-- Emoji + Subject + Lesson# & Room -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:gravity="center_vertical"
            android:orientation="horizontal">

            <TextView
                android:id="@+id/widget_emoji"
                android:layout_width="42dp"
                android:layout_height="42dp"
                android:background="@drawable/bg_emoji_box"
                android:gravity="center"
                android:text="✍️"
                android:textSize="20sp" />

            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_marginStart="9dp"
                android:layout_weight="1"
                android:orientation="vertical">

                <TextView
                    android:id="@+id/widget_subject"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:ellipsize="end"
                    android:maxLines="2"
                    android:text="Русский язык"
                    android:textColor="#FFFFFF"
                    android:textSize="15.5sp"
                    android:textStyle="bold" />

                <TextView
                    android:id="@+id/widget_room_pill"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginTop="3dp"
                    android:background="@drawable/bg_room_pill"
                    android:ellipsize="end"
                    android:maxLines="1"
                    android:paddingStart="8dp"
                    android:paddingTop="2dp"
                    android:paddingEnd="8dp"
                    android:paddingBottom="2dp"
                    android:text="1 ур. • каб. ?"
                    android:textColor="#E6FFFFFF"
                    android:textSize="10sp" />
            </LinearLayout>
        </LinearLayout>

        <!-- Flexible spacer (FrameLayout is RemoteView-safe) -->
        <FrameLayout
            android:layout_width="0dp"
            android:layout_height="0dp"
            android:layout_weight="1" />

        <!-- Bell time -->
        <TextView
            android:id="@+id/widget_time"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:ellipsize="end"
            android:maxLines="1"
            android:text="13:10 – 13:50"
            android:textColor="#FFFFFF"
            android:textSize="21sp"
            android:textStyle="bold" />

        <!-- Live Countdown Chronometer (with seconds) -->
        <Chronometer
            android:id="@+id/widget_chronometer"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:ellipsize="end"
            android:maxLines="1"
            android:textColor="#D9FFFFFF"
            android:textSize="12sp"
            android:visibility="gone" />

        <!-- Static substatus (Завтра / В понедельник / Отдых) -->
        <TextView
            android:id="@+id/widget_substatus"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="2dp"
            android:ellipsize="end"
            android:maxLines="1"
            android:text="Завтра"
            android:textColor="#D9FFFFFF"
            android:textSize="12sp" />

        <!-- Lesson Progress Bar (visible during active lesson) -->
        <ProgressBar
            android:id="@+id/widget_progress_bar"
            style="?android:attr/progressBarStyleHorizontal"
            android:layout_width="match_parent"
            android:layout_height="4dp"
            android:layout_marginTop="5dp"
            android:layout_marginEnd="6dp"
            android:max="100"
            android:progress="40"
            android:progressDrawable="@drawable/progress_lesson"
            android:visibility="gone" />

        <!-- Progress dots (up to 10 lessons: 0..9) -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="7dp"
            android:gravity="center_vertical"
            android:orientation="horizontal">

            <ImageView android:id="@+id/widget_dot_0" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_active" />
            <ImageView android:id="@+id/widget_dot_1" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" />
            <ImageView android:id="@+id/widget_dot_2" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" />
            <ImageView android:id="@+id/widget_dot_3" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" />
            <ImageView android:id="@+id/widget_dot_4" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" />
            <ImageView android:id="@+id/widget_dot_5" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" />
            <ImageView android:id="@+id/widget_dot_6" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" android:visibility="gone" />
            <ImageView android:id="@+id/widget_dot_7" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" android:visibility="gone" />
            <ImageView android:id="@+id/widget_dot_8" android:layout_width="wrap_content" android:layout_height="wrap_content" android:layout_marginEnd="5dp" android:src="@drawable/dot_future" android:visibility="gone" />
            <ImageView android:id="@+id/widget_dot_9" android:layout_width="wrap_content" android:layout_height="wrap_content" android:src="@drawable/dot_future" android:visibility="gone" />
        </LinearLayout>
    </LinearLayout>

    <!-- Right side: RelativeLayout fixes MIUI/HyperOS ListView height clipping -->
    <RelativeLayout
        android:id="@+id/widget_next_panel"
        android:layout_width="0dp"
        android:layout_height="match_parent"
        android:layout_marginStart="10dp"
        android:layout_weight="42"
        android:background="@drawable/bg_next_panel"
        android:padding="10dp">

        <TextView
            android:id="@+id/widget_next_header"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_alignParentTop="true"
            android:ellipsize="end"
            android:letterSpacing="0.07"
            android:maxLines="1"
            android:paddingBottom="4dp"
            android:text="ДАЛЬШЕ"
            android:textColor="#BFFFFFFF"
            android:textSize="9sp"
            android:textStyle="bold" />

        <TextView
            android:id="@+id/widget_next_empty"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_below="@id/widget_next_header"
            android:layout_alignParentBottom="true"
            android:gravity="center_vertical"
            android:text="Последний урок на этот день 🎉"
            android:textColor="#CCFFFFFF"
            android:textSize="11sp"
            android:visibility="gone" />

        <ListView
            android:id="@+id/widget_next_list"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_below="@id/widget_next_header"
            android:layout_alignParentBottom="true"
            android:cacheColorHint="#00000000"
            android:divider="@null"
            android:dividerHeight="0dp"
            android:fadingEdgeLength="10dp"
            android:listSelector="@android:color/transparent"
            android:requiresFadingEdge="vertical"
            android:scrollbars="none" />
    </RelativeLayout>
</LinearLayout>
"""

# === КОНЕЦ ЧАСТИ 1 ИЗ 3 ===

# ==============================================================================
# 3. KOTLIN SOURCE FILES — ЯДРО, ЛОГИ, КОД ПЕРЕНОСА, УВЕДОМЛЕНИЯ И ВИДЖЕТ (v1.5)
# ==============================================================================
PKG_DIR = "app/src/main/java/com/uroki/widget"

FILES[f"{PKG_DIR}/UrokiApp.kt"] = r"""package com.uroki.widget

import android.app.Application

class UrokiApp : Application() {
    override fun onCreate() {
        super.onCreate()
        AppLogger.installCrashHandler(this)
        LessonNotificationHelper.ensureChannel(this)
        AppLogger.info(this, "App", "Запуск приложения v1.5")
    }
}
"""

FILES[f"{PKG_DIR}/AppLogger.kt"] = r"""package com.uroki.widget

import android.content.Context
import android.os.Build
import org.json.JSONArray
import org.json.JSONObject
import java.io.PrintWriter
import java.io.StringWriter
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

data class LogEntry(
    val timestamp: Long,
    val level: String,
    val tag: String,
    val message: String
)

object AppLogger {
    private const val PREFS_NAME = "uroki_widget_logs_v1"
    private const val KEY_LOGS = "logs_json"
    private const val MAX_LOGS = 150

    const val LEVEL_INFO = "INFO"
    const val LEVEL_ERROR = "ERR"

    private val lock = Any()
    @Volatile
    private var crashHandlerInstalled = false

    fun installCrashHandler(context: Context) {
        if (crashHandlerInstalled) return
        crashHandlerInstalled = true
        val appCtx = context.applicationContext
        val previous = Thread.getDefaultUncaughtExceptionHandler()
        Thread.setDefaultUncaughtExceptionHandler { thread, throwable ->
            try {
                error(appCtx, "CRASH", "Вылет в потоке ${thread.name}", throwable)
            } catch (_: Exception) {
            }
            previous?.uncaughtException(thread, throwable)
        }
    }

    fun info(context: Context, tag: String, message: String) {
        append(context, LEVEL_INFO, tag, message)
    }

    fun error(context: Context, tag: String, message: String, throwable: Throwable? = null) {
        val fullMsg = if (throwable != null) {
            val sw = StringWriter()
            throwable.printStackTrace(PrintWriter(sw))
            val trace = sw.toString().trim().take(900)
            "$message: ${throwable.javaClass.simpleName}: ${throwable.message ?: ""}\n$trace"
        } else {
            message
        }
        append(context, LEVEL_ERROR, tag, fullMsg)
    }

    private fun append(context: Context, level: String, tag: String, message: String) {
        synchronized(lock) {
            try {
                val appCtx = context.applicationContext
                val prefs = appCtx.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
                val raw = prefs.getString(KEY_LOGS, null)
                val arr = if (raw != null) {
                    try {
                        JSONArray(raw)
                    } catch (_: Exception) {
                        JSONArray()
                    }
                } else {
                    JSONArray()
                }

                arr.put(JSONObject().apply {
                    put("ts", System.currentTimeMillis())
                    put("lvl", level)
                    put("tag", tag)
                    put("msg", message.take(1200))
                })

                val trimmed = if (arr.length() > MAX_LOGS) {
                    val out = JSONArray()
                    val start = arr.length() - MAX_LOGS
                    for (i in start until arr.length()) {
                        out.put(arr.get(i))
                    }
                    out
                } else {
                    arr
                }

                val editor = prefs.edit().putString(KEY_LOGS, trimmed.toString())
                if (level == LEVEL_ERROR) {
                    editor.commit()
                } else {
                    editor.apply()
                }
            } catch (_: Exception) {
            }
        }
    }

    fun getEntries(context: Context, onlyErrors: Boolean = false): List<LogEntry> {
        synchronized(lock) {
            return try {
                val prefs = context.applicationContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
                val raw = prefs.getString(KEY_LOGS, null) ?: return emptyList()
                val arr = JSONArray(raw)
                val list = mutableListOf<LogEntry>()
                for (i in 0 until arr.length()) {
                    val obj = arr.optJSONObject(i) ?: continue
                    val lvl = obj.optString("lvl", LEVEL_INFO)
                    if (onlyErrors && lvl != LEVEL_ERROR) continue
                    list.add(
                        LogEntry(
                            timestamp = obj.optLong("ts", 0L),
                            level = lvl,
                            tag = obj.optString("tag", "App"),
                            message = obj.optString("msg", "")
                        )
                    )
                }
                list.reversed()
            } catch (_: Exception) {
                emptyList()
            }
        }
    }

    fun formatForCopy(context: Context, onlyErrors: Boolean = false): String {
        val entries = getEntries(context, onlyErrors)
        val df = SimpleDateFormat("dd.MM HH:mm:ss", Locale.US)
        val sb = StringBuilder()
        sb.appendLine("=== Расписание уроков v1.5 ===")
        sb.appendLine("Устройство: ${Build.MANUFACTURER} ${Build.MODEL} (Android ${Build.VERSION.RELEASE}, API ${Build.VERSION.SDK_INT})")
        sb.appendLine("Записей: ${entries.size} (${if (onlyErrors) "только ошибки" else "все"})")
        sb.appendLine("==============================")
        if (entries.isEmpty()) {
            sb.appendLine("Лог пуст.")
        } else {
            entries.forEach { e ->
                val t = df.format(Date(e.timestamp))
                sb.appendLine("[$t] [${e.level}] [${e.tag}] ${e.message}")
            }
        }
        return sb.toString().trim()
    }

    fun clear(context: Context) {
        synchronized(lock) {
            context.applicationContext
                .getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
                .edit()
                .remove(KEY_LOGS)
                .apply()
        }
    }
}
"""

FILES[f"{PKG_DIR}/Models.kt"] = r"""package com.uroki.widget

import android.graphics.Color
import org.json.JSONArray
import org.json.JSONObject
import java.util.Calendar
import java.util.Locale

data class Lesson(
    var slot: Int,
    var subject: String,
    var room: String = "",
    var cancelled: Boolean = false
)

data class BellSlot(
    var start: String,
    var end: String
)

data class SubjectStyle(
    val emoji: String,
    val gradIndex: Int
)

data class GradientPalette(
    val startColor: Int,
    val centerColor: Int,
    val endColor: Int,
    val drawableRes: Int,
    val emojiDrawableRes: Int
)

object WidgetTheme {
    const val GRADIENT = "GRADIENT"
    const val GLASS = "GLASS"
    const val DARK = "DARK"
}

object ShortenMode {
    const val MINUS10 = "MINUS10"
    const val SHIFT1_30 = "SHIFT1_30"
    const val SHIFT2_30 = "SHIFT2_30"

    fun shortLabel(mode: String?): String = when (mode) {
        MINUS10 -> "−10 мин ✓"
        SHIFT1_30 -> "1 см. 08:00 ✓"
        SHIFT2_30 -> "2 см. 11:00 ✓"
        else -> "Выкл ▼"
    }

    fun description(mode: String?): String = when (mode) {
        MINUS10 -> "Обычная: уроки −10 мин, перемены те же"
        SHIFT1_30 -> "1 смена: с 08:00 (уроки 30 мин, перемены 10)"
        SHIFT2_30 -> "2 смена: с 11:00 (уроки 30 мин, перемены 10)"
        else -> "Обычные звонки • нажми, чтобы выбрать вариант"
    }
}

data class AppState(
    var minLesson: Int = 0,
    var maxLesson: Int = 6,
    var bells: MutableMap<Int, BellSlot> = mutableMapOf(),
    var baseSchedule: MutableMap<Int, MutableList<Lesson>> = mutableMapOf(),
    var weekKey: String = currentWeekKey(),
    var weeklyOverrides: MutableMap<Int, MutableList<Lesson>> = mutableMapOf(),
    var weeklyShortenedModes: MutableMap<Int, String> = mutableMapOf(),
    var weeklyBellOverrides: MutableMap<Int, MutableMap<Int, BellSlot>> = mutableMapOf(),
    var weeklyNoLessonDays: MutableSet<Int> = mutableSetOf(),
    var customStyles: MutableMap<String, SubjectStyle> = mutableMapOf(),
    var widgetTheme: String = WidgetTheme.GRADIENT,
    // v1.5 options (backward-compatible defaults)
    var hideUnknownRoom: Boolean = false,
    var showProgressBar: Boolean = true,
    var notifyBeforeEnabled: Boolean = false,
    var notifyBeforeMinutes: Int = 3
)

object ScheduleMeta {
    val DAY_SHORT = mapOf(1 to "Пн", 2 to "Вт", 3 to "Ср", 4 to "Чт", 5 to "Пт")
    val DAY_FULL = mapOf(
        1 to "Понедельник",
        2 to "Вторник",
        3 to "Среда",
        4 to "Четверг",
        5 to "Пятница"
    )
    val DAY_ACC = mapOf(
        1 to "В понедельник",
        2 to "Во вторник",
        3 to "В среду",
        4 to "В четверг",
        5 to "В пятницу"
    )

    val POPULAR_SUBJECTS = listOf(
        "Русский язык", "Алгебра", "Геометрия", "Литература", "Физика",
        "История", "Английский язык", "География", "Биология", "Информатика",
        "Химия", "Обществознание", "Физкультура", "Труд", "ИЗО",
        "Музыка", "Вероятность и статистика", "ФГ", "ОБЗР"
    )

    val POPULAR_EMOJIS = listOf(
        "📚", "✍️", "➗", "📐", "⚡", "🏛️", "🇬🇧", "📖",
        "🌍", "🌿", "💻", "🏃", "🛠️", "🎨", "🎵", "📊",
        "🧠", "🧪", "⚖️", "🛡️", "🔭", "🎭", "🧮", "📝"
    )

    val GRADIENTS = listOf(
        GradientPalette(Color.parseColor("#C2924A"), Color.parseColor("#8A6026"), Color.parseColor("#5C3D15"), R.drawable.bg_grad_0, R.drawable.bg_emoji_grad_0),
        GradientPalette(Color.parseColor("#3B82F6"), Color.parseColor("#1D4ED8"), Color.parseColor("#1E3A8A"), R.drawable.bg_grad_1, R.drawable.bg_emoji_grad_1),
        GradientPalette(Color.parseColor("#6366F1"), Color.parseColor("#4338CA"), Color.parseColor("#312E81"), R.drawable.bg_grad_2, R.drawable.bg_emoji_grad_2),
        GradientPalette(Color.parseColor("#0EA5E9"), Color.parseColor("#0369A1"), Color.parseColor("#0C4A6E"), R.drawable.bg_grad_3, R.drawable.bg_emoji_grad_3),
        GradientPalette(Color.parseColor("#EC4899"), Color.parseColor("#BE185D"), Color.parseColor("#831843"), R.drawable.bg_grad_4, R.drawable.bg_emoji_grad_4),
        GradientPalette(Color.parseColor("#D97706"), Color.parseColor("#92400E"), Color.parseColor("#451A03"), R.drawable.bg_grad_5, R.drawable.bg_emoji_grad_5),
        GradientPalette(Color.parseColor("#D946EF"), Color.parseColor("#A21CAF"), Color.parseColor("#701A75"), R.drawable.bg_grad_6, R.drawable.bg_emoji_grad_6),
        GradientPalette(Color.parseColor("#06B6D4"), Color.parseColor("#0E7490"), Color.parseColor("#164E63"), R.drawable.bg_grad_7, R.drawable.bg_emoji_grad_7),
        GradientPalette(Color.parseColor("#EF4444"), Color.parseColor("#B91C1C"), Color.parseColor("#7F1D1D"), R.drawable.bg_grad_8, R.drawable.bg_emoji_grad_8),
        GradientPalette(Color.parseColor("#F97316"), Color.parseColor("#C2410C"), Color.parseColor("#7C2D12"), R.drawable.bg_grad_9, R.drawable.bg_emoji_grad_9),
        GradientPalette(Color.parseColor("#A855F7"), Color.parseColor("#7E22CE"), Color.parseColor("#581C87"), R.drawable.bg_grad_10, R.drawable.bg_emoji_grad_10),
        GradientPalette(Color.parseColor("#22C55E"), Color.parseColor("#15803D"), Color.parseColor("#14532D"), R.drawable.bg_grad_11, R.drawable.bg_emoji_grad_11),
        GradientPalette(Color.parseColor("#14B8A6"), Color.parseColor("#0F766E"), Color.parseColor("#134E4A"), R.drawable.bg_grad_12, R.drawable.bg_emoji_grad_12),
        GradientPalette(Color.parseColor("#475569"), Color.parseColor("#1E293B"), Color.parseColor("#0F172A"), R.drawable.bg_grad_13, R.drawable.bg_emoji_grad_13)
    )

    private val BUILTIN_STYLES = mapOf(
        "история" to SubjectStyle("🏛️", 0),
        "алгебра" to SubjectStyle("➗", 1),
        "математика" to SubjectStyle("➗", 1),
        "геометрия" to SubjectStyle("📐", 2),
        "физика" to SubjectStyle("⚡", 3),
        "изо" to SubjectStyle("🎨", 4),
        "труд" to SubjectStyle("🛠️", 5),
        "технология" to SubjectStyle("🛠️", 5),
        "музыка" to SubjectStyle("🎵", 6),
        "фг" to SubjectStyle("🧠", 7),
        "английский" to SubjectStyle("🇬🇧", 8),
        "русский" to SubjectStyle("✍️", 9),
        "литература" to SubjectStyle("📖", 10),
        "лит-ра" to SubjectStyle("📖", 10),
        "биология" to SubjectStyle("🌿", 11),
        "география" to SubjectStyle("🌍", 12),
        "информатика" to SubjectStyle("💻", 3),
        "физкультура" to SubjectStyle("🏃", 5),
        "физ-ра" to SubjectStyle("🏃", 5),
        "вероятность" to SubjectStyle("📊", 10),
        "химия" to SubjectStyle("🧪", 11),
        "обществознание" to SubjectStyle("⚖️", 0),
        "обзр" to SubjectStyle("🛡️", 8),
        "обж" to SubjectStyle("🛡️", 8)
    )

    fun resolveStyle(subject: String, customStyles: Map<String, SubjectStyle>): SubjectStyle {
        val key = subject.trim().lowercase(Locale.getDefault())
        customStyles[key]?.let { return it }
        BUILTIN_STYLES[key]?.let { return it }
        for ((k, v) in BUILTIN_STYLES) {
            if (key.contains(k)) return v
        }
        return SubjectStyle("📚", 13)
    }

    fun getGradient(index: Int): GradientPalette {
        return GRADIENTS.getOrElse(index) { GRADIENTS.last() }
    }

    fun formatRoom(room: String, hideUnknown: Boolean = false): String {
        val trimmed = room.trim()
        return when {
            trimmed.isNotEmpty() -> "каб. $trimmed"
            hideUnknown -> ""
            else -> "каб. ?"
        }
    }

    fun formatLessonMeta(slot: Int, room: String, hideUnknown: Boolean): String {
        val r = formatRoom(room, hideUnknown)
        return if (r.isEmpty()) "$slot ур." else "$slot ур. • $r"
    }

    fun formatNextMeta(startStr: String, slot: Int, room: String, hideUnknown: Boolean): String {
        val r = formatRoom(room, hideUnknown)
        return if (r.isEmpty()) "$startStr • $slot ур." else "$startStr • $slot ур. • $r"
    }

    fun shortName(subject: String): String {
        return when (subject.trim()) {
            "Английский язык" -> "Английский"
            "Вероятность и статистика" -> "Вероятность"
            "Русский язык" -> "Русский"
            else -> subject.trim()
        }
    }
}

fun currentWeekKey(cal: Calendar = Calendar.getInstance()): String {
    val c = (cal.clone() as Calendar).apply {
        firstDayOfWeek = Calendar.MONDAY
        minimalDaysInFirstWeek = 4
    }
    val year = c.get(Calendar.YEAR)
    val week = c.get(Calendar.WEEK_OF_YEAR)
    val month = c.get(Calendar.MONTH)
    val isoYear = when {
        month == Calendar.JANUARY && week >= 52 -> year - 1
        month == Calendar.DECEMBER && week == 1 -> year + 1
        else -> year
    }
    return String.format(Locale.US, "%04d-W%02d", isoYear, week)
}

fun timeToMinutes(t: String): Int {
    val parts = t.split(":")
    if (parts.size != 2) return -1
    val h = parts[0].toIntOrNull() ?: return -1
    val m = parts[1].toIntOrNull() ?: return -1
    return h * 60 + m
}

fun formatTimeHM(h: Int, m: Int): String = String.format(Locale.US, "%02d:%02d", h, m)

fun minutesToTimeStr(totalMinutes: Int): String {
    val clamped = totalMinutes.coerceIn(0, 23 * 60 + 59)
    return formatTimeHM(clamped / 60, clamped % 60)
}

fun AppState.toJsonString(): String {
    val root = JSONObject()
    root.put("minLesson", minLesson)
    root.put("maxLesson", maxLesson)
    root.put("weekKey", weekKey)
    root.put("widgetTheme", widgetTheme)
    root.put("hideUnknownRoom", hideUnknownRoom)
    root.put("showProgressBar", showProgressBar)
    root.put("notifyBeforeEnabled", notifyBeforeEnabled)
    root.put("notifyBeforeMinutes", notifyBeforeMinutes)

    val bellsObj = JSONObject()
    bells.forEach { (slot, b) ->
        bellsObj.put(slot.toString(), JSONObject().apply {
            put("start", b.start)
            put("end", b.end)
        })
    }
    root.put("bells", bellsObj)

    fun encodeDays(map: Map<Int, List<Lesson>>): JSONObject {
        val obj = JSONObject()
        map.forEach { (day, list) ->
            val arr = JSONArray()
            list.forEach { l ->
                arr.put(JSONObject().apply {
                    put("slot", l.slot)
                    put("subject", l.subject)
                    put("room", l.room)
                    put("cancelled", l.cancelled)
                })
            }
            obj.put(day.toString(), arr)
        }
        return obj
    }

    root.put("baseSchedule", encodeDays(baseSchedule))
    root.put("weeklyOverrides", encodeDays(weeklyOverrides))

    val shortModesObj = JSONObject()
    weeklyShortenedModes.forEach { (day, mode) ->
        shortModesObj.put(day.toString(), mode)
    }
    root.put("weeklyShortenedModes", shortModesObj)

    val weekBellsObj = JSONObject()
    weeklyBellOverrides.forEach { (day, slotsMap) ->
        if (slotsMap.isNotEmpty()) {
            val dayObj = JSONObject()
            slotsMap.forEach { (slot, b) ->
                dayObj.put(slot.toString(), JSONObject().apply {
                    put("start", b.start)
                    put("end", b.end)
                })
            }
            weekBellsObj.put(day.toString(), dayObj)
        }
    }
    root.put("weeklyBellOverrides", weekBellsObj)

    val noLessonArr = JSONArray()
    weeklyNoLessonDays.forEach { noLessonArr.put(it) }
    root.put("weeklyNoLessonDays", noLessonArr)

    val stylesObj = JSONObject()
    customStyles.forEach { (k, st) ->
        stylesObj.put(k, JSONObject().apply {
            put("emoji", st.emoji)
            put("gradIndex", st.gradIndex)
        })
    }
    root.put("customStyles", stylesObj)

    return root.toString()
}

fun appStateFromJson(raw: String): AppState {
    val root = JSONObject(raw)
    val parsedTheme = root.optString("widgetTheme", WidgetTheme.GRADIENT)
    val safeTheme = if (parsedTheme == WidgetTheme.GLASS || parsedTheme == WidgetTheme.DARK) parsedTheme else WidgetTheme.GRADIENT
    val parsedNotifyMin = root.optInt("notifyBeforeMinutes", 3).let {
        if (it in listOf(1, 2, 3, 5, 10)) it else 3
    }

    val state = AppState(
        minLesson = root.optInt("minLesson", 0).coerceIn(0, 9),
        maxLesson = root.optInt("maxLesson", 6).coerceIn(0, 9),
        weekKey = root.optString("weekKey", currentWeekKey()),
        widgetTheme = safeTheme,
        hideUnknownRoom = root.optBoolean("hideUnknownRoom", false),
        showProgressBar = root.optBoolean("showProgressBar", true),
        notifyBeforeEnabled = root.optBoolean("notifyBeforeEnabled", false),
        notifyBeforeMinutes = parsedNotifyMin
    )
    if (state.minLesson > state.maxLesson) state.maxLesson = state.minLesson

    val bellsObj = root.optJSONObject("bells")
    if (bellsObj != null) {
        val keys = bellsObj.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            val slot = k.toIntOrNull() ?: continue
            val b = bellsObj.optJSONObject(k) ?: continue
            state.bells[slot] = BellSlot(b.optString("start", "13:10"), b.optString("end", "13:50"))
        }
    }

    fun decodeDays(obj: JSONObject?): MutableMap<Int, MutableList<Lesson>> {
        val result = mutableMapOf<Int, MutableList<Lesson>>()
        if (obj == null) return result
        val keys = obj.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            val day = k.toIntOrNull() ?: continue
            if (day !in 1..5) continue
            val arr = obj.optJSONArray(k) ?: continue
            val list = mutableListOf<Lesson>()
            for (i in 0 until arr.length()) {
                val item = arr.optJSONObject(i) ?: continue
                list.add(
                    Lesson(
                        slot = item.optInt("slot", 1).coerceIn(0, 9),
                        subject = item.optString("subject", ""),
                        room = item.optString("room", ""),
                        cancelled = item.optBoolean("cancelled", false)
                    )
                )
            }
            result[day] = list
        }
        return result
    }

    state.baseSchedule = decodeDays(root.optJSONObject("baseSchedule"))
    for (d in 1..5) {
        if (!state.baseSchedule.containsKey(d)) state.baseSchedule[d] = mutableListOf()
    }
    state.weeklyOverrides = decodeDays(root.optJSONObject("weeklyOverrides"))

    val shortModesObj = root.optJSONObject("weeklyShortenedModes")
    if (shortModesObj != null) {
        val keys = shortModesObj.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            val d = k.toIntOrNull() ?: continue
            val m = shortModesObj.optString(k, "")
            if (d in 1..5 && m.isNotBlank()) state.weeklyShortenedModes[d] = m
        }
    } else {
        val shortArr = root.optJSONArray("weeklyShortenedDays")
        if (shortArr != null) {
            for (i in 0 until shortArr.length()) {
                val d = shortArr.optInt(i, -1)
                if (d in 1..5) state.weeklyShortenedModes[d] = ShortenMode.MINUS10
            }
        }
    }

    val noLessonArr = root.optJSONArray("weeklyNoLessonDays")
    if (noLessonArr != null) {
        for (i in 0 until noLessonArr.length()) {
            val d = noLessonArr.optInt(i, -1)
            if (d in 1..5) state.weeklyNoLessonDays.add(d)
        }
    }

    val weekBellsObj = root.optJSONObject("weeklyBellOverrides")
    if (weekBellsObj != null) {
        val dayKeys = weekBellsObj.keys()
        while (dayKeys.hasNext()) {
            val dk = dayKeys.next()
            val d = dk.toIntOrNull() ?: continue
            if (d !in 1..5) continue
            val slotsObj = weekBellsObj.optJSONObject(dk) ?: continue
            val slotsMap = mutableMapOf<Int, BellSlot>()
            val slotKeys = slotsObj.keys()
            while (slotKeys.hasNext()) {
                val sk = slotKeys.next()
                val slot = sk.toIntOrNull() ?: continue
                if (slot !in 0..9) continue
                val b = slotsObj.optJSONObject(sk) ?: continue
                slotsMap[slot] = BellSlot(b.optString("start", "13:10"), b.optString("end", "13:50"))
            }
            if (slotsMap.isNotEmpty()) {
                state.weeklyBellOverrides[d] = slotsMap
            }
        }
    }

    val stylesObj = root.optJSONObject("customStyles")
    if (stylesObj != null) {
        val keys = stylesObj.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            val st = stylesObj.optJSONObject(k) ?: continue
            state.customStyles[k] = SubjectStyle(
                emoji = st.optString("emoji", "📚"),
                gradIndex = st.optInt("gradIndex", 13).coerceIn(0, ScheduleMeta.GRADIENTS.lastIndex)
            )
        }
    }

    val fallbackBells = ScheduleRepository.presetSecondShiftBells()
    for (s in 0..9) {
        if (!state.bells.containsKey(s)) {
            state.bells[s] = fallbackBells[s]!!.copy()
        }
    }

    return state
}
"""

FILES[f"{PKG_DIR}/ScheduleShareCodec.kt"] = r"""package com.uroki.widget

import android.util.Base64
import java.io.ByteArrayInputStream
import java.io.ByteArrayOutputStream
import java.util.zip.GZIPInputStream
import java.util.zip.GZIPOutputStream

object ScheduleShareCodec {
    const val PREFIX = "UROKI1:"

    fun encode(state: AppState): String {
        val jsonBytes = state.toJsonString().toByteArray(Charsets.UTF_8)
        val baos = ByteArrayOutputStream()
        GZIPOutputStream(baos).use { gz ->
            gz.write(jsonBytes)
        }
        val b64 = Base64.encodeToString(
            baos.toByteArray(),
            Base64.NO_WRAP or Base64.URL_SAFE or Base64.NO_PADDING
        )
        return PREFIX + b64
    }

    fun decode(rawInput: String): AppState {
        val cleaned = rawInput.trim().replace("\\s+".toRegex(), "")
        if (!cleaned.startsWith(PREFIX)) {
            throw IllegalArgumentException("Код должен начинаться с $PREFIX")
        }
        val payload = cleaned.removePrefix(PREFIX)
        if (payload.isEmpty()) {
            throw IllegalArgumentException("Пустой код расписания")
        }
        val compressed = Base64.decode(payload, Base64.URL_SAFE or Base64.NO_WRAP)
        val jsonStr = GZIPInputStream(ByteArrayInputStream(compressed)).bufferedReader(Charsets.UTF_8).use {
            it.readText()
        }
        if (!jsonStr.trim().startsWith("{")) {
            throw IllegalArgumentException("Повреждённый формат данных")
        }
        return appStateFromJson(jsonStr)
    }
}
"""

FILES[f"{PKG_DIR}/ScheduleRepository.kt"] = r"""package com.uroki.widget

import android.content.Context
import org.json.JSONArray

object ScheduleRepository {
    private const val PREFS_NAME = "uroki_widget_prefs_v1"
    private const val KEY_STATE = "app_state_json"
    private const val KEY_UNDO_STACK = "undo_stack_json"
    private const val MAX_UNDO = 25

    fun presetSecondShiftBells(): MutableMap<Int, BellSlot> = mutableMapOf(
        0 to BellSlot("12:20", "13:00"),
        1 to BellSlot("13:10", "13:50"),
        2 to BellSlot("14:00", "14:40"),
        3 to BellSlot("14:50", "15:30"),
        4 to BellSlot("15:40", "16:20"),
        5 to BellSlot("16:25", "17:05"),
        6 to BellSlot("17:10", "17:50"),
        7 to BellSlot("17:55", "18:35"),
        8 to BellSlot("18:40", "19:20"),
        9 to BellSlot("19:25", "20:05")
    )

    fun presetFirstShiftBells(): MutableMap<Int, BellSlot> = mutableMapOf(
        0 to BellSlot("07:40", "08:20"),
        1 to BellSlot("08:30", "09:10"),
        2 to BellSlot("09:20", "10:00"),
        3 to BellSlot("10:20", "11:00"),
        4 to BellSlot("11:20", "12:00"),
        5 to BellSlot("12:15", "12:55"),
        6 to BellSlot("13:05", "13:45"),
        7 to BellSlot("13:55", "14:35"),
        8 to BellSlot("14:45", "15:25"),
        9 to BellSlot("15:35", "16:15")
    )

    fun presetShortBells(): MutableMap<Int, BellSlot> = mutableMapOf(
        0 to BellSlot("08:00", "08:30"),
        1 to BellSlot("08:40", "09:10"),
        2 to BellSlot("09:20", "09:50"),
        3 to BellSlot("10:00", "10:30"),
        4 to BellSlot("10:40", "11:10"),
        5 to BellSlot("11:20", "11:50"),
        6 to BellSlot("12:00", "12:30"),
        7 to BellSlot("12:40", "13:10"),
        8 to BellSlot("13:20", "13:50"),
        9 to BellSlot("14:00", "14:30")
    )

    fun createDefaultState(): AppState {
        return AppState(
            minLesson = 0,
            maxLesson = 6,
            bells = presetSecondShiftBells(),
            weekKey = currentWeekKey(),
            baseSchedule = mutableMapOf(
                1 to mutableListOf(
                    Lesson(1, "Русский язык"),
                    Lesson(2, "Геометрия"),
                    Lesson(3, "Литература"),
                    Lesson(4, "География"),
                    Lesson(5, "История"),
                    Lesson(6, "ИЗО")
                ),
                2 to mutableListOf(
                    Lesson(1, "Русский язык"),
                    Lesson(2, "Физика"),
                    Lesson(3, "Труд"),
                    Lesson(4, "Труд"),
                    Lesson(5, "История"),
                    Lesson(6, "Английский язык")
                ),
                3 to mutableListOf(
                    Lesson(0, "Алгебра"),
                    Lesson(1, "Физкультура"),
                    Lesson(2, "Геометрия"),
                    Lesson(3, "Вероятность и статистика"),
                    Lesson(4, "Музыка"),
                    Lesson(5, "Русский язык"),
                    Lesson(6, "Английский язык")
                ),
                4 to mutableListOf(
                    Lesson(1, "Русский язык"),
                    Lesson(2, "История"),
                    Lesson(3, "Алгебра"),
                    Lesson(4, "ФГ"),
                    Lesson(5, "Литература"),
                    Lesson(6, "География")
                ),
                5 to mutableListOf(
                    Lesson(0, "Физкультура"),
                    Lesson(1, "Английский язык"),
                    Lesson(2, "Алгебра"),
                    Lesson(3, "Информатика"),
                    Lesson(4, "Биология"),
                    Lesson(5, "Русский язык"),
                    Lesson(6, "Физика")
                )
            ),
            weeklyOverrides = mutableMapOf(),
            weeklyShortenedModes = mutableMapOf(),
            weeklyBellOverrides = mutableMapOf(),
            weeklyNoLessonDays = mutableSetOf(),
            customStyles = mutableMapOf(),
            widgetTheme = WidgetTheme.GRADIENT
        )
    }

    fun load(context: Context): AppState {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val raw = prefs.getString(KEY_STATE, null)
        val state = if (raw != null) {
            try {
                appStateFromJson(raw)
            } catch (e: Exception) {
                AppLogger.error(context, "Repo", "Ошибка чтения состояния, сброс на дефолт", e)
                createDefaultState()
            }
        } else {
            createDefaultState()
        }

        val nowWeek = currentWeekKey()
        if (state.weekKey != nowWeek) {
            AppLogger.info(context, "Repo", "Новая неделя ($nowWeek): автосброс временных правок")
            state.weekKey = nowWeek
            state.weeklyOverrides.clear()
            state.weeklyShortenedModes.clear()
            state.weeklyBellOverrides.clear()
            state.weeklyNoLessonDays.clear()
            saveInternal(context, state)
        }
        return state
    }

    private fun saveInternal(context: Context, state: AppState) {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        prefs.edit().putString(KEY_STATE, state.toJsonString()).apply()
    }

    fun commit(context: Context, state: AppState, recordUndo: Boolean = true) {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        if (recordUndo) {
            val previous = prefs.getString(KEY_STATE, null) ?: createDefaultState().toJsonString()
            pushUndoSnapshot(context, previous)
        }
        state.weekKey = currentWeekKey()
        saveInternal(context, state)
        ScheduleWidgetProvider.updateAllWidgets(context, forceListRebind = true)
        LessonNotificationHelper.scheduleNext(context, state)
    }

    private fun getUndoList(context: Context): MutableList<String> {
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        val raw = prefs.getString(KEY_UNDO_STACK, null) ?: return mutableListOf()
        return try {
            val arr = JSONArray(raw)
            MutableList(arr.length()) { arr.getString(it) }
        } catch (_: Exception) {
            mutableListOf()
        }
    }

    private fun saveUndoList(context: Context, list: List<String>) {
        val arr = JSONArray()
        list.forEach { arr.put(it) }
        val prefs = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
        prefs.edit().putString(KEY_UNDO_STACK, arr.toString()).apply()
    }

    private fun pushUndoSnapshot(context: Context, snapshotJson: String) {
        val list = getUndoList(context)
        if (list.lastOrNull() == snapshotJson) return
        list.add(snapshotJson)
        while (list.size > MAX_UNDO) {
            list.removeAt(0)
        }
        saveUndoList(context, list)
    }

    fun undoCount(context: Context): Int = getUndoList(context).size

    fun undo(context: Context): AppState? {
        val list = getUndoList(context)
        if (list.isEmpty()) return null
        val previousJson = list.removeAt(list.lastIndex)
        saveUndoList(context, list)
        val restored = try {
            appStateFromJson(previousJson)
        } catch (e: Exception) {
            AppLogger.error(context, "Repo", "Ошибка Undo", e)
            return null
        }
        saveInternal(context, restored)
        ScheduleWidgetProvider.updateAllWidgets(context, forceListRebind = true)
        LessonNotificationHelper.scheduleNext(context, restored)
        AppLogger.info(context, "Repo", "Выполнен Undo (осталось ${list.size})")
        return restored
    }
}
"""

FILES[f"{PKG_DIR}/ScheduleCalculator.kt"] = r"""package com.uroki.widget

import java.util.Calendar

data class ActiveLesson(
    val slot: Int,
    val subject: String,
    val room: String,
    val startStr: String,
    val endStr: String,
    val startMin: Int,
    val endMin: Int
)

data class WidgetSnapshot(
    val isEmpty: Boolean,
    val isLessonActive: Boolean,
    val lessonProgressPercent: Int,
    val statusLabel: String,
    val overrideBadgeText: String?,
    val emoji: String,
    val gradIndex: Int,
    val subject: String,
    val roomText: String,
    val timeRange: String,
    val countdownTargetMillis: Long?,
    val countdownPrefix: String,
    val staticSubstatus: String,
    val totalDots: Int,
    val activeDotIndex: Int,
    val upcoming: List<ActiveLesson>,
    val nextAlarmMillis: Long
)

data class NextNotifyTarget(
    val triggerAtMillis: Long,
    val lesson: ActiveLesson,
    val minutesBefore: Int,
    val notifyKey: String
)

object ScheduleCalculator {

    private const val SHORTEN_MINUTES = 10
    private const val PROGRESS_REFRESH_INTERVAL_MS = 120_000L

    fun calDayToIsoDay(calDay: Int): Int {
        return if (calDay == Calendar.SUNDAY) 7 else calDay - 1
    }

    fun getEffectiveBellsForDay(
        state: AppState,
        isoDay: Int,
        ignoreShortened: Boolean = false
    ): Map<Int, BellSlot> {
        val baseBells = mutableMapOf<Int, BellSlot>()
        val mode = state.weeklyShortenedModes[isoDay]
        if (ignoreShortened || mode == null) {
            state.bells.forEach { (k, v) -> baseBells[k] = v.copy() }
        } else if (mode == ShortenMode.SHIFT1_30 || mode == ShortenMode.SHIFT2_30) {
            val firstLessonStart = if (mode == ShortenMode.SHIFT1_30) 8 * 60 else 11 * 60
            for (s in 0..9) {
                val startMin = (firstLessonStart + (s - 1) * 40).coerceAtLeast(0)
                val endMin = (startMin + 30).coerceAtMost(23 * 60 + 59)
                baseBells[s] = BellSlot(minutesToTimeStr(startMin), minutesToTimeStr(endMin))
            }
        } else {
            val anchor = if (1 in state.minLesson..state.maxLesson && state.bells.containsKey(1)) {
                1
            } else {
                state.minLesson
            }
            val anchorOrig = state.bells[anchor]
            if (anchorOrig == null) {
                state.bells.forEach { (k, v) -> baseBells[k] = v.copy() }
            } else {
                val anchorStart = timeToMinutes(anchorOrig.start)
                val anchorEnd = timeToMinutes(anchorOrig.end)
                if (anchorStart < 0 || anchorEnd < 0) {
                    state.bells.forEach { (k, v) -> baseBells[k] = v.copy() }
                } else {
                    val anchorDur = (anchorEnd - anchorStart - SHORTEN_MINUTES).coerceAtLeast(5)
                    val newStarts = mutableMapOf<Int, Int>()
                    val newEnds = mutableMapOf<Int, Int>()
                    newStarts[anchor] = anchorStart
                    newEnds[anchor] = (anchorStart + anchorDur).coerceAtMost(23 * 60 + 59)

                    var prevSlot = anchor
                    for (s in (anchor + 1)..9) {
                        val origCur = state.bells[s] ?: continue
                        val origPrev = state.bells[prevSlot] ?: continue
                        val curS = timeToMinutes(origCur.start)
                        val curE = timeToMinutes(origCur.end)
                        val prevE = timeToMinutes(origPrev.end)
                        if (curS < 0 || curE < 0 || prevE < 0) continue

                        val breakMin = (curS - prevE).coerceAtLeast(0)
                        val dur = (curE - curS - SHORTEN_MINUTES).coerceAtLeast(5)
                        val ns = (newEnds[prevSlot]!! + breakMin).coerceAtMost(23 * 60 + 54)
                        val ne = (ns + dur).coerceAtMost(23 * 60 + 59)
                        newStarts[s] = ns
                        newEnds[s] = ne
                        prevSlot = s
                    }

                    var nextSlot = anchor
                    for (s in (anchor - 1) downTo 0) {
                        val origCur = state.bells[s] ?: continue
                        val origNext = state.bells[nextSlot] ?: continue
                        val curS = timeToMinutes(origCur.start)
                        val curE = timeToMinutes(origCur.end)
                        val nextS = timeToMinutes(origNext.start)
                        if (curS < 0 || curE < 0 || nextS < 0) continue

                        val breakMin = (nextS - curE).coerceAtLeast(0)
                        val dur = (curE - curS - SHORTEN_MINUTES).coerceAtLeast(5)
                        val ne = (newStarts[nextSlot]!! - breakMin).coerceAtLeast(5)
                        val ns = (ne - dur).coerceAtLeast(0)
                        newStarts[s] = ns
                        newEnds[s] = ne
                        nextSlot = s
                    }

                    for (s in 0..9) {
                        val ns = newStarts[s]
                        val ne = newEnds[s]
                        if (ns != null && ne != null) {
                            baseBells[s] = BellSlot(minutesToTimeStr(ns), minutesToTimeStr(ne))
                        } else {
                            state.bells[s]?.let { baseBells[s] = it.copy() }
                        }
                    }
                }
            }
        }

        if (!ignoreShortened) {
            state.weeklyBellOverrides[isoDay]?.forEach { (slot, customBell) ->
                baseBells[slot] = customBell.copy()
            }
        }
        return baseBells
    }

    private fun badgeForDay(state: AppState, isoDay: Int): String? {
        val isShort = state.weeklyShortenedModes.containsKey(isoDay)
        val hasCustomBells = !state.weeklyBellOverrides[isoDay].isNullOrEmpty()
        val isEdited = state.weeklyOverrides.containsKey(isoDay) || hasCustomBells
        return when {
            isShort -> "СОКР."
            isEdited -> "ИЗМ."
            else -> null
        }
    }

    fun getActiveLessonsForDay(state: AppState, isoDay: Int): List<ActiveLesson> {
        if (isoDay !in 1..5) return emptyList()
        if (isoDay in state.weeklyNoLessonDays) return emptyList()
        val rawList = state.weeklyOverrides[isoDay] ?: state.baseSchedule[isoDay] ?: return emptyList()
        val dayBells = getEffectiveBellsForDay(state, isoDay)
        return rawList
            .filter { !it.cancelled && it.subject.isNotBlank() }
            .mapNotNull { l ->
                val bell = dayBells[l.slot] ?: return@mapNotNull null
                val sMin = timeToMinutes(bell.start)
                val eMin = timeToMinutes(bell.end)
                if (sMin < 0 || eMin < 0) return@mapNotNull null
                ActiveLesson(
                    slot = l.slot,
                    subject = l.subject.trim(),
                    room = l.room.trim(),
                    startStr = bell.start,
                    endStr = bell.end,
                    startMin = sMin,
                    endMin = eMin
                )
            }
            .sortedBy { it.slot }
    }

    private fun millisAtDayOffsetMinute(now: Calendar, dayOffset: Int, totalMinutes: Int): Long {
        val target = (now.clone() as Calendar).apply {
            if (dayOffset != 0) add(Calendar.DAY_OF_YEAR, dayOffset)
            set(Calendar.HOUR_OF_DAY, totalMinutes / 60)
            set(Calendar.MINUTE, totalMinutes % 60)
            set(Calendar.SECOND, 0)
            set(Calendar.MILLISECOND, 0)
        }
        return target.timeInMillis
    }

    private fun millisAtTodayMinute(now: Calendar, totalMinutes: Int): Long {
        return millisAtDayOffsetMinute(now, 0, totalMinutes)
    }

    private fun millisAtNextMidnight(now: Calendar): Long {
        val next = (now.clone() as Calendar).apply {
            add(Calendar.DAY_OF_YEAR, 1)
            set(Calendar.HOUR_OF_DAY, 0)
            set(Calendar.MINUTE, 0)
            set(Calendar.SECOND, 2)
            set(Calendar.MILLISECOND, 0)
        }
        return next.timeInMillis
    }

    fun findNextNotificationTarget(state: AppState, now: Calendar = Calendar.getInstance()): NextNotifyTarget? {
        if (!state.notifyBeforeEnabled) return null
        val minsBefore = state.notifyBeforeMinutes.coerceIn(1, 15)
        val leadMs = minsBefore * 60_000L
        val nowMillis = now.timeInMillis
        val todayIso = calDayToIsoDay(now.get(Calendar.DAY_OF_WEEK))

        for (dayOffset in 0..7) {
            val targetIso = ((todayIso - 1 + dayOffset) % 7) + 1
            val lessons = getActiveLessonsForDay(state, targetIso)
            for (lesson in lessons) {
                val startMs = millisAtDayOffsetMinute(now, dayOffset, lesson.startMin)
                val triggerMs = startMs - leadMs
                if (triggerMs > nowMillis + 5_000L) {
                    val key = "${startMs}_${lesson.slot}_${lesson.subject}"
                    return NextNotifyTarget(
                        triggerAtMillis = triggerMs,
                        lesson = lesson,
                        minutesBefore = minsBefore,
                        notifyKey = key
                    )
                }
            }
        }
        return null
    }

    fun calculate(state: AppState, now: Calendar = Calendar.getInstance()): WidgetSnapshot {
        val isoDay = calDayToIsoDay(now.get(Calendar.DAY_OF_WEEK))
        val nowMillis = now.timeInMillis
        val todayLessons = getActiveLessonsForDay(state, isoDay)
        val hideUnknown = state.hideUnknownRoom

        val currentIdx = todayLessons.indexOfFirst { l ->
            val startMs = millisAtTodayMinute(now, l.startMin)
            val endMs = millisAtTodayMinute(now, l.endMin)
            nowMillis >= startMs && nowMillis < endMs
        }

        if (currentIdx != -1) {
            val lesson = todayLessons[currentIdx]
            val startMs = millisAtTodayMinute(now, lesson.startMin)
            val endMs = millisAtTodayMinute(now, lesson.endMin)
            val durationMs = (endMs - startMs).coerceAtLeast(1L)
            val elapsedMs = (nowMillis - startMs).coerceIn(0L, durationMs)
            val progressPct = ((elapsedMs * 100L) / durationMs).toInt().coerceIn(0, 100)
            val style = ScheduleMeta.resolveStyle(lesson.subject, state.customStyles)
            val nextWake = if (state.showProgressBar) {
                minOf(endMs + 1000L, nowMillis + PROGRESS_REFRESH_INTERVAL_MS)
            } else {
                endMs + 1000L
            }

            return WidgetSnapshot(
                isEmpty = false,
                isLessonActive = true,
                lessonProgressPercent = progressPct,
                statusLabel = "СЕЙЧАС ИДЁТ",
                overrideBadgeText = badgeForDay(state, isoDay),
                emoji = style.emoji,
                gradIndex = style.gradIndex,
                subject = lesson.subject,
                roomText = ScheduleMeta.formatLessonMeta(lesson.slot, lesson.room, hideUnknown),
                timeRange = "${lesson.startStr} – ${lesson.endStr}",
                countdownTargetMillis = endMs,
                countdownPrefix = "До конца ",
                staticSubstatus = "",
                totalDots = todayLessons.size,
                activeDotIndex = currentIdx,
                upcoming = todayLessons.drop(currentIdx + 1),
                nextAlarmMillis = nextWake
            )
        }

        val upcomingIdx = todayLessons.indexOfFirst { l ->
            nowMillis < millisAtTodayMinute(now, l.startMin)
        }

        if (upcomingIdx != -1) {
            val lesson = todayLessons[upcomingIdx]
            val startMs = millisAtTodayMinute(now, lesson.startMin)
            val style = ScheduleMeta.resolveStyle(lesson.subject, state.customStyles)
            return WidgetSnapshot(
                isEmpty = false,
                isLessonActive = false,
                lessonProgressPercent = 0,
                statusLabel = if (upcomingIdx == 0) "СЛЕДУЮЩИЙ УРОК" else "ПЕРЕМЕНА • ДАЛЕЕ",
                overrideBadgeText = badgeForDay(state, isoDay),
                emoji = style.emoji,
                gradIndex = style.gradIndex,
                subject = lesson.subject,
                roomText = ScheduleMeta.formatLessonMeta(lesson.slot, lesson.room, hideUnknown),
                timeRange = "${lesson.startStr} – ${lesson.endStr}",
                countdownTargetMillis = startMs,
                countdownPrefix = "Через ",
                staticSubstatus = "",
                totalDots = todayLessons.size,
                activeDotIndex = upcomingIdx,
                upcoming = todayLessons.drop(upcomingIdx + 1),
                nextAlarmMillis = startMs + 1000L
            )
        }

        for (offset in 1..7) {
            val nextIso = ((isoDay - 1 + offset) % 7) + 1
            val nextLessons = getActiveLessonsForDay(state, nextIso)
            if (nextLessons.isNotEmpty()) {
                val first = nextLessons[0]
                val style = ScheduleMeta.resolveStyle(first.subject, state.customStyles)
                val sub = if (offset == 1) "Завтра" else (ScheduleMeta.DAY_ACC[nextIso] ?: "Скоро")
                return WidgetSnapshot(
                    isEmpty = false,
                    isLessonActive = false,
                    lessonProgressPercent = 0,
                    statusLabel = "СЛЕДУЮЩИЙ УРОК",
                    overrideBadgeText = badgeForDay(state, nextIso),
                    emoji = style.emoji,
                    gradIndex = style.gradIndex,
                    subject = first.subject,
                    roomText = ScheduleMeta.formatLessonMeta(first.slot, first.room, hideUnknown),
                    timeRange = "${first.startStr} – ${first.endStr}",
                    countdownTargetMillis = null,
                    countdownPrefix = "",
                    staticSubstatus = sub,
                    totalDots = nextLessons.size,
                    activeDotIndex = 0,
                    upcoming = nextLessons.drop(1),
                    nextAlarmMillis = millisAtNextMidnight(now)
                )
            }
        }

        return WidgetSnapshot(
            isEmpty = true,
            isLessonActive = false,
            lessonProgressPercent = 0,
            statusLabel = "РАСПИСАНИЕ",
            overrideBadgeText = null,
            emoji = "🎉",
            gradIndex = 13,
            subject = "Уроков нет",
            roomText = "Отдых",
            timeRange = "— : —",
            countdownTargetMillis = null,
            countdownPrefix = "",
            staticSubstatus = "Нажми, чтобы добавить",
            totalDots = 0,
            activeDotIndex = 0,
            upcoming = emptyList(),
            nextAlarmMillis = millisAtNextMidnight(now)
        )
    }
}
"""

FILES[f"{PKG_DIR}/LessonNotificationHelper.kt"] = r"""package com.uroki.widget

import android.Manifest
import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.core.content.ContextCompat
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

object LessonNotificationHelper {
    const val ACTION_LESSON_NOTIFY = "com.uroki.widget.ACTION_LESSON_NOTIFY"
    private const val CHANNEL_ID = "uroki_before_lesson_v1"
    private const val ALARM_REQUEST_CODE = 4202
    private const val NOTIF_ID = 7301
    private const val PREFS_DEDUP = "uroki_notif_dedup_v1"
    private const val KEY_LAST_SENT = "last_sent_key"

    private const val EXTRA_SUBJECT = "extra_subject"
    private const val EXTRA_ROOM = "extra_room"
    private const val EXTRA_SLOT = "extra_slot"
    private const val EXTRA_START = "extra_start"
    private const val EXTRA_MINS = "extra_mins"
    private const val EXTRA_KEY = "extra_key"

    fun ensureChannel(context: Context) {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val nm = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            if (nm.getNotificationChannel(CHANNEL_ID) == null) {
                val ch = NotificationChannel(
                    CHANNEL_ID,
                    "Напоминания до урока",
                    NotificationManager.IMPORTANCE_HIGH
                ).apply {
                    description = "Уведомления на перемене за пару минут до начала урока"
                    lockscreenVisibility = android.app.Notification.VISIBILITY_PUBLIC
                }
                nm.createNotificationChannel(ch)
            }
        }
    }

    fun hasPermission(context: Context): Boolean {
        val granted = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
            ContextCompat.checkSelfPermission(
                context,
                Manifest.permission.POST_NOTIFICATIONS
            ) == PackageManager.PERMISSION_GRANTED
        } else {
            true
        }
        return granted && NotificationManagerCompat.from(context).areNotificationsEnabled()
    }

    private fun buildAlarmPendingIntent(
        context: Context,
        target: NextNotifyTarget?
    ): PendingIntent {
        val intent = Intent(context, ScheduleWidgetProvider::class.java).apply {
            action = ACTION_LESSON_NOTIFY
            if (target != null) {
                putExtra(EXTRA_SUBJECT, target.lesson.subject)
                putExtra(EXTRA_ROOM, target.lesson.room)
                putExtra(EXTRA_SLOT, target.lesson.slot)
                putExtra(EXTRA_START, target.lesson.startStr)
                putExtra(EXTRA_MINS, target.minutesBefore)
                putExtra(EXTRA_KEY, target.notifyKey)
            }
        }
        return PendingIntent.getBroadcast(
            context,
            ALARM_REQUEST_CODE,
            intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
    }

    fun cancel(context: Context) {
        val am = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        am.cancel(buildAlarmPendingIntent(context, null))
    }

    fun scheduleNext(context: Context, state: AppState) {
        ensureChannel(context)
        if (!state.notifyBeforeEnabled) {
            cancel(context)
            return
        }
        val target = ScheduleCalculator.findNextNotificationTarget(state)
        if (target == null) {
            cancel(context)
            AppLogger.info(context, "Notify", "Нет ближайших уроков для уведомления")
            return
        }

        val am = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        val pi = buildAlarmPendingIntent(context, target)
        val safeTrigger = target.triggerAtMillis.coerceAtLeast(System.currentTimeMillis() + 5_000L)
        try {
            if (WidgetAlarmScheduler.canScheduleExact(context)) {
                am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, safeTrigger, pi)
            } else {
                am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, safeTrigger, pi)
            }
            val fmt = SimpleDateFormat("dd.MM HH:mm", Locale.US).format(Date(safeTrigger))
            AppLogger.info(
                context,
                "Notify",
                "Запланировано на $fmt: ${target.lesson.subject} (за ${target.minutesBefore} мин)"
            )
        } catch (e: SecurityException) {
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, safeTrigger, pi)
            AppLogger.error(context, "Notify", "Fallback будильник уведомления (нет exact)", e)
        }
    }

    fun showFromIntent(context: Context, intent: Intent) {
        ensureChannel(context)
        val state = ScheduleRepository.load(context)
        if (!state.notifyBeforeEnabled) {
            cancel(context)
            return
        }
        if (!hasPermission(context)) {
            AppLogger.error(context, "Notify", "Нет разрешения POST_NOTIFICATIONS — пуш не показан")
            return
        }

        val subject = intent.getStringExtra(EXTRA_SUBJECT) ?: return
        val room = intent.getStringExtra(EXTRA_ROOM) ?: ""
        val slot = intent.getIntExtra(EXTRA_SLOT, 1)
        val startStr = intent.getStringExtra(EXTRA_START) ?: ""
        val mins = intent.getIntExtra(EXTRA_MINS, state.notifyBeforeMinutes)
        val key = intent.getStringExtra(EXTRA_KEY) ?: ""

        val prefs = context.getSharedPreferences(PREFS_DEDUP, Context.MODE_PRIVATE)
        if (key.isNotEmpty() && prefs.getString(KEY_LAST_SENT, null) == key) {
            scheduleNext(context, state)
            return
        }

        val style = ScheduleMeta.resolveStyle(subject, state.customStyles)
        val roomPart = ScheduleMeta.formatRoom(room, state.hideUnknownRoom)
        val title = if (roomPart.isNotEmpty()) {
            "${style.emoji} Скоро $subject • $roomPart"
        } else {
            "${style.emoji} Скоро $subject"
        }
        val body = "Начало в $startStr (через $mins мин) • $slot урок"

        postNotification(context, title, body)
        if (key.isNotEmpty()) {
            prefs.edit().putString(KEY_LAST_SENT, key).apply()
        }
        AppLogger.info(context, "Notify", "Отправлено: $title | $body")
        scheduleNext(context, state)
    }

    fun sendTestNotification(context: Context): Boolean {
        ensureChannel(context)
        if (!hasPermission(context)) {
            AppLogger.error(context, "Notify", "Тест пуша: нет разрешения")
            return false
        }
        val state = ScheduleRepository.load(context)
        val snap = ScheduleCalculator.calculate(state)
        val title = if (!snap.isEmpty) {
            "${snap.emoji} Тест: скоро ${snap.subject}"
        } else {
            "🔔 Тест: уведомления работают!"
        }
        val body = "Пуш придёт на экран блокировки за ${state.notifyBeforeMinutes} мин до звонка"
        postNotification(context, title, body)
        AppLogger.info(context, "Notify", "Отправлен тестовый пуш")
        return true
    }

    private fun postNotification(context: Context, title: String, body: String) {
        val openIntent = Intent(context, MainActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
        }
        val pi = PendingIntent.getActivity(
            context,
            4203,
            openIntent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        val notification = NotificationCompat.Builder(context, CHANNEL_ID)
            .setSmallIcon(R.drawable.ic_stat_bell)
            .setContentTitle(title)
            .setContentText(body)
            .setPriority(NotificationCompat.PRIORITY_HIGH)
            .setCategory(NotificationCompat.CATEGORY_REMINDER)
            .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
            .setAutoCancel(true)
            .setContentIntent(pi)
            .build()

        try {
            NotificationManagerCompat.from(context).notify(NOTIF_ID, notification)
        } catch (e: SecurityException) {
            AppLogger.error(context, "Notify", "SecurityException при показе пуша", e)
        }
    }
}
"""

FILES[f"{PKG_DIR}/WidgetAlarmScheduler.kt"] = r"""package com.uroki.widget

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.PowerManager
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

object WidgetAlarmScheduler {
    private const val REQUEST_CODE = 4201

    fun canScheduleExact(context: Context): Boolean {
        val am = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        return if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            am.canScheduleExactAlarms()
        } else {
            true
        }
    }

    fun isIgnoringBatteryOptimizations(context: Context): Boolean {
        val pm = context.getSystemService(Context.POWER_SERVICE) as PowerManager
        return pm.isIgnoringBatteryOptimizations(context.packageName)
    }

    private fun buildPendingIntent(context: Context): PendingIntent {
        val intent = Intent(context, ScheduleWidgetProvider::class.java).apply {
            action = ScheduleWidgetProvider.ACTION_REFRESH_WIDGET
        }
        return PendingIntent.getBroadcast(
            context,
            REQUEST_CODE,
            intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
    }

    fun scheduleNext(context: Context, triggerAtMillis: Long) {
        val am = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        val pi = buildPendingIntent(context)
        val safeTrigger = triggerAtMillis.coerceAtLeast(System.currentTimeMillis() + 5_000L)
        try {
            if (canScheduleExact(context)) {
                am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, safeTrigger, pi)
            } else {
                am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, safeTrigger, pi)
            }
            val fmt = SimpleDateFormat("HH:mm:ss", Locale.US).format(Date(safeTrigger))
            AppLogger.info(context, "Alarm", "Следующее обновление виджета в $fmt")
        } catch (e: SecurityException) {
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, safeTrigger, pi)
            AppLogger.error(context, "Alarm", "Fallback будильник виджета", e)
        }
    }

    fun cancel(context: Context) {
        val am = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        am.cancel(buildPendingIntent(context))
    }
}
"""

FILES[f"{PKG_DIR}/NextLessonsWidgetService.kt"] = r"""package com.uroki.widget

import android.content.Context
import android.content.Intent
import android.widget.RemoteViews
import android.widget.RemoteViewsService

class NextLessonsWidgetService : RemoteViewsService() {
    override fun onGetViewFactory(intent: Intent): RemoteViewsFactory {
        return NextLessonsFactory(applicationContext)
    }
}

private class NextLessonsFactory(
    private val context: Context
) : RemoteViewsService.RemoteViewsFactory {

    private var items: List<ActiveLesson> = emptyList()
    private var customStyles: Map<String, SubjectStyle> = emptyMap()
    private var hideUnknownRoom: Boolean = false

    override fun onCreate() {
        reload()
    }

    override fun onDataSetChanged() {
        reload()
    }

    private fun reload() {
        try {
            val state = ScheduleRepository.load(context)
            val snap = ScheduleCalculator.calculate(state)
            items = snap.upcoming
            customStyles = state.customStyles.toMap()
            hideUnknownRoom = state.hideUnknownRoom
            val names = items.joinToString(", ") { "${it.slot}:${ScheduleMeta.shortName(it.subject)}" }
            AppLogger.info(context, "ListView", "Загружено ${items.size} строк: [$names]")
        } catch (e: Exception) {
            items = emptyList()
            customStyles = emptyMap()
            AppLogger.error(context, "ListView", "Ошибка загрузки списка ДАЛЬШЕ", e)
        }
    }

    override fun onDestroy() {
        items = emptyList()
        customStyles = emptyMap()
    }

    override fun getCount(): Int = items.size

    override fun getViewAt(position: Int): RemoteViews {
        val views = RemoteViews(context.packageName, R.layout.widget_next_item)
        if (position !in items.indices) return views

        val lesson = items[position]
        val style = ScheduleMeta.resolveStyle(lesson.subject, customStyles)
        views.setTextViewText(R.id.widget_item_title, "${style.emoji} ${ScheduleMeta.shortName(lesson.subject)}")
        views.setTextViewText(
            R.id.widget_item_meta,
            ScheduleMeta.formatNextMeta(lesson.startStr, lesson.slot, lesson.room, hideUnknownRoom)
        )

        views.setOnClickFillInIntent(R.id.widget_item_root, Intent())
        return views
    }

    override fun getLoadingView(): RemoteViews {
        return RemoteViews(context.packageName, R.layout.widget_next_item).apply {
            setTextViewText(R.id.widget_item_title, "")
            setTextViewText(R.id.widget_item_meta, "")
        }
    }

    override fun getViewTypeCount(): Int = 1

    override fun getItemId(position: Int): Long {
        if (position !in items.indices) return position.toLong()
        val l = items[position]
        return (l.slot * 10007L) + (l.subject.hashCode().toLong() and 0xFFFFL) + (l.startMin * 31L)
    }

    override fun hasStableIds(): Boolean = true
}
"""

FILES[f"{PKG_DIR}/ScheduleWidgetProvider.kt"] = r"""package com.uroki.widget

import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.SystemClock
import android.view.View
import android.widget.RemoteViews
import java.util.concurrent.atomic.AtomicInteger

class ScheduleWidgetProvider : AppWidgetProvider() {

    override fun onReceive(context: Context, intent: Intent) {
        super.onReceive(context, intent)
        when (intent.action) {
            ACTION_REFRESH_WIDGET -> {
                val forceRebind = intent.getBooleanExtra(EXTRA_FORCE_REBIND, false)
                if (forceRebind) {
                    AppLogger.info(context, "Widget", "Ручной рефреш по тапу на ДАЛЬШЕ")
                }
                updateAllWidgets(context, forceListRebind = forceRebind)
            }
            LessonNotificationHelper.ACTION_LESSON_NOTIFY -> {
                LessonNotificationHelper.showFromIntent(context, intent)
            }
        }
    }

    override fun onUpdate(context: Context, appWidgetManager: AppWidgetManager, appWidgetIds: IntArray) {
        updateAllWidgets(context, forceListRebind = true)
    }

    override fun onEnabled(context: Context) {
        super.onEnabled(context)
        AppLogger.info(context, "Widget", "Виджет добавлен на рабочий стол")
        updateAllWidgets(context, forceListRebind = true)
    }

    override fun onDisabled(context: Context) {
        super.onDisabled(context)
        AppLogger.info(context, "Widget", "Все виджеты удалены с рабочего стола")
        WidgetAlarmScheduler.cancel(context)
    }

    companion object {
        const val ACTION_REFRESH_WIDGET = "com.uroki.widget.ACTION_REFRESH_WIDGET"
        const val EXTRA_FORCE_REBIND = "extra_force_rebind"

        private val rebindCounter = AtomicInteger(1)

        private val DOT_IDS = intArrayOf(
            R.id.widget_dot_0, R.id.widget_dot_1, R.id.widget_dot_2, R.id.widget_dot_3, R.id.widget_dot_4,
            R.id.widget_dot_5, R.id.widget_dot_6, R.id.widget_dot_7, R.id.widget_dot_8, R.id.widget_dot_9
        )

        fun updateAllWidgets(context: Context, forceListRebind: Boolean = false) {
            try {
                val appWidgetManager = AppWidgetManager.getInstance(context)
                val component = ComponentName(context, ScheduleWidgetProvider::class.java)
                val ids = appWidgetManager.getAppWidgetIds(component)

                val state = ScheduleRepository.load(context)
                val snapshot = ScheduleCalculator.calculate(state)

                if (forceListRebind) {
                    rebindCounter.incrementAndGet()
                }
                val rev = rebindCounter.get()

                if (ids.isNotEmpty()) {
                    for (id in ids) {
                        val views = buildRemoteViews(context, id, state, snapshot, rev)
                        appWidgetManager.updateAppWidget(id, views)
                    }
                    appWidgetManager.notifyAppWidgetViewDataChanged(ids, R.id.widget_next_list)
                    WidgetAlarmScheduler.scheduleNext(context, snapshot.nextAlarmMillis)
                    AppLogger.info(
                        context,
                        "Widget",
                        "Обновлено (${ids.size} шт): ${snapshot.statusLabel} «${snapshot.subject}», далее=${snapshot.upcoming.size}, rev=$rev"
                    )
                }
                LessonNotificationHelper.scheduleNext(context, state)
            } catch (e: Exception) {
                AppLogger.error(context, "Widget", "Ошибка обновления виджета", e)
            }
        }

        private fun buildRemoteViews(
            context: Context,
            appWidgetId: Int,
            state: AppState,
            snap: WidgetSnapshot,
            rev: Int
        ): RemoteViews {
            val views = RemoteViews(context.packageName, R.layout.widget_schedule)

            val grad = ScheduleMeta.getGradient(snap.gradIndex)
            when (state.widgetTheme) {
                WidgetTheme.GLASS -> {
                    views.setInt(R.id.widget_root, "setBackgroundResource", R.drawable.bg_theme_glass)
                    views.setInt(R.id.widget_next_panel, "setBackgroundResource", R.drawable.bg_next_panel_glass)
                    views.setInt(R.id.widget_emoji, "setBackgroundResource", grad.emojiDrawableRes)
                }
                WidgetTheme.DARK -> {
                    views.setInt(R.id.widget_root, "setBackgroundResource", R.drawable.bg_theme_dark)
                    views.setInt(R.id.widget_next_panel, "setBackgroundResource", R.drawable.bg_next_panel_dark)
                    views.setInt(R.id.widget_emoji, "setBackgroundResource", grad.emojiDrawableRes)
                }
                else -> {
                    views.setInt(R.id.widget_root, "setBackgroundResource", grad.drawableRes)
                    views.setInt(R.id.widget_next_panel, "setBackgroundResource", R.drawable.bg_next_panel)
                    views.setInt(R.id.widget_emoji, "setBackgroundResource", R.drawable.bg_emoji_box)
                }
            }

            // Tap anywhere on widget -> open settings
            val launchIntent = Intent(context, MainActivity::class.java).apply {
                flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
            }
            val pendingIntent = PendingIntent.getActivity(
                context,
                0,
                launchIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            views.setOnClickPendingIntent(R.id.widget_root, pendingIntent)

            // Tap on ДАЛЬШЕ header -> silent force refresh (fixes MIUI/HyperOS launcher cache)
            val forceRefreshIntent = Intent(context, ScheduleWidgetProvider::class.java).apply {
                action = ACTION_REFRESH_WIDGET
                putExtra(EXTRA_FORCE_REBIND, true)
            }
            val forceRefreshPi = PendingIntent.getBroadcast(
                context,
                4205,
                forceRefreshIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            views.setOnClickPendingIntent(R.id.widget_next_header, forceRefreshPi)

            views.setTextViewText(R.id.widget_status_label, snap.statusLabel)
            if (snap.overrideBadgeText != null) {
                views.setViewVisibility(R.id.widget_override_badge, View.VISIBLE)
                views.setTextViewText(R.id.widget_override_badge, snap.overrideBadgeText)
            } else {
                views.setViewVisibility(R.id.widget_override_badge, View.GONE)
            }
            views.setTextViewText(R.id.widget_emoji, snap.emoji)
            views.setTextViewText(R.id.widget_subject, snap.subject)
            views.setTextViewText(R.id.widget_room_pill, snap.roomText)
            views.setTextViewText(R.id.widget_time, snap.timeRange)

            val targetMs = snap.countdownTargetMillis
            if (targetMs != null) {
                val remainingMs = (targetMs - System.currentTimeMillis()).coerceAtLeast(0L)
                val baseElapsed = SystemClock.elapsedRealtime() + remainingMs
                views.setViewVisibility(R.id.widget_chronometer, View.VISIBLE)
                views.setViewVisibility(R.id.widget_substatus, View.GONE)
                views.setChronometerCountDown(R.id.widget_chronometer, true)
                views.setChronometer(R.id.widget_chronometer, baseElapsed, "${snap.countdownPrefix}%s", true)
            } else {
                views.setViewVisibility(R.id.widget_chronometer, View.GONE)
                views.setViewVisibility(R.id.widget_substatus, View.VISIBLE)
                views.setTextViewText(R.id.widget_substatus, snap.staticSubstatus)
            }

            // Progress bar during active lesson
            if (state.showProgressBar && snap.isLessonActive) {
                views.setViewVisibility(R.id.widget_progress_bar, View.VISIBLE)
                views.setProgressBar(R.id.widget_progress_bar, 100, snap.lessonProgressPercent, false)
            } else {
                views.setViewVisibility(R.id.widget_progress_bar, View.GONE)
            }

            val count = snap.totalDots.coerceAtMost(DOT_IDS.size)
            for (i in DOT_IDS.indices) {
                if (i < count) {
                    views.setViewVisibility(DOT_IDS[i], View.VISIBLE)
                    val dotRes = when {
                        i == snap.activeDotIndex -> R.drawable.dot_active
                        i < snap.activeDotIndex -> R.drawable.dot_past
                        else -> R.drawable.dot_future
                    }
                    views.setImageViewResource(DOT_IDS[i], dotRes)
                } else {
                    views.setViewVisibility(DOT_IDS[i], View.GONE)
                }
            }

            val headerText = if (snap.upcoming.size > 3) {
                "ДАЛЬШЕ (${snap.upcoming.size}) ↕"
            } else {
                "ДАЛЬШЕ"
            }
            views.setTextViewText(R.id.widget_next_header, headerText)

            // Data-hash + rev in Uri guarantees MIUI/HyperOS drops stale cached ListView items
            val dataSignature = snap.upcoming.joinToString("|") {
                "${it.slot}:${it.subject}:${it.startStr}:${it.room}"
            } + "|hide=${state.hideUnknownRoom}"
            val serviceIntent = Intent(context, NextLessonsWidgetService::class.java).apply {
                putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, appWidgetId)
                data = Uri.parse("uroki://nextlist/$appWidgetId?h=${dataSignature.hashCode()}&r=$rev")
            }
            views.setRemoteAdapter(R.id.widget_next_list, serviceIntent)
            views.setEmptyView(R.id.widget_next_list, R.id.widget_next_empty)

            val listTemplateIntent = PendingIntent.getActivity(
                context,
                1,
                launchIntent,
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
            )
            views.setPendingIntentTemplate(R.id.widget_next_list, listTemplateIntent)

            if (snap.upcoming.isEmpty()) {
                views.setViewVisibility(R.id.widget_next_empty, View.VISIBLE)
                views.setViewVisibility(R.id.widget_next_list, View.GONE)
                views.setTextViewText(
                    R.id.widget_next_empty,
                    if (snap.isEmpty) "Свободный день!" else "Последний урок на этот день 🎉"
                )
            } else {
                views.setViewVisibility(R.id.widget_next_empty, View.GONE)
                views.setViewVisibility(R.id.widget_next_list, View.VISIBLE)
            }

            return views
        }
    }
}
"""

FILES[f"{PKG_DIR}/BootReceiver.kt"] = r"""package com.uroki.widget

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val action = intent.action ?: return
        if (action == Intent.ACTION_BOOT_COMPLETED ||
            action == Intent.ACTION_TIME_CHANGED ||
            action == Intent.ACTION_TIMEZONE_CHANGED ||
            action == Intent.ACTION_DATE_CHANGED ||
            action == Intent.ACTION_MY_PACKAGE_REPLACED
        ) {
            AppLogger.info(context, "Boot", "Системное событие: $action")
            ScheduleWidgetProvider.updateAllWidgets(context, forceListRebind = true)
        }
    }
}
"""

# === КОНЕЦ ЧАСТИ 2 ИЗ 3 ===

FILES[f"{PKG_DIR}/MainActivity.kt"] = r"""package com.uroki.widget

import android.Manifest
import android.app.AlertDialog
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.provider.Settings
import android.text.Editable
import android.text.InputFilter
import android.text.InputType
import android.text.SpannableString
import android.text.TextUtils
import android.text.TextWatcher
import android.text.style.StrikethroughSpan
import android.util.TypedValue
import android.view.Gravity
import android.view.HapticFeedbackConstants
import android.view.KeyEvent
import android.view.MotionEvent
import android.view.View
import android.view.ViewGroup
import android.view.WindowManager
import android.view.inputmethod.EditorInfo
import android.widget.CheckBox
import android.widget.EditText
import android.widget.HorizontalScrollView
import android.widget.LinearLayout
import android.widget.ProgressBar
import android.widget.ScrollView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import java.text.SimpleDateFormat
import java.util.Calendar
import java.util.Date
import java.util.Locale

class MainActivity : AppCompatActivity() {

    companion object {
        private const val REQ_POST_NOTIFICATIONS = 5101
    }

    private data class SubjectSummary(
        val displayName: String,
        val normalizedKey: String,
        val baseCount: Int,
        val uniqueRooms: Set<String>
    )

    private lateinit var state: AppState
    private var activeTab = 0          // 0 = Уроки, 1 = Звонки, 2 = Опции
    private var editWeekScope = true   // true = Эта неделя, false = Навсегда
    private var selectedDay = 1        // 1..5 (Пн..Пт)
    private var pendingNotifyEnable = false

    // UI references
    private lateinit var undoBtn: TextView
    private lateinit var previewContainer: LinearLayout
    private lateinit var pvRightPanel: LinearLayout
    private lateinit var tabContentContainer: LinearLayout
    private lateinit var tabBtns: List<TextView>

    // Live preview sub-views (updated every second)
    private lateinit var pvStatus: TextView
    private lateinit var pvOverride: TextView
    private lateinit var pvEmoji: TextView
    private lateinit var pvSubject: TextView
    private lateinit var pvRoom: TextView
    private lateinit var pvTime: TextView
    private lateinit var pvSubstatus: TextView
    private lateinit var pvProgressBar: ProgressBar
    private lateinit var pvDotsRow: LinearLayout
    private lateinit var pvNextHeader: TextView
    private lateinit var pvNextList: LinearLayout

    private val tickerHandler = Handler(Looper.getMainLooper())
    private val tickerRunnable = object : Runnable {
        override fun run() {
            updateLivePreview()
            tickerHandler.postDelayed(this, 1000L)
        }
    }

    // Palette
    private val colBg = Color.parseColor("#0B1120")
    private val colCard = Color.parseColor("#141D2F")
    private val colCardSoft = Color.parseColor("#1B263B")
    private val colBorder = Color.parseColor("#273549")
    private val colAmber = Color.parseColor("#F59E0B")
    private val colAmberBg = Color.parseColor("#2EF59E0B")
    private val colSky = Color.parseColor("#38BDF8")
    private val colSkyBg = Color.parseColor("#2638BDF8")
    private val colGreen = Color.parseColor("#34D399")
    private val colGreenBg = Color.parseColor("#2210B981")
    private val colRose = Color.parseColor("#FB7185")
    private val colRoseBg = Color.parseColor("#26F43F5E")
    private val colText = Color.parseColor("#F8FAFC")
    private val colMuted = Color.parseColor("#94A3B8")
    private val colDarkText = Color.parseColor("#0B1120")

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        state = ScheduleRepository.load(this)

        val todayIso = ScheduleCalculator.calDayToIsoDay(Calendar.getInstance().get(Calendar.DAY_OF_WEEK))
        selectedDay = if (todayIso in 1..5) todayIso else 1

        buildRootUI()
        refreshAllUI()
        ScheduleWidgetProvider.updateAllWidgets(this, forceListRebind = true)
    }

    override fun onResume() {
        super.onResume()
        state = ScheduleRepository.load(this)
        refreshAllUI()
        ScheduleWidgetProvider.updateAllWidgets(this, forceListRebind = false)
        tickerHandler.removeCallbacks(tickerRunnable)
        tickerHandler.post(tickerRunnable)
    }

    override fun onPause() {
        super.onPause()
        tickerHandler.removeCallbacks(tickerRunnable)
    }

    override fun onRequestPermissionsResult(
        requestCode: Int,
        permissions: Array<out String>,
        grantResults: IntArray
    ) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode == REQ_POST_NOTIFICATIONS) {
            val granted = grantResults.isNotEmpty() && grantResults[0] == PackageManager.PERMISSION_GRANTED
            if (granted && pendingNotifyEnable) {
                pendingNotifyEnable = false
                state.notifyBeforeEnabled = true
                saveChanges("Уведомления за ${state.notifyBeforeMinutes} мин до урока включены")
            } else {
                pendingNotifyEnable = false
                AppLogger.error(this, "Notify", "Пользователь не выдал POST_NOTIFICATIONS")
                toast("Разрешение на уведомления не выдано")
                refreshAllUI()
            }
        }
    }

    // =========================================================================
    // ROOT SCREEN LAYOUT
    // =========================================================================
    private fun buildRootUI() {
        val scroll = ScrollView(this).apply {
            setBackgroundColor(colBg)
            isFillViewport = true
            clipChildren = false
        }

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(14), dp(14), dp(14), dp(28))
            clipChildren = false
            clipToPadding = false
        }

        val header = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            layoutParams = lpMatchWrap(bottom = dp(12))
        }

        val titleCol = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        titleCol.addView(TextView(this).apply {
            text = "Расписание уроков"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 19f)
            typeface = Typeface.DEFAULT_BOLD
        })
        titleCol.addView(TextView(this).apply {
            text = "Живой предпросмотр и настройки виджета"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
        })
        header.addView(titleCol)

        undoBtn = TextView(this).apply {
            text = "↩ Отменить"
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
            typeface = Typeface.DEFAULT_BOLD
            setPadding(dp(12), dp(8), dp(12), dp(8))
            setOnClickListener { performUndo() }
        }
        header.addView(undoBtn)
        root.addView(header)

        previewContainer = buildLivePreviewCard()
        root.addView(previewContainer)

        val tabBar = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            background = roundRect(colCard, 18f, colBorder)
            setPadding(dp(4), dp(4), dp(4), dp(4))
            layoutParams = lpMatchWrap(top = dp(14), bottom = dp(12))
        }

        val titles = listOf("✏️ Уроки", "🔔 Звонки", "⚙️ Опции")
        tabBtns = titles.mapIndexed { idx, label ->
            TextView(this).apply {
                text = label
                gravity = Gravity.CENTER
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
                typeface = Typeface.DEFAULT_BOLD
                setPadding(dp(6), dp(10), dp(6), dp(10))
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
                setOnClickListener {
                    activeTab = idx
                    updateTabBarVisuals()
                    renderActiveTab()
                }
            }
        }
        tabBtns.forEach { tabBar.addView(it) }
        root.addView(tabBar)

        tabContentContainer = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = lpMatchWrap()
            clipChildren = false
            clipToPadding = false
        }
        root.addView(tabContentContainer)

        scroll.addView(root)
        setContentView(scroll)
    }

    // =========================================================================
    // LIVE WIDGET PREVIEW (matches home screen widget 1:1)
    // =========================================================================
    private fun buildLivePreviewCard(): LinearLayout {
        val card = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            setPadding(dp(15), dp(15), dp(15), dp(15))
            layoutParams = lpMatchWrap()
            minimumHeight = dp(168)
        }

        val left = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 58f)
        }

        val statusRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
        }
        pvStatus = TextView(this).apply {
            setTextColor(Color.parseColor("#D9FFFFFF"))
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 9.5f)
            typeface = Typeface.DEFAULT_BOLD
            letterSpacing = 0.06f
        }
        pvOverride = TextView(this).apply {
            text = "ИЗМ."
            setTextColor(Color.WHITE)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 8f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(Color.parseColor("#38FFFFFF"), 6f)
            setPadding(dp(5), dp(1), dp(5), dp(1))
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
            ).apply { marginStart = dp(6) }
        }
        statusRow.addView(pvStatus)
        statusRow.addView(pvOverride)
        left.addView(statusRow)

        val subjRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            layoutParams = lpMatchWrap(top = dp(9))
        }
        pvEmoji = TextView(this).apply {
            gravity = Gravity.CENTER
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 20f)
            background = roundRect(Color.parseColor("#26FFFFFF"), 14f, Color.parseColor("#2EFFFFFF"))
            layoutParams = LinearLayout.LayoutParams(dp(42), dp(42))
        }
        val subjTextCol = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginStart = dp(9)
            }
        }
        pvSubject = TextView(this).apply {
            setTextColor(Color.WHITE)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 15.5f)
            typeface = Typeface.DEFAULT_BOLD
            maxLines = 2
            ellipsize = TextUtils.TruncateAt.END
        }
        pvRoom = TextView(this).apply {
            setTextColor(Color.parseColor("#E6FFFFFF"))
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 10f)
            background = roundRect(Color.parseColor("#38000000"), 99f)
            setPadding(dp(8), dp(2), dp(8), dp(2))
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
            layoutParams = LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT,
                ViewGroup.LayoutParams.WRAP_CONTENT
            ).apply { topMargin = dp(3) }
        }
        subjTextCol.addView(pvSubject)
        subjTextCol.addView(pvRoom)
        subjRow.addView(pvEmoji)
        subjRow.addView(subjTextCol)
        left.addView(subjRow)

        left.addView(View(this).apply {
            layoutParams = LinearLayout.LayoutParams(0, 0, 1f)
        })

        pvTime = TextView(this).apply {
            setTextColor(Color.WHITE)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 21f)
            typeface = Typeface.DEFAULT_BOLD
            maxLines = 1
            layoutParams = lpMatchWrap(top = dp(8))
        }
        pvSubstatus = TextView(this).apply {
            setTextColor(Color.parseColor("#D9FFFFFF"))
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
            layoutParams = lpMatchWrap(top = dp(2))
        }
        pvProgressBar = ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal).apply {
            max = 100
            progress = 0
            progressDrawable = ContextCompat.getDrawable(this@MainActivity, R.drawable.progress_lesson)
            visibility = View.GONE
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, dp(4)).apply {
                topMargin = dp(5)
                marginEnd = dp(6)
            }
        }
        pvDotsRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            layoutParams = lpMatchWrap(top = dp(7))
        }
        left.addView(pvTime)
        left.addView(pvSubstatus)
        left.addView(pvProgressBar)
        left.addView(pvDotsRow)

        pvRightPanel = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            background = roundRect(Color.parseColor("#36000000"), 16f, Color.parseColor("#1CFFFFFF"))
            setPadding(dp(10), dp(10), dp(10), dp(10))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.MATCH_PARENT, 42f).apply {
                marginStart = dp(10)
            }
        }
        pvNextHeader = TextView(this).apply {
            text = "ДАЛЬШЕ"
            setTextColor(Color.parseColor("#BFFFFFFF"))
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 9f)
            typeface = Typeface.DEFAULT_BOLD
            letterSpacing = 0.07f
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
        }
        pvRightPanel.addView(pvNextHeader)

        val pvNextScroll = ScrollView(this).apply {
            isVerticalScrollBarEnabled = false
            isVerticalFadingEdgeEnabled = true
            setFadingEdgeLength(dp(10))
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, dp(124)).apply {
                topMargin = dp(4)
            }
            setOnTouchListener { v, event ->
                if (v.canScrollVertically(1) || v.canScrollVertically(-1)) {
                    v.parent?.requestDisallowInterceptTouchEvent(
                        event.actionMasked != MotionEvent.ACTION_UP &&
                            event.actionMasked != MotionEvent.ACTION_CANCEL
                    )
                }
                false
            }
        }
        pvNextList = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = lpMatchWrap()
        }
        pvNextScroll.addView(pvNextList)
        pvRightPanel.addView(pvNextScroll)

        card.addView(left)
        card.addView(pvRightPanel)
        return card
    }

    private fun updateLivePreview() {
        val snap = ScheduleCalculator.calculate(state)
        val grad = ScheduleMeta.getGradient(snap.gradIndex)

        when (state.widgetTheme) {
            WidgetTheme.GLASS -> {
                previewContainer.background = roundRect(
                    Color.parseColor("#780F172A"),
                    24f,
                    Color.parseColor("#4DFFFFFF")
                )
                pvRightPanel.background = roundRect(
                    Color.parseColor("#40000000"),
                    16f,
                    Color.parseColor("#30FFFFFF")
                )
                pvEmoji.background = GradientDrawable(
                    GradientDrawable.Orientation.TL_BR,
                    intArrayOf(grad.startColor, grad.endColor)
                ).apply {
                    cornerRadius = dp(14).toFloat()
                    setStroke(dp(1), Color.parseColor("#38FFFFFF"))
                }
            }
            WidgetTheme.DARK -> {
                previewContainer.background = GradientDrawable(
                    GradientDrawable.Orientation.TL_BR,
                    intArrayOf(Color.parseColor("#F5162033"), Color.parseColor("#F5090E1A"))
                ).apply {
                    cornerRadius = dp(24).toFloat()
                    setStroke(dp(1), Color.parseColor("#28FFFFFF"))
                }
                pvRightPanel.background = roundRect(
                    Color.parseColor("#CC1A263D"),
                    16f,
                    Color.parseColor("#1EFFFFFF")
                )
                pvEmoji.background = GradientDrawable(
                    GradientDrawable.Orientation.TL_BR,
                    intArrayOf(grad.startColor, grad.endColor)
                ).apply {
                    cornerRadius = dp(14).toFloat()
                    setStroke(dp(1), Color.parseColor("#38FFFFFF"))
                }
            }
            else -> {
                previewContainer.background = GradientDrawable(
                    GradientDrawable.Orientation.TL_BR,
                    intArrayOf(grad.startColor, grad.centerColor, grad.endColor)
                ).apply {
                    cornerRadius = dp(24).toFloat()
                    setStroke(dp(1), Color.parseColor("#26FFFFFF"))
                }
                pvRightPanel.background = roundRect(
                    Color.parseColor("#36000000"),
                    16f,
                    Color.parseColor("#1CFFFFFF")
                )
                pvEmoji.background = roundRect(
                    Color.parseColor("#26FFFFFF"),
                    14f,
                    Color.parseColor("#2EFFFFFF")
                )
            }
        }

        pvStatus.text = snap.statusLabel
        if (snap.overrideBadgeText != null) {
            pvOverride.visibility = View.VISIBLE
            pvOverride.text = snap.overrideBadgeText
        } else {
            pvOverride.visibility = View.GONE
        }
        pvEmoji.text = snap.emoji
        pvSubject.text = snap.subject
        pvRoom.text = snap.roomText
        pvTime.text = snap.timeRange

        val targetMs = snap.countdownTargetMillis
        if (targetMs != null) {
            val sec = ((targetMs - System.currentTimeMillis()) / 1000L).coerceAtLeast(0L)
            val h = sec / 3600
            val m = (sec % 3600) / 60
            val s = sec % 60
            val formatted = if (h > 0) {
                String.format(Locale.US, "%d:%02d:%02d", h, m, s)
            } else {
                String.format(Locale.US, "%02d:%02d", m, s)
            }
            pvSubstatus.text = "${snap.countdownPrefix}$formatted"
        } else {
            pvSubstatus.text = snap.staticSubstatus
        }

        if (state.showProgressBar && snap.isLessonActive) {
            pvProgressBar.visibility = View.VISIBLE
            pvProgressBar.progress = snap.lessonProgressPercent
        } else {
            pvProgressBar.visibility = View.GONE
        }

        pvDotsRow.removeAllViews()
        val dotsCount = snap.totalDots.coerceAtMost(10)
        for (i in 0 until dotsCount) {
            val isAct = i == snap.activeDotIndex
            val size = dp(if (isAct) 7 else 5)
            val col = when {
                isAct -> Color.WHITE
                i < snap.activeDotIndex -> Color.parseColor("#99FFFFFF")
                else -> Color.parseColor("#40FFFFFF")
            }
            pvDotsRow.addView(View(this).apply {
                background = GradientDrawable().apply {
                    shape = GradientDrawable.OVAL
                    setColor(col)
                }
                layoutParams = LinearLayout.LayoutParams(size, size).apply {
                    marginEnd = dp(5)
                }
            })
        }

        pvNextHeader.text = if (snap.upcoming.size > 3) "ДАЛЬШЕ (${snap.upcoming.size}) ↕" else "ДАЛЬШЕ"
        pvNextList.removeAllViews()
        if (snap.upcoming.isEmpty()) {
            pvNextList.addView(TextView(this).apply {
                text = if (snap.isEmpty) "Свободный день!" else "Последний урок на этот день 🎉"
                setTextColor(Color.parseColor("#CCFFFFFF"))
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
                gravity = Gravity.CENTER_VERTICAL
                layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, dp(114))
            })
        } else {
            snap.upcoming.forEach { l ->
                val st = ScheduleMeta.resolveStyle(l.subject, state.customStyles)
                val row = LinearLayout(this).apply {
                    orientation = LinearLayout.VERTICAL
                    setPadding(0, dp(3), 0, dp(4))
                    layoutParams = lpMatchWrap()
                }
                row.addView(TextView(this).apply {
                    text = "${st.emoji} ${ScheduleMeta.shortName(l.subject)}"
                    setTextColor(Color.WHITE)
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
                    typeface = Typeface.DEFAULT_BOLD
                    maxLines = 1
                    ellipsize = TextUtils.TruncateAt.END
                })
                row.addView(TextView(this).apply {
                    text = ScheduleMeta.formatNextMeta(l.startStr, l.slot, l.room, state.hideUnknownRoom)
                    setTextColor(Color.parseColor("#BFFFFFFF"))
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 9f)
                    maxLines = 1
                    ellipsize = TextUtils.TruncateAt.END
                })
                pvNextList.addView(row)
            }
        }
    }

    // =========================================================================
    // REFRESH & UNDO
    // =========================================================================
    private fun refreshAllUI() {
        updateUndoVisual()
        updateTabBarVisuals()
        updateLivePreview()
        renderActiveTab()
    }

    private fun updateUndoVisual() {
        val count = ScheduleRepository.undoCount(this)
        if (count > 0) {
            undoBtn.isEnabled = true
            undoBtn.text = "↩ Отменить ($count)"
            undoBtn.setTextColor(colAmber)
            undoBtn.background = roundRect(colAmberBg, 12f, colAmber)
        } else {
            undoBtn.isEnabled = false
            undoBtn.text = "↩ Отменить"
            undoBtn.setTextColor(Color.parseColor("#475569"))
            undoBtn.background = roundRect(colCard, 12f, colBorder)
        }
    }

    private fun performUndo() {
        val restored = ScheduleRepository.undo(this)
        if (restored != null) {
            state = restored
            refreshAllUI()
            toast("Действие отменено")
        }
    }

    private fun saveChanges(toastMsg: String? = null) {
        ScheduleRepository.commit(this, state, recordUndo = true)
        refreshAllUI()
        if (toastMsg != null) toast(toastMsg)
    }

    private fun updateTabBarVisuals() {
        tabBtns.forEachIndexed { idx, btn ->
            if (idx == activeTab) {
                btn.background = roundRect(colAmber, 14f)
                btn.setTextColor(colDarkText)
            } else {
                btn.background = null
                btn.setTextColor(colMuted)
            }
        }
    }

    private fun renderActiveTab() {
        tabContentContainer.removeAllViews()
        when (activeTab) {
            0 -> renderLessonsTab()
            1 -> renderBellsTab()
            2 -> renderOptionsTab()
        }
    }

    // =========================================================================
    // TAB 0: SCHEDULE EDITOR
    // =========================================================================
    private fun ensureEditableDayList(day: Int): MutableList<Lesson> {
        return if (editWeekScope) {
            state.weeklyOverrides.getOrPut(day) {
                (state.baseSchedule[day] ?: mutableListOf()).map { it.copy() }.toMutableList()
            }
        } else {
            state.baseSchedule.getOrPut(day) { mutableListOf() }
        }
    }

    private fun getDisplayDayList(day: Int): List<Lesson> {
        val raw = if (editWeekScope) {
            state.weeklyOverrides[day] ?: state.baseSchedule[day] ?: emptyList()
        } else {
            state.baseSchedule[day] ?: emptyList()
        }
        return raw.sortedBy { it.slot }
    }

    private fun getCurrentEditorBells(day: Int): Map<Int, BellSlot> {
        return ScheduleCalculator.getEffectiveBellsForDay(
            state = state,
            isoDay = day,
            ignoreShortened = !editWeekScope
        )
    }

    private fun renderLessonsTab() {
        val scopeCard = cardBox()
        val scopeRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }

        val btnWeek = TextView(this).apply {
            text = "📅 Только эта неделя"
            gravity = Gravity.CENTER
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            typeface = Typeface.DEFAULT_BOLD
            setPadding(dp(8), dp(10), dp(8), dp(10))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginEnd = dp(4)
            }
            if (editWeekScope) {
                background = roundRect(colAmberBg, 12f, colAmber)
                setTextColor(colAmber)
            } else {
                background = roundRect(colBg, 12f)
                setTextColor(colMuted)
            }
            setOnClickListener {
                editWeekScope = true
                renderActiveTab()
            }
        }

        val btnBase = TextView(this).apply {
            text = "📌 Основное (навсегда)"
            gravity = Gravity.CENTER
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            typeface = Typeface.DEFAULT_BOLD
            setPadding(dp(8), dp(10), dp(8), dp(10))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginStart = dp(4)
            }
            if (!editWeekScope) {
                background = roundRect(colSkyBg, 12f, colSky)
                setTextColor(colSky)
            } else {
                background = roundRect(colBg, 12f)
                setTextColor(colMuted)
            }
            setOnClickListener {
                editWeekScope = false
                renderActiveTab()
            }
        }
        scopeRow.addView(btnWeek)
        scopeRow.addView(btnBase)
        scopeCard.addView(scopeRow)

        scopeCard.addView(TextView(this).apply {
            text = if (editWeekScope) {
                "Отмены, перестановки, сокращёнки, своё время дня и выходные действуют только на эту неделю и сами сбросятся в понедельник."
            } else {
                "Редактирование основного расписания — сохранится на все недели."
            }
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
            layoutParams = lpMatchWrap(top = dp(8))
        })
        tabContentContainer.addView(scopeCard)

        val daysRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = lpMatchWrap(top = dp(10), bottom = dp(10))
        }
        for (day in 1..5) {
            val isSel = day == selectedDay
            val hasEdit = state.weeklyOverrides.containsKey(day) ||
                state.weeklyShortenedModes.containsKey(day) ||
                !state.weeklyBellOverrides[day].isNullOrEmpty() ||
                state.weeklyNoLessonDays.contains(day)
            val label = (ScheduleMeta.DAY_SHORT[day] ?: "") + if (hasEdit) " •" else ""
            daysRow.addView(TextView(this).apply {
                text = label
                gravity = Gravity.CENTER
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
                typeface = Typeface.DEFAULT_BOLD
                setPadding(dp(4), dp(10), dp(4), dp(10))
                background = if (isSel) roundRect(Color.WHITE, 13f) else roundRect(colCard, 13f, colBorder)
                setTextColor(if (isSel) colDarkText else if (hasEdit) colAmber else colText)
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    if (day > 1) marginStart = dp(6)
                }
                setOnClickListener {
                    selectedDay = day
                    renderActiveTab()
                }
            })
        }
        tabContentContainer.addView(daysRow)

        val dayHeader = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            layoutParams = lpMatchWrap(bottom = dp(8))
        }
        val hasWeekLessonsEdit = state.weeklyOverrides.containsKey(selectedDay)
        val shortMode = state.weeklyShortenedModes[selectedDay]
        val isShortened = shortMode != null
        val customBellsMap = state.weeklyBellOverrides[selectedDay]
        val hasCustomBells = !customBellsMap.isNullOrEmpty()
        val isNoLessons = selectedDay in state.weeklyNoLessonDays
        val hasAnyWeekChange = hasWeekLessonsEdit || isShortened || hasCustomBells || isNoLessons

        val dayTitleCol = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        dayTitleCol.addView(TextView(this).apply {
            text = ScheduleMeta.DAY_FULL[selectedDay] ?: ""
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 16f)
            typeface = Typeface.DEFAULT_BOLD
        })
        dayTitleCol.addView(TextView(this).apply {
            text = when {
                !editWeekScope -> "Основное расписание"
                isNoLessons -> "На этот день отмечено: нет уроков"
                hasCustomBells && isShortened -> "Сокращёнка и своё время уроков на этот день"
                hasCustomBells -> "Изменено время уроков на этот день (${customBellsMap?.size ?: 0})"
                isShortened && hasWeekLessonsEdit -> "Сокращёнка и правки на эту неделю"
                isShortened -> ShortenMode.description(shortMode)
                hasWeekLessonsEdit -> "Есть временные правки на эту неделю"
                else -> "Совпадает с основным расписанием"
            }
            setTextColor(
                when {
                    !editWeekScope -> colMuted
                    isNoLessons -> colRose
                    hasCustomBells -> colSky
                    hasAnyWeekChange -> colAmber
                    else -> colMuted
                }
            )
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
        })
        dayHeader.addView(dayTitleCol)

        if (editWeekScope && hasAnyWeekChange) {
            dayHeader.addView(TextView(this).apply {
                text = "Сбросить день"
                setTextColor(colRose)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
                typeface = Typeface.DEFAULT_BOLD
                background = roundRect(colRoseBg, 11f)
                setPadding(dp(10), dp(7), dp(10), dp(7))
                setOnClickListener {
                    state.weeklyOverrides.remove(selectedDay)
                    state.weeklyShortenedModes.remove(selectedDay)
                    state.weeklyBellOverrides.remove(selectedDay)
                    state.weeklyNoLessonDays.remove(selectedDay)
                    saveChanges("Правки дня сброшены")
                }
            })
        }
        tabContentContainer.addView(dayHeader)

        if (editWeekScope) {
            val quickRow = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                layoutParams = lpMatchWrap(bottom = dp(8))
            }

            val shortBtn = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                background = if (isShortened && !isNoLessons) {
                    roundRect(colAmberBg, 15f, colAmber)
                } else {
                    roundRect(colCard, 15f, colBorder)
                }
                setPadding(dp(11), dp(9), dp(11), dp(9))
                alpha = if (isNoLessons) 0.5f else 1f
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1.15f).apply {
                    marginEnd = dp(6)
                }
                setOnClickListener {
                    if (isNoLessons) {
                        toast("Сначала выключи «Нет уроков»")
                    } else {
                        openShortenPickerDialog()
                    }
                }
            }
            shortBtn.addView(TextView(this).apply {
                text = "⚡ Сокращёнка"
                setTextColor(if (isShortened && !isNoLessons) colAmber else colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
                typeface = Typeface.DEFAULT_BOLD
                maxLines = 1
                ellipsize = TextUtils.TruncateAt.END
            })
            shortBtn.addView(TextView(this).apply {
                text = ShortenMode.shortLabel(shortMode)
                setTextColor(if (isShortened && !isNoLessons) Color.parseColor("#FDE68A") else colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 10.5f)
                maxLines = 1
                ellipsize = TextUtils.TruncateAt.END
                layoutParams = lpMatchWrap(top = dp(2))
            })
            quickRow.addView(shortBtn)

            val noLessonsBtn = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                background = if (isNoLessons) {
                    roundRect(colRoseBg, 15f, colRose)
                } else {
                    roundRect(colCard, 15f, colBorder)
                }
                setPadding(dp(11), dp(9), dp(11), dp(9))
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 0.85f)
                setOnClickListener {
                    if (isNoLessons) {
                        state.weeklyNoLessonDays.remove(selectedDay)
                        saveChanges("Уроки дня возвращены")
                    } else {
                        state.weeklyNoLessonDays.add(selectedDay)
                        saveChanges("Отмечено: нет уроков")
                    }
                }
            }
            noLessonsBtn.addView(TextView(this).apply {
                text = "🚫 Нет уроков"
                setTextColor(if (isNoLessons) colRose else colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
                typeface = Typeface.DEFAULT_BOLD
                maxLines = 1
                ellipsize = TextUtils.TruncateAt.END
            })
            noLessonsBtn.addView(TextView(this).apply {
                text = if (isNoLessons) "Включено ✓" else "Выкл"
                setTextColor(if (isNoLessons) Color.parseColor("#FECDD3") else colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 10.5f)
                maxLines = 1
                layoutParams = lpMatchWrap(top = dp(2))
            })
            quickRow.addView(noLessonsBtn)
            tabContentContainer.addView(quickRow)

            val dayBellsBtn = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                background = if (hasCustomBells && !isNoLessons) {
                    roundRect(colSkyBg, 15f, colSky)
                } else {
                    roundRect(colCard, 15f, colBorder)
                }
                setPadding(dp(12), dp(10), dp(12), dp(10))
                alpha = if (isNoLessons) 0.5f else 1f
                layoutParams = lpMatchWrap(bottom = dp(10))
                setOnClickListener {
                    if (isNoLessons) {
                        toast("Сначала выключи «Нет уроков»")
                    } else {
                        openDayBellsDialog(selectedDay)
                    }
                }
            }
            dayBellsBtn.addView(TextView(this).apply {
                text = "🕒 Время уроков только на этот день"
                setTextColor(if (hasCustomBells && !isNoLessons) colSky else colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
                typeface = Typeface.DEFAULT_BOLD
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            })
            dayBellsBtn.addView(TextView(this).apply {
                text = if (hasCustomBells) "Изм. (${customBellsMap?.size ?: 0}) ✎" else "Настроить ›"
                setTextColor(if (hasCustomBells && !isNoLessons) Color.parseColor("#BAE6FD") else colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
                typeface = Typeface.DEFAULT_BOLD
            })
            tabContentContainer.addView(dayBellsBtn)
        }

        if (editWeekScope && isNoLessons) {
            val emptyDayCard = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                gravity = Gravity.CENTER
                background = roundRect(Color.parseColor("#181523"), 18f, Color.parseColor("#55FB7185"))
                setPadding(dp(18), dp(22), dp(18), dp(20))
                layoutParams = lpMatchWrap(bottom = dp(10))
            }
            emptyDayCard.addView(TextView(this).apply {
                text = "🎉 Нет уроков"
                gravity = Gravity.CENTER
                setTextColor(colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 16f)
                typeface = Typeface.DEFAULT_BOLD
            })
            emptyDayCard.addView(TextView(this).apply {
                text = "Виджет автоматически пропустит этот день и покажет следующий учебный."
                gravity = Gravity.CENTER
                setTextColor(colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
                layoutParams = lpMatchWrap(top = dp(6), bottom = dp(14))
            })
            emptyDayCard.addView(TextView(this).apply {
                text = "Вернуть уроки на этот день"
                gravity = Gravity.CENTER
                setTextColor(colGreen)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
                typeface = Typeface.DEFAULT_BOLD
                background = roundRect(colGreenBg, 12f, colGreen)
                setPadding(dp(14), dp(9), dp(14), dp(9))
                setOnClickListener {
                    state.weeklyNoLessonDays.remove(selectedDay)
                    saveChanges("Уроки дня возвращены")
                }
            })
            tabContentContainer.addView(emptyDayCard)
            return
        }

        val lessons = getDisplayDayList(selectedDay)
        val dayBells = getCurrentEditorBells(selectedDay)
        if (lessons.isEmpty()) {
            tabContentContainer.addView(TextView(this).apply {
                text = "На этот день уроков нет.\nНажми «+ Добавить урок» ниже."
                gravity = Gravity.CENTER
                setTextColor(colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
                background = roundRect(colCard, 18f, colBorder)
                setPadding(dp(16), dp(22), dp(16), dp(22))
                layoutParams = lpMatchWrap(bottom = dp(10))
            })
        } else {
            val lessonsListContainer = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                layoutParams = lpMatchWrap()
                clipChildren = false
                clipToPadding = false
            }
            lessons.forEachIndexed { idx, lesson ->
                lessonsListContainer.addView(
                    buildLessonRow(
                        lesson = lesson,
                        idx = idx,
                        total = lessons.size,
                        dayBells = dayBells,
                        showShortenedStyle = editWeekScope && isShortened,
                        hasCustomSlotBell = editWeekScope && (customBellsMap?.containsKey(lesson.slot) == true),
                        container = lessonsListContainer
                    )
                )
            }
            tabContentContainer.addView(lessonsListContainer)

            if (lessons.size > 1) {
                tabContentContainer.addView(TextView(this).apply {
                    text = "💡 Зажми предмет и потяни вверх/вниз, чтобы поменять порядок"
                    gravity = Gravity.CENTER
                    setTextColor(Color.parseColor("#64748B"))
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 10.5f)
                    layoutParams = lpMatchWrap(top = dp(2), bottom = dp(4))
                })
            }
        }

        tabContentContainer.addView(TextView(this).apply {
            text = if (editWeekScope) "+ Добавить урок / замену" else "+ Добавить урок в основное"
            gravity = Gravity.CENTER
            setTextColor(colDarkText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colAmber, 16f)
            setPadding(dp(14), dp(13), dp(14), dp(13))
            layoutParams = lpMatchWrap(top = dp(6))
            setOnClickListener { openLessonDialog(existingIndex = null) }
        })
    }

    private fun buildLessonRow(
        lesson: Lesson,
        idx: Int,
        total: Int,
        dayBells: Map<Int, BellSlot>,
        showShortenedStyle: Boolean,
        hasCustomSlotBell: Boolean,
        container: LinearLayout
    ): LinearLayout {
        val style = ScheduleMeta.resolveStyle(lesson.subject, state.customStyles)
        val bell = dayBells[lesson.slot]
        val timeText = if (bell != null) "${bell.start}–${bell.end}" else "— : —"
        val isCancelled = lesson.cancelled

        val defaultRowBg = if (isCancelled) {
            roundRect(Color.parseColor("#111624"), 16f, Color.parseColor("#44F43F5E"))
        } else {
            roundRect(colCard, 16f, colBorder)
        }

        val rowGap = dp(8)
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = defaultRowBg
            setPadding(dp(10), dp(10), dp(10), dp(10))
            layoutParams = lpMatchWrap(bottom = rowGap)
            alpha = if (isCancelled) 0.65f else 1f
        }

        row.addView(TextView(this).apply {
            text = "${lesson.slot} ур."
            gravity = Gravity.CENTER
            setTextColor(colAmber)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colBg, 11f, colBorder)
            setPadding(dp(8), dp(8), dp(8), dp(8))
            setOnClickListener { openQuickSlotPicker(idx, lesson.slot) }
        })

        val infoCol = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginStart = dp(10)
                marginEnd = dp(6)
            }
            setOnClickListener { openLessonDialog(existingIndex = idx) }
        }
        val titleStr = "${style.emoji} ${lesson.subject}"
        infoCol.addView(TextView(this).apply {
            text = if (isCancelled) {
                SpannableString(titleStr).apply {
                    setSpan(StrikethroughSpan(), 0, length, 0)
                }
            } else titleStr
            setTextColor(if (isCancelled) colMuted else colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13.5f)
            typeface = Typeface.DEFAULT_BOLD
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
        })
        val timePrefix = when {
            isCancelled -> ""
            hasCustomSlotBell -> "🕒 "
            showShortenedStyle -> "⚡ "
            else -> ""
        }
        val roomStr = ScheduleMeta.formatRoom(lesson.room, state.hideUnknownRoom)
        val metaLine = buildString {
            append(timePrefix)
            append(timeText)
            if (roomStr.isNotEmpty()) append(" • ").append(roomStr)
            if (isCancelled) append(" • ОТМЕНЁН")
        }
        infoCol.addView(TextView(this).apply {
            text = metaLine
            setTextColor(
                when {
                    isCancelled -> colRose
                    hasCustomSlotBell -> colSky
                    showShortenedStyle -> Color.parseColor("#FBBF24")
                    else -> colMuted
                }
            )
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
        })

        var dragging = false
        var lastRawY = 0f
        var startRawY = 0f
        var targetIdx = idx

        infoCol.setOnLongClickListener { v ->
            if (total <= 1) return@setOnLongClickListener false
            dragging = true
            targetIdx = idx
            startRawY = lastRawY
            v.parent?.requestDisallowInterceptTouchEvent(true)
            row.performHapticFeedback(HapticFeedbackConstants.LONG_PRESS)
            row.elevation = dp(10).toFloat()
            row.background = roundRect(colCardSoft, 16f, colAmber)
            row.animate().scaleX(1.03f).scaleY(1.03f).setDuration(120).start()
            true
        }

        infoCol.setOnTouchListener { v, event ->
            when (event.actionMasked) {
                MotionEvent.ACTION_DOWN -> {
                    lastRawY = event.rawY
                    false
                }
                MotionEvent.ACTION_MOVE -> {
                    if (!dragging) {
                        lastRawY = event.rawY
                        false
                    } else {
                        val dy = event.rawY - startRawY
                        row.translationY = dy
                        val rowCenter = row.top + row.height / 2f + dy

                        var newTarget = idx
                        for (j in 0 until container.childCount) {
                            val child = container.getChildAt(j)
                            val childMid = child.top + child.height / 2f
                            if (j < idx && rowCenter < childMid) {
                                newTarget = minOf(newTarget, j)
                            } else if (j > idx && rowCenter > childMid) {
                                newTarget = maxOf(newTarget, j)
                            }
                        }

                        if (newTarget != targetIdx) {
                            targetIdx = newTarget
                            row.performHapticFeedback(HapticFeedbackConstants.CLOCK_TICK)
                            val shiftStep = (row.height + rowGap).toFloat()
                            for (j in 0 until container.childCount) {
                                if (j == idx) continue
                                val shift = when {
                                    idx < targetIdx && j in (idx + 1)..targetIdx -> -shiftStep
                                    idx > targetIdx && j in targetIdx until idx -> shiftStep
                                    else -> 0f
                                }
                                container.getChildAt(j).animate().translationY(shift).setDuration(130).start()
                            }
                        }
                        true
                    }
                }
                MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                    if (!dragging) {
                        false
                    } else {
                        dragging = false
                        v.parent?.requestDisallowInterceptTouchEvent(false)
                        if (event.actionMasked == MotionEvent.ACTION_UP && targetIdx != idx) {
                            moveLessonOrder(idx, targetIdx)
                        } else {
                            row.animate().translationY(0f).scaleX(1f).scaleY(1f).setDuration(150).start()
                            row.elevation = 0f
                            row.background = defaultRowBg
                            for (j in 0 until container.childCount) {
                                if (j != idx) {
                                    container.getChildAt(j).animate().translationY(0f).setDuration(150).start()
                                }
                            }
                        }
                        true
                    }
                }
                else -> false
            }
        }

        row.addView(infoCol)

        row.addView(iconActionBtn("↑", idx > 0) { swapLessons(idx, idx - 1) })
        row.addView(iconActionBtn("↓", idx < total - 1) { swapLessons(idx, idx + 1) })
        row.addView(iconActionBtn("✎", true) { openLessonDialog(existingIndex = idx) })

        if (editWeekScope) {
            row.addView(TextView(this).apply {
                text = if (isCancelled) "Вернуть" else "✕"
                gravity = Gravity.CENTER
                setTextSize(TypedValue.COMPLEX_UNIT_SP, if (isCancelled) 10.5f else 12.5f)
                typeface = Typeface.DEFAULT_BOLD
                setTextColor(if (isCancelled) colGreen else colRose)
                background = roundRect(if (isCancelled) colGreenBg else colRoseBg, 10f)
                setPadding(dp(if (isCancelled) 8 else 0), 0, dp(if (isCancelled) 8 else 0), 0)
                layoutParams = LinearLayout.LayoutParams(
                    if (isCancelled) ViewGroup.LayoutParams.WRAP_CONTENT else dp(30),
                    dp(30)
                ).apply { marginStart = dp(4) }
                setOnClickListener {
                    val arr = ensureEditableDayList(selectedDay)
                    arr.sortBy { it.slot }
                    if (idx in arr.indices) {
                        arr[idx].cancelled = !arr[idx].cancelled
                        saveChanges(if (arr[idx].cancelled) "Урок отменён на эту неделю" else "Урок возвращён")
                    }
                }
            })
        } else {
            row.addView(TextView(this).apply {
                text = "🗑"
                gravity = Gravity.CENTER
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
                background = roundRect(colRoseBg, 10f)
                layoutParams = LinearLayout.LayoutParams(dp(30), dp(30)).apply { marginStart = dp(4) }
                setOnClickListener {
                    val arr = ensureEditableDayList(selectedDay)
                    arr.sortBy { it.slot }
                    if (idx in arr.indices) {
                        arr.removeAt(idx)
                        saveChanges("Урок удалён")
                    }
                }
            })
        }

        return row
    }

    private fun iconActionBtn(symbol: String, enabled: Boolean, onClick: () -> Unit): TextView {
        return TextView(this).apply {
            text = symbol
            gravity = Gravity.CENTER
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
            typeface = Typeface.DEFAULT_BOLD
            setTextColor(if (enabled) colText else Color.parseColor("#334155"))
            background = roundRect(if (enabled) colCardSoft else Color.parseColor("#0F172A"), 10f)
            layoutParams = LinearLayout.LayoutParams(dp(30), dp(30)).apply { marginStart = dp(4) }
            isEnabled = enabled
            if (enabled) setOnClickListener { onClick() }
        }
    }

    private fun swapLessons(idxA: Int, idxB: Int) {
        val arr = ensureEditableDayList(selectedDay)
        arr.sortBy { it.slot }
        if (idxA !in arr.indices || idxB !in arr.indices) return
        val tmpSubj = arr[idxA].subject
        val tmpRoom = arr[idxA].room
        val tmpCanc = arr[idxA].cancelled
        arr[idxA].subject = arr[idxB].subject
        arr[idxA].room = arr[idxB].room
        arr[idxA].cancelled = arr[idxB].cancelled
        arr[idxB].subject = tmpSubj
        arr[idxB].room = tmpRoom
        arr[idxB].cancelled = tmpCanc
        saveChanges("Порядок уроков изменён")
    }

    private fun moveLessonOrder(fromIdx: Int, toIdx: Int) {
        val arr = ensureEditableDayList(selectedDay)
        arr.sortBy { it.slot }
        if (fromIdx !in arr.indices || toIdx !in arr.indices || fromIdx == toIdx) return
        val slots = arr.map { it.slot }
        val moved = arr.removeAt(fromIdx)
        arr.add(toIdx, moved)
        for (i in arr.indices) {
            arr[i].slot = slots[i]
        }
        saveChanges("Порядок уроков изменён")
    }

    private fun openQuickSlotPicker(idx: Int, currentSlot: Int) {
        val slots = (state.minLesson..state.maxLesson).toList()
        val dayBells = getCurrentEditorBells(selectedDay)
        val labels = slots.map { s ->
            val b = dayBells[s]
            "$s урок (${b?.start ?: "—"}–${b?.end ?: "—"})"
        }.toTypedArray()

        AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle("Перенести на другой урок")
            .setSingleChoiceItems(labels, slots.indexOf(currentSlot).coerceAtLeast(0)) { dlg, which ->
                val arr = ensureEditableDayList(selectedDay)
                arr.sortBy { it.slot }
                if (idx in arr.indices) {
                    arr[idx].slot = slots[which]
                    arr.sortBy { it.slot }
                    saveChanges("Номер урока обновлён")
                }
                dlg.dismiss()
            }
            .setNegativeButton("Отмена", null)
            .show()
    }

    private fun openShortenPickerDialog() {
        val currentMode = state.weeklyShortenedModes[selectedDay]
        val anchorSlot = if (1 in state.minLesson..state.maxLesson && state.bells.containsKey(1)) 1 else state.minLesson
        val anchorStart = state.bells[anchorSlot]?.start ?: "13:10"

        val items = arrayOf(
            "Обычные звонки (выкл)",
            "Обычная (−10 мин, начало в $anchorStart)",
            "1 смена: с 08:00 (30 мин / перемена 10)",
            "2 смена: с 11:00 (30 мин / перемена 10)"
        )
        val checked = when (currentMode) {
            ShortenMode.MINUS10 -> 1
            ShortenMode.SHIFT1_30 -> 2
            ShortenMode.SHIFT2_30 -> 3
            else -> 0
        }

        AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle("Сокращёнка — ${ScheduleMeta.DAY_FULL[selectedDay]}")
            .setSingleChoiceItems(items, checked) { dlg, which ->
                state.weeklyBellOverrides.remove(selectedDay)
                when (which) {
                    0 -> {
                        state.weeklyShortenedModes.remove(selectedDay)
                        saveChanges("Обычные звонки возвращены")
                    }
                    1 -> {
                        state.weeklyShortenedModes[selectedDay] = ShortenMode.MINUS10
                        saveChanges("Сокращёнка (−10 мин) включена")
                    }
                    2 -> {
                        state.weeklyShortenedModes[selectedDay] = ShortenMode.SHIFT1_30
                        saveChanges("Сокращёнка: 1 смена с 08:00 (30/10)")
                    }
                    3 -> {
                        state.weeklyShortenedModes[selectedDay] = ShortenMode.SHIFT2_30
                        saveChanges("Сокращёнка: 2 смена с 11:00 (30/10)")
                    }
                }
                dlg.dismiss()
            }
            .setNegativeButton("Отмена", null)
            .show()
    }

    // =========================================================================
    // ADD / EDIT LESSON DIALOG
    // =========================================================================
    private fun openLessonDialog(existingIndex: Int?) {
        val existingList = getDisplayDayList(selectedDay)
        val dayBells = getCurrentEditorBells(selectedDay)
        val existing = if (existingIndex != null && existingIndex in existingList.indices) {
            existingList[existingIndex]
        } else null

        var pickedSlot = existing?.slot ?: run {
            val used = existingList.map { it.slot }.toSet()
            (state.minLesson..state.maxLesson).firstOrNull { it !in used } ?: state.minLesson
        }
        val initialStyle = if (existing != null) {
            ScheduleMeta.resolveStyle(existing.subject, state.customStyles)
        } else {
            SubjectStyle("📚", 1)
        }
        var pickedEmoji = initialStyle.emoji
        var pickedGrad = initialStyle.gradIndex
        var styleModified = false

        val scroll = ScrollView(this)
        val box = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(18), dp(14), dp(18), dp(8))
        }

        box.addView(sectionLabel("Название предмета"))
        val subjectInput = EditText(this).apply {
            setText(existing?.subject ?: "")
            hint = "Например: Физика, ОБЗР..."
            setTextColor(colText)
            setHintTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            background = roundRect(colBg, 12f, colBorder)
            setPadding(dp(12), dp(10), dp(12), dp(10))
            layoutParams = lpMatchWrap(top = dp(4), bottom = dp(8))
        }
        box.addView(subjectInput)

        val subjScroll = HorizontalScrollView(this).apply {
            isHorizontalScrollBarEnabled = false
            layoutParams = lpMatchWrap(bottom = dp(12))
        }
        val subjChips = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        ScheduleMeta.POPULAR_SUBJECTS.forEach { name ->
            val st = ScheduleMeta.resolveStyle(name, state.customStyles)
            subjChips.addView(TextView(this).apply {
                text = "${st.emoji} $name"
                setTextColor(colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
                background = roundRect(colCardSoft, 99f, colBorder)
                setPadding(dp(10), dp(6), dp(10), dp(6))
                layoutParams = LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.WRAP_CONTENT,
                    ViewGroup.LayoutParams.WRAP_CONTENT
                ).apply { marginEnd = dp(6) }
                setOnClickListener {
                    subjectInput.setText(name)
                    val resolved = ScheduleMeta.resolveStyle(name, state.customStyles)
                    pickedEmoji = resolved.emoji
                    pickedGrad = resolved.gradIndex
                }
            })
        }
        subjScroll.addView(subjChips)
        box.addView(subjScroll)

        val metaRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = lpMatchWrap(bottom = dp(12))
        }

        val slotCol = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginEnd = dp(6)
            }
        }
        slotCol.addView(sectionLabel("Номер урока"))
        val slotBtn = TextView(this).apply {
            val b = dayBells[pickedSlot]
            text = "$pickedSlot ур. (${b?.start ?: "—"}) ▼"
            setTextColor(colAmber)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colBg, 12f, colBorder)
            setPadding(dp(12), dp(11), dp(12), dp(11))
            layoutParams = lpMatchWrap(top = dp(4))
        }
        slotCol.addView(slotBtn)

        val roomCol = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginStart = dp(6)
            }
        }
        roomCol.addView(sectionLabel("Кабинет (пусто = без каб.)"))
        val roomInput = EditText(this).apply {
            setText(existing?.room ?: "")
            hint = if (state.hideUnknownRoom) "—" else "?"
            setTextColor(colText)
            setHintTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13.5f)
            background = roundRect(colBg, 12f, colBorder)
            setPadding(dp(12), dp(10), dp(12), dp(10))
            layoutParams = lpMatchWrap(top = dp(4))
        }
        roomCol.addView(roomInput)
        metaRow.addView(slotCol)
        metaRow.addView(roomCol)
        box.addView(metaRow)

        var customSlotTimeBtn: TextView? = null
        if (editWeekScope) {
            fun refreshSlotTimeBtn() {
                val b = getCurrentEditorBells(selectedDay)[pickedSlot]
                val isOverridden = state.weeklyBellOverrides[selectedDay]?.containsKey(pickedSlot) == true
                customSlotTimeBtn?.text = "🕒 Время $pickedSlot ур. (${ScheduleMeta.DAY_SHORT[selectedDay]}): ${b?.start ?: "—"} – ${b?.end ?: "—"}  ✎"
                customSlotTimeBtn?.setTextColor(if (isOverridden) colSky else colMuted)
                customSlotTimeBtn?.background = if (isOverridden) roundRect(colSkyBg, 12f, colSky) else roundRect(colBg, 12f, colBorder)
            }
            customSlotTimeBtn = TextView(this).apply {
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
                typeface = Typeface.DEFAULT_BOLD
                setPadding(dp(12), dp(9), dp(12), dp(9))
                layoutParams = lpMatchWrap(bottom = dp(12))
                setOnClickListener {
                    val curBell = getCurrentEditorBells(selectedDay)[pickedSlot] ?: BellSlot("13:10", "13:50")
                    openTimeRangeDialog(
                        title = "$pickedSlot урок • ${ScheduleMeta.DAY_FULL[selectedDay]} (эта нед.)",
                        initialStart = curBell.start,
                        initialEnd = curBell.end,
                        focusEnd = false
                    ) { newStart, newEnd ->
                        state.weeklyBellOverrides.getOrPut(selectedDay) { mutableMapOf() }[pickedSlot] = BellSlot(newStart, newEnd)
                        saveChanges("Время $pickedSlot ур. (${ScheduleMeta.DAY_SHORT[selectedDay]}): $newStart – $newEnd")
                        slotBtn.text = "$pickedSlot ур. ($newStart) ▼"
                        refreshSlotTimeBtn()
                    }
                }
            }
            refreshSlotTimeBtn()
            box.addView(customSlotTimeBtn)
        }

        slotBtn.setOnClickListener {
            val slots = (state.minLesson..state.maxLesson).toList()
            val freshBells = getCurrentEditorBells(selectedDay)
            val items = slots.map { s ->
                val b = freshBells[s]
                "$s урок (${b?.start ?: "—"}–${b?.end ?: "—"})"
            }.toTypedArray()
            AlertDialog.Builder(this@MainActivity, R.style.DarkDialogTheme)
                .setTitle("Выбери урок")
                .setItems(items) { _, w ->
                    pickedSlot = slots[w]
                    val b = freshBells[pickedSlot]
                    slotBtn.text = "$pickedSlot ур. (${b?.start ?: "—"}) ▼"
                    if (editWeekScope) {
                        val isOverridden = state.weeklyBellOverrides[selectedDay]?.containsKey(pickedSlot) == true
                        customSlotTimeBtn?.text = "🕒 Время $pickedSlot ур. (${ScheduleMeta.DAY_SHORT[selectedDay]}): ${b?.start ?: "—"} – ${b?.end ?: "—"}  ✎"
                        customSlotTimeBtn?.setTextColor(if (isOverridden) colSky else colMuted)
                        customSlotTimeBtn?.background = if (isOverridden) roundRect(colSkyBg, 12f, colSky) else roundRect(colBg, 12f, colBorder)
                    }
                }
                .show()
        }

        box.addView(sectionLabel("Эмодзи предмета (по желанию)"))
        val emojiScroll = HorizontalScrollView(this).apply {
            isHorizontalScrollBarEnabled = false
            layoutParams = lpMatchWrap(top = dp(5), bottom = dp(10))
        }
        val emojiRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        val emojiViews = mutableListOf<Pair<String, TextView>>()
        fun refreshEmojiSelection() {
            emojiViews.forEach { (em, tv) ->
                tv.background = if (em == pickedEmoji) {
                    roundRect(colAmberBg, 10f, colAmber)
                } else {
                    roundRect(colBg, 10f, colBorder)
                }
            }
        }
        ScheduleMeta.POPULAR_EMOJIS.forEach { em ->
            val tv = TextView(this).apply {
                text = em
                gravity = Gravity.CENTER
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 17f)
                layoutParams = LinearLayout.LayoutParams(dp(38), dp(38)).apply { marginEnd = dp(6) }
                setOnClickListener {
                    pickedEmoji = em
                    styleModified = true
                    refreshEmojiSelection()
                }
            }
            emojiViews.add(em to tv)
            emojiRow.addView(tv)
        }
        refreshEmojiSelection()
        emojiScroll.addView(emojiRow)
        box.addView(emojiScroll)

        box.addView(sectionLabel("Цвет градиента виджета"))
        val gradScroll = HorizontalScrollView(this).apply {
            isHorizontalScrollBarEnabled = false
            layoutParams = lpMatchWrap(top = dp(5), bottom = dp(4))
        }
        val gradRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        val gradViews = mutableListOf<Pair<Int, View>>()
        fun refreshGradSelection() {
            gradViews.forEach { (idx, v) ->
                val p = ScheduleMeta.GRADIENTS[idx]
                v.background = GradientDrawable(
                    GradientDrawable.Orientation.TL_BR,
                    intArrayOf(p.startColor, p.endColor)
                ).apply {
                    shape = GradientDrawable.OVAL
                    if (idx == pickedGrad) setStroke(dp(3), Color.WHITE)
                    else setStroke(dp(1), Color.parseColor("#44FFFFFF"))
                }
            }
        }
        ScheduleMeta.GRADIENTS.indices.forEach { idx ->
            val v = View(this).apply {
                layoutParams = LinearLayout.LayoutParams(dp(34), dp(34)).apply { marginEnd = dp(8) }
                setOnClickListener {
                    pickedGrad = idx
                    styleModified = true
                    refreshGradSelection()
                }
            }
            gradViews.add(idx to v)
            gradRow.addView(v)
        }
        refreshGradSelection()
        gradScroll.addView(gradRow)
        box.addView(gradScroll)

        scroll.addView(box)

        AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle(if (existing == null) "Новый урок" else "Редактировать урок")
            .setView(scroll)
            .setPositiveButton("Сохранить") { _, _ ->
                val subj = subjectInput.text.toString().trim()
                val room = roomInput.text.toString().trim()
                if (subj.isEmpty()) {
                    toast("Введи название предмета")
                    return@setPositiveButton
                }
                if (styleModified) {
                    state.customStyles[subj.lowercase(Locale.getDefault())] = SubjectStyle(pickedEmoji, pickedGrad)
                }
                val arr = ensureEditableDayList(selectedDay)
                arr.sortBy { it.slot }
                if (existingIndex != null && existingIndex in arr.indices) {
                    arr[existingIndex].slot = pickedSlot
                    arr[existingIndex].subject = subj
                    arr[existingIndex].room = room
                } else {
                    arr.add(Lesson(slot = pickedSlot, subject = subj, room = room, cancelled = false))
                }
                arr.sortBy { it.slot }
                saveChanges(if (existing == null) "Урок добавлен" else "Урок обновлён")
            }
            .setNegativeButton("Отмена", null)
            .show()
    }

    // =========================================================================
    // TAB 1: BELLS & LESSON RANGE (0..9 + Presets)
    // =========================================================================
    private fun renderBellsTab() {
        val presetsCard = cardBox()
        presetsCard.addView(TextView(this).apply {
            text = "Быстрые пресеты звонков"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(8))
        })

        val pRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        pRow.addView(presetChip("1-я смена\n8:30") {
            state.bells = ScheduleRepository.presetFirstShiftBells()
            state.minLesson = 1
            state.maxLesson = 7
            saveChanges("Применён пресет: 1-я смена")
        })
        pRow.addView(presetChip("2-я смена\n12:20", marginStart = dp(6)) {
            state.bells = ScheduleRepository.presetSecondShiftBells()
            state.minLesson = 0
            state.maxLesson = 6
            saveChanges("Применён пресет: 2-я смена")
        })
        pRow.addView(presetChip("Короткие\nпо 30 мин", marginStart = dp(6)) {
            state.bells = ScheduleRepository.presetShortBells()
            state.minLesson = 1
            state.maxLesson = 7
            saveChanges("Применён пресет: сокращённые")
        })
        presetsCard.addView(pRow)
        tabContentContainer.addView(presetsCard)

        val rangeCard = cardBox(topMargin = dp(10))
        rangeCard.addView(TextView(this).apply {
            text = "Диапазон уроков (от 0 до 9)"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(8))
        })

        val rangeRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        rangeRow.addView(stepperBox("Мин. урок", state.minLesson,
            onMinus = {
                if (state.minLesson > 0) {
                    state.minLesson--
                    saveChanges("Минимум: ${state.minLesson} урок")
                }
            },
            onPlus = {
                if (state.minLesson < state.maxLesson) {
                    state.minLesson++
                    saveChanges("Минимум: ${state.minLesson} урок")
                }
            }
        ))
        rangeRow.addView(stepperBox("Макс. урок", state.maxLesson, marginStart = dp(8),
            onMinus = {
                if (state.maxLesson > state.minLesson) {
                    state.maxLesson--
                    saveChanges("Максимум: ${state.maxLesson} урок")
                }
            },
            onPlus = {
                if (state.maxLesson < 9) {
                    state.maxLesson++
                    saveChanges("Максимум: ${state.maxLesson} урок")
                }
            }
        ))
        rangeCard.addView(rangeRow)
        tabContentContainer.addView(rangeCard)

        val bellsCard = cardBox(topMargin = dp(10))
        bellsCard.addView(TextView(this).apply {
            text = "Время звонков (нажми на время — ввод с клавиатуры)"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(8))
        })

        for (slot in state.minLesson..state.maxLesson) {
            val bell = state.bells.getOrPut(slot) { BellSlot("13:10", "13:50") }
            val row = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                background = roundRect(colBg, 13f, colBorder)
                setPadding(dp(12), dp(9), dp(12), dp(9))
                layoutParams = lpMatchWrap(bottom = dp(7))
            }
            row.addView(TextView(this).apply {
                text = "$slot урок"
                setTextColor(colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 13.5f)
                typeface = Typeface.DEFAULT_BOLD
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            })
            row.addView(timePill(bell.start) {
                openTimeRangeDialog("$slot урок (основные звонки)", bell.start, bell.end, focusEnd = false) { s, e ->
                    bell.start = s
                    bell.end = e
                    saveChanges("$slot урок: $s – $e")
                }
            })
            row.addView(TextView(this).apply {
                text = " – "
                setTextColor(colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
            })
            row.addView(timePill(bell.end) {
                openTimeRangeDialog("$slot урок (основные звонки)", bell.start, bell.end, focusEnd = true) { s, e ->
                    bell.start = s
                    bell.end = e
                    saveChanges("$slot урок: $s – $e")
                }
            })
            bellsCard.addView(row)
        }
        tabContentContainer.addView(bellsCard)
    }

    private fun presetChip(label: String, marginStart: Int = 0, onClick: () -> Unit): TextView {
        return TextView(this).apply {
            text = label
            gravity = Gravity.CENTER
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colCardSoft, 13f, colBorder)
            setPadding(dp(8), dp(10), dp(8), dp(10))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                this.marginStart = marginStart
            }
            setOnClickListener { onClick() }
        }
    }

    private fun stepperBox(
        title: String,
        value: Int,
        marginStart: Int = 0,
        onMinus: () -> Unit,
        onPlus: () -> Unit
    ): LinearLayout {
        val box = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            background = roundRect(colBg, 14f, colBorder)
            setPadding(dp(10), dp(8), dp(10), dp(10))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                this.marginStart = marginStart
            }
        }
        box.addView(TextView(this).apply {
            text = title
            gravity = Gravity.CENTER
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
            layoutParams = lpMatchWrap(bottom = dp(6))
        })
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER
        }
        row.addView(TextView(this).apply {
            text = "−"
            gravity = Gravity.CENTER
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 16f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colCardSoft, 10f)
            layoutParams = LinearLayout.LayoutParams(dp(34), dp(34))
            setOnClickListener { onMinus() }
        })
        row.addView(TextView(this).apply {
            text = value.toString()
            gravity = Gravity.CENTER
            setTextColor(colAmber)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 17f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = LinearLayout.LayoutParams(dp(40), ViewGroup.LayoutParams.WRAP_CONTENT)
        })
        row.addView(TextView(this).apply {
            text = "+"
            gravity = Gravity.CENTER
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 16f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colCardSoft, 10f)
            layoutParams = LinearLayout.LayoutParams(dp(34), dp(34))
            setOnClickListener { onPlus() }
        })
        box.addView(row)
        return box
    }

    private fun timePill(currentTime: String, accentColor: Int = colAmber, onClick: () -> Unit): TextView {
        return TextView(this).apply {
            text = currentTime
            setTextColor(accentColor)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colCardSoft, 10f, colBorder)
            setPadding(dp(12), dp(6), dp(12), dp(6))
            setOnClickListener { onClick() }
        }
    }

    // =========================================================================
    // FAST KEYBOARD TIME RANGE INPUT (HH MM -> auto-jump without ':')
    // =========================================================================
    private fun openTimeRangeDialog(
        title: String,
        initialStart: String,
        initialEnd: String,
        focusEnd: Boolean = false,
        onSaved: (newStart: String, newEnd: String) -> Unit
    ) {
        fun splitHM(t: String, defH: String, defM: String): Pair<String, String> {
            val parts = t.split(":")
            val h = parts.getOrNull(0)?.toIntOrNull()?.coerceIn(0, 23)?.let { String.format(Locale.US, "%02d", it) } ?: defH
            val m = parts.getOrNull(1)?.toIntOrNull()?.coerceIn(0, 59)?.let { String.format(Locale.US, "%02d", it) } ?: defM
            return h to m
        }

        val (initSH, initSM) = splitHM(initialStart, "13", "10")
        val (initEH, initEM) = splitHM(initialEnd, "13", "50")

        val scroll = ScrollView(this)
        val box = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(16), dp(12), dp(16), dp(8))
        }
        scroll.addView(box)

        box.addView(TextView(this).apply {
            text = "Вводи цифры подряд (само перекинет на минуты) или жми + / − для каждого поля:"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(10))
        })

        fun makeDigitBox(initial: String): EditText {
            return EditText(this).apply {
                setText(initial)
                hint = "00"
                inputType = InputType.TYPE_CLASS_NUMBER
                gravity = Gravity.CENTER
                setTextColor(colAmber)
                setHintTextColor(Color.parseColor("#475569"))
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 20f)
                typeface = Typeface.DEFAULT_BOLD
                background = roundRect(colBg, 13f, colBorder)
                setPadding(dp(4), dp(6), dp(4), dp(6))
                filters = arrayOf(InputFilter.LengthFilter(3))
                setSelectAllOnFocus(true)
                layoutParams = LinearLayout.LayoutParams(dp(56), dp(44))
            }
        }

        fun makeColon(): TextView = TextView(this).apply {
            text = ":"
            gravity = Gravity.CENTER
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 20f)
            typeface = Typeface.DEFAULT_BOLD
            setPadding(dp(6), 0, dp(6), 0)
        }

        val startH = makeDigitBox(initSH)
        val startM = makeDigitBox(initSM)
        val endH = makeDigitBox(initEH)
        val endM = makeDigitBox(initEM)

        var programmaticChange = false

        fun shiftField(hBox: EditText, mBox: EditText, deltaMins: Int) {
            val h = hBox.text.toString().trim().toIntOrNull()
            val m = mBox.text.toString().trim().ifEmpty { "0" }.toIntOrNull()
            if (h == null || m == null || h !in 0..23 || m !in 0..59) {
                toast("Сначала введи корректное время (00:00–23:59)")
                return
            }
            val total = (h * 60 + m + deltaMins).coerceIn(0, 23 * 60 + 59)
            val newH = String.format(Locale.US, "%02d", total / 60)
            val newM = String.format(Locale.US, "%02d", total % 60)
            programmaticChange = true
            hBox.setText(newH)
            mBox.setText(newM)
            hBox.setSelection(newH.length)
            mBox.setSelection(newM.length)
            programmaticChange = false
        }

        fun buildTimeSection(
            label: String,
            hBox: EditText,
            mBox: EditText,
            bottomMargin: Int
        ): LinearLayout {
            val section = LinearLayout(this).apply {
                orientation = LinearLayout.VERTICAL
                background = roundRect(colCardSoft, 16f, colBorder)
                setPadding(dp(11), dp(10), dp(11), dp(10))
                layoutParams = lpMatchWrap(bottom = bottomMargin)
            }

            val inputRow = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                gravity = Gravity.CENTER_VERTICAL
                layoutParams = lpMatchWrap(bottom = dp(8))
            }
            inputRow.addView(TextView(this).apply {
                text = label
                setTextColor(colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
                typeface = Typeface.DEFAULT_BOLD
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            })
            inputRow.addView(hBox)
            inputRow.addView(makeColon())
            inputRow.addView(mBox)
            section.addView(inputRow)

            val plusRow = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
                layoutParams = lpMatchWrap(bottom = dp(5))
            }
            listOf(30, 40, 45).forEachIndexed { idx, mins ->
                plusRow.addView(TextView(this).apply {
                    text = "+$mins мин"
                    gravity = Gravity.CENTER
                    setTextColor(colGreen)
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
                    typeface = Typeface.DEFAULT_BOLD
                    background = roundRect(colGreenBg, 10f)
                    setPadding(dp(6), dp(6), dp(6), dp(6))
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                        if (idx > 0) marginStart = dp(5)
                    }
                    setOnClickListener { shiftField(hBox, mBox, +mins) }
                })
            }
            section.addView(plusRow)

            val minusRow = LinearLayout(this).apply {
                orientation = LinearLayout.HORIZONTAL
            }
            listOf(30, 40, 45).forEachIndexed { idx, mins ->
                minusRow.addView(TextView(this).apply {
                    text = "−$mins мин"
                    gravity = Gravity.CENTER
                    setTextColor(colRose)
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
                    typeface = Typeface.DEFAULT_BOLD
                    background = roundRect(colRoseBg, 10f)
                    setPadding(dp(6), dp(6), dp(6), dp(6))
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                        if (idx > 0) marginStart = dp(5)
                    }
                    setOnClickListener { shiftField(hBox, mBox, -mins) }
                })
            }
            section.addView(minusRow)

            return section
        }

        box.addView(buildTimeSection("Начало", startH, startM, bottomMargin = dp(10)))
        box.addView(buildTimeSection("Конец", endH, endM, bottomMargin = dp(2)))

        val dialog = AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle(title)
            .setView(scroll)
            .setPositiveButton("Сохранить", null)
            .setNegativeButton("Отмена", null)
            .create()

        fun trySave() {
            val sh = startH.text.toString().trim().toIntOrNull()
            val sm = startM.text.toString().trim().toIntOrNull()
            val eh = endH.text.toString().trim().toIntOrNull()
            val em = endM.text.toString().trim().toIntOrNull()
            if (sh == null || sm == null || eh == null || em == null ||
                sh !in 0..23 || sm !in 0..59 || eh !in 0..23 || em !in 0..59
            ) {
                toast("Проверь время: часы 00–23, минуты 00–59")
                return
            }
            onSaved(formatTimeHM(sh, sm), formatTimeHM(eh, em))
            dialog.dismiss()
        }

        fun wireBox(et: EditText, prev: EditText?, next: EditText?, isLast: Boolean = false) {
            et.imeOptions = if (isLast) EditorInfo.IME_ACTION_DONE else EditorInfo.IME_ACTION_NEXT
            et.setOnFocusChangeListener { _, hasFocus ->
                et.background = roundRect(colBg, 13f, if (hasFocus) colAmber else colBorder)
                if (hasFocus) et.post { et.selectAll() }
            }
            et.addTextChangedListener(object : TextWatcher {
                private var insertedDigits = ""
                override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
                override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                    insertedDigits = if (s != null && count > 0 && start + count <= s.length) {
                        s.subSequence(start, start + count).toString().filter { it.isDigit() }
                    } else ""
                }
                override fun afterTextChanged(s: Editable?) {
                    if (programmaticChange || s == null) return
                    val digits = s.toString().filter { it.isDigit() }
                    if (digits.length > 2) {
                        val fresh = (if (insertedDigits.isNotEmpty()) insertedDigits else digits.last().toString()).take(2)
                        programmaticChange = true
                        s.replace(0, s.length, fresh)
                        et.setSelection(fresh.length)
                        programmaticChange = false
                        if (fresh.length == 2 && next != null) {
                            next.requestFocus()
                            next.post { next.selectAll() }
                        }
                    } else if (digits != s.toString()) {
                        programmaticChange = true
                        s.replace(0, s.length, digits)
                        et.setSelection(digits.length)
                        programmaticChange = false
                    } else if (digits.length == 2 && next != null) {
                        next.requestFocus()
                        next.post { next.selectAll() }
                    }
                }
            })
            et.setOnKeyListener { _, keyCode, event ->
                if (keyCode == KeyEvent.KEYCODE_DEL && event.action == KeyEvent.ACTION_DOWN && et.text.isEmpty() && prev != null) {
                    prev.requestFocus()
                    prev.post { prev.setSelection(prev.text.length) }
                    true
                } else false
            }
            if (isLast) {
                et.setOnEditorActionListener { _, actionId, _ ->
                    if (actionId == EditorInfo.IME_ACTION_DONE) {
                        trySave()
                        true
                    } else false
                }
            }
        }

        wireBox(startH, prev = null, next = startM)
        wireBox(startM, prev = startH, next = endH)
        wireBox(endH, prev = startM, next = endM)
        wireBox(endM, prev = endH, next = null, isLast = true)

        dialog.window?.setSoftInputMode(WindowManager.LayoutParams.SOFT_INPUT_STATE_ALWAYS_VISIBLE)
        dialog.show()
        dialog.getButton(AlertDialog.BUTTON_POSITIVE)?.setOnClickListener { trySave() }

        val target = if (focusEnd) endH else startH
        target.post {
            target.requestFocus()
            target.selectAll()
        }
    }

    // =========================================================================
    // SINGLE-DAY BELLS OVERRIDE DIALOG (ONLY THIS WEEK)
    // =========================================================================
    private fun openDayBellsDialog(day: Int) {
        val scroll = ScrollView(this)
        val container = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(16), dp(12), dp(16), dp(8))
        }
        scroll.addView(container)

        fun renderRows() {
            container.removeAllViews()
            val effective = ScheduleCalculator.getEffectiveBellsForDay(state, day, ignoreShortened = false)
            val overrides = state.weeklyBellOverrides[day]

            container.addView(TextView(this).apply {
                text = "Эти звонки действуют только на ${ScheduleMeta.DAY_ACC[day]?.lowercase(Locale.getDefault()) ?: "этот день"} на этой неделе и сами сбросятся в понедельник."
                setTextColor(colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
                layoutParams = lpMatchWrap(bottom = dp(10))
            })

            for (slot in state.minLesson..state.maxLesson) {
                val bell = effective[slot] ?: BellSlot("13:10", "13:50")
                val isCustom = overrides?.containsKey(slot) == true
                val row = LinearLayout(this).apply {
                    orientation = LinearLayout.HORIZONTAL
                    gravity = Gravity.CENTER_VERTICAL
                    background = if (isCustom) roundRect(colSkyBg, 13f, colSky) else roundRect(colBg, 13f, colBorder)
                    setPadding(dp(10), dp(8), dp(10), dp(8))
                    layoutParams = lpMatchWrap(bottom = dp(7))
                }
                row.addView(TextView(this).apply {
                    text = "$slot ур." + if (isCustom) " •" else ""
                    setTextColor(if (isCustom) colSky else colText)
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
                    typeface = Typeface.DEFAULT_BOLD
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
                })
                row.addView(timePill(bell.start, accentColor = if (isCustom) colSky else colAmber) {
                    openTimeRangeDialog("$slot урок • ${ScheduleMeta.DAY_SHORT[day]} (эта нед.)", bell.start, bell.end, focusEnd = false) { s, e ->
                        state.weeklyBellOverrides.getOrPut(day) { mutableMapOf() }[slot] = BellSlot(s, e)
                        saveChanges("$slot ур. (${ScheduleMeta.DAY_SHORT[day]}): $s – $e")
                        renderRows()
                    }
                })
                row.addView(TextView(this).apply {
                    text = " – "
                    setTextColor(colMuted)
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
                })
                row.addView(timePill(bell.end, accentColor = if (isCustom) colSky else colAmber) {
                    openTimeRangeDialog("$slot урок • ${ScheduleMeta.DAY_SHORT[day]} (эта нед.)", bell.start, bell.end, focusEnd = true) { s, e ->
                        state.weeklyBellOverrides.getOrPut(day) { mutableMapOf() }[slot] = BellSlot(s, e)
                        saveChanges("$slot ур. (${ScheduleMeta.DAY_SHORT[day]}): $s – $e")
                        renderRows()
                    }
                })
                container.addView(row)
            }

            if (!overrides.isNullOrEmpty()) {
                container.addView(actionButton("Сбросить время этого дня", colRose, colRoseBg, topMargin = dp(6)) {
                    state.weeklyBellOverrides.remove(day)
                    saveChanges("Своё время дня сброшено")
                    renderRows()
                })
            }
        }

        renderRows()

        AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle("Звонки — ${ScheduleMeta.DAY_FULL[day]}")
            .setView(scroll)
            .setPositiveButton("Готово", null)
            .show()
    }

    // =========================================================================
    // TAB 2: OPTIONS (Reliability, Notifications, Look, Share Code, Subjects, Logs)
    // =========================================================================
    private fun renderOptionsTab() {
        // 1. Reliability & Force Widget Refresh
        val relCard = cardBox()
        val exactOk = WidgetAlarmScheduler.canScheduleExact(this)
        val batteryOk = WidgetAlarmScheduler.isIgnoringBatteryOptimizations(this)

        relCard.addView(TextView(this).apply {
            text = "⚡ Чтобы виджет не зависал"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
            typeface = Typeface.DEFAULT_BOLD
        })
        relCard.addView(TextView(this).apply {
            text = "На Xiaomi / Redmi и Realme система усыпляет виджеты. Дай два разрешения — и звонки будут переключаться ровно в срок:"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(top = dp(4), bottom = dp(10))
        })

        relCard.addView(statusActionRow(
            title = "Точные звонки (AlarmManager)",
            isOk = exactOk,
            btnLabel = if (exactOk) "Готово ✓" else "Включить"
        ) {
            openExactAlarmSettings()
        })

        relCard.addView(statusActionRow(
            title = "Без ограничений батареи",
            isOk = batteryOk,
            btnLabel = if (batteryOk) "Готово ✓" else "Настроить",
            topMargin = dp(8)
        ) {
            openBatterySettings()
        })

        relCard.addView(actionButton("🔄 Пересобрать виджет на рабочем столе", colSky, colSkyBg, topMargin = dp(8)) {
            ScheduleWidgetProvider.updateAllWidgets(this, forceListRebind = true)
            toast("Виджет и список «ДАЛЬШЕ» принудительно обновлены")
        })
        tabContentContainer.addView(relCard)

        // 2. Notifications before lesson (v1.5)
        val notifCard = cardBox(topMargin = dp(10))
        val notifPermOk = LessonNotificationHelper.hasPermission(this)
        notifCard.addView(TextView(this).apply {
            text = "🔔 Уведомление до урока"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
            typeface = Typeface.DEFAULT_BOLD
        })
        notifCard.addView(TextView(this).apply {
            text = "Присылает пуш на экран блокировки на перемене: какой следующий урок и кабинет. Учитывает отмены и сокращёнки."
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(top = dp(4), bottom = dp(10))
        })

        notifCard.addView(toggleOptionRow(
            title = "Напоминать на перемене",
            subtitle = if (state.notifyBeforeEnabled) {
                if (notifPermOk) "За ${state.notifyBeforeMinutes} мин до звонка" else "Нужно разрешение на уведомления"
            } else {
                "Выключено"
            },
            enabled = state.notifyBeforeEnabled
        ) {
            toggleLessonNotifications()
        })

        if (state.notifyBeforeEnabled) {
            val minsLabel = TextView(this).apply {
                text = "За сколько минут предупреждать:"
                setTextColor(colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
                layoutParams = lpMatchWrap(top = dp(9), bottom = dp(6))
            }
            notifCard.addView(minsLabel)

            val minsRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
            val choices = listOf(2, 3, 5, 10)
            choices.forEachIndexed { idx, mins ->
                val sel = state.notifyBeforeMinutes == mins
                minsRow.addView(TextView(this).apply {
                    text = "$mins мин"
                    gravity = Gravity.CENTER
                    setTextColor(if (sel) colDarkText else colText)
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
                    typeface = Typeface.DEFAULT_BOLD
                    background = if (sel) roundRect(colAmber, 11f) else roundRect(colBg, 11f, colBorder)
                    setPadding(dp(6), dp(8), dp(6), dp(8))
                    layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                        if (idx > 0) marginStart = dp(6)
                    }
                    setOnClickListener {
                        if (state.notifyBeforeMinutes != mins) {
                            state.notifyBeforeMinutes = mins
                            saveChanges("Уведомление за $mins мин до урока")
                        }
                    }
                })
            }
            notifCard.addView(minsRow)

            if (!notifPermOk) {
                notifCard.addView(actionButton("⚠️ Разрешить уведомления в настройках", colAmber, colAmberBg, topMargin = dp(8)) {
                    openNotificationSettings()
                })
            }

            notifCard.addView(actionButton("📨 Проверить уведомление сейчас", colGreen, colGreenBg, topMargin = dp(8)) {
                if (LessonNotificationHelper.sendTestNotification(this)) {
                    toast("Тестовый пуш отправлен!")
                } else {
                    openNotificationSettings()
                    toast("Сначала разреши уведомления для приложения")
                }
            })
        }
        tabContentContainer.addView(notifCard)

        // 3. Widget Theme & Visual Toggles (v1.5)
        val themeCard = cardBox(topMargin = dp(10))
        themeCard.addView(TextView(this).apply {
            text = "✨ Стиль и вид виджета"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(4))
        })
        themeCard.addView(TextView(this).apply {
            text = "Подбери оформление под свои обои на рабочем столе:"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(10))
        })

        val themeRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        val themes = listOf(
            Triple(WidgetTheme.GRADIENT, "🌈\nГрадиент", "Стиль: Градиент"),
            Triple(WidgetTheme.GLASS, "🧊\nСтекло", "Стиль: Полупрозрачное стекло"),
            Triple(WidgetTheme.DARK, "🖤\nТёмный", "Стиль: Тёмный минимализм")
        )
        themes.forEachIndexed { idx, (key, label, msg) ->
            val isSel = state.widgetTheme == key
            themeRow.addView(TextView(this).apply {
                text = label
                gravity = Gravity.CENTER
                setTextColor(if (isSel) colAmber else colText)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
                typeface = Typeface.DEFAULT_BOLD
                background = if (isSel) roundRect(colAmberBg, 14f, colAmber) else roundRect(colBg, 14f, colBorder)
                setPadding(dp(8), dp(10), dp(8), dp(10))
                layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                    if (idx > 0) marginStart = dp(7)
                }
                setOnClickListener {
                    if (state.widgetTheme != key) {
                        state.widgetTheme = key
                        saveChanges(msg)
                    }
                }
            })
        }
        themeCard.addView(themeRow)

        themeCard.addView(toggleOptionRow(
            title = "Полоска прогресса урока",
            subtitle = "Показывает, сколько урока уже прошло",
            enabled = state.showProgressBar,
            topMargin = dp(10)
        ) {
            state.showProgressBar = !state.showProgressBar
            saveChanges(if (state.showProgressBar) "Полоска прогресса включена" else "Полоска прогресса скрыта")
        })

        themeCard.addView(toggleOptionRow(
            title = "Скрывать «каб. ?»",
            subtitle = "Если кабинет пустой — показывать просто «1 ур.»",
            enabled = state.hideUnknownRoom,
            topMargin = dp(8)
        ) {
            state.hideUnknownRoom = !state.hideUnknownRoom
            saveChanges(if (state.hideUnknownRoom) "«каб. ?» скрыт" else "«каб. ?» снова отображается")
        })
        tabContentContainer.addView(themeCard)

        // 4. Transfer Schedule via Share Code (v1.5)
        val transferCard = cardBox(topMargin = dp(10))
        transferCard.addView(TextView(this).apply {
            text = "📦 Перенос расписания (код)"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(4))
        })
        transferCard.addView(TextView(this).apply {
            text = "Скопируй код со всеми уроками, звонками, кабинетами и цветами, чтобы перенести на новый телефон или скинуть однокласснику."
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(10))
        })

        val transferRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        transferRow.addView(TextView(this).apply {
            text = "📋 Скопировать код"
            gravity = Gravity.CENTER
            setTextColor(colDarkText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colAmber, 13f)
            setPadding(dp(10), dp(12), dp(10), dp(12))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginEnd = dp(6)
            }
            setOnClickListener {
                try {
                    val code = ScheduleShareCodec.encode(state)
                    copyToClipboard("Код расписания", code)
                    AppLogger.info(this@MainActivity, "Transfer", "Экспортирован код (${code.length} симв.)")
                    toast("Код скопирован! Сохрани его в Избранном ТГ")
                } catch (e: Exception) {
                    AppLogger.error(this@MainActivity, "Transfer", "Ошибка экспорта кода", e)
                    toast("Не удалось создать код")
                }
            }
        })
        transferRow.addView(TextView(this).apply {
            text = "📥 Вставить код"
            gravity = Gravity.CENTER
            setTextColor(colSky)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colSkyBg, 13f, colSky)
            setPadding(dp(10), dp(12), dp(10), dp(12))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
            setOnClickListener { openImportCodeDialog() }
        })
        transferCard.addView(transferRow)
        tabContentContainer.addView(transferCard)

        // 5. Global Subjects Customization
        val subjectsCard = cardBox(topMargin = dp(10))
        subjectsCard.addView(TextView(this).apply {
            text = "🎨 Предметы (цвета, эмодзи, кабинеты)"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(4))
        })
        subjectsCard.addView(TextView(this).apply {
            text = "Нажми на предмет, чтобы поменять его градиент, эмодзи, кабинет или название сразу во всех днях недели."
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(10))
        })

        val allSubjects = collectAllSubjects()
        if (allSubjects.isEmpty()) {
            subjectsCard.addView(TextView(this).apply {
                text = "В расписании пока нет предметов."
                gravity = Gravity.CENTER
                setTextColor(colMuted)
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
                background = roundRect(colBg, 13f, colBorder)
                setPadding(dp(12), dp(14), dp(12), dp(14))
            })
        } else {
            allSubjects.forEachIndexed { idx, summary ->
                subjectsCard.addView(buildGlobalSubjectRow(summary, topMargin = if (idx == 0) 0 else dp(7)))
            }
        }
        tabContentContainer.addView(subjectsCard)

        // 6. Schedule Management
        val manageCard = cardBox(topMargin = dp(10))
        manageCard.addView(TextView(this).apply {
            text = "Управление расписанием"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(4))
        })
        manageCard.addView(TextView(this).apply {
            text = "Не бойся нажать лишнее — любое действие можно вернуть кнопкой «↩ Отменить» сверху."
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(10))
        })

        manageCard.addView(actionButton("🗑 Очистить всё и сделать с нуля", colRose, colRoseBg) {
            for (d in 1..5) state.baseSchedule[d] = mutableListOf()
            state.weeklyOverrides.clear()
            state.weeklyShortenedModes.clear()
            state.weeklyBellOverrides.clear()
            state.weeklyNoLessonDays.clear()
            saveChanges("Расписание очищено! Если случайно — жми «↩ Отменить»")
        })

        manageCard.addView(actionButton("🧹 Сбросить правки этой недели", colAmber, colAmberBg, topMargin = dp(8)) {
            state.weeklyOverrides.clear()
            state.weeklyShortenedModes.clear()
            state.weeklyBellOverrides.clear()
            state.weeklyNoLessonDays.clear()
            saveChanges("Временные правки, звонки, сокращёнки и выходные недели сброшены")
        })

        manageCard.addView(actionButton("🔄 Загрузить готовый пример расписания", colSky, colSkyBg, topMargin = dp(8)) {
            val keepTheme = state.widgetTheme
            val keepHide = state.hideUnknownRoom
            val keepProgress = state.showProgressBar
            val keepNotif = state.notifyBeforeEnabled
            val keepNotifMin = state.notifyBeforeMinutes
            state = ScheduleRepository.createDefaultState().apply {
                widgetTheme = keepTheme
                hideUnknownRoom = keepHide
                showProgressBar = keepProgress
                notifyBeforeEnabled = keepNotif
                notifyBeforeMinutes = keepNotifMin
            }
            saveChanges("Готовый пример загружен")
        })
        tabContentContainer.addView(manageCard)

        // 7. Diagnostics & Logs (v1.5)
        val logsCard = cardBox(topMargin = dp(10))
        val allLogsCount = AppLogger.getEntries(this, onlyErrors = false).size
        val errLogsCount = AppLogger.getEntries(this, onlyErrors = true).size

        logsCard.addView(TextView(this).apply {
            text = "🐞 Диагностика и логи"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14.5f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(4))
        })
        logsCard.addView(TextView(this).apply {
            text = "Записано событий: $allLogsCount • ошибок: $errLogsCount. Если что-то пойдёт не так — открой и скопируй лог в 1 клик."
            setTextColor(if (errLogsCount > 0) colAmber else colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(10))
        })
        logsCard.addView(actionButton("📜 Открыть список логов", colText, colCardSoft) {
            openLogsDialog()
        })
        tabContentContainer.addView(logsCard)

        // 8. Guide & Version
        val guideCard = cardBox(topMargin = dp(10))
        guideCard.addView(TextView(this).apply {
            text = "📱 Как поставить виджет на экран"
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            typeface = Typeface.DEFAULT_BOLD
            layoutParams = lpMatchWrap(bottom = dp(4))
        })
        guideCard.addView(TextView(this).apply {
            text = "1. Зажми палец на пустом месте рабочего стола.\n2. Выбери «Виджеты» → «Расписание уроков».\n3. Перетащи карточку 4×2 на экран и при желании растяни.\n4. Тап по заголовку «ДАЛЬШЕ» на виджете тихо обновляет список, а тап по остальной карточке открывает настройки."
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
            setLineSpacing(dp(3).toFloat(), 1f)
        })
        guideCard.addView(TextView(this).apply {
            text = "Версия 1.5"
            gravity = Gravity.END
            setTextColor(Color.parseColor("#475569"))
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 10.5f)
            layoutParams = lpMatchWrap(top = dp(8))
        })
        tabContentContainer.addView(guideCard)
    }

    private fun toggleLessonNotifications() {
        if (state.notifyBeforeEnabled) {
            state.notifyBeforeEnabled = false
            LessonNotificationHelper.cancel(this)
            saveChanges("Уведомления до урока выключены")
            return
        }

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU &&
            ContextCompat.checkSelfPermission(this, Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED
        ) {
            pendingNotifyEnable = true
            ActivityCompat.requestPermissions(
                this,
                arrayOf(Manifest.permission.POST_NOTIFICATIONS),
                REQ_POST_NOTIFICATIONS
            )
            return
        }

        state.notifyBeforeEnabled = true
        saveChanges("Уведомления за ${state.notifyBeforeMinutes} мин до урока включены")
        if (!LessonNotificationHelper.hasPermission(this)) {
            toast("Включи уведомления в системных настройках")
            openNotificationSettings()
        }
    }

    private fun openImportCodeDialog() {
        val box = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(18), dp(14), dp(18), dp(8))
        }

        box.addView(TextView(this).apply {
            text = "Вставь код, начинающийся с ${ScheduleShareCodec.PREFIX} (старое расписание можно вернуть кнопкой «↩ Отменить»):"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            layoutParams = lpMatchWrap(bottom = dp(10))
        })

        val codeInput = EditText(this).apply {
            hint = "UROKI1:..."
            setTextColor(colText)
            setHintTextColor(Color.parseColor("#475569"))
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
            typeface = Typeface.MONOSPACE
            minLines = 3
            maxLines = 6
            gravity = Gravity.TOP or Gravity.START
            background = roundRect(colBg, 12f, colBorder)
            setPadding(dp(12), dp(10), dp(12), dp(10))
            layoutParams = lpMatchWrap(bottom = dp(8))
        }
        box.addView(codeInput)

        box.addView(actionButton("📋 Вставить из буфера обмена", colSky, colSkyBg) {
            val clip = readClipboardText()
            if (clip.isNullOrBlank()) {
                toast("Буфер обмена пуст")
            } else {
                codeInput.setText(clip.trim())
                codeInput.setSelection(codeInput.text.length)
            }
        })

        val dlg = AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle("Импорт расписания")
            .setView(box)
            .setPositiveButton("Загрузить", null)
            .setNegativeButton("Отмена", null)
            .create()

        dlg.show()
        dlg.getButton(AlertDialog.BUTTON_POSITIVE)?.setOnClickListener {
            val raw = codeInput.text.toString().trim()
            if (raw.isEmpty()) {
                toast("Сначала вставь код")
                return@setOnClickListener
            }
            try {
                val imported = ScheduleShareCodec.decode(raw)
                state = imported
                saveChanges("Расписание успешно загружено из кода!")
                AppLogger.info(this, "Transfer", "Импортировано расписание из кода (${raw.length} симв.)")
                dlg.dismiss()
            } catch (e: Exception) {
                AppLogger.error(this, "Transfer", "Ошибка импорта кода", e)
                toast("Неверный код: ${e.message ?: "проверь, что скопирован целиком"}")
            }
        }
    }

    private fun openLogsDialog() {
        var onlyErrors = false
        val df = SimpleDateFormat("dd.MM HH:mm:ss", Locale.US)

        val root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(16), dp(10), dp(16), dp(8))
        }

        val filterRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = lpMatchWrap(bottom = dp(8))
        }
        val btnAll = TextView(this).apply {
            text = "Все события"
            gravity = Gravity.CENTER
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
            typeface = Typeface.DEFAULT_BOLD
            setPadding(dp(8), dp(8), dp(8), dp(8))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginEnd = dp(5)
            }
        }
        val btnErr = TextView(this).apply {
            text = "Только ошибки"
            gravity = Gravity.CENTER
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
            typeface = Typeface.DEFAULT_BOLD
            setPadding(dp(8), dp(8), dp(8), dp(8))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        filterRow.addView(btnAll)
        filterRow.addView(btnErr)
        root.addView(filterRow)

        val scroll = ScrollView(this).apply {
            background = roundRect(colBg, 13f, colBorder)
            setPadding(dp(10), dp(10), dp(10), dp(10))
            layoutParams = LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, dp(310))
        }
        val logList = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = lpMatchWrap()
        }
        scroll.addView(logList)
        root.addView(scroll)

        val btnsRow = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            layoutParams = lpMatchWrap(top = dp(10))
        }
        val copyBtn = TextView(this).apply {
            text = "📋 Скопировать"
            gravity = Gravity.CENTER
            setTextColor(colDarkText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colAmber, 12f)
            setPadding(dp(10), dp(10), dp(10), dp(10))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1.3f).apply {
                marginEnd = dp(6)
            }
        }
        val clearBtn = TextView(this).apply {
            text = "🗑 Очистить"
            gravity = Gravity.CENTER
            setTextColor(colRose)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colRoseBg, 12f)
            setPadding(dp(10), dp(10), dp(10), dp(10))
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        }
        btnsRow.addView(copyBtn)
        btnsRow.addView(clearBtn)
        root.addView(btnsRow)

        fun renderEntries() {
            if (!onlyErrors) {
                btnAll.background = roundRect(colAmberBg, 10f, colAmber)
                btnAll.setTextColor(colAmber)
                btnErr.background = roundRect(colBg, 10f, colBorder)
                btnErr.setTextColor(colMuted)
            } else {
                btnErr.background = roundRect(colRoseBg, 10f, colRose)
                btnErr.setTextColor(colRose)
                btnAll.background = roundRect(colBg, 10f, colBorder)
                btnAll.setTextColor(colMuted)
            }

            logList.removeAllViews()
            val entries = AppLogger.getEntries(this, onlyErrors = onlyErrors)
            if (entries.isEmpty()) {
                logList.addView(TextView(this).apply {
                    text = if (onlyErrors) "Ошибок нет — всё работает чисто ✅" else "Журнал пока пуст"
                    gravity = Gravity.CENTER
                    setTextColor(colMuted)
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 12f)
                    setPadding(dp(8), dp(24), dp(8), dp(24))
                })
                return
            }

            entries.forEach { e ->
                val isErr = e.level == AppLogger.LEVEL_ERROR
                val t = df.format(Date(e.timestamp))
                logList.addView(TextView(this).apply {
                    text = "[$t] [${e.tag}] ${e.message}"
                    setTextColor(if (isErr) colRose else Color.parseColor("#CBD5E1"))
                    setTextSize(TypedValue.COMPLEX_UNIT_SP, 10.5f)
                    typeface = Typeface.MONOSPACE
                    setTextIsSelectable(true)
                    setPadding(0, dp(3), 0, dp(5))
                })
            }
        }

        btnAll.setOnClickListener {
            onlyErrors = false
            renderEntries()
        }
        btnErr.setOnClickListener {
            onlyErrors = true
            renderEntries()
        }
        copyBtn.setOnClickListener {
            val formatted = AppLogger.formatForCopy(this, onlyErrors = onlyErrors)
            copyToClipboard("Логи Расписания уроков", formatted)
            toast("Логи скопированы в буфер обмена")
        }
        clearBtn.setOnClickListener {
            AppLogger.clear(this)
            renderEntries()
            refreshAllUI()
            toast("Журнал очищен")
        }

        renderEntries()

        AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle("Журнал логов (v1.5)")
            .setView(root)
            .setPositiveButton("Закрыть", null)
            .show()
    }

    private fun toggleOptionRow(
        title: String,
        subtitle: String,
        enabled: Boolean,
        topMargin: Int = 0,
        onToggle: () -> Unit
    ): LinearLayout {
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = roundRect(colBg, 13f, if (enabled) colAmber else colBorder)
            setPadding(dp(12), dp(10), dp(10), dp(10))
            layoutParams = lpMatchWrap(top = topMargin)
            setOnClickListener { onToggle() }
        }
        val textCol = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginEnd = dp(8)
            }
        }
        textCol.addView(TextView(this).apply {
            text = title
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
            typeface = Typeface.DEFAULT_BOLD
        })
        textCol.addView(TextView(this).apply {
            text = subtitle
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
        })
        row.addView(textCol)
        row.addView(TextView(this).apply {
            text = if (enabled) "Вкл ✓" else "Выкл"
            setTextColor(if (enabled) colDarkText else colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = if (enabled) roundRect(colAmber, 10f) else roundRect(colCardSoft, 10f)
            setPadding(dp(11), dp(6), dp(11), dp(6))
        })
        return row
    }

    private fun collectAllSubjects(): List<SubjectSummary> {
        val displayNames = linkedMapOf<String, String>()
        val baseCounts = mutableMapOf<String, Int>()
        val roomsMap = mutableMapOf<String, MutableSet<String>>()

        for (d in 1..5) {
            state.baseSchedule[d]?.forEach { l ->
                val name = l.subject.trim()
                if (name.isEmpty()) return@forEach
                val key = name.lowercase(Locale.getDefault())
                displayNames.putIfAbsent(key, name)
                baseCounts[key] = (baseCounts[key] ?: 0) + 1
                roomsMap.getOrPut(key) { linkedSetOf() }.add(l.room.trim())
            }
            state.weeklyOverrides[d]?.forEach { l ->
                val name = l.subject.trim()
                if (name.isEmpty()) return@forEach
                val key = name.lowercase(Locale.getDefault())
                displayNames.putIfAbsent(key, name)
                roomsMap.getOrPut(key) { linkedSetOf() }.add(l.room.trim())
            }
        }

        return displayNames.entries
            .map { (key, name) ->
                SubjectSummary(
                    displayName = name,
                    normalizedKey = key,
                    baseCount = baseCounts[key] ?: 0,
                    uniqueRooms = roomsMap[key] ?: emptySet()
                )
            }
            .sortedBy { it.displayName.lowercase(Locale.getDefault()) }
    }

    private fun buildGlobalSubjectRow(summary: SubjectSummary, topMargin: Int): LinearLayout {
        val style = ScheduleMeta.resolveStyle(summary.displayName, state.customStyles)
        val grad = ScheduleMeta.getGradient(style.gradIndex)

        val roomLabel = when {
            summary.uniqueRooms.isEmpty() -> "каб. ?"
            summary.uniqueRooms.size == 1 -> ScheduleMeta.formatRoom(summary.uniqueRooms.first(), false)
            else -> {
                val nonEmpty = summary.uniqueRooms.filter { it.isNotEmpty() }
                if (nonEmpty.isEmpty()) "каб. ?" else "каб. разные (${nonEmpty.take(2).joinToString(", ")})"
            }
        }
        val countLabel = if (summary.baseCount > 0) "${summary.baseCount} ур./нед" else "на этой нед."

        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = roundRect(colBg, 14f, colBorder)
            setPadding(dp(10), dp(9), dp(10), dp(9))
            layoutParams = lpMatchWrap(top = topMargin)
            setOnClickListener { openGlobalSubjectDialog(summary) }
        }

        row.addView(TextView(this).apply {
            text = style.emoji
            gravity = Gravity.CENTER
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 16f)
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(grad.startColor, grad.endColor)
            ).apply {
                cornerRadius = dp(11).toFloat()
                setStroke(dp(1), Color.parseColor("#40FFFFFF"))
            }
            layoutParams = LinearLayout.LayoutParams(dp(36), dp(36))
        })

        val info = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f).apply {
                marginStart = dp(10)
                marginEnd = dp(8)
            }
        }
        info.addView(TextView(this).apply {
            text = summary.displayName
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13.5f)
            typeface = Typeface.DEFAULT_BOLD
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
        })
        info.addView(TextView(this).apply {
            text = "$roomLabel • $countLabel"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11f)
            maxLines = 1
            ellipsize = TextUtils.TruncateAt.END
        })
        row.addView(info)

        row.addView(TextView(this).apply {
            text = "✎"
            gravity = Gravity.CENTER
            setTextColor(colAmber)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(colCardSoft, 10f)
            layoutParams = LinearLayout.LayoutParams(dp(32), dp(32))
        })

        return row
    }

    private fun openGlobalSubjectDialog(summary: SubjectSummary) {
        val currentStyle = ScheduleMeta.resolveStyle(summary.displayName, state.customStyles)
        var pickedEmoji = currentStyle.emoji
        var pickedGrad = currentStyle.gradIndex
        val isMixedRooms = summary.uniqueRooms.size > 1
        val initialRoom = if (!isMixedRooms) summary.uniqueRooms.firstOrNull() ?: "" else ""

        val scroll = ScrollView(this)
        val box = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(18), dp(14), dp(18), dp(8))
        }

        box.addView(sectionLabel("Название предмета (по всей неделе)"))
        val nameInput = EditText(this).apply {
            setText(summary.displayName)
            hint = "Название предмета..."
            setTextColor(colText)
            setHintTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            background = roundRect(colBg, 12f, colBorder)
            setPadding(dp(12), dp(10), dp(12), dp(10))
            layoutParams = lpMatchWrap(top = dp(4), bottom = dp(12))
        }
        box.addView(nameInput)

        box.addView(sectionLabel("Кабинет для всех уроков (пусто = без каб.)"))
        val roomInput = EditText(this).apply {
            setText(initialRoom)
            hint = if (isMixedRooms) "Сейчас разные — введи общий" else "?"
            setTextColor(colText)
            setHintTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 14f)
            background = roundRect(colBg, 12f, colBorder)
            setPadding(dp(12), dp(10), dp(12), dp(10))
            layoutParams = lpMatchWrap(top = dp(4))
        }
        box.addView(roomInput)

        val applyRoomCheck = CheckBox(this).apply {
            text = "Обновить кабинет во всех днях недели"
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            isChecked = !isMixedRooms
            buttonTintList = android.content.res.ColorStateList.valueOf(colAmber)
            layoutParams = lpMatchWrap(top = dp(4), bottom = dp(10))
        }
        roomInput.addTextChangedListener(object : TextWatcher {
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {
                applyRoomCheck.isChecked = true
            }
            override fun afterTextChanged(s: Editable?) {}
        })
        box.addView(applyRoomCheck)

        box.addView(sectionLabel("Эмодзи предмета"))
        val emojiScroll = HorizontalScrollView(this).apply {
            isHorizontalScrollBarEnabled = false
            layoutParams = lpMatchWrap(top = dp(5), bottom = dp(10))
        }
        val emojiRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        val emojiViews = mutableListOf<Pair<String, TextView>>()
        fun refreshEmojiSelection() {
            emojiViews.forEach { (em, tv) ->
                tv.background = if (em == pickedEmoji) {
                    roundRect(colAmberBg, 10f, colAmber)
                } else {
                    roundRect(colBg, 10f, colBorder)
                }
            }
        }
        ScheduleMeta.POPULAR_EMOJIS.forEach { em ->
            val tv = TextView(this).apply {
                text = em
                gravity = Gravity.CENTER
                setTextSize(TypedValue.COMPLEX_UNIT_SP, 17f)
                layoutParams = LinearLayout.LayoutParams(dp(38), dp(38)).apply { marginEnd = dp(6) }
                setOnClickListener {
                    pickedEmoji = em
                    refreshEmojiSelection()
                }
            }
            emojiViews.add(em to tv)
            emojiRow.addView(tv)
        }
        refreshEmojiSelection()
        emojiScroll.addView(emojiRow)
        box.addView(emojiScroll)

        box.addView(sectionLabel("Цвет градиента виджета"))
        val gradScroll = HorizontalScrollView(this).apply {
            isHorizontalScrollBarEnabled = false
            layoutParams = lpMatchWrap(top = dp(5), bottom = dp(4))
        }
        val gradRow = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        val gradViews = mutableListOf<Pair<Int, View>>()
        fun refreshGradSelection() {
            gradViews.forEach { (idx, v) ->
                val p = ScheduleMeta.GRADIENTS[idx]
                v.background = GradientDrawable(
                    GradientDrawable.Orientation.TL_BR,
                    intArrayOf(p.startColor, p.endColor)
                ).apply {
                    shape = GradientDrawable.OVAL
                    if (idx == pickedGrad) setStroke(dp(3), Color.WHITE)
                    else setStroke(dp(1), Color.parseColor("#44FFFFFF"))
                }
            }
        }
        ScheduleMeta.GRADIENTS.indices.forEach { idx ->
            val v = View(this).apply {
                layoutParams = LinearLayout.LayoutParams(dp(34), dp(34)).apply { marginEnd = dp(8) }
                setOnClickListener {
                    pickedGrad = idx
                    refreshGradSelection()
                }
            }
            gradViews.add(idx to v)
            gradRow.addView(v)
        }
        refreshGradSelection()
        gradScroll.addView(gradRow)
        box.addView(gradScroll)

        scroll.addView(box)

        AlertDialog.Builder(this, R.style.DarkDialogTheme)
            .setTitle("Настройка для всей недели")
            .setView(scroll)
            .setPositiveButton("Сохранить всем") { _, _ ->
                val newName = nameInput.text.toString().trim()
                if (newName.isEmpty()) {
                    toast("Название предмета не может быть пустым")
                    return@setPositiveButton
                }
                val newKey = newName.lowercase(Locale.getDefault())
                val oldKey = summary.normalizedKey
                val newRoom = roomInput.text.toString().trim()
                val shouldUpdateRoom = applyRoomCheck.isChecked

                if (newKey != oldKey) {
                    state.customStyles.remove(oldKey)
                }
                state.customStyles[newKey] = SubjectStyle(pickedEmoji, pickedGrad)

                for (d in 1..5) {
                    state.baseSchedule[d]?.forEach { l ->
                        if (l.subject.trim().lowercase(Locale.getDefault()) == oldKey) {
                            l.subject = newName
                            if (shouldUpdateRoom) l.room = newRoom
                        }
                    }
                    state.weeklyOverrides[d]?.forEach { l ->
                        if (l.subject.trim().lowercase(Locale.getDefault()) == oldKey) {
                            l.subject = newName
                            if (shouldUpdateRoom) l.room = newRoom
                        }
                    }
                }

                saveChanges("Обновлено по всей неделе: $newName")
            }
            .setNegativeButton("Отмена", null)
            .show()
    }

    private fun statusActionRow(
        title: String,
        isOk: Boolean,
        btnLabel: String,
        topMargin: Int = 0,
        onClick: () -> Unit
    ): LinearLayout {
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            background = roundRect(colBg, 13f, colBorder)
            setPadding(dp(12), dp(10), dp(10), dp(10))
            layoutParams = lpMatchWrap(top = topMargin)
        }
        row.addView(TextView(this).apply {
            text = (if (isOk) "✅ " else "⚠️ ") + title
            setTextColor(colText)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 12.5f)
            layoutParams = LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f)
        })
        row.addView(TextView(this).apply {
            text = btnLabel
            setTextColor(if (isOk) colGreen else colAmber)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(if (isOk) colGreenBg else colAmberBg, 10f)
            setPadding(dp(10), dp(6), dp(10), dp(6))
            setOnClickListener { onClick() }
        })
        return row
    }

    private fun actionButton(
        label: String,
        textColor: Int,
        bgColor: Int,
        topMargin: Int = 0,
        onClick: () -> Unit
    ): TextView {
        return TextView(this).apply {
            text = label
            gravity = Gravity.CENTER
            setTextColor(textColor)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 13f)
            typeface = Typeface.DEFAULT_BOLD
            background = roundRect(bgColor, 13f)
            setPadding(dp(12), dp(12), dp(12), dp(12))
            layoutParams = lpMatchWrap(top = topMargin)
            setOnClickListener { onClick() }
        }
    }

    private fun openExactAlarmSettings() {
        try {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                val intent = Intent(Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM).apply {
                    data = Uri.parse("package:$packageName")
                }
                startActivity(intent)
            } else {
                toast("На твоей версии Android разрешение уже активно")
            }
        } catch (_: Exception) {
            openAppDetailsSettings()
        }
    }

    private fun openBatterySettings() {
        try {
            startActivity(Intent(Settings.ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS))
        } catch (_: Exception) {
            openAppDetailsSettings()
        }
    }

    private fun openNotificationSettings() {
        try {
            val intent = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).apply {
                    putExtra(Settings.EXTRA_APP_PACKAGE, packageName)
                }
            } else {
                Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS).apply {
                    data = Uri.parse("package:$packageName")
                }
            }
            startActivity(intent)
        } catch (_: Exception) {
            openAppDetailsSettings()
        }
    }

    private fun openAppDetailsSettings() {
        try {
            startActivity(Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS).apply {
                data = Uri.parse("package:$packageName")
            })
        } catch (_: Exception) {
            toast("Открой настройки приложения вручную")
        }
    }

    private fun copyToClipboard(label: String, value: String) {
        val cm = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
        cm.setPrimaryClip(ClipData.newPlainText(label, value))
    }

    private fun readClipboardText(): String? {
        val cm = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
        val clip = cm.primaryClip ?: return null
        if (clip.itemCount == 0) return null
        return clip.getItemAt(0).coerceToText(this)?.toString()
    }

    // =========================================================================
    // UI HELPERS
    // =========================================================================
    private fun cardBox(topMargin: Int = 0): LinearLayout {
        return LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            background = roundRect(colCard, 20f, colBorder)
            setPadding(dp(14), dp(14), dp(14), dp(14))
            layoutParams = lpMatchWrap(top = topMargin)
        }
    }

    private fun sectionLabel(text: String): TextView {
        return TextView(this).apply {
            this.text = text
            setTextColor(colMuted)
            setTextSize(TypedValue.COMPLEX_UNIT_SP, 11.5f)
            typeface = Typeface.DEFAULT_BOLD
        }
    }

    private fun roundRect(fillColor: Int, radiusDp: Float, strokeColor: Int? = null): GradientDrawable {
        return GradientDrawable().apply {
            shape = GradientDrawable.RECTANGLE
            setColor(fillColor)
            cornerRadius = dp(radiusDp.toInt()).toFloat()
            if (strokeColor != null) setStroke(dp(1), strokeColor)
        }
    }

    private fun lpMatchWrap(top: Int = 0, bottom: Int = 0): LinearLayout.LayoutParams {
        return LinearLayout.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT,
            ViewGroup.LayoutParams.WRAP_CONTENT
        ).apply {
            topMargin = top
            bottomMargin = bottom
        }
    }

    private fun dp(value: Int): Int =
        TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, value.toFloat(), resources.displayMetrics).toInt()

    private fun toast(msg: String) {
        Toast.makeText(this, msg, Toast.LENGTH_SHORT).show()
    }
}
"""


def main():
    for path, content in FILES.items():
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
    print(f"Successfully generated {len(FILES)} Android project files (v1.5)!")


if __name__ == "__main__":
    main()
