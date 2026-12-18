# Chashma Bazaar — Muse ke baghair app sambhalne ki guide

Shah g, ye guide is liye hai ke agar kabhi Muse ka account na rahe, to aap khud apni **Chashma Bazaar** app ko chala saken. App aap ke apne accounts par chalti hai — Muse sirf banane mein madadgar tha, malik aap hain.

---

## 1) App kis par chalti hai?

- **Firebase project:** `chashma-bazaar` (Google ki free service)
- **Malik Gmail:** `hhamzaa644@gmail.com` — **is Gmail ka password kabhi kisi ko na dein.** Yehi sab se ahem chaabi hai.
- **Firebase Console (control room):** https://console.firebase.google.com/
  - Gmail se sign in karein, phir project **Chashma Bazaar** chunein.
  - Seedha link: https://console.firebase.google.com/u/1/project/chashma-bazaar/overview
- **Database:** Cloud Firestore, location **asia-south1 (Mumbai)**, plan **Spark (free)**.
- App ka saara data (accounts, postein, dukanein, karigar, bhao, aelaanat) isi Firestore mein rehta hai. Muse band ho jaye to bhi data aur app chalte rahenge, kyunke ye Google ke server par hain.

### Firebase config (ye values public hain, in se koi khatra nahi)

Ye code app ke andar pehle se laga hua hai. Agar kabhi developer ko chahiye ho to ye dein:

```
apiKey: "AIzaSyD9Q5Z5dK7zZy1CJKPKLHzP0sqRuTMA0ac"
authDomain: "chashma-bazaar.firebaseapp.com"
projectId: "chashma-bazaar"
storageBucket: "chashma-bazaar.firebasestorage.app"
messagingSenderId: "658558218497"
appId: "1:658558218497:web:3061ed26bb77976db06b00"
```

Note: Firebase ki ye `apiKey` aam website wali chaabi jaisi hai — ye chhupane wali cheez nahi. Asal hifazat **Firestore Rules** aur aap ke **Gmail password** se hoti hai.

---

## 2) Roz ka admin kaam (app ke andar se)

Roz ka kaam Gmail ya Firebase par nahi hota — **app ke Admin Panel** se hota hai:

1. App kholein.
2. Upar **"Chashma Bazaar" title par 5 dafa tap** karein.
3. **Admin PIN** dalen. (Shuru mein default PIN `1234` hai — **public launch se pehle lazmi badlein**, neeche tareeqa hai.)
4. Admin Panel khul jayega. Wahan se:
   - **Naye accounts approve / reject** karein (pending accounts ki list).
   - **Postein approve / reject / delete** karein.
   - **Reports** dekhein (logon ki shikayatein).
   - **Duplicate postein** ("Mumkinah Duplicate" wali) check karein, ghalat account **suspend** karein.
   - **Numayan (featured)** requests approve karein.
   - **Rozana Bhao** update karein, **Aelaanat** lagayein.
   - **Demo postein** delete karein (launch se pehle).

**PIN badalna:** Admin Panel → Settings → PIN change. Naya PIN kisi kagaz par likh kar ghar par mehfooz rakhein — PIN bhool jayein to developer ko code se reset karna parega.

**WhatsApp wala nizam:** Naya user chahe to app se aap ke WhatsApp **03442805977** par tasdeeq ka message bhej sakta hai (ye **ikhtiyari** hai). Message aye ya na aye, approval hamesha Admin Panel se hi hoga.

---

## 3) Firebase Console mein data dekhna

Kabhi data seedha dekhna ya saaf karna ho to:

1. https://console.firebase.google.com/ par `hhamzaa644@gmail.com` se sign in karein.
2. Project **Chashma Bazaar** → left menu mein **Firestore Database** → **Data** tab.
   - Seedha link: https://console.firebase.google.com/u/1/project/chashma-bazaar/firestore/databases/-default-/data
3. Wahan collections nazar ayengi:
   - `accounts` — users ke accounts (mobile number, naam, status)
   - `listings` — postein (bechna hai / chahiye / muft / kiraya)
   - `shops` — dukanein
   - `karigars` — karigar (mistri, plumber waghera)
   - `rates` — rozana bhao
   - `announcements` — aelaanat
   - `donors` — khoon dene wale
   - `reports` — shikayatein
   - `featureRequests` — numayan ki darkhwastein
   - `settings` — app ki settings
4. Kisi ghalat post/account ko yahan se bhi delete kar sakte hain, lekin roz ka kaam Admin Panel se hi asaan hai.

### ⚠️ Launch se pehle lazmi kaam: Rules sakht karna

Abhi Firestore Rules **khuli** hain (`allow read, write: if true;`) — matlab takneeki tor par koi bhi data parh/likh sakta hai. Ye sirf test ke liye tha.

**Public launch se pehle** kisi developer se ye karwayein:

1. Console → Firestore Database → **Rules** tab:
   https://console.firebase.google.com/u/1/project/chashma-bazaar/firestore/databases/-default-/security/rules
2. Developer se kahein: rules mein **data ki jaanch (validation)** lagaye — har post/account mein lazmi fields hon, size hadd se zyada na ho, ghalat qisam ka data reject ho.
3. Behtareen hifazat ke liye developer **Firebase Authentication** lagaye, taake sirf asal users hi likh saken. (App abhi mobile + PIN se chalti hai; Auth lagana developer ka kaam hai, aap ko sirf ye kehna hai ke "rules sakht karo aur test kar ke do".)
4. Rules badalne ke baad **lazmi test karein**: naya account banayein, post lagayein, admin se approve karein. Sab chale to hi launch karein.

Jab tak rules sakht na hon, roz Admin Panel mein spam/ghalat postein check kar ke delete karte rahen.

---

## 4) APK download links (logon ko ye dein)

- **GitHub repo (asli download jagah):** https://github.com/hamzahabibshah/hamza-apps
  - Releases mein Chashma Bazaar ka APK milega. Link hamesha is shakl mein dein:
    `https://github.com/hamzahabibshah/hamza-apps/releases/download/<tag>/Chashma-Bazaar.apk`
- **Google Drive folder "Hamza Apps Updates":**
  https://drive.google.com/drive/folders/1DU2TajrlGbkEJdx7EUCNmXstAme3klQM
  - APK file ID: `1WnbizWMi0V7xIM6ktXPW8aBWG0qzkFzY`
  - Seedha download link: https://drive.usercontent.google.com/download?id=1WnbizWMi0V7xIM6ktXPW8aBWG0qzkFzY&export=download&confirm=t
  - Version JSON ID: `1seWSucC44SOa7gZSMni9SY7yoEQCDwJq` (app isi ko parh kar update check karti hai)
- **Backup folder "Chashma Bazaar Backup"** (is guide ke sath wali files): link is pack ke akhir mein diya gaya hai jab upload ho jaye. Ye folder **private** rakhein, kisi ko share na karein.

**Naya version (update) nikalna ho to:**
1. Naya APK banwayein (neeche section 5).
2. Drive par purane APK ki jagah nayi file **usi file ID par** replace karein (file delete kar ke nayi na lagayein, warna link badal jayega).
3. Version JSON mein `versionCode` barha dein.
4. GitHub par nayi Release banayein.
5. App khulne par users ko update ka message khud aa jayega.

---

## 5) Naya APK banana ho to

Aap ko khud code likhne ki zaroorat nahi. Kisi bhi **Android developer** (Fiverr par bhi mil jata hai) ko ye cheezein dein:

- `chashma-bazaar.html` — app ka asal code (poori app isi ek file mein hai)
- `android-project/` folder — Android wrapper (AndroidManifest.xml, MainActivity.java, icon)
- `BUILD.md` — banane ka tareeqa (commands is mein likhe hain)
- **Keystore file** — neeche wali warning parhein

Developer se kahein: "HTML ko `assets/index.html` mein rakho, versionCode barhao, isi keystore se sign kar ke APK do."

### 🔑 Keystore = app ki chaabi (sab se ahem)

- File: `PRIVATE-KEYSTORE-KISI-KO-NA-DEIN/chashma-bazaar.keystore`
- Ye file app ki **chaabi** hai. Har naya APK isi chaabi se sign hota hai, tabhi purane users ke phone par update lagta hai.
- **Agar ye file kho gayi, to app ka update kabhi nahi ban sakega** — nayi app alag se lagani paregi aur purane users ko dobara download karna hoga.
- **Is file ko kabhi public na karein** — GitHub par na lagayein, kisi group mein na bhejein. Sirf usi developer ko dein jo APK bana raha ho, aur kaam ke baad us se delete karwayein.
- Keystore ka password sirf private `BUILD.md` mein hai (Drive backup mein). Wo bhi kisi ko na batayein.
- Is file ki ek copy apne computer/USB par bhi rakhein.

---

## 6) Kharcha (paisay kab lagenge?)

- **Spark plan bilkul free hai** — card bhi nahi manga gaya. Aam tor par **koi paisa nahi lagega**.
- Free hadd (rozana, aadhi raat Pacific time par reset hoti hai):
  - Data parhna (reads): **50,000 rozana**
  - Data likhna (writes): **20,000 rozana**
  - Delete: **20,000 rozana**
  - Kul data size: **1 GB**
  - Bahir bheja gaya data: **10 GB mahina**
- Chashma jaisi chhoti community ke liye ye hadd bohat zyada hai. Tasveerein app mein chhoti (lagbhag 150KB) kar ke rakhi jati hain, is liye 1 GB mein hazaron postein aa sakti hain.
- Agar kabhi hadd paar ho jaye to us din app kuch dair ke liye data nahi de gi (aglay din khud theek ho jayegi) — paisay khud-ba-khud nahi katte, kyunke card laga hi nahi hai.
- Paisay tabhi lagenge agar aap khud **Blaze (paid) plan** on karein. Jab tak app bohat bari na ho jaye, is ki zaroorat nahi. Koi "upgrade karo" wala message aye to pehle soch kar faisla karein, ghabrayein nahi.
- **Play Store** par lagana ho to Google ka developer account ek dafa **$25** mangta hai (ye Firebase se alag hai). Abhi zaroorat nahi; APK link se kaam chalta hai.

---

## 7) Teen cheezein jo sirf aap ne sambhalni hain

1. **Gmail `hhamzaa644@gmail.com` ka password** — Firebase, Drive aur GitHub sab isi se khulte hain. Phone par 2-step verification on rakhein.
2. **Keystore file** (`chashma-bazaar.keystore`) — kho gayi to update band. Private rakhein, backup rakhein.
3. **Admin PIN** — launch se pehle `1234` se badlein, aur kisi ko na batayein.

Ye teen cheezein mehfooz rahen to app hamesha aap ke qabze mein rahegi — Muse ho ya na ho.

---

## 8) Is backup pack mein kya hai?

| File | Kaam |
|---|---|
| `GUIDE-URDU.md` | Ye guide |
| `chashma-bazaar.html` | App ka asal code |
| `android-project/` | Android wrapper (developer ke liye) |
| `BUILD.md` | APK banane ka tareeqa — **PRIVATE** (is mein keystore ka password hai; GitHub par kabhi na lagayein) |
| `Chashma-Bazaar-v1.0.apk` | Tayyar APK (version 1.0) |
| `khushkhabri-poster.jpg` | Launch poster |
| `make_khushkhabri_poster.py` | Poster dobara banane ka code |
| `icon-option-A-chand-bag.webp` / `icon-option-B-dukaan.webp` | Naye icon ke 2 options |
| `PRIVATE-KEYSTORE-KISI-KO-NA-DEIN/` | 🔑 App ki chaabi — **kisi ko na dein** |

**Version note:** Is pack ki HTML **v1.1 (versionCode 2)** hai jis mein Firebase laga hua hai. Sath wala tayyar APK **v1.0** hai. Naya APK banate waqt developer `AndroidManifest.xml` mein versionCode **2** (ya us se zyada) aur versionName **1.1** lazmi kare, warna update check ulta chalega.

---

*Made by Hamza Habib Shah — WhatsApp: 03442805977*
*Guide tayyar: 18 December 2026*
