# Bab 00 — PLAYBOOK FILM PENDEK 4–5 MENIT (realistis + kontinuitas)

Bab ini adalah prosedur kerja utama untuk membuat film pendek naratif 4–5 menit seperti para pemenang kontes Higgsfield 2026. Isinya disusun dari:
- workflow resmi Higgsfield yang diaudit verbatim (`raw/workflows/short-drama__*`, `katana__*`, `character-sheet__*`, `drama-ads__*`, `sfx`, `dubbing`, `higgsfield-enhance-video`);
- katalog model (`raw/models/`);
- riset pemenang kontes (Bab 05).

Label sumber:
- **[RESMI]** = teks workflow Higgsfield.
- **[PEMENANG]** = data proyek pemenang atau Hell Grind (sebagian dari ringkasan pencarian, lihat Bab 05).
- **[SINTESIS]** = kesimpulanku dari keduanya.

Prompt dan istilah teknis tetap dalam bahasa Inggris. Model menerimanya lebih baik, dan teks aslinya memang Inggris.

> **KOREKSI 12 Des 2026, dari data 34 pemenang (Bab 06).** Beberapa aturan di bawah berasal dari workflow short-drama resmi dan tidak cocok dengan cara pemenang bekerja:
> - **Hukum 5 (extend maksimal satu sambungan, tanpa start/end frame)** adalah aturan workflow short-drama, bukan cara pemenang. Pemenang menyambung adegan dengan melampirkan klip sebelumnya sebagai referensi video, sering berantai panjang (Are You Okay, Sweetheart? 85% klip, Locker 53%).
> - **"Jangan beri still sebagai input video untuk look photoreal"** adalah aturan Katana. 23 dari 34 pemenang melampirkan still sebagai gambar referensi di separuh klip atau lebih. Still adegan + Elements adalah resep hybrid yang paling umum.
> - **Shot 1–2,5 detik dan multi-shot per klip** bukan keharusan. Juara 1 Festival memakai satu shot kontinu per klip.
> - **Resolusi:** pemenang mencoba di 480p dan 720p (dua pertiga klip), bukan langsung 1080p.
> - **Stack:** Seedance 2.5 untuk sekitar 94% klip. Happy Wan Prime (model workflow short-drama) hampir tidak dipakai pemenang.
> - Pohon keputusan yang berlaku sekarang ada di Bab 06 §1 dan di dashboard: https://claude.ai/artifact/UvMgsrD29sWMxxwCXZ6KkX

---

## 0. Sepuluh hukum emas (hafalkan ini dulu)

1. **Aset dulu, video belakangan.** Karakter (sheet), lokasi (plate kosong) dan prop dibuat dan disetujui sebelum ada satu pun klip video. Listen to Meh, Hell Grind dan Googly semuanya bekerja begini. [PEMENANG][RESMI]
2. **Referensi adalah sumber kebenaran, teks bukan.** Wajah, baju dan isi lokasi yang sudah ada di gambar referensi tidak boleh dideskripsikan ulang: "A second description is drawn as a second version." Teks hanya untuk aksi, kamera dan cahaya. [RESMI]
3. **Karakter = sheet 3 panel, bukan foto wajah.** Panel kiri depan leher ke bawah, tengah belakang full body, kanan potret besar. "Exactly one visible face across the sheet, in the right panel only." [RESMI]
4. **Lokasi = plate kosong tanpa orang, satu per lokasi.** Ada satu benda patokan (anchor) dan satu logika cahaya: "one source, one direction of shadows, never two suns." Setiap plate wajib dicek tidak ada orangnya, karena Soul Cinema menggambar orang di 6 dari 8 plate. [RESMI][PEMENANG]
5. **Lanjutan adegan = extend, bukan start/end frame.** Klip berikutnya di adegan, tempat dan look yang sama tanpa lompatan waktu di-*extend* dari klip sebelumnya. Rantainya maksimal head + 1 link. Lewat dari itu, mulai klip baru dari referensi asli. [RESMI]
6. **Satu kalimat cahaya per adegan, disalin persis di setiap klip adegan itu.** Kontinuitas warna dan cahaya lahir dari teks yang identik. [RESMI]
7. **Shot pendek, banyak sudut.**
   - Sebagian besar shot 1–2,5 detik. Maksimal 5 detik tanpa close-up.
   - Shot berurutan pada orang yang sama berganti sudut dan naik/turun ukuran minimal 2 tingkat.
   - Satu gerakan kamera per shot. Tidak pernah zoom. [RESMI]
8. **Klip video tanpa musik dan tanpa teks.** Hanya suara diegetik (suara tokoh dan suara tempat). Musik, SFX, judul dan subtitle ditambahkan saat editing. [RESMI]
9. **Realisme datang dari cahaya natural dan fisika.** Pakai sumber cahaya yang disebut namanya, kulit berpori, grain film, dan blok `PHYSICS — weight, contact, inertia`. Jangan pakai kata sifat "cinematic, epic, 8k". [RESMI][PEMENANG]
10. **Rencana > volume.** Juara 1 Talent Contest (ANTHROPY) hanya memakai 584 generasi. Draft murah di 480p/720p, final di 1080p, lalu upscale. [PEMENANG]

---

## 1. Angka patokan film 4–5 menit [SINTESIS]

| Item | Patokan |
|---|---|
| Durasi bersih | 240–300 detik (tanpa kredit) |
| Adegan | 8–15 |
| Shot (potongan di layar) | 120–180 (rata-rata ±2 detik) |
| Klip video yang di-generate | 20–35 klip berdurasi 8–15 detik. Setiap klip berisi 4–8 shot (multi-shot dalam satu job) |
| Karakter utama | 1–3 (lebih sedikit = lebih konsisten) |
| Lokasi | 3–6 |
| Generasi total | 500–1.200 (ANTHROPY 584, Googly 644, Listen to Meh 1.158) |
| Rasio take | 2–3 take per klip final |
| Stack model pemenang | Seedance 2.5 ±30–53% generasi; Seedream 5.x / Nano Banana Pro ±35–38% (aset gambar); Soul Cast/Location; Topaz untuk upscale |

Konsep yang menang itu **sederhana dan visual**. Contohnya komedi 5 menit tanpa dialog dengan satu ide berulang (domba di atap), atau petualangan benda kecil (mata googly). Dialog panjang memperbesar risiko lip-sync dan kontinuitas, jadi kalau baru mulai, pilih cerita yang bertumpu pada aksi dan ekspresi.

---

## 2. Alur kerja lengkap (8 fase)

```
F0 Konsep → F1 Naskah & plan → F2 Aset (karakter/lokasi/prop) → F3 Shot list
→ F4 Pilih metode per klip → F5 Tulis prompt → F6 Generate + QC → F7 Audio & edit → F8 Finishing
```

Ada tiga titik persetujuan, mengikuti short-drama: **stop 1** setelah plan, **stop 2** setelah semua gambar aset, **stop 3** setelah rough cut. Jangan masuk ke video sebelum stop 2 disetujui.

### F0 — Konsep (1 halaman)
- Logline 1 kalimat, genre, nada, aspect ratio (16:9 atau 2.39:1 / 21:9 untuk festival).
- Satu "hook visual" yang bisa diulang sepanjang film.
- Look film dalam satu kalimat. Contoh: `warm tungsten kitchen at night, cool blue porch light outside`.

### F1 — Naskah & plan
Pecah naskah menjadi struktur yang dipakai `/short-drama` (`plan.json`):
- `scenes[]`: tempat, waktu, `time_marker` jika ada lompatan waktu, dan kalimat cahaya adegan.
- `clips[]`: `n`, `scene`, `seconds` (4–15, maksimal 30), `extends` (nomor klip induk atau null), `covers` (baris naskah), `references` (urutan: lokasi → tiap karakter yang terlihat → prop penting), `shots[]`, `audio[]`.
- `characters[]` dengan `looks[]` (ganti kostum = look baru) dan `states[]` (luka, basah, kotor = state).
- `locations[]` dengan `map` (semua benda, material, warna, posisi, pintu).
- `props[]` dengan `states[]` (contoh: surat utuh → surat sobek).

Aturan state:
- Setiap perubahan state harus punya satu shot yang **menunjukkan** perubahan itu. Semua shot sesudahnya mempertahankan state tersebut.
- Baris `Continuity:` di setiap klip menyebut siapa membawa state apa. Yang lain ditulis "clean and unchanged".

### F2 — Aset (inti kontinuitas)

#### 2a. Karakter (rute realisme, [RESMI] short-drama + character-sheet)
| Langkah | Model | Setting | Referensi |
|---|---|---|---|
| 1. Face | `soul_2` | 3:4, quality 2k | tanpa referensi (atau foto aktor nyata yang sudah memberi izin) |
| 2. Outfit flat-lay | `soul_2` | 3:4, 2k | tanpa referensi |
| 3. Sheet 3 panel | `seedream_5_5` (short-drama) / `gpt_image_2_6` (character-sheet realism) | 16:9, 2k | face → outfit |
| 4. Look kedua (ganti baju) | flat-lay baru → sheet baru | 16:9, 2k | face, flat-lay baru, sheet pertama |
| 5. State (luka, kotor, versi anak) | sheet terpisah | 16:9 | sheet utama |

Alternatif Cinema Studio (cara komunitas dan pemenang): **Soul Cast** (`cinematic_studio_soul_cast` / `soul_cast`, "Consistent cinematic character identity"), atau Soul ID dari 20–80 foto, lalu character sheet di Nano Banana Pro. Hasilnya didaftarkan sebagai **Element** `@NamaTokoh`.

Template prompt face, flat-lay dan sheet verbatim ada di **Bab 01 §2** dan `raw/workflows/short-drama__pictures.md`. Aturan wajibnya:
- Fit natural (jangan baggy/oversized), kain matte, warna muted, warna garmen ditulis KAPITAL.
- Kepala polos di sheet. Topi, kacamata dan masker adalah **prop**, dipasang saat klip.
- Tangan kosong, pose netral, cahaya depan rata.
- Jangan tulis kata yang berawalan "portrait" atau "photo" di prompt face.

#### 2b. Lokasi ([RESMI] short-drama + katana)
- Satu gambar **wide establishing setinggi mata, ruang kosong**, dengan lantai tengah yang bisa dilewati. Model: `seedream_5_5` 16:9 2k, atau `soul_location` / `cinematic_studio_soul_location`, atau `soul_cinematic` (photoreal).
- Ruang sempit digambar ±2× lebih lebar dan 1,5× lebih dalam. Ukuran ditulis dalam meter.
- **Reverse view** dan **varian state** (malam, berantakan, terbakar) dibuat sebagai **EDIT** dari plate yang sudah dipilih, bukan generate baru. Pakai kalimat reverse verbatim:
```
Show this same place from its opposite side: the camera now stands at the far side of what this picture shows, at the same height, facing back toward where this camera stood. Everything else stays exactly as in the attached reference image; no people anywhere, the place stands empty.
```
- Taruh **anchor** di setiap lokasi (tiang, lampu, sofa) dan ikat blocking aktor ke anchor itu. [PEMENANG – Hell Grind]
- Cek orang di setiap plate: inspeksi visual. Jika ada orang, generate ulang.

#### 2c. Prop
- Prop penting dibuat sebagai sheet di latar abu-abu polos (`seedream_5_5` 16:9, tanpa referensi).
- Prop dengan teks: prompt-nya memuat kata-katanya persis. Di luar itu, model tidak boleh menghasilkan teks apa pun.

#### 2d. Daftarkan sebagai Elements
Simpan karakter, lokasi dan prop sebagai Elements (`elements_create`) supaya bisa dipanggil `@Nama` di Cinema Studio, atau via `kling_element_ids` (Kling 4.0, maksimal 7).

### F3 — Shot list (tata bahasa shot [RESMI])

Format baris shot (short-drama):
```
S<n> <from>-<to>s · <size>, <camera position>, <height>, <movement> · <action, everyone in frame named>
```
- **Ukuran:** full → medium_wide → medium → medium_close → close → extreme_close (+ insert).
- **Posisi** ditulis berdasarkan sisi layar dan kedalaman (near/middle/far), bukan kiri/kanan tokoh.
- **Eyeline:** tidak pernah ke kamera. Tulis `her look passing right of the lens`.
- **Tinggi kamera mengikuti kuasa:** `slightly low` untuk yang menekan, `slightly high` untuk yang kalah.
- **Gerak:** `slow push-in`, `handheld`, `static`, `whip pan left`. Jangan pernah zoom. Di 9:16: tanpa pan, track samping, atau arc.
- **Isi shot:** setiap shot dibuka dalam gerak ("holds still" dilarang). Maksimal 2 aksi per shot. Jangan menulis emosi abstrak (napas, isak, mata basah), tulis tindakan yang terlihat.
- **Kontak fisik** (pukul, tangkap, jatuh) mendapat shot sendiri ≥1,5 detik dan tidak ditaruh di 2 detik terakhir klip.

Tabel risiko (dari `short-drama__qc`/clips):

| Pola | Perbaikan |
|---|---|
| Late contact | shot sendiri ≥1,5 dtk |
| Hidden holder | bingkai kedua tubuh, sebut tangan siapa memegang apa |
| Impossible eyeline | wajah three-quarter, lawan bicara di luar frame pada sisi arah mata |
| Crowded short shot | maksimal 2 aksi |
| State change with no beat | satu shot menunjukkan perubahan |
| Undescribed prop | lampirkan referensi atau sebut sekali dengan frasa lengkap |
| Reference conflict | state masuk ke reference line |
| Frozen shot | tidak ada "holds still" |

### F4 — Pilih metode per klip (POHON KEPUTUSAN)

```
Apakah klip ini melanjutkan klip sebelumnya di adegan + tempat + look yang sama, tanpa lompatan waktu?
├─ YA → EXTEND dari klip induk (Seedance 2.5 video_extension / Happy Wan video_extend)
│        • maksimal head + 1 link; klip ke-3 dibuat baru dari referensi
│        • JANGAN pakai start/end frame
└─ TIDAK → klip baru (head):
    ├─ Adegan dialog/aksi dengan tokoh + lokasi → OMNI-REFERENCE multi-shot
    │     Seedance 2.5 / Cinema Studio 4.0 (sheet + plate + prop sebagai referensi, 8–15 dtk, 4–8 shot)
    │     atau Happy Wan Prime (short-drama resmi, 4–44 dtk, ≤50 gambar)
    ├─ Shot yang harus berawal dari komposisi yang tepat (hero frame, poster moment)
    │     → keyframe still (cinematic_studio_2_5 / gpt_image_2_6) → Kling 4.0 / Seedance start_image
    ├─ Transisi, reveal, ganti kostum dalam satu gerak, loop, time-lapse
    │     → START + END FRAME (Kling 4.0, Kling o3 FLF, Seedance omni, Veo 3.1 Lite)
    │       kedua frame harus sama cahaya & gaya; start frame menentukan aspect ratio
    ├─ Aksi yang harus mengikuti koreografi / gerak nyata → Genjutsu motion control (video penggerak)
    ├─ Rangkaian storyboard yang ketat (beberapa pose berurutan) → Kling 4.0 keyframes (≤10) / FLUX 3 Video
    └─ B-roll / insert tanpa tokoh → Soul Cinema still → video pendek
```

Ringkasan perbandingan:

| Metode | Kekuatan | Risiko | Pakai untuk |
|---|---|---|---|
| Omni-reference multi-shot | identitas + lokasi terkunci, banyak sudut dalam satu job, audio sinkron | timecode hanya petunjuk urutan, gestur 1,5× lebih lambat | 70% film (adegan) |
| Extend | kontinuitas gerak dan cahaya sempurna | drift setelah ±60 dtk, mewarisi cacat induk | lanjutan adegan |
| Start/end frame | kontrol posisi awal/akhir | cahaya bisa meloncat, gerak dipaksa | transisi, reveal, loop |
| Keyframe still → video | komposisi tepat | still yang di-chain akan drift; photoreal kehilangan identitas | hero shot, insert |
| Per-frame stills (stop-motion feel) | kontrol total | kaku, mahal | hanya untuk gaya, bukan default |

> Catatan penting: **"langsung bikin still per frame" bukan cara pemenang.** Untuk look photoreal, workflow resmi melarang memberi still hasil GPT sebagai input Seedance. Yang diberikan cukup sheet + plate + prop, lalu model video yang menyusun shot-nya. [RESMI katana/short-drama]

### F5 — Template prompt

#### A. Klip adegan omni-reference (struktur 12 bagian [RESMI] short-drama)
Urutan bagian wajib:
1. Sound line
2. Style line + kalimat cahaya adegan
3. Look line
4. Reference lines + `Continuity:`
5. `In frame only:` + geografi
6. Opening
7. Speech budgets
8. Intention
9. Pace
10. Shot lines
11. Audio
12. Restrictions

Contoh lengkap 13 detik ada di Bab 01 §2. Template kosongnya:
```text
STRICT RULE: Absolutely no music, only diegetic sounds.
Realism cinematic, real skin with pores and small marks, natural eyes, people and set lit only by this place's named sources: <SUMBER CAHAYA 1 + arah>, <SUMBER 2>, <area gelap>; <kontras>, <palet>; <udara: still, clear air / light haze>.
Framed on the rule of thirds, with a light anamorphic lens character: softly oval out-of-focus highlights in the background, and a fine 35mm film grain.
Image reference 1 (location <Lokasi>): the <Lokasi> 100% as in the reference.
Image reference 2 (character <A>): <A>, face, hair, body and clothes 100% as in the reference.
Image reference 3 (character <B>): <B>, face, hair, body and clothes 100% as in the reference.
Image reference 4 (prop <Prop>): the <Prop> 100% as in the reference.
Continuity: <A> is <state / clean and unchanged from the reference, with no stain, mark or damage>; <B> is ...
In frame only: <A> and <B>. <anchor near>, <anchor behind>. <A> at <near side, screen left>; <B> at <far side, screen right>, <jarak>. Eyelines never at the camera.
Opening: <A> mid-<aksi>; <B> <posisi>.
<A> speaks aloud <n> times between <t1>s and <t2>s and never again; silent before <t1>s and from <t2>s to the end.
<A> is out to <tujuan>; once <pemicu> <reaksi>, with <grit|resilience|tenacity|...>.
Pace: <tight and pressing / slow and heavy>; every shot opens in motion, a beat only where a line lands.
S1 0.0-1.5s · medium_wide, <posisi kamera>, eye level, slow push-in · <aksi semua orang di frame>.
S2 1.5-3.6s · close, cut at the collarbones, three-quarter from <sisi>, slightly low, handheld · <aksi>; her voice begins at <t>s; her look passing right of the lens, level; only <latar> behind her.
...
All speech is in <English/Indonesian>. Only the words inside double quotation marks are ever spoken aloud; every voice direction and every other word of this text stays silent.
S2 (<t1>-<t2>s) <A> to <B>, <a woman's voice of about 30, a low clear alto, tight and quiet>: "<dialog>"
No speech in S1, S4.
Restrictions:
- No music of any kind: no score, no soundtrack, no background music, no melody, no drone, no pad, no sting, no swell.
- No added sound effects: no whoosh, no boom, no impact hit, no riser.
- Only diegetic sound: the characters' voices and the natural sounds of this place.
- No words but the quoted lines, each only inside its own Audio window; outside them no one on screen speaks, whispers or mouths a word.
```
Batas:
- Bicara: jendela = jumlah kata/3 + maksimal 0,5 detik, maksimal 3,5 kata/detik. Mulut pembicara bebas (tidak sedang makan atau minum).
- Panjang shot line ≤55 kata, reference line ≤35 kata.
- Total prompt ≤20.000 karakter (target ≤13.300).
- Di short-drama jangan menulis `@tag`. Sebut "image reference N". Di Cinema Studio/MCP Seedance, `@image1`/`@Element` dipakai sesuai tool.

#### B. Link EXTEND (lanjutan adegan) [RESMI]
- Request: `mode: "generate"`, video klip induk ditaruh pertama dengan peran video, lalu gambar referensi klip ini sendiri (dinomori ulang dari 1).
- **Wajib diulang:** sound line, style line dengan kalimat cahaya yang SAMA, `Continuity:`, kata-kata suara tiap pembicara, dan `Opening:` = frame terakhir induk.
- **Jangan diulang:** establishing shot, dialog atau momen induk, subjek+ukuran shot terakhir induk.
- `duration` = detik baru saja. Waktu shot dimulai dari 0.0.
- Kirim hanya setelah induk lolos QC. Jika induk di-generate ulang, link juga di-generate ulang.

#### C. Shot pendek ala Cinema Studio (cara komunitas/blog resmi)
Kamera, lensa, aperture dan genre diatur di panel. Prompt berisi **Subject → Setting → Action → urutan**:
```
A policeman in uniform @Adil-Cop enters the locker room with blue lockers @Locker-Room. The policeman stops in front of one of the lockers with his back to the camera.
```
```
Wide shot of @Dave-Cop and @Adil-Cop. Adil replies dryly: "It's just a regular day, man. Nothing special."
```

#### D. Kerangka adegan kompleks / banyak tokoh (gaya Hell Grind [PEMENANG, kerangka])
```text
SCENE CONTEXT — EXACT 3 CHARACTERS — NO DUPLICATES
What happens: <ringkasan aksi>. Who is in frame: <A>, <B>, <C>. Take length: <n>s.
ACTIVE REFERENCES: image 1 = <lokasi>; image 2 = <A sheet>; image 3 = <B sheet>; image 4 = <C sheet>.
LOCATION MAP: <anchor 1 posisi>, <anchor 2>, pintu <tertutup/terbuka>, <jarak meter>.
FIRST-FRAME BLOCKING: <A> at <anchor>, <B> ..., <C> ...
LIGHTING: natural light only, with contre-jour backlight, camera on shadow side, atmospheric haze throughout. Key light from sky and windows only. One source, one direction of shadows.
PHYSICS — weight, contact, inertia of everything that moves: feet plant and push off the floor, cloth lags and settles, objects keep their mass, nothing floats.
SHOTS: Shot 1 (0-3s) ... Shot 2 (3-5s) ...
DIALOGUE: everyone speaks ONLY the line in quotes. <A>: "<...>"
FORMAT: 21:9, photoreal live action, 35mm film grain. No text, no logos, no watermark.
```

#### E. Start + end frame (transisi)
- Kedua frame dibuat dari plate dan sheet yang sama (EDIT, bukan generate baru), dengan cahaya identik.
- Prompt hanya menulis gerak yang **bisa tiba** di frame akhir. Contoh loop: `360° roll to original frame; seamless loop.`

#### F. Kata negatif: beda aturan untuk gambar dan video
- **Model gambar** (sheet, plate, keyframe): tulis **positif saja**. Model menggambar setiap kata benda dan mengabaikan "no/without". Tulis "long sleeves to the wrist", bukan "no short sleeves". Pengecualian: kalimat penutup baku seperti `画面中没有任何人` dan "no people anywhere" di template resmi.
- **Model video** (Seedance) tidak punya negative prompt. Blok `Restrictions:` dan "No text, no logos, no watermark" di akhir prompt terbukti dipakai di template resmi.

### F6 — Generate + QC

**Setting video** [RESMI]:
- Seedance 2.5: durasi bilangan bulat 4–30, `bitrate_mode: "high"`.
- Draft `draft:true` 480p, lalu finalize via `draft_job_id` dalam 7 hari. Draft+finalize = 1,25× biaya 1080p langsung, jadi pakai draft hanya untuk klip yang berisiko.
- Harga Seedance 2.5: 3 / 7 / 12 kredit per detik (480p / 720p / 1080p).
- Jika memakai musik sendiri: `generate_audio:false` dan **tanpa audio refs** (kombinasi audio refs menghasilkan nsfw 4/4).
- Untuk dialog: `generate_audio:true` dengan blok Restrictions di atas.

**Estimasi kredit film 5 menit** [SINTESIS]:
- 300 detik final × ±2,5 take × 12 kr/dtk (1080p) ≈ **9.000 kredit**.
- Draft di 720p menekan angka ini. Listen to Meh memakai ±61.000 kredit, ANTHROPY ±6.500.

**QC per klip** (dari `short-drama__qc` + katana):
- [ ] Wajah sama dengan sheet di semua shot (tidak ada wajah kedua atau kembar).
- [ ] Baju dan prop sesuai look/state, tidak berubah di tengah klip.
- [ ] Jumlah orang tepat (EXACT N), tidak ada figuran tak diminta.
- [ ] Eyeline benar, tidak ada yang menatap kamera.
- [ ] Anatomi utuh: tidak ada tangan atau kaki ekstra, tidak ada orang melayang.
- [ ] Dialog: kata salah, berulang, atau tambahan? Lip-sync jatuh di jendelanya?
- [ ] Cahaya konsisten dengan kalimat cahaya adegan.
- [ ] Tidak ada teks, logo, atau watermark.

Jika gagal, perbaiki **pola berisiko** penyebabnya (tabel F3), lalu generate ulang klip itu saja. Jangan memoles wajah dengan crop/paste lokal. Klip yang diblokir moderasi jangan diakali dengan mengganti kata. Ubah staging-nya (cut away, mainkan di wajah).

### F7 — Audio & edit [RESMI short-drama/sfx/dubbing]
1. Rakit timeline (EDL) dari klip final. Potong per shot; timecode di prompt hanya panduan, potongan sesungguhnya dipilih dari frame nyata.
2. Dialog: pakai audio native klip. Jika lip-sync gagal, ulang shot itu sebagai klip 3–8 detik dengan satu pembicara, atau pakai `sync_so` (Lipsync 3) / Intone.
3. SFX & foley: workflow `/sfx` (cue map per frame, Epidemic Sound atau generate).
4. Musik: ElevenLabs Music v2/v2.5 (3–600 detik), dibuat sesuai durasi rough cut.
5. Mix: dialog di atas, musik di-duck. Master **-14 LUFS / -1 dBTP**.
6. Dubbing ke bahasa lain (opsional): `/dubbing` dengan Seed Audio 1.5 (termasuk `id`).

### F8 — Finishing
- Upscale/enhance: `/higgsfield-enhance-video` (Kling 4.0 video-edit 1:1 dengan prompt bertimecode; input minimal 720px di sisi pendek), atau `topaz_video` / `bytedance_video_upscale` (preset `short_series`/`old_film`). Googly memakai Topaz. [PEMENANG]
- Grading akhir di NLE (DaVinci Resolve). Cek deflicker (`video_deflicker`) bila perlu.
- Judul dan kredit dibuat sebagai layer editor, bukan hasil model.

---

## 3. Contoh jadwal produksi (solo, ±2 minggu) [SINTESIS]

| Hari | Kerja | Output |
|---|---|---|
| 1 | Konsep, logline, look, moodboard | 1 halaman konsep |
| 2–3 | Naskah, beat, `plan.json` (adegan/klip/karakter/lokasi/prop/state) | **Stop 1** |
| 4–5 | Karakter: face → flat-lay → sheet → look/state | sheet disetujui |
| 5–6 | Lokasi: plate + reverse + varian; prop sheet; daftarkan Elements | **Stop 2** |
| 7 | Shot list lengkap + metode per klip (pohon F4) + prompt | prompt siap |
| 8–10 | Generate klip per adegan (draft 720p → final 1080p), QC per klip | klip final |
| 11 | Rough cut + dialog | **Stop 3** |
| 12 | SFX, musik, mix -14 LUFS | audio final |
| 13 | Upscale, grade, judul, kredit | master |
| 14 | Cadangan untuk re-generate shot gagal | — |

---

## 4. Peta tool MCP Higgsfield untuk tiap fase

| Fase | Tool |
|---|---|
| Muat aturan | `get_preset_instructions {preset:"/short-drama"}` (+ referensinya), `/character-sheet`, `/sfx`, `/dubbing`, `/higgsfield-enhance-video` |
| Cek model & harga | `models_explore`, `estimate_image_cost`, `estimate_video_cost` |
| Aset gambar | `generate_image` / `generate_image_batch` (`soul_2`, `seedream_5_5`, `gpt_image_2_6`, `soul_cinematic`, `cinematic_studio_2_5`, `soul_cast`, `soul_location`) |
| Elements | `elements_create`, `elements_search`, `elements_assign` |
| Video | `generate_video` / `generate_video_batch` (`seedance_2_5`, `cinematic_studio_video_4_0`, `kling4_0`, `happy_wan`) → `jobs_wait` → `show_generation_by_ids` |
| Motion | `generate_video` model `hf_mult_motion_control` |
| Edit/timeline | `prepare_editing_room`, `editing_room_*`, `video_analysis_create` |
| Audio | `generate_audio` (ElevenLabs Music, Eleven v4, Seed Audio), `search_sound_effects` |
| Finishing | `upscale_video`, `/higgsfield-enhance-video` |
| Proyek | `create_project`, `attach_project_asset` (simpan semua aset per film) |

---

## 5. Checklist realisme (tempel di setiap prompt) [RESMI + PEMENANG]
- [ ] Cahaya hanya dari sumber yang disebut namanya di tempat itu (jendela, lampu meja, langit), dengan satu arah bayangan.
- [ ] `real skin with pores and small marks, natural eyes`.
- [ ] `fine 35mm film grain`, `light anamorphic lens character` (opsional).
- [ ] Palet muted, kontras lembut. Hindari neon dan saturasi tinggi.
- [ ] Blok fisika: berat, kontak, inersia, kain yang tertinggal geraknya.
- [ ] Gerak kamera manusiawi (handheld ringan, push-in pelan). Shake atau pan besar ditambahkan di edit, karena gerak kamera model hanya ±1/3 dari referensi.
- [ ] Hindari kata-kata yang menghasilkan "look AI": `epic, ultra detailed, 8k, masterpiece, hyperrealistic`.
- [ ] Tidak ada teks atau logo di frame, tidak ada musik di klip.

---

## 6. Yang masih belum diketahui (jujur)
- Prompt lengkap per shot dari film pemenang (Listen to Meh, ANTHROPY, Googly) belum terbaca. Prompt itu ada di halaman proyek publik Higgsfield, yang diblokir jaringan sesi ini. Begitu diizinkan, bagian 2–F5 akan diperbarui dengan prompt asli pemenang.
- Isi "8 teknik" dari video breakdown Listen to Meh belum terverifikasi.
- Batas karakter prompt di Cinema Studio belum dikonfirmasi resmi.

Sumber lengkap: Bab 01 (workflow), Bab 04 (model), Bab 05 (kontes, dengan URL), folder `raw/`.
