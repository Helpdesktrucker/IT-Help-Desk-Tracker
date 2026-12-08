[app]

title = IT Help Desk Ticket Tracker
package.name = helpdesktracker
package.domain = org.student
p4a.branch = master

source.dir = .
source.include_exts = py,json,png,jpg,kv

version = 1.0
requirements = python3==3.12.10,hostpython3==3.12.10,kivy

orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 24
android.ndk = 28c
android.skip_update = False
android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
