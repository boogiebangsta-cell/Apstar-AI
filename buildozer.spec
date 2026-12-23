[app]
title = Apstar AI
package.name = apstarai
package.domain = org.apstar
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,txt
version = 1.0
requirements = python3,kivy==2.3.1,openssl,sqlite3,pyjnius,android,pillow
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/apstar.png
presplash.filename = %(source.dir)s/apstar.png
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.ndk = 25b
android.build_tools_version = 33.0.2
android.accept_sdk_license = True
p4a.branch = v2024.01.21
[buildozer]
log_level = 2
warn_on_root = 1
