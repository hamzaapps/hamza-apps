# Chashma Bazaar — چشمہ بازار

Local buy & sell app for Chashma, Mianwali (Pakistan). Made by **Hamza Habib Shah** — WhatsApp: 03442805977.

## What it is

- Single-file web app (`chashma-bazaar.html`) wrapped in an Android WebView APK.
- Backend: **Firebase Cloud Firestore** (project `chashma-bazaar`, Spark free plan, `asia-south1`). Photos are compressed in the browser (~150KB) and stored as base64 inside Firestore documents — no paid Storage bucket needed.
- Accounts: mobile number + 4-digit PIN (SHA-256 hashed), admin approval, no paid OTP.
- Features: sell / wanted / free / rent listings in 9 categories, shops directory, karigar (tradesmen) directory, daily rates (Rozana Bhao), announcements, jobs, featured posts, referrals, blood donors, Urdu (Roman + Nastaliq script) / English toggle.
- Admin: tap the title 5 times, enter the admin PIN. **Change the default PIN before any public launch.**

## Build the APK

1. Copy `chashma-bazaar.html` to `assets/index.html` in the Android project (`android-project/` in this folder).
2. Bump `versionCode` / `versionName` in `AndroidManifest.xml` and `CURRENT_VERSION_CODE` in the HTML (keep them in sync).
3. Compile with aapt2 + javac + d8, zipalign, then sign with the owner's keystore.

> 🔑 The signing keystore is **private** and is NOT in this repo. The owner holds it. Every update must be signed with the same keystore or it will not install over the old version.

## Before public launch

- Tighten Firestore security rules (they start open for testing): add field/size validation and, ideally, Firebase Authentication. Test signup → post → admin approve after any rules change.
- Change the default admin PIN.
- Delete the seeded demo listings from the admin panel.

## Guide

See `GUIDE-URDU.md` (Roman Urdu) for running the app day to day: Firebase console, admin panel, download links, update procedure, and free-plan limits.

## Downloads

APK releases: https://github.com/hamzahabibshah/hamza-apps/releases
