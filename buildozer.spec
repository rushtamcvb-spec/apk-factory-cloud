[app]
title = MyApp
package.name = myapp
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0

android.accept_sdk_license = True
p4a.branch = develop
android.api = 36
android.ndk = 29

[buildozer]
log_level = 2
warn_on_root = 1
