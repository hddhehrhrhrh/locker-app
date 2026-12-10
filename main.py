[app]
title = System Locker
package.name = mylocker
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0
requirements = python3,kivy,pyjnius

orientation = portrait
fullscreen = 1

android.permissions = VIBRATE

android.api = 30
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
