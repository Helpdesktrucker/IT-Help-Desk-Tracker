[app]

title = IT Help Desk Ticket Tracker
package.name = helpdesktracker
package.domain = org.student

source.dir = .
source.include_exts = py,json,png,jpg,kv

version = 1.0
p4a.branch = develop
p4a.url = https://github.com/kivy/python-for-android.git

requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.api = 36
android.minapi = 24
android.ndk = 29c
android.skip_update = False
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
