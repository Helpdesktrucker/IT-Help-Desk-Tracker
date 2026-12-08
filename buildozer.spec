[app]

title = IT Help Desk Ticket Tracker
package.name = helpdesktracker
package.domain = org.student

source.dir = .
source.include_exts = py,json,png,jpg,kv

version = 1.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

[buildozer]

log_level = 2
warn_on_root = 1

[android]

android.api = 35
android.minapi = 24
android.ndk = 28c
android.archs = arm64-v8a, armeabi-v7a
android.skip_update = True
