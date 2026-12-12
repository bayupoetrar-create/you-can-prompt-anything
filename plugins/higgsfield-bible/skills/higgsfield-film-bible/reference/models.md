# Bab 04 — Model, Galeri & Komunitas Higgsfield

> Diaudit 12 Desember 2026 lewat Higgsfield MCP, **hanya baca** (tidak ada generate, execute_preset, join kontes, atau pengeluaran kredit).
> Data mentah: the full bible (not included in this repo), `raw/galleries/`, `raw/contests/`, `raw/apps/`.
> Prompt dikutip apa adanya dalam bahasa Inggris.

---

## 0. Ringkasan cepat

- **Model default video = `auto` = Seedance 2.5** (Bytedance): t2v, omni-reference, video edit, video extension, 4–30 dtk, sampai 4K, audio native. Model default gambar = **`auto` = GPT Image 2.6** (Sunburst).
- Katalog: **71 model video, 59 model gambar, 13 model audio, 42 model 3D** (`has_more=false` untuk semua).
- `models_explore get` mengembalikan data yang sama persis dengan item `list` (sudah dicek untuk `seedance_2_5`, `kling4_0`, `soul_2`), jadi file per-model di `raw/models/video/*.json` dan `raw/models/image/*.json` setara dengan hasil `get`.
- **Arena dan Hustle contest tidak tersedia untuk akun ini** (error dari server). Tidak ada prompt Arena yang bisa diambil. Sebagai gantinya, prompt komunitas/produksi paling berharga diambil dari **preset Katana** dan dokumen referensi internal Katana (`/katana/references/examples`, `/katana/references/generation`), yang berisi prompt nyata dan pelajaran yang sudah terverifikasi.
- Galeri **komunitas** Genjutsu (trending/new) dan Isekai (community) **dianonimkan** untuk klien MCP: nama "Community … preset", tanpa judul atau prompt. Pengguna harus memilihnya sendiri di widget.

---

## 1. Panduan memilih model (tugas → model)

### 1.1 Tabel kemampuan model video utama

| Model (id) | Durasi | Resolusi | Start/End frame | Referensi (img/vid/audio) | Edit | Extend | Audio native | Catatan |
|---|---|---|---|---|---|---|---|---|
| **Seedance 2.5** (`auto` / `seedance_2_5`) | 4–30 dtk | 480p (draft) / 720p / 1080p / 4K | Ya (hanya mode `omni_reference`) | img ≤30 (termasuk start/end), vid ≤10, audio ≤10 | `video_edit` | `video_extension` maju/mundur | Ya (default ON) | Draft 480p bisa difinalisasi ≤7 hari via `draft_job_id`; `bitrate_mode` high. AR: auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 |
| Seedance 2.5 Flash (`seedance_2_5_flash`) | 4–30 | 480p/720p | Ya (omni) | img ≤10, vid ≤5, audio ≤5 | Ya | Ya | Ya | Versi cepat/murah |
| Seedance 2.0 (`seedance_2_0`) | 4–15 | 480p–4K | Ya | ≤9 gambar total, vid 2–15 dtk ≤3, audio 2–15 dtk ≤3 (butuh img/vid) | – | – | Ya | Param `genre` (action/horror/comedy/noir/drama/epic), mode std/fast |
| Seedance 2.0 Mini | 4–15 | 480p/720p | Ya | sama dgn 2.0 | – | – | Ya | Budget |
| **Cinema Studio 4.0** (`cinematic_studio_video_4_0`) | 4–30 | 480p–1080p | Ya (omni) | img ≤30, vid ≤10, audio ≤10 | Ya | Ya | Ya | Kontrol era, body kamera, lensa, aperture, pacing, genre, rig lampu kustom (arah/warna/brightness/diffuse), color palette |
| Cinematic Studio Video 3.5 | 4–? (def 15) | 480p–1080p | Ya | ≤15 media total | – | – | opsional | `multi_shots` + `multi_prompt`, `camera_style` (classic_static, one_take, epic_scale, impossible_camera, dreamy_flow…), `light_scheme`, `color_grading` (teal_orange_epic, bleach_bypass, classic_bw…) |
| Cinema Studio Video 3.0 | – | sampai 4K | start/end + image | – | – | – | opsional | genre |
| **Kling 4.0** (`kling4_0`) | 3–30 (def 10) | 720p/1080p/4K, **HDR** (1080p/4K) | Ya + **keyframe tengah berurutan** (img ≤10) | img ≤10, vid ≤5 | `video-edit` | – | – | **`kling_element_ids` ≤7 (Elements)**. AR 21:9/16:9/9:16/1:1/auto |
| Kling 4.0 Flash | 3–20 | 720p | start saja | img ≤10, vid ≤5 | Ya | – | – | elements ≤7 |
| Kling 3.0 Omni (`kling_o3_image_reference`) | 3–15 | std/pro/4k | – | img ≤7 | – | – | sound on/off | **`multi_shots` + `multi_prompt` [{prompt, duration}]** |
| Kling 3.0 Omni Frames (`kling_o3_flf`) | 3–15 | std/pro/4k | Ya | – | – | – | Ya | multi-shot juga |
| Kling 3.0 Omni Edit (`kling_video_edit`) | sumber | std/pro/4k | – | vid 1 + img ≤4 | Ya | – | – | Edit dengan teks + gambar |
| Kling 3.0 Motion Control | – | std/pro | – | 1 img + 1 vid | – | – | – | `background_source` input_image/input_video |
| Kling v3.0 / 2.6 / 3.0 Turbo | 3–15 / 5–10 / 3–15 | – | 3.0: start+end; 2.6/Turbo: start | – | – | – | sound | AR hanya 16:9/9:16/1:1 |
| **Happy Wan / Happy Wan Prime** (`happy_wan`) | **2–45 dtk (terpanjang)** | 480p–1080p | Ya (tidak bisa digabung dgn referensi) | img ≤50, vid ≤10 (total 45 dtk), audio ≤10 (2–45 dtk) | `video_edit` | `video_extend` | Ya | Mode extend: video pertama diteruskan, sisanya jadi referensi |
| Wan 3.0 / 3.0 Prime | 2–30 atau **-1 (smart duration, hanya unlim)** | 480p–1080p | Ya (tidak bisa + ref) | img ≤10, vid ≤5, audio ≤5 | – | – | Ya | `enable_thinking` (lebih patuh prompt) |
| Wan 2.7 | 2–15 | 720p/1080p | Ya | audio refs | – | – | sinkron | konsistensi karakter |
| Wan 2.6 | 5/10/15 | 720p/1080p | – | img ≤1, vid ≤3, audio ≤1 | – | – | – | stylized/eksperimental |
| MAGI-2 (`magi_2`) | 4–30 | 1080p tetap | start/end (start tdk bisa + ref) | img ≤10, vid ≤5 (total 30 dtk), audio ≤5 | – | – | Ya | Murah, lambat; dipakai untuk harga template Isekai |
| MiniMax H3 | 4–15 | 2K | Ya | img ≤9, vid ≤3, audio ≤3 | – | – | – | `batch_size` 1–4 |
| MiniMax H3 Max | 5–15 | 480p/768p | Ya | img/vid/audio ≤12 | – | – | – | cepat |
| Minimax Hailuo | 6–10 | 512/768/1080 | Ya (end tidak di 512) | – | – | – | – | fisika & ekspresi wajah |
| FLUX 3 Video | 5–20 | 720p–4K | Ya + **frame tengah berurutan (≤10)** | vid 1 (lanjutkan dari frame akhir) | FLUX 3 Video Edit (≤15 dtk pertama) | continuation | Ya | AR termasuk 2:1 |
| Gemini Omni Flash 1.2 | 3–15 (t2v/1 frame), 3–10 (ref/FLF) | 360p–4K | Ya | img ≤7, vid ≤3 | `edit` (3–15 dtk) | **`extend` +3–10 dtk (sumber 1–30 dtk)** | Ya | AR hanya 16:9/9:16 |
| Gemini Omni Flash 1.1 | 3–10 | 360p–4K | Ya | img ≤7 (≤5 jika ada vid) | edit | – | Ya | |
| Google Veo 3.1 | 4/6/8 | basic/high/ultra | start saja | – | – | – | – | "Ultra-realistic"; variant preview (terbaik) / fast |
| Veo 3.1 Lite | 4/6/8 | – | start+end | – | – | – | opsional | budget batch |
| Grok Video 1.5 | 2–15 | 480p–1080p | start | img ≤7, audio 1 (butuh img) | – | – | – | |
| Grok Imagine 1.5 Lite | 1–15 | 1080p (upscale dari 720p) | start | – | – | – | – | cepat |
| Happy Horse Video | 3–15 | 720p/1080p | start | – | – | – | – | |
| **Higgsfield Intone** (`intone`) | 4–30 (durasi suara + 2,5 dtk) | 480p–1080p | – | 1–2 `character_images`, `location_image`, 1–6 rekaman suara (2–30 dtk total) | Mode lip-sync video sumber | – | dari rekaman | Talking head 1–2 karakter, sampai 5 shot |
| Higgsfield Isekai (`cameo`) | video 4–30 dtk atau template | – | – | 1–10 foto orang (`@image1`…) | ganti orang dalam video | – | menjaga suara asli | 2 free gens tersedia di akun ini |
| Genjutsu (`hf_mult_motion_control`) | sesuai video | 480p–1080p | – | img 1–49 subjek + 1 video penggerak | – | – | – | Motion transfer |
| Genjutsu Lite (`…_flash`) | ≤15 dtk | 480p–1080p | – | img 1–10 + 1 vid | – | – | – | |
| Genjutsu Replace (`hf_mult_replace_object`) | sumber 4–30 dtk | 480p–1080p (Lite sampai 4K) | – | img 1–30 (Lite 1–10) | ganti objek | – | – | |
| Ad Multiplier Recreate (`ad_multiplier_v2`) | sumber 4–30 | ≤1080p | – | vid 1 + img ≤20 | recreate / ganti hook-CTA saja | – | – | Backend analisis iklan sumber & tulis prompt sendiri |
| Editing Room (`videoshop_edit/relight/camera_move/genjutsu`) | klip 0,5–30 dtk | ≤1080p | – | – | edit area, relight, gerak kamera/angle baru, swap objek | – | – | |

Utilitas video: `reframe`, `draw_to_video` (sketsa + video penggerak), `topaz_video` (1080p/2160p + interpolasi), `topaz_hyperion_2_5` (SDR→HDR, h265/prores/exr), `bytedance_video_upscale` (1080p–4K, preset aigc/short_series/ugc/old_film, fps 24–60), `fps_boost` (16–120 fps), `video_deflicker`, `sam_3_video` & `video_background_remover`, `depth_anything_video`, `sync_so` (Lipsync 3), `dubbing` (ElevenLabs/Seed Audio 1.5, 30 bahasa termasuk `ind`), `voice_change`.

### 1.2 Tugas → model terbaik

| Tugas | Pilihan utama | Alternatif | Alasan / batasan |
|---|---|---|---|
| Video umum dari teks | **Seedance 2.5** (`auto`) | Kling 4.0, Veo 3.1 | Default server; 4–30 dtk; audio native |
| Animasikan keyframe yang sudah disetujui (frame awal persis) | Seedance 2.5 `omni_reference` + `start_image` | Kling 4.0 image-to-video, Veo 3.1 | Di Seedance, start/end **hanya** di mode omni; di omni start_image diperlakukan sbg referensi → pilih in-point dari frame hasil |
| Start **dan** end frame | Seedance 2.5 omni, Kling 4.0, Kling o3 FLF, Veo 3.1 Lite, MiniMax H3, Wan 3.0, FLUX 3 Video, Gemini 1.2 | Hailuo (tidak di 512) | Veo 3.1 penuh & Kling 2.6/Turbo/Grok hanya start |
| Keyframe tengah berurutan (storyboard) | **Kling 4.0** (img ≤10 berurutan) | **FLUX 3 Video** (≤10 frame tengah) | |
| Konsistensi karakter multi-referensi | Seedance 2.5 omni (≤30 img) | Kling 4.0 + **Elements** (`kling_element_ids` ≤7), Happy Wan (≤50 img) | Header identitas eksplisit "in every shot" |
| Multi-shot dalam satu job | Seedance 2.5 (prompt "Shot n (a-bs)") | Kling 3.0 Omni `multi_shots`+`multi_prompt`; Cinema Studio 3.5 `multi_shots` | Timecode hanya petunjuk urutan |
| Durasi panjang 1 job | **Happy Wan (≤45 dtk)** | Seedance 2.5 / Cinema Studio 4.0 / Kling 4.0 / Wan 3.0 / MAGI-2 (≤30) | |
| Extend video | Seedance 2.5 `video_extension` (forward/backward) | Happy Wan `video_extend`, Gemini 1.2 `extend` (+3–10 dtk), FLUX 3 Video continuation | AR mengikuti video yang diperpanjang |
| Edit video dengan prompt | Seedance 2.5 `video_edit` (bayar per durasi sumber) | Kling 4.0 video-edit, Kling o3 Edit, Happy Wan, FLUX 3 Edit (≤15 dtk), Editing Room Edit | |
| Audio/dialog native | Seedance 2.5 | Wan 3.0, MAGI-2, FLUX 3 Video, Gemini Omni | Untuk pipeline edit profesional Katana: `generate_audio:false` + musik asli |
| Talking head/lip-sync dari suara | **Intone** | `sync_so` Lipsync 3 | Intone: 1–2 karakter, ≤6 rekaman |
| Ganti orang di video (face/body swap template) | **Isekai (`cameo`)** | Genjutsu Replace | Hanya foto orang yang memberi izin |
| Salin gerakan/koreografi | Genjutsu motion control | Kling 3.0 Motion Control | Input <~4 dtk ditolak (HTTP 422) |
| Gaya sinematik terkontrol (lensa, era, lampu) | **Cinema Studio 4.0** | Cinema Studio 3.5 | |
| Iklan produk | Marketing Studio Video v2 (`type` 2d_motion/hypermotion/mixed_media/saas_motion/ugc/product_link/ad_reference/app_video) | Ad Multiplier, Ads Studio | |
| Draft murah | Seedance 2.5 `draft:true` (480p) | Seedance 2.5 Flash, Kling 4.0 Flash, MiniMax H3 Max, Veo 3.1 Lite | Draft+finalisasi = 1,25× harga 1080p langsung |

### 1.3 Model gambar utama

| Model | Kapan dipakai (dari field `purpose`) | Batasan |
|---|---|---|
| **GPT Image 2.6** (`auto`) | Default semua gambar: foto, produk, edit, teks, desain, GIF & SVG native | img ref ≤16 (tidak untuk SVG); quality auto→max; 1k/2k/4k; background transparan; GIF 2–64 frame |
| GPT Image 2.6 Flare | Hanya jika diminta; di Katana = **model keyframe default** & plate lokasi bergaya | default quality low |
| Nano Banana 2.1 | Karakter kartun/ilustrasi baru. *Bukan* untuk foto/produk/teks persis | img ≤14 + 1 video ref; mask; AR ekstrem 4:1, 8:1 |
| Nano Banana 3 | Jika diminta: 8K, SVG, PNG/WebP transparan, ≤14 img + ≤10 video ref, mask | |
| **Soul 2.0** (`soul_2`) | Orang fotoreal baru dari teks (influencer, editorial, fashion). *Bukan* objek, hewan, tipografi, edit, atau menjaga wajah referensi | 1,5k/2k; `style_id` (33 Soul style) + `soul_id`; style tidak bisa + gambar referensi; ≤1 gambar |
| **Seedream 5.5** | Character sheet; edit yang harus menjaga semua bagian lain tak berubah (termasuk wajah foto asli) | ≤10 img; latar transparan; 1k–4k |
| Recraft V4.1 | Vektor, logo, ikon, aset brand | `model_type` vector/utility/utility_vector |
| Soul Cinema (`soul_cinematic`) | Still sinematik/concept art; di Katana = plate lokasi fotoreal | sering menambahkan orang walau diminta "no people" (6/8) |
| Kling Image 4.0 | Gambar dengan Elements | 2k–8k, `@image_N` |
| FLUX 3.1 Image | Edit dengan mask + bounding box | ≤10 img |
| Ideogram 4.6 / Vector | Tipografi, SVG, vectorize | |
| Cinematic Studio Image | Pilih body kamera, lensa, focal length, aperture | |

Audio: Seed Audio 1.5 (generate / video_translation 30 bahasa termasuk `id` / stem_separation), Eleven v4 (dialog ≤10 suara, 10.000 karakter), Qwen TTS (instruksi emosi ≤128 karakter), ElevenLabs Music v2/v2.5 (3–600 dtk, lirik ≤120 dtk), Text to Speech V2 (multi-engine).
3D: Meshy 7.1, Hunyuan 3D v3.1, Tripo H3.1/P2, Hyper3D Rodin Gen-2.5 (≤2M segitiga), TRELLIS 2, IDOL Max (siap game + animasi), Hunyuan Motion (FBX SMPL-H dari teks), plus retexture/remesh/segment/rigging.

### 1.4 Harga & fakta teknis terverifikasi (dari referensi Katana)

- **Seedance 2.5: 12 / 7 / 3 kredit per detik di 1080p / 720p / 480p.** Sama untuk t2v, omni_reference, dan extension. Audio, `bitrate_mode: high`, aspect ratio, dan jumlah referensi tidak mengubah harga, jadi **bitrate high gratis**.
- Contoh nyata: 1 plate 10 dtk 720p 4:3 (lima shot 2 dtk) = 70 kredit; satu remake fashion film = 7,9 kredit per detik final.
- Output Seedance 24 fps. 1080p 4:3 = 1664×1248 HEVC Main10; 720p 4:3 = 1112×834 H.264.
- Default Seedance kalau parameter kosong: t2v, 720p, 5 dtk, 16:9, audio ON. **"t2v rejects all reference media."**
- Draft: tagihan 480p (3 kr/dtk, 752×560). Finalisasi selalu 1080p dengan harga penuh, jadi draft + finalisasi = 1,25× job 1080p langsung. Hanya untung bila lebih dari 20–25% take akan ditolak.
- Soul 2.0 still: 0,12 kredit (2k 3:4 = 1536×2048). Seedream 5.5 i2i: 2,5 kredit.
- Harga template Isekai = detik template × tarif per detik MAGI-2.

---

## 2. Galeri

### 2.1 Viral Hub (`source=viral`) — 87 preset, habis dalam 2 halaman
Semua `kind=chain`, preview video. List **tidak** menampilkan prompt atau skema input.
Dua kelompok:
1. **Efek naratif/kamera** (hook viral). Contoh menonjol: *Floating fall* (reveal produk saat jatuh slow-mo), *Vanish* (tubuh hilang, baju jatuh), *Eyes in* (kamera masuk ke pupil, transisi scene), *Wild ride* (orbit cepat high→low), *Smash and grab* (produk lewat kaca mobil), *Clones / Infinite clones / Selfception*, *Act natural* & *Frozen in motion* (time freeze), *Street colossus* (subjek jadi raksasa kota), *World morphing* & *Architecture wave*, *High flip*, *Earth zoom* (dari orbit ke jalan dalam satu gerakan), *Bullet time*, *Orbit 360*, *Action figure*, *3D render*, *Sticker peel*, *Race track*, *Pigeons/Puffin/Dolphin/Penguin ride/Skatedog* (komedi absurd), split-screen lukisan klasik (*Fallen angel, Cyclope, Pearl earring, Argus*).
2. **Mixed-media style overlay** (`mixed_media_preset`): Ink Riot, Comic, Cold vision, Particles, Canvas, Tracking, LSD, Palette, Fragments, Overexposed, Multiverse, Noir, Ocean, Sketch, Akrill, Magazine, Cannabis, Bubbles, Acid, Flash comic, Paper, Random Glow, Toxic, Broken mirror, Hand paint, Lava, Marble, Modern, Origami, Two color, Ultraviolet, Vintage, Windows.

Pola deskripsi: *[aksi visual konkret] + "Built for [3 use case]"*. Contohnya "Built for viral hooks, comedic reveals, and surreal visual effects."

### 2.2 Marketing Studio
- **product-shot: 418 template** (diambil 50). Tipe `product_shots` (produk saja) dan `product_shots_people` (produk + orang). Nama menggambarkan set/prop: *Ice Cube Hover, Buried in Ice, Pistachio Void, Paint Puddle, Botanical Shadows, Checkerboard Mosaic, Fingertip Drop/Balance, Focus Pull Trio, Peach Sphere, Fruit Ice Bed, Uncapped Macro, Crescent Shadow, Slatted Light Breakfast, Yellow Cab Carry*; dengan orang: *Chilled Can, Golden Dew, Spa Morning, Street Skate, Denim Pocket, Clay Court Chic, Workout Mat, Picnic Trio, Retro Hotline*. Tanpa deskripsi atau prompt.
- **motion: 231 template** (diambil 50). Empat tipe yang dipetakan ke `marketing_studio_v2_video.type`: `hypermotion` (Green Tea Macro, Claymation Storm, Liquid Gold, Signal Red HUD, Ukiyo-e Paper Waves), `mixed_media` (90s Bedroom CRT, Halftone Street Collage, DVD Collage, Y2K Flip Phone, Xerox Meme Window), `2d_motion` (Storybook Page Turns, Split Flap Scoreboard, Falling Type Mosaic, Constellation Bottle Outline), `saas_motion` (Echo Wave, Ink & Ribbon, Vibrant Carousel, Manifesto Pop, Magnet). `saas_motion` menerima ≤9 gambar produk; tipe motion lain menerima tepat 1.
- Kategori "effects" di Marketing Studio sama dengan Viral Hub.

### 2.3 Genjutsu
- **Katalog Higgsfield (`genjutsu`): 37 preset** (habis). Dua operasi: *Motion transfer* (Selfie Walk, Umbrella Transformation, Magenta Routine, Clone Recast, Handbag Slide, Patchwork Runway, Pink Street Runway, Cat Performer, Urban Motion, Multi-Scene Recast, Diner Recast, House on Fire, Commercial Recast, Infinite Zoom, Ride Recast, World Shift, Fight Recast, Cats in Motion, Waiter Recast, Outfit Swap, Parkour Flow, Fantasy Rider, Street Flow) dan *Object replacement* (Countryside Duo, Orange Jacket, Dance Duo, Anime Times Square, Couple Recast, Desert Duo, Golden Gown, Toronto Recast, Playroom Recast, Streetwear Recast). Setiap deskripsi menyertakan URL video penggerak dan aturan: "Use the user's reference image, never the catalog example's character… copying actions or camera movement uses hf_mult_motion_control; replacing a subject uses hf_mult_replace_object."
- **Trending / New**: komunitas, dianonimkan (hanya id).
- **Styles (Restyle) — 20 gaya**: Mission, Classic Cel, Knitted, Bold Toon, Vinyl Toy, Felt Puppet, Street Doll, Soft 3D, Graphic Cel, Gouache, Sculpted, Low-Poly, CG Anime, Painted 3D, Flat Cel, Oil Paint, Neon Graphic, Rough Gouache, Comic 3D, Retro Game. Gaya ini menggambar ulang video pengguna; "motion, camera and framing stay as filmed."

### 2.4 Isekai (`cameo`) — 134 template resmi + 454 komunitas
Template = video jadi yang orang-orangnya diganti dengan foto pengguna. Slot foto diberi nama peran ("You", "Your partner", "Mom, Son, Dad", "4 friends"). Durasinya **16–120 detik**, jauh lebih panjang dari 1 job model biasa karena template berisi banyak shot. Contoh: *The Red Riders* (120 dtk, swordsman vs penunggang berjubah merah), *Rain at the Bus Stop* (112 dtk), *Telling Mom* (107 dtk), *Before the Ramen* (100 dtk), *Still Dancing* (91 dtk), *Tiny for a Day*, *Five More Minutes* (menunggu sampai menua), *Made with Love* (ibu dari tanah liat).
Pola deskripsinya adalah **cerita satu kalimat dengan 2–4 beat berurutan**, misalnya "A drive out of the city, burgers at the lookout and a dance in the poppies." Temanya pasangan, keluarga, sahabat, dan emosi (romantis, haru).

### 2.5 Soul 2.0 Styles — 33 gaya
General, Warm ambient, Y2K studio, Swag era, Theatrical light, Y2K street, Flash editorial, Old smartphone, Street photography, Retro BW, Asian nostalgia, Surreal solarization, Subtle flash, Digital camera, Siren, Mystique city, Candy pop, Double exposure, 2000s band, Frutiger aero, Drain, Extraterrestrial, Editorial street style, Nature light, New Indie, Underwater, 80s horror, Disposable camera, Neutral pastel film, Warm vivid film, BW film, Warm contrast film, Muted cool film. Pakai `id` sebagai `style_id` di `generate_image model=soul_2`.

### 2.6 Short Drama — 15 look
Higgsfield Cinematic, Coming of Age, K-Drama, Romantic comedy, 90's (35mm colour-negative), Dark Academia (steel-blue grade), Anime, 2.5D (gouache), Classic 2D, Painterly 2D, Furry, Classic 3D, Painterly 3D, CGI (porcelain skin), Noir 3D. Deskripsinya memakai rumus **medium + finishing/grade + ciri wajah**.

### 2.7 Katana (editor remix berbasis referensi)
- `katana_source=higgsfield` → **kosong**. Semua preset adalah komunitas.
- personalized_edits (≈21): candy-pop, Kinetic Tech Edit, Daytona Drift, Pop Cutout Fashion Edit, Chrome Noir Style Edit, Aura Fast, FW26 Style Lookbook, Track Day Showcase, Neon Laser Motion Graphics Edit, Pop Art Comic Edit, Swole Cinema Aesthetic, Kinetic Graphic Photo Edit, Kinetic Typography Edit, High Octane Turbo Sprint, Noir Crowned Fashion Montage, Surreal Collage Vibe, Monochrome Glitch Montage, Perfume Commercial Style Edit, Vintage Cinematic Rap Video, Silhouette Eyes & Lips Beat Edit.
- style_transfer (18): monolith, comic, Neon Monolith, Anime Concert Star, Monochrome 1-Bit Anime, monochrome, Dark Geometric Animation, Cyberpunk Scan Analysis, Cartoon Edit, Cinematic Film Look, Xerox 1/2/3, Nocturne, Dark Aura, Painting Flow, Dark and Moody, Blue Eyes.
- motion_transfer (3): Camera Shots, Clone Squad, Frame Dance.
- Setiap preset terdiri dari video referensi + prompt penulis (konteks kreatif) + form input (`media.images` 1–10 wajib, `slot_values.prompt` ≤2000 karakter opsional). Pipeline-nya: analisis frame demi frame di sandbox → plate lokasi → still keyframe → **hanya Seedance 2.5** untuk scene baru → overlay tipografi → musik asli.

### 2.8 Marketplace Apps
Hanya 1 app: **Match Cut + Tracelab**, dengan 28 aksi seperti facecut, logocut, productcut, stickercut, wordstack, typewriter, crt, vhs, thermal, nightvision, glitch, nokia, dan lain-lain.

---

## 3. Semua prompt komunitas/produksi yang ditemukan (verbatim)

> Arena: **tidak tersedia** ("Arena is not available for this account.") Hustle: **tidak tersedia**. Prompt di bawah berasal dari preset Katana komunitas dan contoh produksi resmi Katana.

### 3.1 Prompt penulis preset Katana
**/katana/candy-pop**. Model pipeline: Seedance 2.5 untuk video, GPT Image 2.6 Flare atau Soul Cinema untuk still. Referensi 1920×1080. Input 1–10 gambar.
```
Make me a candy pop girl-group lookbook like this.

Context: Pastel Y2K lookbook edit: UI-style cards, sticker frames and quick cuts between group poses and close-ups, styled like a K-pop debut teaser.
```
**/katana/kinetic-tech-edit**. Referensi 1152×720. Input 1–5 gambar.
```
Create a fast technology montage using the supplied subject and reference video. Follow the sequence of oversized typography, a side-profile portrait with small on-screen labels, a purple-lit face with glasses, dot-matrix numerals, a wide conference-hall shot, and a dark robotic figure. Alternate bright white panels with near-black frames, cyan accents, and purple highlights. Use sharp cuts, brief graphic distortion, subtle light streaks, and tight portrait framing. Preserve the reference’s shot rhythm and closing small-text card, adapting featured faces and any names to the supplied references.
```

### 3.2 Soul 2.0: hero selfie UGC (model `soul_2`, quality 2k, AR 3:4, 1 gambar, 0,12 kr)
```
Phone front-camera selfie photo at arm's length of a fictional 21-year-old Korean K-pop idol girl in a bright white backstage waiting room. Long straight glossy jet-black hair past the shoulders with soft wispy face-framing side bangs, a small silver rhinestone hair clip above one temple. Pale luminous glass skin, rosy pink blush across the cheeks and nose bridge, sparkly aegyo-sal under the eyes, soft brown eyeliner with a small wing, glossy pink gradient lips. She wears a black halter top with thin white horizontal stripes, layered chunky silver chain necklaces, a chunky glossy brown tortoiseshell bangle on one wrist and a translucent pink bangle on the other, silver rings, long almond nails with white chrome nail art. She makes cute cat-paw hands under her chin, head tilted, sweet closed-mouth smile, looking straight into the lens. Background: plain white walls, a pale lime-green shelf near the ceiling, two mop handles leaning in the corner. Soft overexposed daylight, lifted creamy whites, pinkish skin glow, slight phone-camera softness, candid vlog snapshot.
```
Struktur: perangkat & framing → karakter → lokasi → rambut → kulit & makeup → outfit → gestur → prop latar → cahaya & tekstur.

### 3.3 Seedream 5.5: ganti look, wajah tetap (i2i, 2k, 2,5 kr)
```
Keep the exact same girl from the reference photo: identical face, eyes, makeup, rosy blush, long straight jet-black hair with side bangs and the silver hair clip. Change only her outfit and pose: she now wears a big fluffy caramel-brown faux-fur coat worn open and slipping off her shoulders over a white ribbed tank top, a thin silver chain necklace, long silver threader drop earrings, silver rings, white chrome almond nails. Pose: both hands raised near her cheeks making small finger hearts, playful open-mouth smile, looking straight into the lens. Same bright white backstage waiting room with plain white walls and two mop handles leaning in the corner, soft overexposed daylight, lifted creamy whites, phone front-camera selfie at arm's length, slight phone-camera softness. No text, no logos.
```
Catatan: GPT Image 2 menghasilkan mantel beige alih-alih caramel-brown, sedangkan Seedream benar.

### 3.4 Seedream 5.5: stiker die-cut (1:1, 1k, `background: transparent`)
```
A single die-cut vinyl sticker of {ITEM}. Bold flat graphic illustration, thick clean white die-cut border around the whole shape, colors only black, white and acid lime green, slight screen-print grain. Centered on a plain light grey background. No text, no letters, no logo, no watermark.
```
Hasilnya 1024×1024 RGBA dengan art mengisi 50–85% kanvas. Crop ke bbox alpha +6 px.

### 3.5 Seedance 2.5 `omni_reference`: plate fashion film multi-shot
Setting: `mode: omni_reference`, `generate_audio: false`, `bitrate_mode: high`, 1080p, 15 dtk per plate (catatan: plate ini terlalu panjang dan proyek akhirnya hanya memakai 24 dtk dari 270 dtk; lihat aturan durasi di §4).

HEADER-FULL:
```
@image1 is the woman and her complete outfit, @image2 shows the same woman full-length and her face up close. Keep her exact face, makeup, knee-length lime-green wig with blunt bangs, camouflage bomber with fur hood, chains and crosses, studded belt, denim micro shorts, white thigh-highs with black cross print, black gloves and black platform boots in every shot.
```
HEADER-CU:
```
@image1 is the woman and her complete outfit, @image2 shows the same woman full-length and her face up close. Keep her exact face, dark smoky eye makeup, dark green lipstick, lime-green wig with blunt bangs, cross choker, chains and camouflage bomber with fur hood in every shot.
```
Scene b (dance) = HEADER-FULL +
```
Fashion film on a seamless pure white studio cyclorama, bright high-key on-camera flash look, crisp detail, handheld camera with a light natural drift. She dances loosely and confidently with a cool, understated attitude.

Shot 1 (0-3s): full-length wide, head to platform boots, she sways her hips side to side and flicks the long lime-green hair over one shoulder.
Shot 2 (3-6s): medium shot from the waist up, both gloved arms rise above her head, hands slide into her hair, eyes half closed.
Shot 3 (6-9s): low angle from floor level, the black platform boots stomp twice on the white floor, the long hair swings behind her legs.
Shot 4 (9-12s): full-length, she turns her back to the camera, the hair hangs down to her knees, then she looks back over her shoulder into the lens.
Shot 5 (12-15s): waist-level crop of the studded belt and shorts as she sways, one gloved hand resting on her hip.

No text, no logos, no watermark.
```
Scene c (close-up "hiss") = HEADER-CU +
```
Fashion film close-ups on a seamless pure white studio background, bright high-key on-camera flash look, crisp skin and hair detail, handheld camera with a light natural drift. Cool, confident, understated attitude.

Shot 1 (0-3s): close-up of her face, she looks straight into the lens, slowly tilts her head, a strand of lime-green hair falls across one eye.
Shot 2 (3-6s): medium close-up, both black-gloved hands push the bangs up and back into her hair, eyes closed, then she opens her eyes to the camera.
Shot 3 (6-9s): extreme close-up of her eyes and bangs only, smoky makeup, her eyes glance to the side, then back into the lens.
Shot 4 (9-12s): close-up, she lifts both gloved hands beside her face with fingers curled like claws and bares her teeth in a short playful hiss, then relaxes.
Shot 5 (12-15s): medium shot, she gives a small smirk, tilts her head and pulls the fur hood edge closer to her cheek.

No text, no logos, no watermark.
```
Scene f1, **"aura recipe"** (slow motion + angin samping + "calm, unbothered … no smiling"). Ini scene terbaik proyek tersebut: = HEADER-FULL +
```
Slow-motion fashion film on a seamless pure white studio cyclorama, bright high-key flash look, crisp detail. A strong studio wind fan blows from the side the whole time. She is calm, unbothered and completely confident, a cool understated stare, no smiling.

Shot 1 (0-4s): full-length, she stands perfectly still with her hands in her jacket pockets while the wind blows her very long lime-green hair sideways like a flag; she slowly lifts her chin and looks straight into the lens.
Shot 2 (4-8s): low angle from floor level, hero shot looking up at her, she looks down into the lens, fur hood and hair fluttering in the wind.
Shot 3 (8-11s): medium shot, she slowly turns her head from profile to face the camera, hair whipping across her face in slow motion.
Shot 4 (11-15s): full-length slow-motion walk straight toward the camera, hands in pockets, wind streaming her hair behind her.

No text, no logos, no watermark.
```
Scene f3 (Prop line) = HEADER-FULL +
```
Prop: a katana sheathed in a glossy black lacquered scabbard with an acid lime-green cord-wrapped handle. It stays sheathed except in shot 3.

Slow-motion fashion film on a seamless pure white studio cyclorama, bright high-key flash look, crisp detail, a studio wind fan blowing her hair. She is calm and completely confident, a cool understated stare.

Shot 1 (0-4s): full-length low angle, she stands with the sheathed katana resting on her right shoulder, the wind blows her long hair sideways, she stares into the lens.
Shot 2 (4-8s): medium shot, she swings the sheathed katana down from her shoulder and plants the scabbard tip on the floor in front of her, both gloved hands resting on the handle, eyes on the camera.
Shot 3 (8-11s): close-up of her gloved hand on the lime-green handle, her thumb pushes the guard and the blade slides two inches out of the scabbard with a bright glint of light, then clicks back in.
Shot 4 (11-15s): close-up, she holds the sheathed katana horizontally at eye level, her eyes look over it straight into the lens, hair moving in the wind.

No text, no logos, no watermark.
```
Pelajaran: dengan look threshold, shot 1 menjadi siluet hitam pekat dan kilau di shot 3 menjadi batang putih yang tidak terbaca.

### 3.6 Seedance 2.5: plate "gesture pool" selfie UGC (10 dtk, @image1 = heroine dari Soul)
```
Realistic phone front-camera selfie video at arm's length of the adult woman from @image1, a K-pop idol in her twenties: same face, long straight jet-black hair with side bangs, silver hair clip, black-and-white striped top, chunky silver chain necklace, brown tortoiseshell bangle, pink bangle, white almond nails. Bright white backstage waiting room: plain white walls, a pale lime-green shelf high on the wall, mop handles leaning in the corner. Soft overexposed daylight, lifted creamy whites. Handheld micro-wobble, chest-up framing, her hands always visible near her face. She does a cheerful counting hand routine for a fan video, mouthing 'yaong, hana, dul, set, yaong, saranghae' to an upbeat rhythm.
0.0-0.4s: cat-paw hands under her chin, head tilt.
0.45-0.85s: one finger raised beside her cheek.
0.9-1.3s: two fingers.
1.35-2.2s: three fingers, then both open hands raised beside her head, waving side to side.
2.25-2.65s: cat-paw hands again with a small nose scrunch.
2.7-3.6s: finger heart toward the lens, then a cheerful wave.
3.6-4.5s: laughs, leans closer to the lens, tucks hair behind her ear.
4.5-9.0s: repeats the same routine with a little more energy and ends with a wink and a finger heart.
Natural, friendly, understated expressions. One continuous take, no cuts, no on-screen text.
```
Pelajaran: gestur datang 1,5–1,6× lebih lambat dari timecode. Tidak ada yang terpakai setelah 4,89 dtk, jadi jangan minta "repeats the same routine".

### 3.7 Template still dua referensi (GPT Image 2.6 Flare, quality high, 2k)
```
The first reference owns the composition, pose, camera angle, framing and <assigned style, texture, light and setting>. Place the person from the second reference in <the hero's position>, with the same face and identity and wearing exactly the clothing from the second reference, rendered in the first reference's style. Do not blend their face with the first reference's performer and do not use that performer's clothes. Do not copy the second reference's background. Keep the first reference's face visibility and occlusions; a hidden face stays hidden. <Planned changes to setting, props, other people and text, or: keep them unchanged.>
```

### 3.8 "Trick line": cara menganalisis video referensi viral
- "The trick of this ref is that every traffic-signal change swaps the walker's outfit and brings in an element of the signal's colour, on the bar, so each beat reads as a transformation."
- "The trick of this ref is that each syllable of the chant becomes a different graphic on its beat (arc letters, a word on the face, a giant letter behind her, a typed word), with an overexposure burn hiding every jump cut."
- "The trick of this ref is one girl turned into a photocopied zine: hard B/W threshold, one accent colour, a boiling pen contour and doodles, cut on every beat, looping back to its first frame."
- "The trick of this ref is a motivational sentence spelled across film heroes, one or two words per cut fading in inside a rounded window, often behind the hero's head."
- "The trick of this ref is a locked-camera photo series where one detail changes every 1–2 frames, so the city seems to rearrange itself on the beat." (jalurnya STILL + CODE, bukan video)

---

## 4. Pola prompt yang kuat (sintesis)

1. **Kepemilikan referensi eksplisit.** Sebutkan peran setiap `@imageN`: identitas & pakaian, lokasi, atau komposisi/gaya. Contoh: "@image1 is the woman and her complete outfit, @image2 shows…". Tanpa ini model akan mencampur wajah dan latar.
2. **Inventaris identitas lengkap + "in every shot".** Daftarkan setiap item pakaian dan aksesori, lalu kunci dengan frasa "in every shot". Gunakan header terpisah untuk body shot (FULL) dan close-up (CU).
3. **Struktur shot-list.** Header → baris prop → baris gaya & scene (set, cahaya, perilaku kamera, attitude) → `Shot n (a-bs): framing + satu aksi` → penutup "No text, no logos, no watermark." Satu aksi yang jelas per shot.
4. **Timecode hanya petunjuk urutan.** Taruh beat penting di awal. Durasi plate dihitung = Σ clamp(2 × detik yang dibutuhkan, 2, 4). Jangan menulis "repeat the routine". Pilih in-point dari frame hasil.
5. **Energi kamera ditulis dengan magnitudo** ("fast handheld push-in", "whip pan left", "hard shaky tracking"). Seedance menghasilkan gerakan sekitar 1/3 lebih tenang dari referensi, jadi tambahkan shake/pan/punch saat edit.
6. **Resep "aura"**: slow motion + kipas angin samping + "calm, unbothered, cool understated stare, no smiling". Kata "barely visible smirk" justru menghasilkan senyum genit.
7. **Konkret, bukan kata sifat berulang.** Ikuti urutan perangkat/framing → subjek → lokasi → rambut → kulit → outfit → gestur → prop → cahaya/tekstur. Tulis cahaya sebagai deskripsi fisik ("soft overexposed daylight, lifted creamy whites, slight phone-camera softness").
8. **Prompt edit (i2i) dimulai dengan apa yang dipertahankan**: "Keep the exact same … Change only … Same location, light, camera. Exclusions."
9. **Prompt Genjutsu maksimal 1–2 kalimat atau 40 kata.** Referensi yang membawa detail. Sebutkan pakaian dalam satu klausa singkat agar tidak drift (sepatu bot berubah jadi sneakers).
10. **Teks dibuat sebagai overlay**, bukan di-generate. Matikan audio Seedance (`generate_audio:false`) jika memakai musik asli. **Jangan memakai audio reference bersama `generate_audio:true`** karena memicu nsfw 4/4 dan Seedance mengucapkan ulang isi audio.
11. **Hindari pemicu gagal**: kostum berhak cipta (Spider-suit → nsfw 5/6), siluet backlit atau kilau spekular pada look threshold, prop menunjuk ke lensa, sudut wajah worm's-eye, menulis "SAME FRAME". Untuk Soul Cinema, "no people" tidak cukup, jadi selalu cek hasilnya.
12. **Pola deskripsi galeri resmi** yang bisa ditiru untuk caption atau brief: *aksi visual satu kalimat + "Built for [3 use case]"* (Viral), *cerita 2–4 beat dalam satu kalimat* (Isekai), *medium + grade + ciri wajah* (Short Drama).

---

## 5. Keterbatasan audit

- Arena & Hustle: tidak tersedia untuk akun ini, sehingga tidak ada data leaderboard atau prompt arena.
- Marketing Studio product-shot (418) dan motion (231): hanya halaman pertama (50 + 50) yang direkam. Item hanya berisi nama, tanpa deskripsi atau prompt. Halaman berikutnya dilewati untuk menghemat anggaran.
- Isekai: 50 dari 134 template resmi. Komunitas (Genjutsu trending/new, Isekai community) dianonimkan oleh server.
- Katana: `get_preset_instructions` dipanggil untuk 2 preset (candy-pop, kinetic-tech-edit) dan 2 referensi (generation, examples). Setiap preset juga mengembalikan ~10k token workflow generik, jadi sampel dibatasi.
- `models_explore get` dipanggil untuk 3 model sebagai verifikasi. Data `get` identik dengan `list`, sehingga file per-model dibuat dari `list`.
