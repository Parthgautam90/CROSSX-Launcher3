
[app]

title = CROSSX Launcher
package.name = crossxlauncher
package.domain = com.crossx

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,ttf
version = 1.0

requirements = python3,kivy,pyjnius

orientation = portrait
fullscreen = 0

# Android configuration
android.api = 36
android.minapi = 26
android.ndk = 29
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# Register CROSSX as a Home launcher
android.home_app = True

# Device permissions
android.permissions = CAMERA,QUERY_ALL_PACKAGES,POST_NOTIFICATIONS

# Build settings
p4a.bootstrap = sdl2
p4a.branch = develop

[buildozer]

log_level = 2
warn_on_root = 1
