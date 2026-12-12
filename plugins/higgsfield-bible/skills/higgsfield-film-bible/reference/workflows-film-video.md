# Bab 01 — Workflow Film & Video Higgsfield

Sumber: teks verbatim bawaan Higgsfield di `/home/user/higgsfield-bible/raw/workflows/`, dimuat lewat `get_preset_instructions`. Bab ini merangkum dalam bahasa Indonesia. Template prompt dan istilah teknis tetap dalam bahasa Inggris, persis seperti sumbernya. Kalau ada keraguan, file raw yang berlaku.

Konvensi:
- **Model** ditulis dengan ID persis, misalnya `seedance_2_5` atau `soul_2`.
- **"Raw:"** menunjuk file sumber.
- Semua angka (durasi, harga, batas karakter) disalin dari sumber. Angka-angka itu bisa berubah. Cek ulang lewat `models_explore` atau quote sebelum spend.

---

## 0. Prinsip lintas-workflow (berlaku hampir di semua workflow)

1. **Muat workflow dulu, baru generate.** Untuk video multi-langkah, panggil `get_preset_instructions` dengan preset `/<nama>` sebelum `generate_*` apa pun. Semua reference file yang disebut workflow juga harus dimuat.
2. **Referensi visual adalah sumber kebenaran.**
   - Jangan pernah mendeskripsikan ulang wajah, rambut, baju atau isi lokasi yang sudah ada di gambar referensi.
   - Kutipan short-drama: "A second description is drawn as a second version." Shorts: "Never describe a face you already have."
3. **Kepemilikan referensi harus eksplisit.** Tiap `@ImageN` / "image reference N" diberi peran: identitas, lokasi, gaya, atau prop. Request bersifat stateless, jadi setiap prompt menyatakan ulang peran referensinya.
4. **Lokasi = plate kosong tanpa orang.** Satu plate per lokasi, dipakai ulang lintas shot. Lokasi tidak boleh hanya berupa teks, dan tidak boleh "dipanggang" ke dalam gambar hero.
5. **Karakter = sheet, bukan wajah saja.** Short-drama dan drama-ads: "A character reference is a sheet, never a face alone." Sheet tiga panel 16:9: depan, belakang, potret besar.
6. **Kalimat positif.** Model gambar menggambar setiap kata benda yang dibacanya dan mengabaikan "no, not, never, without". Tulis apa yang ada ("long sleeves to the wrist"), bukan apa yang tidak ada.
7. **Tidak ada teks on-screen dari model.** Judul dan caption dibuat sebagai layer compositing atau editor. Teks hanya boleh muncul pada prop yang memang memuatnya, dan prompt picture prop itu harus berisi kata-kata persisnya.
8. **Wajah tidak pernah diperbaiki dengan kode lokal.** Katana: "Never crop and paste a face/head, blend identities, warp facial landmarks…". Koreksi wajah selalu lewat model generatif.
9. **Kamera:** jangan pernah zoom. Gerakan harus punya besaran dan batas ("slow push-in", "fast handheld push-in", "whip pan left").
10. **Read-only vs spend:** membuka gallery atau preset tidak sama dengan izin generate. `execute_preset` dan generate hanya dijalankan atas permintaan eksplisit.

---

## 1. Katana (`/katana`)

**Kapan dipakai (trigger)**
- Pengguna memberi footage sumber plus brief edit, atau video referensi (edit orang lain) untuk di-remix ke subjek pengguna dengan scene, motion dan teks baru.
- Bukan untuk:
  - analisis saja
  - swap subjek tunggal, restyle saja, atau motion transfer saja (itu Genjutsu)
  - varian iklan (itu ad-multiplier)
- `/katana` tanpa input apa pun membuka katalog preset Katana. Jangan menebak slug.

**Urutan langkah (Raw: `katana.md`, `katana__routing.md`, `katana__stills.md`, `katana__generation.md`)**
1. **Analisis referensi penuh.** Census gaya (`style.py census`), `analysis/style.json` berisi frame "owner" gaya, dan `analysis/energy.json` berisi pan, shake dan hit.
2. **Rencana kreatif + routing per output-shot** (`plan/routes.json`):
   - footage asli
   - GENERATE (Seedance)
   - REPERFORM (Genjutsu)
   - stills, matte, audio
3. **Stills, keyframe-first:**
   - S1 primary keyframe → S2 judge → S3 secondary stills.
   - Topologi bintang: semua still sekunder mereferensi keyframe yang diterima sebagai `@image1`. Jangan pernah membuat rantai still-ke-still.
   - Model look bergaya: `gpt_image_2_6_flare` (quality `high`, `2k`). Jika identitas lebih penting dari stilisasi: `gpt_image_2_6` (Sunburst).
   - Look photoreal tidak membuat keyframe. Seedance hanya menerima foto pengguna apa adanya atau sheet G1, plus plate lokasi Soul Cinema.
4. **Location plate**, satu per lokasi, tanpa orang:
   - Photoreal: `soul_cinematic`, `1.5k`/`2k`, maksimal 1 input image, `takes: 2`.
   - Bergaya: `gpt_image_2_6_flare`, dengan keyframe sebagai `@image1` dan bukti lokasi sebagai `@image2`.
   - People check wajib: `faces.py detect`, lalu inspeksi visual. Soul Cinema menggambar orang di 6 dari 8 plate meski prompt berisi "no people".
5. **Video:** hanya `seedance_2_5`.
   - Mode `omni_reference` (multi-shot plate, G7) atau per-cut clip dengan `start_image` (G8).
   - Wajib: `generate_audio: false`, `bitrate_mode: "high"`, durasi integer 4–30.
   - Tanpa audio refs.
6. **Genjutsu** hanya untuk shot yang butuh performa atau jalur kamera tertentu (`hf_mult_motion_control`) atau penggantian objek (`hf_mult_replace_object`). Prompt maksimal 2 kalimat / 40 kata.
7. **Assembly, tipografi, motion, QA, lalu delivery** via `show_result` dengan action `"katana"`.

**Konsistensi**
- **Identitas:**
  - Bergaya: keyframe yang diterima menjadi `@image1` untuk semua still dan Seedance.
  - Photoreal: foto pengguna atau sheet G1.
  - Jangan pernah menambah gambar identitas ketiga untuk "memperlebar" identitas.
- **Lokasi:** plate terpisah sebagai media `role: "image"` sendiri. Frame awal yang sudah menampilkan lokasi tidak menggantikan plate.
- **Start frame:** di `omni_reference`, start image diperlakukan sebagai referensi dan hanya mengunci frame awalnya sendiri. In-point dipilih dari contact sheet nyata (`frames.py catalog`), bukan dari timecode prompt.
- **Durasi plate:**
  - `Σ clamp(2 × detik layar yang dibutuhkan, 2, 4)` per shot.
  - Rutin kontinu: `ceil(1.6–2 × panjang rutin)`.
  - Jangan membulatkan ke 15 hanya karena contoh lama berakhir di 15.

**Template prompt — S1 keyframe (struktur kalimat VERIFIED, isi identitas jangan disalin)**
```
1. Style owner: "The first reference image owns the art style only: outline <colour, weight, uniform or tapered>; shading <cel steps or gradient, shadow colour>; eyes <size, shape, iris, highlights, lashes>; nose and mouth <how they are simplified>; skin <flat tone, blush>; hair <strands, highlight shape>; proportions <head to body, jaw>; <palette and light>; background <treatment>."
1b. "Draw the person from the second reference as a character of this show at exactly this stylisation level: construct the eyes, nose, mouth, outline and shading the way the first reference draws them; keep the person recognisable through face shape, hair length and parting, skin tone, build and any glasses or facial hair the photo shows, never through photographic detail; a drawing in the first reference's medium, not a photo, not a painted-over photo, not a 3D render."
2. "Do not use its character(s), their faces, hairstyles, accessories or clothes." (+ sebut item khas performer referensi)
3. "The second reference owns the identity and clothing: draw the person from it with the same face and the same <hair as seen in the photo>, wearing exactly <the garments visible in the photo>."
4. The shot: satu aksi terbaca, framing, crop, gaze (1–2 kalimat).
5. "Render the person fully in the first reference's style, as a drawing rather than a photo."
6. "Do not copy the second reference's background, lighting or <accessories visible in the photo: earphones, phone, cables, lanyard>."
7. "No text or lettering anywhere; signs are blank shapes."
8. "Do not blend their face with the first reference's characters; a hidden face stays hidden."
```

**Template Seedance G7 (bentuk prompt):**
1. Header: apa tiap `@image`, plus inventaris item identitas yang dijaga "in every shot". Pakai HEADER-FULL untuk shot badan, HEADER-CU untuk close-up.
2. Prop line.
3. Style & scene line.
4. Shot list: `Shot n (a-bs): …`.
5. Closing line berisi lock.

**Contoh bentuk G8 (VERBATIM, identitas milik user lain, jangan disalin):**
```
Slow dramatic push-in from a low angle while he crouches on the gargoyle ledge; wind moves his hair and blazer, he slowly tilts his head down and locks eyes with the camera, a slight confident smirk. The man keeps exactly the face from <<<image_1>>> in every frame: same eyes, nose, jaw, stubble and short light-brown hair. He wears his dark navy blazer and open-collar white shirt throughout. Cinematic action-film look, anamorphic, photoreal, no text. <<<image_1>>>
```
Lewat MCP, pakai tag `@image1`.

**Template Genjutsu pendek:**
```
Apply the source video's motion to the character in the reference image, keeping their clothing, the framing and the timing.
```

**Kesalahan yang dilarang**
- Model video selain `seedance_2_5` untuk scene baru. Jika Seedance tidak tersedia, jangan pindah model.
- `generate_audio` dibiarkan default (TRUE). Audio refs (pernah menghasilkan nsfw 4/4).
- Still bergaya, komposit hero-in-location, atau still GPT yang dipakai sebagai input Seedance untuk look photoreal (ledger menolak).
- Rantai still. Prompt gaya yang hanya menyebut medium ("anime style").
- Menyalin item identitas atau wardrobe dari contoh cookbook.
- `SAME FRAME`. Shot backlit silhouette dan specular glint di bawah threshold look tanpa cek canary.
- Menghapus performer yang direncanakan demi memudahkan matting.

---

## 2. Short Drama (`/short-drama`)

**Kapan dipakai:** drama pendek multi-episode atau film pendek naratif dengan dialog, cast berulang dan lokasi berulang. Ini pipeline "Drama Studio" penuh.

**Urutan langkah (Raw: `short-drama.md`, `short-drama__*.md`)**
0. **Onboarding:** format, gaya, kualitas.
1. **Plan (stop 1):** naskah menjadi `plan.json` berisi scenes, clips, characters, locations, props, states dan looks.
2. **Pictures (stop 2):**
   - Rantai karakter:
     - Face: `soul_2`, 3:4, `quality: "2k"`, tanpa referensi.
     - Outfit flat-lay: `soul_2`, 3:4, 2k, tanpa referensi.
     - Sheet: `seedream_5_5`, 16:9, `resolution: "2k"`, dengan referensi face lalu outfit.
   - Lokasi: `seedream_5_5`, 16:9, 2k. Prompt berbahasa Mandarin.
   - Prop: `seedream_5_5`, 16:9, 2k, tanpa referensi.
   - Hanya sheet yang dilampirkan ke video.
3. **Clips:**
   - Model `happy_wan_prime`, `mode: "generate"`, `duration` 4–44 detik (bilangan bulat), `generate_audio: true`.
   - `resolution` 480p/720p/1080p langsung, tanpa draft.
   - Maksimal 50 image references.
   - `check.py clips plan.json` harus mencetak `OK`, lalu kirim file request verbatim.
4. **Film** (edit/EDL, musik, sound).
5. **Changes (stop 3).**
6. **Edited film.** Loudness -14 LUFS / -1 dBTP.

**Konsistensi**
- **Karakter:**
  - Sheet tiga panel. Wajah hanya di panel kanan: "Exactly one visible face across the sheet, in the right panel only."
  - Outfit kedua memakai `looks[]`: flat-lay baru, lalu sheet baru dengan 3 referensi (face, flat-lay baru, sheet pertama). Kostum adalah look, bukan `states[]`.
  - Kacamata, masker dan benda di tangan adalah prop, tidak masuk sheet.
- **Lokasi:**
  - Satu gambar lebar ruang kosong dengan lantai tengah yang bisa dilalui.
  - Reverse view dan state variant adalah EDIT dari gambar terpilih (`seedream_5_5`, referensi = gambar itu).
- **Reference line:** ditempel verbatim dari `check.py lines`. Label `Image reference N (kind Name)`, lalu "100% as in the reference".
- **`Continuity:` line:** siapa membawa state apa. Semua yang lain "clean and unchanged".
- **Extend vs frame:**
  - `extends` adalah default untuk klip berikutnya di scene, tempat dan look yang sama tanpa time cut.
  - Rantai maksimal head + 1 link.
  - **"Never use a start frame or an end frame."**
  - Link mengulang:
    - sound line
    - style line dengan kalimat cahaya yang sama
    - `Continuity:`
    - kata-kata suara tiap pembicara
    - opening state = frame terakhir parent
  - Link tidak mengulang establishing shot, dialog parent, atau subjek+ukuran terakhir parent.

**Aturan shot (sangat penting)**
- **Durasi shot:**
  - Kebanyakan shot 1–2,5 detik. Quick cut 0,8–1,2 detik hanya di puncak. Tidak ada shot di bawah 0,25 detik.
  - Maksimal 15 shot per klip 15 detik.
  - Maksimal 5 detik tanpa close atau extreme_close.
- **Ukuran:** tangga ukuran: full, medium_wide, medium, medium_close, close, extreme_close. Shot berurutan pada orang yang sama berganti sudut dan naik/turun ukuran ≥2 langkah.
- **Posisi dan eyeline:**
  - Posisi ditulis berdasarkan sisi layar dan kedalaman (near/middle/far), bukan kiri/kanan karakter.
  - Eyeline tidak pernah ke kamera.
  - Tinggi kamera mengikuti kuasa: "slightly low" untuk yang menekan, "slightly high" untuk yang kalah.
- **Gerak kamera:** tidak pernah zoom. Pada 9:16: tidak ada pan, track ke samping, atau arc.
- **Isi shot line:**
  - Tiap shot line dibuka dalam gerak dan menyebut semua orang di frame.
  - Tidak menyebut perasaan, napas, isak, blush, mata basah, atau teks yang terbaca.
- **Bicara:**
  - Jendela audio = kata/3 + maksimal 0,5 detik. Maksimal 3,5 kata/detik.
  - Mulut pembicara bebas (tidak makan atau minum) selama ia berbicara.
- **Intention sentence** memakai satu dorongan dari daftar: excitement, perseverance, inspiration, willpower, grit, zeal, tenacity, persistence, resilience.

**Template — Face prompt (VERBATIM, isi hanya slot)**
```
front-view shot, face close up of a [ADJECTIVE] [AGE] [ORIGIN], with [FACE], [IDENTITY DETAILS, ]natural skin texture, and [HAIR]. [PRONOUN] [has/have] [LOOK], wearing a simple neckline outfit (a protected person: a plain crew-neck top, shoulders covered). Head-and-shoulders, whole head and hair visible, seamless bright white studio backdrop, soft even light on both sides of [POSSESSIVE] face, neutral colour, true-to-life realism, gaze locked on the lens.
```
Catatan:
- ADJECTIVE: "stunningly beautiful" / "strikingly handsome".
- LOOK berdasarkan peran (underdog, pure_heart, protector, oppressor, impostor, witness) ada di raw `short-drama__pictures.md` §3.
- Jangan pernah menulis kata berawalan "portrait" atau "photo".

**Template — Outfit flat-lay (VERBATIM)**
```
A top-down flat-lay photograph of one complete [men's / women's] outfit[ for a BUILD man / woman], laid out as a single dressed figure on a plain light stone-grey linen background, in a vertical 3:4 frame, like a wardrobe department continuity photograph. The outfit is [COUNT], each appearing once. The garments are laid flat and empty, layered into one standing silhouette in the centre of the frame from collar to footwear, the whole outfit inside the frame at full length with even empty space around it. [CHARACTER SENTENCE] [GARMENTS] [PALETTE]. Soft, even, neutral daylight from directly above, neutral white balance, gentle natural shadows under each item, true-to-life colour and texture: [TEXTURES], with plain inner collars, linings and insoles. Clean, crisp, high-resolution photograph.
```

**Template — Sheet (VERBATIM)**
```
the first attached reference image is the single source of truth for this [woman's / man's] face: the same facial structure, brows, eyes, nose, lips and skin tone, a full likeness match to the first attached reference image. the second attached reference image is the single source of truth for [her / his] clothes: the same garments, footwear and accessories as in the second attached reference image, with their cut, construction, materials and hardware, now worn on [her / his] body. With this exact [woman / man] in this exact outfit, create a horizontal three-panel photographic character appearance sheet on a plain neutral light-grey studio backdrop with thin white vertical separators, lit from the front by soft, even, diffused studio light, the same in all three panels and equal on both sides of the face and body: a wardrobe fitting of a real [actress / actor] in real clothes, cinematic live-action realism, natural skin texture with visible pores, subtle photographic grain. [Age and build.] [The hair sentence.] [She / He] wears [the outfit, garment by garment]. Every material reads as real [materials] with visible stitching and [its finish]. [The palette sentence.] [She / He] stands straight in a relaxed, neutral pose with natural adult proportions, the waist at the middle of the figure, arms loose at the sides; every hand is empty and relaxed. Left panel: the front of the outfit from the neck down to the footwear, natural proportions, the head above the crop, showing [the front: fit, closures, textures, wear]. Centre panel: a full-length rear view from head to footwear, showing [the back of the hair and of every garment]. Right panel: one large head-and-shoulders portrait with the whole head inside the frame and clear space above it, the same face as the first attached reference image, [the hair as styled], [what shows at the neck and shoulders], calm and neutral, eyes to the camera. Exactly one visible face across the sheet, in the right panel only. The garments, materials, colours, hardware and footwear stay identical across all three views.
```
Aturan untuk sheet:
- Fit natural. Jangan pernah menulis baggy/loose/oversized.
- Kain matte. Warna muted: tanpa neon, vivid, hot, royal.
- Warna garmen ditulis dalam KAPITAL.
- Wajah tidak pernah dideskripsikan dengan kata.

**Template — Lokasi:**
- Satu paragraf bahasa Mandarin, 350–600 karakter (maksimal 650).
- Dibuka `电影剧照，` dan ditutup verbatim `画面中没有任何人，没有人影。`.
- Isi berurutan:
  1. film look (seberapa gelap, porsi bayangan, sumber kunci beserta warnanya)
  2. tempat beserta semua item `map` (material, warna, posisi) dan semua pintu (tertutup)
  3. kamera: wide establishing setinggi mata
  4. lampu tempat itu yang menyala
- Ruang sempit digambar sekitar 2× lebih lebar dan 1,5× lebih dalam. Lebar dan dalam ditulis dalam meter.

**Template — Reverse view (edit):**
- Dibuka dengan menamai "the attached reference image".
- Kalimat reverse:
```
Show this same place from its opposite side: the camera now stands at the far side of what this picture shows, at the same height, facing back toward where this camera stood.
```
- Ditutup verbatim:
```
Everything else stays exactly as in the attached reference image; no people anywhere, the place stands empty.
```

**Template — Clip prompt (urutan 12 bagian):**
1. Sound line
2. Style line (+ kalimat cahaya scene, disalin persis di setiap klip scene itu)
3. Look line
4. Reference lines + `Continuity:`
5. `In frame only:` + geografi, diakhiri `Eyelines never at the camera.`
6. Opening state
7. Speech budgets
8. Intention sentences
9. Pace line
10. Shot lines `S1 0.0-2.5s · size, camera, height, movement · action`
11. Audio
12. Restrictions

Batas panjang:
- Total maksimal 20.000 karakter, target ≤13.300.
- Shot line ≤55 kata. Reference line ≤35 kata. Cast line beserta geografi ≤170 kata.
- Jangan pernah menulis `@tag`, `<<<` atau `[[`. Sebut gambar hanya sebagai "image reference N".

Contoh lengkap 13 detik (VERBATIM):
```text
STRICT RULE: Absolutely no music, only diegetic sounds.
Realism cinematic, real skin with pores and small marks, natural eyes, people and set lit only by this place's named sources: the tall window behind the sink, daylight falling across the counter onto the faces from one side, the hallway dark; soft contrast, muted warm palette; still, clear air.
Framed on the rule of thirds, with a light anamorphic lens character: softly oval out-of-focus highlights in the background, and a fine 35mm film grain.
Image reference 1 (location Kitchen): the Kitchen 100% as in the reference.
Image reference 2 (character Mira): Mira, face, hair, body and clothes 100% as in the reference.
Image reference 3 (character Daniel): Daniel, face, hair, body and clothes 100% as in the reference.
Image reference 4 (prop Letter): the Letter 100% as in the reference.
Continuity: Mira is clean and unchanged from the reference, with no stain, mark or damage; Daniel is clean and unchanged from the reference, with no stain, mark or damage.
In frame only: Mira and Daniel. The counter near, the window behind it. Mira at the counter's near side, screen left; Daniel at its far side, screen right, an arm's length across it. Eyelines never at the camera.
Opening: Mira mid-stride toward the counter, the letter in her hand; Daniel standing at the sink, three steps from her.
Mira speaks aloud 2 times between 1.6s and 10.3s and never again; silent before 1.6s and from 10.3s to the end.
Daniel speaks aloud 1 time between 3.7s and 6.0s and never again; silent before 3.7s and from 6.0s to the end.
Mira is out to make Daniel own the signature; once he admits it she presses for the whole truth, with grit.
Daniel is out to slow her down; once the letter lands he decides to face it, with resilience.
Pace: tight and pressing; every shot opens in motion, a beat only where a line lands.
S1 0.0-1.5s · medium_wide, from the near end of the counter looking along it, eye level, slow push-in · Mira, full length near left, strides to the counter, the letter in her hand; Daniel, middle right, turns from the sink to face her; the window behind him.
S2 1.5-3.6s · close, cut at the collarbones, three-quarter from across the counter, slightly low, handheld · Mira plants her free hand on the counter and lifts the letter into frame; her voice begins at 1.6s; her look passing right of the lens, level; only the dark hallway behind her.
S3 3.6-6.1s · close, cut at the collarbones, three-quarter from Mira's side, slightly high, handheld · Daniel steps in to the counter's far edge, both hands closing on it; his voice begins at 3.7s; his look passing left of the lens, level; only the window behind him.
S4 6.1-7.6s · insert, from above the counter, high, static · Mira's hand comes in from the left and drops the letter on the counter; it lands at 6.9s and slides a hand's width right; her fingers open and lift away.
S5 7.6-10.4s · extreme_close, brows to lips, profile from the window side, slightly low, slow push-in · Mira leans in over the counter; her voice begins at 7.7s and ends at 10.3s; her look going off the right edge, level; the dark hallway soft behind her.
S6 10.4-13.0s · close, cut at the collarbones, from the front, slightly high, slow push-in · Daniel's eyes go down to the letter on the counter and stay there, his jaw sets, his hands flatten either side of it; only the window behind him.
All speech is in English. Only the words inside double quotation marks are ever spoken aloud; every voice direction and every other word of this text stays silent.
S2 (1.6-3.5s) Mira to Daniel, a woman's voice of about 30, a low clear alto, tight and quiet: "You signed it. Without me."
S3 (3.7-6.0s) Daniel to Mira, a man's voice of about 35, a warm baritone, careful and low: "I was going to tell you tonight."
S5 (7.7-10.3s) Mira to Daniel, hard and close: "Then tell me. Who gets the house?"
No speech in S1, S4, S6.
Restrictions:
- No music of any kind: no score, no soundtrack, no background music, no melody, no drone, no pad, no sting, no swell.
- No added sound effects: no whoosh, no boom, no impact hit, no riser.
- Only diegetic sound: the characters' voices and the natural sounds of this place.
- No words but the quoted lines, each only inside its own Audio window; outside them no one on screen speaks, whispers or mouths a word.
```

**Kesalahan yang dilarang (Risky patterns)**

| Pola | Masalah | Perbaikan |
|---|---|---|
| Late contact | Kontak (pukulan, tangkapan, jatuh) di shot di bawah 2 detik atau di 2 detik terakhir | Beri shot sendiri ≥1,5 detik |
| Hidden holder | Yang memegang tidak terlihat | Bingkai kedua tubuh, sebut tangan siapa memegang apa |
| Impossible eyeline | Orang yang dilihat ada di belakang wajah atau di sisi lensa | Putar wajah three-quarter, taruh lawan bicara di luar frame pada sisi arah mata |
| Crowded short shot | Banyak aksi di shot pendek | Maksimal 2 aksi per shot |
| State change with no beat | Kostum, prop atau luka berubah tanpa shot yang menunjukkannya | Satu shot menunjukkan perubahan, semua shot berikutnya mempertahankannya |
| Undescribed prop | Aksi bergantung pada prop yang tak pernah dideskripsikan | Lampirkan referensinya, atau sebut sekali dengan frasa lengkap |
| Reference conflict | State tambahan di samping "100% as in the reference" | Masukkan state ke reference line, atau ubah shot |
| Frozen shot | Kamera statis dan pose diam | "holds still" dilarang |

Juga dilarang:
- Teks on-screen.
- Mengutip dialog di shot line.
- Catatan delivery yang berbagi kata dengan dialognya.
- Slow-mo di bawah dialog.

---

## 3. Drama Ads (`/drama-ads`)

**Kapan dipakai:** micro-drama iklan dari Ads Studio. Satu film, tanpa episode, dengan produk atau brand dalam cerita.

**Beda utama dari Short Drama (Raw: `drama-ads__clips.md`, `drama-ads__pictures.md`)**
- **Video:**
  - `seedance_2_5`, `mode: "omni_reference"`, 4–30 detik, `generate_audio: true`, `bitrate_mode: "high"`.
  - Draft: `resolution: "480p"`, `draft: true`.
  - Final: request draft yang persis sama, hanya diubah `draft: false`, `draft_job_id` dan `resolution: "1080p"`. Alternatif: 720p langsung.
  - Maksimal 30 image references.
- **Sheet:** `seedream_v5_pro` (16:9, 2k, `is_inpaint: false`, `remove_bg: false`). Face dan flat-lay tetap `soul_2`.
- **`same_face_as`:** dua profil berbagi wajah persis (kembar, tahap transformasi tubuh). Face kedua tidak digenerate; face donor menjadi referensi pertama sheet.
- **Extend opt-in:**
  - Default: klip `omni_reference` independen, dirender paralel.
  - `extends` = `mode: "video_extension"`, `extension_mode: "forward"`, +25% biaya, menunggu serial. Hanya untuk gerak kontinu tanpa potongan.
  - Parent di atas 30 detik tidak pernah dilanjutkan.
  - Tetap: "Never use a start frame or an end frame."
- **Tambahan cast line:**
  - `to_camera` (bicara ke kamera, menggantikan "Eyelines never at the camera.").
  - `blocking`: `Blocking in viewer coordinates (camera on the <side> side, these screen sides hold across cuts and nobody crosses the frame): …`.
  - Geografi harus cocok dengan landmark kiri/kanan di gambar lokasi, diulang verbatim di setiap klip di tempat itu.
  - Speech budget memisahkan VO (`"vo": true`) dari bicara langsung.
- **Shot line, tambahan larangan:**
  - Senyum yang dinegasi ("smile fades")
  - Kata kulit plastik ("porcelain/glowing skin")
  - Ganti baju di tengah shot
  - Bicara serempak
  - Cermin
  - Rantai "and then"
- **Audio line `No speech in …`:** hanya shot yang tidak tumpang tindih dengan jendela audio mana pun.

Template face, flat-lay, sheet, lokasi dan clip identik dengan Short Drama, kecuali perbedaan di atas.

---

## 4. Shorts (`/shorts`, Shorts Studio)

**Kapan dipakai:**
- Reel presenter atau talking-head vertikal: host generatif, atau rekaman pengguna sendiri (own-recording mode, 1–10 video).
- `/shorts/<slug>` = preset gaya yang dipublikasikan.

**Urutan langkah (Raw: `shorts.md`, `shorts__*.md`)**
1. Resolve brief.
2. Host dan lokasi:
   - Casting: `soul_cinematic`, 4 kandidat.
   - Ruangan: `soul_cinematic`.
   - Mode Wan memakai identity sheet.
3. Script dan plan (`planning_wpm`, N = 210 wpm).
4. Generate takes (`generate_video_batch`, ≤12 request per call):
   - `seedance_2_5`, 1080p, `mode: "omni_reference"`, `generate_audio: true`, `bitrate_mode: "high"`.
   - Wan/Basic: `wan3_0_prime`, 720p, `enable_thinking: true`, tanpa mode, bitrate atau draft.
   - Satu model untuk seluruh reel.
5. Ukur, musik, cutouts.
6. Compose dan render.
7. Review dan deliver.

**Durasi take:** `duration = max(4, round(60 × W / N + P))`.
- W = jumlah kata yang diucapkan, N = `planning_wpm`, P = detik jeda diam yang disengaja.
- Di atas 30 detik, take dipecah di batas kalimat. Jangan clamp atau pad.

**Konsistensi:**
- `@Image1` = identitas dan wardrobe. `@Image2` = lokasi. `@Image3` = objek cerita. `@Audio1` = identitas suara.
- Satu take per shot.
- Jangan pernah mendeskripsikan wajah, usia, build atau etnis presenter.
- Bagian bawah tubuh yang tidak terlihat di foto dipilih sekali, lalu ditulis dengan kata-kata yang sama di setiap take.

**Template — Reference roles (VERBATIM)**
```text
@Image1 defines the presenter's identity and wardrobe only. Its background and
pose are not the scene. @Image2 defines the location: its space, furniture,
materials and light. It is a place, not a fixed camera position; the shot below
sets the camera and the presenter's position in it.
```
Jika `@Image1` adalah sheet: `It is a sheet of several views of one person; its layout, background and poses are not the scene.`

Objek: `@Image3 is the <object>. Keep it exactly the same object.`

Suara: `@Audio1 supplies voice identity only: timbre and accent. Do not reuse its words, timing or delivery.`

Supplied video:
```text
@Video1 is the reference of the character, voice and location. Preserve the wardrobe,
the location and its light. It is not a fixed camera position; the shot below sets the
camera and the presenter's position in that location.
```
Audio-first:
```text
@Audio1 is this take's spoken performance reference: voice, exact words,
delivery, pace and pauses. Generate the presenter's audible speech and
synchronized mouth movements following this performance. Speak the line once,
without rewriting or repeating words. The visual references define identity
and location only.
```
Audio block:
```text
Audio: Generate only the presenter's clean, close-miked speaking voice. Use reference
audio for voice identity only. Keep the background silent. No music, score, instrumental
bed, ambient sounds, sound effects or other voices. Do not carry over background audio
from the references.
```
Urutan prompt:
1. Reference roles
2. Blok Audio, Delivery, Body, Light
3. Satu shot take dengan setup kamera dan dialog persis

**Kesalahan yang dilarang:**
- Menghilangkan field. Default-nya 720p, 5 detik, 16:9.
- Spasi di `@Image 1`.
- Menulis ulang prompt yang sudah terkirim. Perubahan berarti request baru.
- Mencampur model dalam satu reel.
- Musik atau ambience dalam take. Semua take kering; suara ditambahkan saat edit.

---

## 5. Faceless Video (`/faceless-video`)

**Kapan dipakai:** video bernarasi AI tanpa wajah. Contoh: explainer, sejarah, cerita personal atau filosofis, lagu anak, kids talking characters.

**Urutan langkah (Raw: `faceless-video.md`, `faceless-video__prompts.md`, `__picture-flow.md`, `__vo_and_captions.md`)**
- Phase 0: intake, satu kali, urutan tetap.
- Phase 1: style anchor.
  - Style formula 80–100 kata, ditempel byte-identik di semua prompt.
  - Style key: `seedream_5_5`, 1k.
- Phase 2: asset roster, wajib.
  - Karakter: 2:3, 1k, background warna solid.
  - Lokasi: aspek terpilih, kosong, satu anchor object.
  - Prop: 1:1.
  - Semua memakai `seedream_5_5`, dengan style key sebagai `image_references`.
- Phase 3: script dan block plan. VO 20–23 kata per blok.
- Phase 4: blok video.
  - `minimax_h3`, `duration: 10`, `resolution: "2K"`, hanya 16:9 atau 9:16.
  - Medias berurutan lokasi → karakter → prop, maksimal 7 referensi.
- Phase 5: voiceover. Muat `narration`, ElevenLabs `text2speech_v2`, jangan improvisasi TTS.
- Phase 6: assemble clean master (satu command assembler).
- Phase 7: caption, hanya jika diminta.
- Phase 8: tidak ada upscale otomatis.
- Phase 8b: thumbnail, hanya jika diminta.
- Phase 9: deliver.
- Mode stills (slides): `seedream_5_5`, `seed_audio`, `build_scene_timeline.py`, `assemble_slides.sh`.

**Template — Blok 10 detik, 5 hard cut (VERBATIM)**
```
Style: {STYLE}; {MOTION} — the visual style is EXACTLY as in the reference images, same rendering, same surface treatment.
PALETTE LOCK: use ONLY the colors and the background treatment of the reference images ({e.g. flat off-white/clean webcomic background}). Do NOT introduce any new or foreign colors, no colored/gradient/painted backgrounds that aren't in the references, no recoloring of characters or objects.
A single 10-second scene of FIVE hard-cut shots. Do NOT open the video on any reference image or show a sheet/swatch — stage everything fresh, matching characters, room, colors and background to their references. Characters only emote and gesture, they do NOT talk. Motion starts on frame 1 (no opening freeze).
REFERENCES (look, identity, palette): @Image1 = LOCATION ({desc}). @Image2 = {CHARACTER A} ({desc}). @Image3 = {CHARACTER B}. @Image4 = {PROP}.
SHOT 1 — 0.0s to 2.0s — {SIZE+ANGLE}: {beat}.
HARD CUT.
SHOT 2 — 2.0s to 4.0s — {DIFFERENT SIZE+ANGLE}: {beat}.
HARD CUT.
SHOT 3 — 4.0s to 6.0s — {DIFFERENT SIZE+ANGLE}: {beat}.
HARD CUT.
SHOT 4 — 6.0s to 8.0s — {DIFFERENT SIZE+ANGLE}: {beat}.
HARD CUT.
SHOT 5 — 8.0s to 10.0s — {DIFFERENT SIZE+ANGLE}: {payoff}.
Five hard-cut shots at 2.0s, 4.0s, 6.0s and 8.0s, no dissolves, no fades. {MOTION}, continuous motion within each shot, never freezes.
AUDIO: {diegetic SFX only} — no voice, no narration, no music.
NEGATIVE: opening on a reference image, a sheet/swatch or a static first frame, leading freeze, dissolves or fades, NEW or foreign colors, colored/gradient/painted background not in the references, recolored characters, style drift, extra people, cloned characters, characters talking, lip-sync, on-screen text, captions, photorealism{2D-ONLY: , 3D render}, watermark.
```

**Token `{MOTION}`:**
- 2D datar: `simple limited animation on twos`.
- Dimensional: `smooth simple handcrafted motion, subtle stop-motion feel`. Untuk gaya ini, hapus `3D render` dari NEGATIVE.

**Template aset:**
- Karakter: `Full-body character centered on a plain flat solid-color background, in THIS EXACT style: {STYLE}. Character: {desc — distinctive, readable silhouette}. No text, no watermark.`
- Lokasi: `{interior/exterior} … in THIS EXACT style: {STYLE}. {key furnishings + ONE named anchor object with a position}. Empty room — no people, no characters, no figures. Wide establishing. No text, no watermark.`

**Aturan shot dan konsistensi:**
- Sekitar 2 detik per shot adalah HUKUM. Tidak ada shot di atas 2,5 detik.
- Blok anak: 4 cut × 2,5 detik.
- Ganti ukuran dan sudut di setiap cut.
- OTS hanya jika bahu karakter yang diberi nama benar-benar terlihat. Tanpa karakter itu, model menciptakan orang.
- Hanya blok pertama di lokasi baru yang boleh dibuka dengan establishing WIDE.
- Maksimal 2 blok berurutan per lokasi.
- Setiap blok punya minimal satu impact beat yang di-echo di AUDIO.

**Dilarang:**
- Karakter berbicara atau lip-sync di blok.
- Teks on-screen.
- Fotorealisme.
- Membuka video pada gambar referensi.
- Membuat ulang style formula. House style memakai formula pinned verbatim.

---

## 6. Content Factory (`/content-factory`)

**Kapan dipakai:**
- What-if shorts 9:16, sekitar 60 detik, "what if…".
- Setiap frame digambar dengan kode (Higgsedit) di `sandbox_exec`. Satu-satunya panggilan berbayar adalah VO ElevenLabs v4.

**Langkah:**
1. `/content-factory` tanpa apa pun → `get_presets({"source":"what_if"})` lalu berhenti.
2. Jika ada topik, langsung buat:
   - `what-if-reference`: pelajari video referensi.
   - Tulis cerita dalam format dan pacing referensi, tanpa menyalin kata, premis atau karakternya.
   - `what-if-voiceover`: satu take.
   - `higgsedit`: build, render, loudness.
   - `glsl-3d`: hanya jika referensinya 3D.

**Konsistensi seri:** desain look sekali (karakter, palet, font). Suara narator dan `stability` sama untuk seluruh seri. Episode dibuat satu per satu, berurutan.

**Dilarang:**
- Generate gambar atau video untuk format ini.
- Mengambil referensi dan meminta voice dalam step yang sama.
- Me-re-voice episode yang sudah lolos.

---

## 7. Video Montage (`/video-montage`)

**Kapan dipakai:**
- Merakit klip yang sudah ada menjadi video jadi.
- Mengganti soundtrack.
- Burn atau restyle caption ucapan. Workflow ini pemilik semua transkripsi, alignment dan burn subtitle.

**Langkah:**
1. Probe setiap sumber dengan ffprobe.
2. Concat manifest berurutan dengan stream copy jika codec, dimensi, fps dan audio sama. Normalisasi hanya yang perlu.
3. Default hard cut. Transisi hanya jika diminta.
4. Musik: pertahankan ucapan, duck dan trim ke edit. Jangan menambah musik yang tidak diminta.
5. Caption setelah edit bersih: transkripsi audio aktual, verifikasi kata, burn, lalu inspeksi hasil encode.
6. Upload slot dipesan sebelum `sandbox_exec` yang memproduksi file. PUT, lalu `media_confirm`.

**Dilarang:**
- Mengklaim assembly sukses hanya dari exit code. Verifikasi durasi, stream, frame pertama dan terakhir, dan setiap sambungan.
- Menata ulang klip saat hanya diminta caption.
- Memperlakukan permintaan terjemahan teks sebagai render.

---

## 8. Video Editing (`/video-editing`, Higgsedit native)

**Kapan dipakai:** edit footage atau motion graphics berbasis file yang menghasilkan project Higgsedit native: layout, teks animasi, shader GLSL, overlay, title card.
- Bukan untuk generate footage, transkripsi, atau caption biasa (itu video-montage).

**Langkah:**
- Higgsedit CLI v0.14.0 (pinned). API: `project()`, `p.add()`, `p.cut()`, `p.compose()`.
- Satu `sandbox_exec` memuat semuanya: download input, buat project, render, verifikasi, dan PUT. Setelah itu `media_confirm`.
- Referensi: `shot-blueprints`, `motion-language`, `title-animation`, `caption-systems`, `failure-modes`, `animation-contract`, dll.

**Dilarang:**
- Menginstal atau mengganti runtime saat versi tidak cocok. Laporkan mismatch.
- Memakai React/DOM/HTML scene.
- Mengoper path sandbox ke tool upload.

---

## 9. Genjutsu (`/genjutsu`)

**Kapan dipakai:**
- Memilih preset Genjutsu.
- Menerapkan Genjutsu Style ke video pengguna.
- Menganimasikan karakter AI Influencer.
- Recreate, motion transfer, atau mengganti subjek atau objek di video.

**Jalur:**
- **`/genjutsu` polos:** `get_presets({source:"genjutsu",category:"genjutsu"})` lalu berhenti. Untuk trending: `category:"genjutsu-trending"`.
- **Style (redraw tiap frame, gerak tetap):**
  - `category:"genjutsu-styles"`.
  - Video 4–30 detik, maksimal 5 gambar referensi.
  - Quote via `get_presets`. `execute_preset` hanya jika pengguna meminta.
- **Direct:** `generate_video`.
  - Copy motion, gerakan, tarian atau kamera → `hf_mult_motion_control`.
  - Replace objek, produk, garmen atau karakter → `hf_mult_replace_object`.
  - `medias`: gambar referensi `role: "image"` + tepat satu video `role: "video"`.

**Konsistensi:**
- Wajah, kostum dan komposisi berasal dari media.
- Prompt maksimal 2 kalimat / 40 kata.
- Klip sumber minimal 4 detik. Klip di atas 30 detik dipotong.
- Referensi karakter maksimal 5.

**Dilarang:**
- `genjutsu` dipakai sebagai model ID.
- Memakai karakter dari contoh katalog sebagai referensi pengguna.
- Execute dua kali.
- Menganggap membuka gallery sebagai izin generate.

---

## 10. 3D Jutsu (`/3d-jutsu`)

**Kapan dipakai:**
- Scene 3D hosted (bpy via `scene_builder_3d_*`). Gratis untuk dibangun; hanya render-ke-AI yang berbayar.
- Sudut kamera baru dari satu lokasi yang diberikan → muat dulu `/3d-jutsu/references/location-new-angles`.

**Langkah:**
1. Tentukan rute satu kali. Pilihannya:
   - hosted (default gratis)
   - Blender Studio (GPU sewaan, `/gpu`)
   - Blender lokal (`/scene-builder`)
2. Pilih atau buat project. Satu kali create; list dulu sebelum retry.
3. Loop guard `revision` + `sceneSequence`.
4. Rekonstruksi penampilan lokasi: Seedream 5.5, utamakan `scene_builder_3d_generate_angles`.

**Dilarang:**
- Membuat project hosted saat pengguna memilih Blender Studio.
- Mengimpor mesh hasil generate ke scene hosted (hanya aset katalog).
- Kritik gambar saja dianggap izin kerja scene.

---

## 11. Character Sheet (`/character-sheet`)

**Kapan dipakai:** character sheet, model sheet, turnaround, atau referensi multi-view yang konsisten. Bisa berdiri sendiri, atau sebagai tahap casting di dalam workflow lain. Di dalam workflow lain ia menggantikan tahap casting induk, dan aturan induk yang lebih ketat menang.

**Langkah (Raw: `character-sheet.md`, plus semua gaya di `character-sheet__<style>-*.md`)**
1. Style.
2. Casting read.
3. Tulis prompt sebagai "writer" terpisah:
   - Input JSON: `image`, `style`, `aspectRatio`, `spicy`, `subject`, `look`, `images`, `notes`, `retry`, `childAge`, `face`.
   - Output `{"output":"<prompt>"}`. Output kosong berarti ditolak.
4. Rute:
   - **Outfit route** (Realism, Romcom, K-Drama, 90s): face → outfit flat-lay → sheet → look sheets.
   - **Face-and-sheet route** (Coming of Age, Dark Academia).
   - **Drawn route** (Anime, 2.5D, Furry, Classic 3D, Painterly 3D, CGI, Noir 3D, Classic 2D, Painterly 2D): sheet dari teks saja. Look memakai Variation mode dengan sheet terpilih.
   - **Photo route:** foto pengguna sebagai wajah.
5. Model:
   - Face Realism, 90s, Coming of Age: `soul_2` 3:4.
   - Sheet dan look sheet Realism (termasuk dari foto): `gpt_image_2_6` 16:9 2K.
   - Lainnya: `seedream_5_5` 2K. Face, edit wajah dan outfit 3:4. Sheet 16:9.
6. Stop untuk persetujuan tiga kali: setelah cast, setelah tiap face, setelah sheet.
7. Satu wajah per sheet, untuk rute non-drawn. Jika gagal, retry satu kali.

**Aturan konsistensi inti (semua gaya)**
- Face image = satu-satunya sumber wajah. Outfit image = sumber pakaian.
- **Wajah dan kepala bare di semua view:** tanpa topi, kacamata atau masker; klip menambahkannya nanti. Klip rambut, pita dan tiara yang memang bagian karakter boleh.
- Tangan kosong, kecuali senjata yang dibawa look (tidak pernah dengan `childAge`).
- Look baru selalu dibuat di atas gambar pertama pada level yang sama. Level spicy bukan look.
- **Body through the clothes:**
  - Area tertutup ditulis lewat garmennya.
  - Build ditulis dengan kata sumber dan tidak pernah diintensifkan.
  - Tidak ada daftar otot, six-pack atau abs.
  - Setiap atasan menyatakan panjang lengan dan penutupan depan, sama di semua view.
- **Usia:**
  - Tanpa `childAge`, semua karakter tampil 18+.
  - Kata-kata youth dilarang, bahkan dalam negasi.
  - Minor, peran sekolah dan youth yang tidak pasti selalu Basic.
  - Skala bust berhenti di full/fuller/generous.
- Tidak ada nama orang, film, studio atau brand.

**Anchor verbatim per gaya (contoh 2.5D, Raw: `character-sheet__painted_25d-sheet.txt.md`)**
```
Paint in hand-painted digital gouache, constructing every rounded form from a few broad, flat-edged brush shapes of local colour. Shape each head and body with a few long contour runs and one or two firmer corners where cranium, facial mask, neck and torso meet. Inside, lay one large light shape, overlap a halftone shape along the turn, then place a darker shadow shape beyond it, each stroke following the direction the surface wraps. On a gentle turn, pull the halftone shape into its neighbour so the edge merges; at a sharp turn or overlap, keep the cut edge of the nearer shape crisp. Each face is built the same way but stays fully lit: a front plane and a slightly deeper, warmer side plane meet along one cut edge that blends away where the form continues. Features are small shaped strokes set inside those masses; lids wrap rounded eyes with a clear iris and pupil. Keep brush shapes proportional to each form. The enlarged portrait shares this one painted construction with the small full figures.
```
```
Light: one broad, soft, even white light from the front lighting the whole figure and face, at most a thin pale rim along the silhouette, small soft contact shadows, the same on every view.
```
```
Right third of the sheet: a large face-dominant portrait whose crown-to-chin height is about three fifths to two thirds of the sheet height, its complete hair and any headwear or head appendages inside a slim top margin, the face itself dominating this area with large, clearly readable features, and below the chin only the neck and the top of the shoulders, continuing down to the bottom edge of the sheet.
```

**Painterly 2D — opening wajib (VERBATIM):**
```
Graphic brush-and-paper character model sheet: an airy illustration of broad flat-brush passes, sparse fragments of a fine dark line and visible warm off-white paper, the figure built as clean hard-edged cut shapes in flat matte local colour with broad coloured shadow strokes, translucent overlaps and dry-brush endings, paper gaps completing some edges, large graphic eyes and economical features; no gloss, gradient, 3D shading, photorealism or anime cel shading.
```

**Painterly 3D — layout template (VERBATIM):**
```
Character reference sheet, a single [RATIO] image showing three views of the same character side by side on one plain light warm-grey painted backdrop. Left: full-body front three-quarter view, head to feet fully visible. Middle: full-body rear three-quarter view, head to feet, the back of the hair and garments clearly shown. Right column: a large, strictly frontal head-and-shoulders portrait, face straight on and symmetrical, eyes looking directly at the viewer, the bust cropped by the bottom edge of the image so it fills its whole column with no empty space below. Both full-body figures at the same scale on one ground line with soft painted contact shadows, in a neutral relaxed standing pose, arms at the sides, hands relaxed and open. Identical body, face, hair, garments, local colours and lighting in all three views. No text, labels, captions, numbers, colour swatches, borders or logos.
```
Penutup Painterly 3D: `One finished sheet of the same character, consistent in all three views.`

Background tiap gaya: 2.5D putih #FFFFFF; Painterly 2D kertas off-white hangat; Painterly 3D abu-abu hangat; Realism abu-abu muda.

**Dilarang:**
- Memendekkan atau menulis ulang teks writer gaya.
- Menulis prompt tanpa memuat teks gaya itu.
- Mereplikasi orang nyata atau IP.
- Mendeskripsikan wajah dengan kata saat face image ada.
- Memakai kata pengecualian ("no hat") yang justru memasukkan objek itu ke gambar.

---

## 12. Monsters (`/monsters`)

**Kapan dipakai:** monster, creature, alien, undead, hybrid, chimera, ras dark-fantasy, atau "turn me into a monster". Juga robot, kendaraan, bangunan dan lokasi studio Monsters.

**Langkah:**
- Engine `scripts/monsters.mjs` di sandbox memutuskan semuanya: prompt, model, parameter, urutan referensi, sampel material dan harga.
- Agen hanya:
  1. menerjemahkan permintaan menjadi `choices.json`
  2. menjalankan output engine persis lewat `generate_image_batch`
  3. berbicara dengan pengguna
- Urutan: grey sculpt → foto sampel material nyata → variasi / material baru / 3D.
- Baca `driver.md` dulu, lalu `choices.md`, `pictures.md`, `after.md` saat langkahnya tiba.

**Dilarang:**
- Menulis atau mengubah prompt, model, parameter atau urutan referensi.
- Generate sesuatu yang tidak dicetak engine.
- Retry otomatis.

---

## 13. Photo to 3D Model (`/photo-to-3d-model`)

**Kapan dipakai:** foto objek, produk atau karakter menjadi GLB bertekstur sesuai penggunaan. Untuk "build it in Blender", modelkan di Blender saja.

**Langkah:**
1. Satu objek per model. Penggunaan default web/AR. Sebaiknya 2–4 foto.
2. `remove_background` untuk latar yang ramai.
3. Model:
   - Default: `meshy_v7_image_to_3d`.
   - Multi-foto, detail maksimal, atau creature yang kena nsfw Meshy: `hunyuan3d_v3_image_to_3d`.
   - Tripo hanya jika diminta.
4. Field polygon per provider:

| Provider | Field |
|---|---|
| Meshy | `target_polycount` |
| Hunyuan | `face_count`, minimal 40.000 |
| Tripo | `face_limit` |

Field yang salah provider dibuang diam-diam, dan hasilnya tanpa batas polygon.

5. Budget:

| Penggunaan | Triangles |
|---|---|
| Game hero | 10k–30k |
| Prop / mobile | 2k–8k |
| Web/AR | 30k–50k |
| Print | 200k+ |
| Render | 100k–500k |

---

## 14. Dubbing (`/dubbing`)

**Kapan dipakai:** redub video jadi (film AI, anime, drama, iklan) dengan Seed Audio 1.5. Bisa cast baru atau speaker asli, dengan terjemahan opsional. Musik dan efek asli tetap.

**Langkah (Raw: `dubbing.md`)**
- Prep: transkripsi dan diff terhadap naskah. Yang dipakai adalah baris seperti yang diucapkan di video.
- A1: sampel suara ≥5 detik per karakter (`voice_ref.py`).
  - Part ≤34 detik. Video lebih panjang dipotong ≤20 detik di jeda.
  - `spec.json` dengan handle `@AudioN`.
- A2: dua take per part sebagai dua request (`batch_size: 1` masing-masing). Maksimal 3 part (6 request) per `generate_audio_batch`.
- A3: trim, split, `separate_stems`.
- A4: pilih berdasarkan pengukuran (kata dan sinkron bibir).
- A5: voices.
- A6: mix. Gate A, dip, master, gate B.

**Template suara (VERBATIM):**
```
exactly the voice of @AudioN: the same timbre, pitch, accent and the same manner of speaking: this character's own rhythm, intonation and mannerisms as in @AudioN.
```
Untuk 3 sampel atau lebih: `exactly the voice of @AudioN: same timbre, pitch and manner of speaking.`

Requirements:
- Dibuka `Microphone recording: close, dry, clean dialogue.`
- Ditutup `No music.`

**Aturan mix:**
- Bed turun hanya sejauh perlu agar ≥8 dB di bawah dialog, maksimal 6 dB.
- Kurva cosine, maksimal 10 dB/s.
- Master -14 LUFS / -1 dBTP.

**Dilarang:**
- Sampel 0,3–3 detik (semua take gagal).
- `batch_size 2`.
- Suara yang didesain lewat prompt untuk karakter yang suaranya ingin dipertahankan (suara drift).
- Room-fill yang di-loop.
- Musik dari Seed.

---

## 15. SFX (`/sfx`)

**Kapan dipakai:** sound design untuk video yang sudah ada: efek suara, foley, whoosh dan impact di frame-nya, dicampur dengan audio asli.

**Langkah:**
1. Intake. Loudness platform: YouTube/IG/FB -14 LUFS, TikTok -12 LUFS, true peak -1 dBTP.
2. Cue map. Cut detection dan `video_analysis_create`, lalu `cues.json` dengan `why` per cue.
3. Library Epidemic dulu (`search_sound_effects`, `download_sound_effect`, `quality: "high"`). Generate hanya yang tidak ada.
4. `mix_sfx.py plan.json`:
   - Setiap hit tepat di frame kontak, tidak pernah lebih awal.
   - Tangga level: hero -2…-4 dB, detail -12…-18 dB, ambience -18…-24 dB.
   - Dengan ucapan: efek 17–23 dB di bawah suara.
5. Cek: ±1 LU, peak ≤ -1 dBTP, coverage.

**Dilarang:**
- Suara pada potongan biasa.
- Menggandakan suara yang sudah ada di video.
- Semua hit di level yang sama.
- Hero yang hanya frekuensi rendah.

---

## 16. Higgsfield Enhance Video (`/higgsfield-enhance-video`)

**Kapan dipakai:** upscale/enhance 1:1 sampai 1080p. Permintaan yang menyebut nama ini tidak pernah pergi ke `upscale_video`.

**Langkah:**
1. `prep.py`:
   - Sisi pendek ≥720 px (Lanczos).
   - Part sekitar 15 detik.
   - Contact sheet, cuts, transkrip.
2. Tulis blok 1:1 per part (VIDEO/LOOK, SHOTS, DIALOGUE, TEXT, SOUND) sesuai `brief.md`. Maksimal sekitar 1.650 karakter.
3. `build_prompt.py`: header + blok. Peringatan muncul di atas 2.900 karakter; pendekkan blok, jangan header.
4. Upload. Lalu `generate_video_batch`:
   - `kling4_0`, `mode: "video-edit"`, `resolution: "1080p"`
   - `duration` = panjang part
   - `medias: [{"role":"video_references", ...}]`
5. `finish.py`: retime, colour match per shot, audio sumber dikembalikan.
6. QA: SSIM, cut ±2 frame. Deliver `final.mp4` dan `compare.mp4`.

**Aturan prompt:**
- Selalu header + blok berwaktu. Jangan pernah "upscale this" saja.
- Deskripsikan apa yang tampak. Look flat/log disebut flat.
- Dialog word-for-word dalam bahasa asli.
- Semua teks yang terbaca dieja persis.
- "no captions or subtitles" bila sumber tidak punya caption.

**Dilarang:**
- Kata grading seperti "cinematic" atau "vivid".
- Menyebut look "soft/hazy".
- Brand kamera, judul film, nama orang nyata.

---

## 17. Use After Effects / Use Blender (setup)

**Kapan dipakai:** `/use-after-effects` atau `/use-blender` adalah permintaan instalasi dan koneksi MCP lokal di komputer pengguna:
- AE: `higgsfield-use-after-effects`
- Blender: `higgsfield-use-blender`, `fnf-blender-mcp@latest`, proses Blender background tanpa add-on

**Langkah:**
1. Cek tool yang sudah ada.
2. Muat `/…/references/installation`, lalu `/…/references/verification`.

Jalankan hanya di shell lokal: Claude Code Local atau Codex lokal. Tidak bisa di sandbox cloud atau `sandbox_exec`.

**Dilarang:**
- Membuka gallery preset.
- Generate.
- Menginstal di sandbox lalu mengklaim terhubung.

AE tanpa instalasi lokal: tawarkan box Artcraft (`/gpu/references/artcraft-presets`).

---

## 18. Tabel ringkas: extend vs start/end frame vs per-frame stills

| Workflow | Extend video | Start/end frame | Stills per frame/shot |
|---|---|---|---|
| Short Drama | Default untuk lanjutan scene tanpa time cut (head + 1 link) | **Dilarang** | Tidak; referensi = sheet, lokasi, prop |
| Drama Ads | Opt-in `video_extension` forward, +25% | **Dilarang** | Tidak |
| Katana | Extension dibolehkan (Seedance) | `start_image` di G8 (hanya mengunci frame awal) | Ya untuk look bergaya: keyframe-first, star topology |
| Shorts | Tidak; satu take per shot | `finished_frame` sebagai titik awal, bukan kamera tetap | Tidak |
| Faceless | Tidak; blok 10 detik independen | Tidak | Mode stills: slides `seedream_5_5` |
| Enhance | — (video-edit 1:1) | — | — |

---

## 19. Tabel keputusan: Kasus → workflow → langkah pertama

| Kasus | Workflow | Langkah pertama |
|---|---|---|
| Remix video referensi ke wajah/produk saya, atau edit footage saya sesuai brief | Katana | `get_preset_instructions {preset:"/katana"}` (+ `media` dari blok MEDIA); tanpa input apa pun → katalog Katana |
| Drama pendek multi-episode dengan dialog dan cast tetap | Short Drama | Muat `/short-drama`, onboarding, lalu `plan.json` (stop 1) |
| Iklan micro-drama untuk brand/produk | Drama Ads | Muat `/drama-ads` (`get_drama_ads_config`), plan, lalu draft 480p |
| Reel presenter/talking-head vertikal | Shorts | Muat `/shorts`, resolve brief, casting `soul_cinematic` |
| Reel dari rekaman saya sendiri | Shorts (own-recording) | `/shorts/<slug>` dengan `own_recording: true`, 1–10 video |
| Explainer/sejarah/cerita bernarasi tanpa wajah | Faceless Video | Muat `/faceless-video`, Phase 0 intake, lalu style anchor |
| TikTok "what if…" yang digambar kode | Content Factory | `get_presets {source:"what_if"}` jika tanpa topik; jika ada topik, langsung `what-if-reference` |
| Gabung klip, ganti musik, burn subtitle | Video Montage | Muat `/video-montage`, ffprobe semua sumber |
| Motion graphics atau title card native, project editable | Video Editing | Muat `/video-editing`, cek versi Higgsedit |
| Transfer gerak/tarian ke karakter saya | Genjutsu | `generate_video` model `hf_mult_motion_control` (cek `models_explore` dulu) |
| Ganti objek/baju/karakter di video | Genjutsu | `generate_video` model `hf_mult_replace_object` |
| Restyle video ke gaya Genjutsu | Genjutsu Styles | `get_presets {source:"genjutsu", category:"genjutsu-styles", query}` |
| Scene 3D, set, layout kamera | 3D Jutsu | Tanyakan rute (hosted / Blender Studio / lokal) satu kali |
| Sudut kamera baru dari foto lokasi | 3D Jutsu | Muat `/3d-jutsu/references/location-new-angles` |
| Character sheet atau turnaround konsisten | Character Sheet | Muat `/character-sheet`, pilih style, lalu casting read |
| Monster/creature fotoreal, "turn me into a monster" | Monsters | Muat `/monsters`, baca `driver.md`, lalu jalankan engine |
| GLB dari foto objek | Photo to 3D Model | Intake (penggunaan, jumlah foto), lalu `remove_background` bila perlu |
| Redub/terjemahan suara video jadi | Dubbing | Muat `/dubbing`, transkripsi + diff naskah |
| Tambah SFX/foley ke video | SFX | Intake platform/loudness, lalu cue map |
| Upscale/enhance video 1:1 ke 1080p | Higgsfield Enhance Video | `prep.py` di sandbox |
| Hubungkan After Effects / Blender lokal | Use After Effects / Use Blender | Cek tool lokal, lalu muat `references/installation` |
| Lanjutkan scene dari klip sebelumnya | Short Drama (`extends`) / Drama Ads (`video_extension`) | Tunggu parent lolos cek, lalu kirim link tanpa start/end frame |
| Butuh konsistensi tokoh di gaya anime/kartun dalam remix | Katana stills | S1 keyframe `gpt_image_2_6_flare`, lalu semua still memakai keyframe sebagai `@image1` |
