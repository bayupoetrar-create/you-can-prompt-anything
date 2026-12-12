# Bab 2 — Produk, Iklan & UGC: Workflow Produksi Higgsfield

> Sumber: hasil audit read-only `get_preset_instructions` (tanpa generate, tanpa `execute_preset`, tanpa `ads_studio_generate`). Teks asli verbatim ada di `raw/workflows/<workflow>.md` dan referensinya di `raw/workflows/<workflow>__<ref>.md`. Prompt dan istilah teknis sengaja dibiarkan dalam bahasa Inggris (verbatim).

---

## 0. Peta cepat: workflow mana untuk apa

| Kebutuhan | Workflow (preset) | Output | Model inti |
|---|---|---|---|
| Video UGC creator (review, unboxing, try-on, tutorial, product VO, website tour) | `/ugc-video` | 1 MP4 9:16 | `soul_2` → `gpt_image_2_6` → `seedream_5_5` → `seedance_2_5` |
| Iklan UGC untuk website/SaaS/toko dari URL | "SaaS UGC" = `/ugc-video` format `website` (tidak ada preset `/saas-ugc` khusus) | 1 MP4 9:16 | `seedance_2_5` + capture website asli |
| Foto produk (packshot, lifestyle, banner, carousel, ad pack, try-on model, konseptual, restyle) | `/product-photoshoot` | still image | `nano_banana_pro` (2k) |
| Iklan Meta/FB/IG dengan copy (brand/produk/URL) | `/ads-studio` | creative + copy | backend Ads Studio (`ads_studio_*`) |
| Perbanyak satu iklan video 4–30 dtk (ganti orang/produk/teks), recreate untuk market lain, ganti hook/CTA | `/ad-multiplier` | N video | `ad_multiplier` (edit) / `ad_multiplier_v2` (recreate) + `soul_2` |
| Thumbnail YouTube/IG cover | `/thumbnail-generation` | still 4K | `nano_banana_pro` 4k, `gpt_image_2_6` (3D logo), `seedream_5_5` (tweak) |
| Logo, brand kit, brandbook, mockup, packaging, sosial, poster | `/brand-asset-creation` | SVG/PNG/PDF/PPTX/HTML | Recraft (`recraft_v4_1`), GPT Image 2.6, Seedream |
| Karakter AI Influencer (character sheet) | `/ai-influencer` | character sheet | `ai_influencer_prepare` → `ai_influencer_generate` |
| Landing page / web app / game | `/website-builder-flow` | situs live | React 19 + TanStack Start di Cloudflare Worker |
| Efek satu-klik untuk satu foto produk/potret | recipe `/hero-shot`, `/product-spin`, dst. (lihat Bab 3) | image/video | `gpt_image_2_6` / `seedance_2_0` / `seedance_2_5` |

**Aturan routing penting (verbatim dari workflow):**
- "A product URL identifies the product unless its page itself must appear. Do not change formats because a URL was supplied."
- "Silent product-only commercials use ordinary generation, not the voiceover product format."
- Product-photoshoot: "A moving product ad remains a video-generation request. A YouTube or Instagram video cover belongs to `thumbnail-generation`. Creator-led reviews, unboxings, tutorials, and try-ons belong to the matching UGC workflow." Amazon main image / infographic / A+ butuh workflow compliance terpisah.
- Ads Studio: foto produk + permintaan "ads" **tidak boleh** dikirim ke `generate_image`; brand kit baru/logo → `brand-asset-creation`; video creator → `ugc-*`; foto tanpa ad copy → `generate_image`; ad copy saja → tulis di chat.
- Recipe eksplisit (mis. `/hero-shot`) **mengalahkan** workflow bernama mirip: "This explicit preset takes precedence over similarly named thumbnail, product-photography or UGC workflows."

---

## 1. Tabel: Tipe produk → workflow / format / recipe yang cocok

| Tipe produk | Workflow utama | Format UGC yang cocok | Mode product-photoshoot | Recipe gambar | Recipe video | Catatan |
|---|---|---|---|---|---|---|
| **Skincare / kosmetik** | ugc-video, product-photoshoot, ads-studio | `review` (demo aplikasi), `tutorial` (Step N), `unboxing` | `product-shot` (`vibrant-color`, `ingredient-flatlay`, `luxury-editorial`), `closeup-product-with-person`, `conceptual-product` (splash) | `/hero-shot`, `/water-splash`, `/whats-inside`, `/how-it-works`, `/quick-steps`, `/care-guide`, `/in-hand`, `/luxury`, `/myth-fact` | `/liquid-wrap`, `/light-sweep`, `/macro-glide`, `/texture-track` | Klaim hanya dari `approved_claims`; dilarang before/after hasil palsu, klaim medis. |
| **F&B (makanan/minuman)** | product-photoshoot, ugc-video, ads-studio | `review`, `product` (VO off-screen), `unboxing` | `lifestyle-scene`, `product-shot` (`ingredient-flatlay`, `vibrant-color`), `conceptual-product` | `/kitchen-scene`, `/flatlay`, `/powder-cloud`, `/water-splash`, `/ice-capsule`, `/retail-stack`, `/shelf-ready`, `/bundle` | `/paint-wave`, `/liquid-wrap`, `/impact`, `/sunrise-pass` | Recipe tidak boleh menambah bahan/rasa yang tidak ada ("Avoid adding ingredients or uses not supported"). Klaim rasa/kesehatan dilarang. |
| **Fashion / apparel / sepatu** | ugc-video, product-photoshoot, ad-multiplier | `try-on` (fit check/OOTD), `unboxing`, `review` | `virtual-model-tryout`, `lifestyle-scene`, `pinterest-pin`, `social-carousel` | `/fabric-wave`, `/weekend-carry`, `/travel-pack`, `/gym-bag`, `/moodboard`, `/symmetry` | `/texture-track`, `/half-turn`, `/product-spin`, `/whip-pan` | Try-on: tanpa cermin, tanpa adegan ganti baju, slot 4 & 6 macro garment tanpa tangan. |
| **Gadget / elektronik** | product-photoshoot, ugc-video, ads-studio | `review`, `tutorial`, `unboxing`, `product` | `product-shot` (`dramatic-studio`, `floating-product`), `hero-banner`, `ad-creative-pack` | `/feature-zoom`, `/specs`, `/product-angles`, `/power-angle`, `/on-desk`, `/inside-pack`, `/unboxing`, `/three-reasons` | `/product-spin`, `/detail-scan`, `/light-sweep`, `/shadow-motion`, `/crane-reveal`, `/floating-roll` | `/specs` dilarang mengarang ukuran/kapasitas; tutorial wajib analisis penggunaan nyata. |
| **SaaS / aplikasi / website** | ugc-video format `website` ("SaaS UGC"), ads-studio, website-builder-flow | `website` (creator + screenshot asli) | — (bukan produk fisik) | — | — | UI wajib piksel capture asli; jangan generate/restyle UI; caption default ON. |
| **Jewelry / aksesori** | product-photoshoot, ugc-video | `try-on`, `unboxing`, `review` | `product-shot` (`luxury-editorial`), `closeup-product-with-person`, `virtual-model-tryout` | `/luxury`, `/pedestal-shot`, `/symmetry`, `/signature-frame`, `/minimalist-white`, `/in-hand` | `/macro-glide`, `/light-sweep`, `/half-turn`, `/sunrise-pass` | Anti-uncanny + warped jewelry di negative prompt. |
| **Suplemen / kesehatan** | product-photoshoot, ads-studio (hati-hati) | `review` dengan claim allowlist | `product-shot` (`ingredient-flatlay`) | `/whats-inside`, `/benefits`, `/main-benefit`, `/minimalist-white` | `/push-in`, `/label-trace` | Obat resep, nikotin, dll. ditolak oleh safety gate UGC. Tanpa klaim kesehatan. |
| **Home / dekor / kitchenware** | product-photoshoot, ugc-video | `review`, `tutorial`, `product` | `lifestyle-scene`, `hero-banner` | `/kitchen-scene`, `/on-desk`, `/usage-guide`, `/before-after` | `/pull-back`, `/topdown-dive`, `/crane-reveal` | Before/after hanya kontras lingkungan, bukan klaim hasil. |
| **Fitness / sport** | ugc-video, product-photoshoot | `review`, `tutorial`, `try-on` | `lifestyle-scene`, `ad-creative-pack` | `/gym-bag`, `/three-reasons`, `/vertical-hook`, `/reel-cover` | `/impact`, `/whip-pan` | — |
| **Packaging / FMCG umum / retail** | product-photoshoot, brand-asset-creation (packaging), ads-studio | `unboxing`, `product` | `product-shot`, `ad-creative-pack`, `social-carousel` | `/retail-stack`, `/shelf-ready`, `/bundle`, `/new-drop`, `/swipe-opener`, `/share-card`, `/saveable-tip` | `/label-trace`, `/push-in` | Teks label wajib direproduksi persis. |
| **Brand baru (tanpa aset)** | brand-asset-creation → lalu ads-studio / product-photoshoot | — | — | `/moodboard`, `/signature-frame` | — | Brand strategy tidak dikarang kecuali diminta. |
| **Konten Halloween / personal (bukan produk)** | recipe karakter Halloween | — | — | — | `/vampire-castle`, `/full-moon-werewolf`, dst. (17 recipe) | Butuh foto potret; identitas dijaga. |
| **Iklan video yang sudah ada** | ad-multiplier | — | — | — | — | Edit (ganti orang/produk) atau Recreate (market/bahasa baru) atau Hook/CTA. |

---

## 2. Workflow `/ugc-video` (termasuk "SaaS UGC")

### Kapan dipakai
Video UGC jadi (bukan script, bukan plan teks, bukan still, bukan edit footage, bukan testimoni/impersonasi). Satu pipeline, **enam format**; pilih tepat satu. Default = `review`.

| Format | Hasil | Board |
|---|---|---|
| `review` | Kreator dewasa (generated/consent) demo produk atau cerita; produk opsional | 8 slot |
| `product` | Produk jadi hero, voiceover off-screen native; tanpa pembicara on-camera | 4 slot |
| `unboxing` | Kreator membuka paket dan bereaksi | 4 slot |
| `try-on` | Kreator memakai item, demo fit/tekstur | 8 slot |
| `tutorial` | Kreator demo pemakaian dengan label `Step N — Heading` | 4 slot |
| `website` | Website/app asli (capture) + presenter (= "SaaS UGC") | tanpa board |

> Catatan audit: `/saas-ugc` dan `SaaS UGC` **bukan** preset terdaftar — server mengembalikan instruksi generik "unknown token". Deskripsi tool menyebut "UGC-style ad for a website / SaaS / store / product page from its URL ('SaaS UGC')" dan rutenya adalah `ugc-video` format `website` + referensi `saas-*` (`saas-monologue`, `saas-clip-prompt`, `saas-ugc-character`, `website-capture`, `screen-broll-and-composite`).

### Langkah persis (tool + model)
1. **Safety & truth gate** (sebelum intake): kreator hanya generated adult 21+ atau dewasa non-publik yang consent; tolak tokoh publik/selebriti/anak; jangan clone suara. Tolak promosi politik, produk dewasa, judi, obat/rx, tembakau/nikotin, senjata, barang palsu, finansial berisiko, malware, dll. `approved_claims` = allowlist lengkap; tanpa allowlist → copy tanpa klaim. Tidak ada testimoni sintetis.
2. **Intake & aset**: lampiran lokal → `media_upload_widget` (atau `media_upload` → PUT → `media_confirm`); URL gambar → `media_import_url`. Durasi integer ≥ 4 detik wajib (jangan asumsikan 15).
3. **Duration planning** — `sandbox_exec`: `python3 "${HF_WORKFLOWS}/ugc-video/scripts/plan_duration.py" --input output/ugc-duration.json`. Klip Seedance 4–15 dtk. Contoh: 16 → 12+4; 19 → 15+4; 31 → 15+12+4; 46 → 15+15+12+4.
4. **Kreator (character)** — `generate_image` `soul_2` (Soul 2.0), `aspect_ratio:"3:4"`, `quality:"2k"`; satu `character_media_id` untuk seluruh video (jangan regenerasi di tengah). Format `product` melewati langkah ini.
5. **Board** (format fisik) — `generate_image_batch` model `gpt_image_2_6` (GPT Image 2.6 Sunburst), `21:9`, `resolution:"2k"`, `quality:"high"`; strip 21:9 berisi shot 9:16 (8 atau 4 slot). Board dibuat **berurutan**; board K memakai board K-1 yang sudah dibersihkan.
6. **De-slop cleanup wajib** — `generate_image_batch` model `seedream_5_5`, `count 1`, `aspect_ratio 21:9`, `resolution 2k`, input = result_url board mentah (di-`media_import_url` dulu). Lalu inspeksi visual. Hanya hasil bersih yang terinspeksi yang boleh menyemai board/video berikutnya.
7. **Klip video** — tulis semua prompt dulu, lalu `generate_video_batch` model `seedance_2_5`, `mode:"omni_reference"`, `generate_audio:true` (audio/ucapan native; tanpa TTS terpisah), 9:16, maksimal 12 request per batch, `count:1`, indeks stabil. Tunggu dengan `jobs_wait` (≤12 job, `timeout_seconds:15`).
8. **Inspeksi klip** — identitas/produk, durasi aktual, framing, ucapan, teks (Step N wajib di tutorial; teks lain dilarang). Perbaiki hanya klip gagal.
9. **Assembly & caption** — load workflow `video-montage` dengan URL klip berurutan. Caption fisik opt-in; website caption default ON.
10. **Delivery** — `register_result` sekali dengan `kind:"ugc_video"`, `media_id` final, `run_id`.

### Template prompt (verbatim, inti)

**Cleanup Seedream 5.5 (setiap board):**
```text
KEEP EXACTLY the framing, composition, slot layout, camera distances, poses,
identity, body, product geometry and real label. Change only micro-realism:
natural skin/material texture, gentle daylight and fine sensor noise, authentic
phone photo, deep focus. Preserve face proportions exactly. Avoid waxy skin,
beauty filters, oversaturation, HDR glow, oversharpening and cinematic bokeh.
No added watermark or text. Preserve existing tutorial Step N headings exactly.
```

**Closing block karakter Soul 2.0 (append verbatim di akhir setiap prompt kreator):**
```text
Self-portrait selfie shot on iPhone front-facing camera held by the subject at arm's length — head and shoulders fill the frame, casual handheld framing, slight natural tilt, slightly off-center, slightly imperfect, not posed. Phone-sensor grain and realistic skin texture preserved, no retouch, no smooth-skin filter. Authentic UGC creator phone selfie, NOT editorial portrait, NOT fashion magazine.
```
Ekspresi yang disetujui (pilih satu, jangan `warm smile`), mis.: `mid-thought, slight half-smile, eyes glancing slightly off-lens`; `caught mid-laugh, soft natural laugh, head slightly tilted`; `wide-eyed mid-gasp, lips parted, brows lifted — caught at the start of a reaction`. HARD BAN frasa: `centered composition at eye-level`, `straight-on`, `editorial portrait`, `glowing skin`, `flawless skin`, `poses`, `warm smile at the camera`, apa pun yang menyiratkan tripod/studio strobe/ring light. **Tidak boleh ada produk di gambar karakter.**

**Struktur prompt klip Seedance (review, 8 cut) — verbatim:**
```text
Style & Mood: UGC iPhone aesthetic, [light description matching the board], [SELFIE: front-facing camera, intimate handheld feel | STATIC: locked-off static camera, completely static, frozen frame | MIXED: starts SELFIE handheld, hard-cuts to STATIC locked-off, hard-cuts back to SELFIE handheld — POV alternates per cut], social media vertical format.

Narrative Summary: [1 sentence stating what happens in this clip ... NATURAL (DEFAULT) — close with `performed by a natural, engaged creator — genuine reactions, lively but human, never staged screaming energy` ...].

Dynamic Description:
Cut 1 (0-Xs) — [framing distance per board slot 1 ...] [POV per slot 1]: [action from slot 1, explicit hand allocation (role of EACH hand, ≤ 2 simultaneous hand roles), 2+ micro-behaviors, expression, and — only when present — product placement]. Hard cut to.
Cut 2 (...) — ... Hard cut to.
... (sampai Cut 8, tanpa marker setelah Cut 8)

Static Description: [1-2 sentences: setting, ambient details, props, light direction — match the board image's environment].

Audio: She speaks to camera, iPhone microphone audio with natural room tone[...]: "[monologue_segment, distributed across the 8 cuts at natural phrase boundaries]"

Facial features clear and undistorted, consistent clothing throughout. Shot on iPhone, natural lighting, social media aesthetic. [...]. No on-screen text, no subtitles, no captions, no watermarks, no legible text on any object except [when a product exists: the product's own label and] the garment's own large fictional print, no real brand logos anywhere, no cinematic grade, no film grain, no bokeh, no lens flare, no fisheye lens, no ultra-wide distortion, no slow motion, no beauty filter, no third arm, no extra hands, no duplicated limbs, no deformed hands.
```
(Teks lengkap: `raw/workflows/ugc-video__ugc-clip.md`. `Hard cut to.` wajib verbatim — tujuh marker.)

**SaaS/website clip (satu shot talking-head, tanpa board):** urutan bagian = Subject + identity → Framing (9:16, medium shot, kreator ~2/3 frame, kepala di tengah, tangan di luar 15% bawah) → Setting (self-film, ponsel disandarkan, rumah nyata) → Action + delivery (US accent, ~2.4–2.7 words/sec) → Spoken line verbatim → Audio (iPhone front-camera mic, tanpa musik) → dua hard ban (produk hanya muncul di akhir; jangan pernah render website/UI). Detail: `raw/workflows/ugc-video__saas-clip-prompt.md`.

### Aturan per format (ringkas)
- **product**: wajib referensi produk asli; produk hero di setiap slot; orang hanya tangan/crop/POV; voiceover saja, tanpa lip-sync; jangan pakai `generate_audio`/narasi TTS.
- **unboxing**: board 1 slot 1 = kotak tersegel bertape, tanpa produk; reveal di slot 2; kotak hilang selamanya setelah itu; tanpa foto paket → kotak cokelat polos tanpa branding.
- **try-on**: slot 1 = outfit pra-pakai + satu kantong kraft polos; mulai slot 2 produk sudah dipakai; tanpa adegan ganti baju; slot 4 & 6 macro garment tanpa tangan; tanpa cermin/refleksi; tanpa CTA di akhir.
- **tutorial**: analisis penggunaan produk wajib; penomoran global `4*(J-1)+1`…`4*J`; tiap slot satu caption `Step N — Heading` (English Title Case); CTA talking-head ~0.5–1 dtk di akhir board terakhir.
- **website**: konten layar = piksel capture asli; jangan minta user merekam layar; kartu screenshot overlay di atas kreator (tidak full-screen); capture gagal → satu pilihan: kirim screenshot atau versi talking-head saja.

### Larangan (forbidden mistakes)
- Lanjut dari board mentah tanpa cleanup Seedream ("inspection alone is not cleanup").
- Mengganti model terkunci saat tidak tersedia, atau provider-hopping untuk menghindari moderasi.
- Bake teks ke generation (kecuali Step N tutorial); greeting/reintroduksi produk setelah board 1.
- Resubmit seluruh batch karena satu indeks gagal; resubmit karena timeout (poll ID yang ada dulu).
- Mengarang pembelian, hasil, rating, review, before/after; kreator generated bukan "customer nyata".
- Menampilkan nama model, job ID, fase internal ke user.

---

## 3. Workflow `/product-photoshoot`

### Kapan dipakai
Still image produk: packshot, katalog, lifestyle, banner, carousel, ad pack statis, virtual model try-on, konseptual, restyle.

| Mode | Intent |
|---|---|
| `product-shot` | Packshot studio netral/stylized, katalog, Shopify |
| `lifestyle-scene` | Produk di lingkungan nyata / sedang dipakai |
| `closeup-product-with-person` | Produk ketat + tangan / sebagian wajah |
| `pinterest-pin` | Still vertikal native Pinterest |
| `hero-banner` | Header web/email/kampanye lebar |
| `social-carousel` | 3–10 slide produk terhubung |
| `ad-creative-pack` | Varian paid-social statis terkoordinasi |
| `virtual-model-tryout` | Produk dipakai model dewasa generated |
| `conceptual-product` | Surreal, floating, splash, sculptural, CGI |
| `restyle` | Ubah estetika gambar, subjek tetap |

### Langkah persis
1. **Intake**: parse brief (deskripsi/gambar, mode, jumlah varian, arah visual, rasio, teks persis, palet). Mode hands-off (`full auto`, `just do it`, dll.) → tanpa pertanyaan: **3 varian**, `clean-studio`, `1:1`, warna dari produk atau netral. Pertanyaan maks 3 dalam satu panggilan, prioritas: deskripsi produk → preset → jumlah varian → rasio → triage iterasi. Jangan tanya model, resolusi, lensa, Kelvin, f-stop, nama fotografer.
2. **Input media**: gambar lokal → `media_upload_widget({type:"image",multiple:false,min_files:1,max_files:1})`; URL → `media_import_url`. `restyle`, `virtual-model-tryout`, `closeup-product-with-person` wajib punya gambar sumber.
3. **Route & load referensi** via `get_preset_instructions`: `references/<mode>.md`, `typography`, `photography-vocabulary`, `photographer-references`, `negative-prompts`, `refinement-pass` (jangan load ke-10 mode).
4. **Verifikasi model**: `models_explore({action:"get",model_id:"nano_banana_pro"})` sekali (image reference + 2K).
5. **Generate**: `generate_image_batch`, per request `{"model":"nano_banana_pro","prompt":"<assembled mode prompt>\n\nresolution: 2k","aspect_ratio":"<mode ratio>","resolution":"2k","count":1,"medias":[{"value":"<media_id>","role":"image_references"}]}`. Grup submit ≤6, grup wait ≤8; `jobs_wait` `timeout_seconds:15`.
6. **Konsistensi set** (produk teks-saja, multi-view): generate indeks 0 dulu, lalu pakai job ID-nya sebagai referensi semua varian lain.
7. **Refinement** (hanya untuk defect teramati/permintaan spesifik): indeks & rasio sama, referensi = job terbaru indeks itu; maks 2 refinement; total maks 3 submission per indeks.
8. **Delivery**: `show_generation_by_ids` **sekali** berisi final per indeks, berurutan. Setelah 12 panggilan `jobs_wait` aktif → berhenti, laporkan yang pending.

### Template prompt (verbatim — mode `product-shot`)
```text
[SUBJECT]
Hero shot of {{exact product description from reference or user input}}, {{material/finish details}}, {{label/branding visible if applicable}}.

[COMPOSITION]
{{Camera angle}}, {{framing}}, {{rule-of-thirds placement}}, {{negative space directive}}.

[LIGHTING]
{{Lighting setup with direction and quality from photography-vocabulary.md}}. {{Color temperature in Kelvin}}. {{Shadow behavior}}.

[LENS & CAMERA]
Shot on {{focal length}} lens, aperture {{f-stop}}, {{depth of field directive}}, sharp focus on {{specific area}}.

[MATERIALS & TEXTURE]
{{Surface treatments}}, {{reflections}}, {{micro-details}}.

[COLOR PALETTE]
Dominant tones: {{2-3 colors aligned with known brand context}}. {{Contrast directive}}.

[STYLE REFERENCE]
{{Concrete craft descriptors extracted from 2-3 matching entries in photographer-references.md}}. Commercial product photography, magazine editorial quality. Never include the source names.

[BRAND INTEGRATION]
{{Known brand colors}}, {{brand mood — clean / warm / edgy / refined}}.

[QUALITY MARKERS]
Tack-sharp, hyper-detailed, photorealistic, commercial-grade.

[AVOID]
{{universal + anti-text-warp from negative-prompts.md}}

resolution: 2k
```
Style preset `product-shot`: `clean-studio`, `dramatic-studio`, `minimal-design`, `etsy-handmade`, `luxury-editorial`, `vibrant-color`, `floating-product`, `ingredient-flatlay`. Rasio: Shopify/katalog `1:1`; IG e-commerce `4:5`; web hero `3:4`/`4:5`; Pinterest `2:3`. Template mode lain: `raw/workflows/product-photoshoot__<mode>.md`.

**Negative prompt universal (selalu):**
```text
[AVOID]
no AI artifacts, no warped or smeared text, no fake words baked into the image,
no plastic look, no waxy surface, no cartoonish rendering,
no extra fingers, no extra limbs, no melted geometry, no doubled subjects,
no oversaturated HDR, no HDR halos, no oversharpened look,
no flat fluorescent lighting, no harsh on-camera flash,
no generic stock photography poses, no cliché compositions,
no random unrelated brand logos, no watermarks, no signatures,
no AI sheen on hair or skin, no doll-like rendering, no airbrush look,
no flat solid color bands, no empty rectangular areas, no dull gradient zones
that look out of place from the rest of the scene.
```
Tambahan: **Anti-uncanny** (ada manusia), **Anti-text-warp** (ada label: `no warped product label text, no garbled letters, no fake brand names, no melted typography, no doubled labels, no fictional logos.`), **Anti-stock-feel** (ad/hero/lifestyle), **Anti-aesthetic-mixing** (restyle).

**Typography — Three-Case Rule:**
1. User memberi teks persis → masukkan langsung:
```text
[TYPOGRAPHY]
Integrated typography in the scene reads "New Drop" — set in {{font style: bold sans-serif / elegant serif / hand-lettered / clean modern}}, positioned {{naturally within the composition}}, color {{contrasting with background for legibility}}.
```
2. User akan overlay sendiri (Figma/Canva) → baru minta area tenang:
```text
[COMPOSITION FOR TEXT OVERLAY]
Leave one area of the frame visually calm and tonally uniform — natural soft gradient, atmospheric blur, or smooth surface — so the user can overlay typography in post-production. This area must still feel like part of the scene (sky, blurred background, surface), NOT a hard-edged empty rectangle.
```
3. User tidak menyebut teks (default) → jangan sebut teks/zona overlay sama sekali. Jangan pernah pakai frasa `clean negative space` / `reserved white space`.

### Larangan
- Mengganti `nano_banana_pro`, menurunkan dari 2k, atau lupa baris akhir `resolution: 2k`.
- Nama fotografer/publikasi/retailer/kompetitor di prompt, pertanyaan, log, atau delivery (hanya descriptor konkret).
- `count:N` untuk varian berbeda; menampilkan first pass/refinement usang di galeri final.
- Mengarang klaim, material, harga, warna brand, copy label.
- Me-regenerate job yang lambat (timeout ≠ izin regenerasi); retry error safety/kuota/billing.

---

## 4. Workflow `/ads-studio`

### Kapan dipakai
Ad creative (termasuk Meta/Facebook/Instagram) untuk produk atau brand: dari website brand, brand/produk Ads Studio yang ada, link halaman produk, foto produk + deskripsi, atau prompt saja. Jika `ads_studio_list_brands` tidak tersedia → Ads Studio tidak aktif; arahkan ke https://higgsfield.ai/ads-studio dan berhenti.

### Langkah persis
1. **Mulai dari brand atau produk.**
   - Brand: `ads_studio_list_brands` (reuse `status: done`), brand baru → `ads_studio_create_brand` dengan URL website. Hanya nama → server membalas `needs_confirmation: true` + `suggested_website`; konfirmasi satu baris ke user. Jangan menebak domain.
   - Link: domain/homepage = brand; path `/products/...` = produk.
   - Produk: `ads_studio_add_product` (`url`, `text`, `images`); foto chat → `media_upload_widget` → `media_confirm` → kirim `url`.
   - Prompt tanpa apa pun untuk di-file → langsung quote + generate dengan `prompt`.
2. **Tunggu sampai terbaca** (riset brand ~1,5 menit; produk ~1 menit). Beritahu user, **akhiri giliran**; jangan polling. Siap = produk `status: completed` (+ `images_count` > 0 jika dari halaman), `texts_ready: true`, brand `status: done`.
3. **Tawarkan + quote**: `ads_studio_list_products` → `ads_studio_quote` dengan argumen persis yang akan dipakai generate; sebutkan `credits`; tunggu **"ya" eksplisit**. Alokasi dari app: kirim utuh ke `ads_studio_generate` (server meminta konfirmasi native / `approval_required` → setelah ya, ulang dengan `expected_credits`).
4. **Generate** — `ads_studio_generate` sekali: `product_ids` / `include_brand:true` / `prompt`; `brand_id` opsional (`brand_kit:false` untuk tanpa tampilan brand); `images` ≤4 (`role:"product"` atau `"style"`); `total` (≥1 per subjek; "dua produk, tiga iklan masing-masing" = `total: 6`); `aspect_ratio` ∈ `1:1` (default), `9:16`, `16:9`, `3:4` — **`4:5` tidak tersedia**; `objective` hanya bila jelas (`sales`, `leads`, `traffic`, `awareness`, `engagement`); `idempotency_key` unik dan diulang saat retry yang sama.
5. **Ikuti run**: `ads_studio_get_run` hanya saat user bertanya. `status: done` + `still_rendering: true` = belum siap. Jangan kirim `run_id`/`concept_id` ke `show_generation_by_ids`/`jobs_wait`/`job_status`.

### Recovery penting
`partial: true` → laporkan run yang jalan; produk `not_started` hanya di-generate ulang terpisah dengan key baru jika user mau. `ADS_STUDIO_UNAVAILABLE` → cek `ads_studio_list_runs` dulu, jangan retry dengan key baru. Edit/variasi → arahkan ke web app.

### Larangan ("Never")
- Polling `ads_studio_get_*`/`list_products` dalam loop.
- Quote/generate saat produk `queued`/`in_progress`, `texts_ready: false`, atau brand `running`.
- Kirim foto produk + permintaan iklan ke `generate_image`.
- Riset domain yang tidak disebut siapa pun; generate sebelum user setuju harga.
- Kirim `4:5` atau objective yang tidak tersirat; reuse `idempotency_key` untuk batch berbeda / key baru untuk retry.
- Menyamakan brand kit Ads Studio dengan brand kit Marketing Studio.

---

## 5. Workflow `/ad-multiplier`

### Kapan dipakai
"Multiply my ad": satu video sumber 4–30 detik → N video independen. Mode:
- **Edit** (default): ganti/tambah/hapus/modifikasi orang, produk, objek, pakaian, background, atribut, teks target — motion, timing, audio sumber tetap.
- **Recreate**: re-shoot iklan untuk market/audiens/bahasa/cast/produk/setting baru (`ad_multiplier_v2`).
- **Hook atau CTA saja**: `mode:"sections"`, `section:"hook"|"cta"|"both"`.
Jika ambigu: tanya satu pertanyaan (pertahankan footage atau re-shoot?).

### Langkah persis — Edit mode
1. **Stage 1 intake** (sekali): edit + daftar output / N; ada referensi gambar pengganti atau tidak; resolusi `720p` (rekomendasi) atau `1080p`.
2. **Stage 2** register, probe (`ffprobe` via `sandbox_exec`, durasi 4.0–30.0 dtk inklusif; di luar itu → stop), analisis sumber sekali.
3. **Stage 3** rencana output berurutan (zip list, tidak ada Cartesian product).
4. **Stage 4** referensi: gambar user → media_id + URL; orang dewasa tanpa referensi → **Soul 2.0** `generate_image` `soul_2`, tanpa `medias`/`soul_id`, `count:1`, `aspect_ratio:"3:4"`, `quality:"2k"`, prompt natural 140–190 kata dengan kontras dua sumbu (presentasi rasial/etnis berbeda + gaya rambut berbeda). Jangan untuk anak/remaja/hewan/objek.
5. **Stage 5** tulis satu prompt edit per output (kontrak `prompt-writer`, ≤3900 karakter).
6. **Stage 6** submit satu per satu: `generate_video` `{"model":"ad_multiplier","prompt":"<validated prompt verbatim>","count":1,"duration":ceil(SOURCE_DURATION),"duration_policy":"strict","aspect_ratio":"auto","resolution":"720p","mode":"video_edit","generate_audio":false,"medias":[{"value":"<source media id>","role":"video"},{"value":"<@Image1 id>","role":"image"},...]}`. Jangan panggil `seedance_2_5` langsung.
7. **Stage 7** finalisasi (`media-pipeline`): reserve `media_upload` → satu `sandbox_exec` (download sumber + hasil, ekstrak audio default sumber, trim/remux, QC durasi/aspek/resolusi/audio, PUT) → `media_confirm` hanya untuk HTTP 200. Maks 4 output per call.

### Template prompt (verbatim)
**Blok preservasi teks (wajib persis sekali di setiap prompt):**
```text
Preserve every caption, subtitle, and other untargeted on-screen text element from @Video1 exactly as it appears, including its wording, styling, placement, animation, and timing. Text physically attached to a replaced target follows that replacement.
```
**Eksklusi orang yang diganti:**
```text
The original source person identified as [target] in @Video1 must never appear in any frame of the output. Replace that person completely with [ALIAS] from [@ImageN] in every appearance, transferring the complete reference-defined look and retaining only the original performance, pose, blocking, interactions, and timing.
```
**COMPACT** (dilarang untuk penggantian identitas orang):
```text
TASK - VIDEO EDIT:
Preserve every caption, subtitle, and other untargeted on-screen text element from @Video1 exactly as it appears, including its wording, styling, placement, animation, and timing. Text physically attached to a replaced target follows that replacement.
<start>-<end>s: keep everything exactly the same
<start>-<end>s: <one operation sentence>. Keep every unrequested element, camera motion, lighting treatment, and overall color grading from @Video1 exactly the same.
```
**DETAILED**:
```text
[@ImageN] — [ALIAS], the complete replacement look for [TARGET]: [complete visible identity, optional visible build/stature when discernible, hair, outfit, footwear, headwear, eyewear, jewelry, and accessories]. Transfer this entire look from @ImageN, including the full outfit and all worn accessories.
Preserve every caption, subtitle, and other untargeted on-screen text element from @Video1 exactly as it appears, including its wording, styling, placement, animation, and timing. Text physically attached to a replaced target follows that replacement.
Video edit. Keep this @Video1 clip exactly as it is — the same shots and cuts, camera moves, framing, composition, unmapped performers, setting, untargeted held and environmental props, lighting, pacing, and timing. Change only [complete scope], keeping source blocking, poses, motion, position, screen placement, and timing while rendering each replacement person's complete image-defined look.
1. [REPLACE | MODIFY | REMOVE | ADD] — [mapped target and operation, complete-look @ImageN binding when present, resolved clothing override when present, temporal scope, source-person exclusion when required, and interaction/reflection handling].
[IDENTITY | REFERENCE | EDIT] lock: [every mapping, untouched-content protection, anti-bleed rules, and generated two-axis profile when present].
Render [one imperative summary transferring each replacement's complete reference-defined look, including clothing and accessories, while inheriting only source performance and timing].
Everything else — [untouched people, objects, untargeted wardrobe, text, environment, lighting, the camera moves and all timing] — stays exactly the same.
```
Kalimat operasi COMPACT: `Replace only [target] in @Video1 with [replacement] from [@ImageN]` · `Modify only [target] in @Video1 so that [change]` · `Remove only [target] from @Video1 and reconstruct the revealed area consistently with its immediate surroundings` · `Add only [element] at [caption-grounded placement] in @Video1`.

### Recreate (ringkas)
`generate_video` `{"model":"ad_multiplier_v2","prompt":"<permintaan user ≤4000 char>","count":1,"resolution":"720p","medias":[{"value":"<source>","role":"video"},{"value":"<image>","role":"image"}]}` — hanya `prompt`, `medias` (≤20 gambar), `resolution`, `count` (+ `mode`/`section`). Jangan kirim `duration`, `aspect_ratio`, `generate_audio`, `language`, `use_unlim`, `use_free_gens`. Credits saja (tanpa unlim), butuh Pro plan. Jangan trim/QC hasil — job selesai = deliverable. Hook 4–15 dtk, CTA 4–5 dtk; dicadangkan 15/5/20 dtk, dibayar sesuai render.

### Larangan
- Trim/split/loop/clamp sumber di luar 4–30 dtk.
- Menghapus/menambah caption otomatis; mempertahankan pakaian orang yang diganti secara default.
- Tag media salah kapitalisasi (`@video1`, `@image1`) atau UUID/URL/job id di prompt.
- Batch submit / galeri multi-hasil; resubmit posisi yang masih pending; menyerahkan preview silent widget sebagai final.
- Mengirim final silent padahal sumber punya audio (ekstraksi gagal → jangan deliver).

---

## 6. Workflow `/thumbnail-generation`

### Kapan dipakai
"youtube thumbnail", "video cover", "instagram cover", packaging viral untuk video. Wajib di-load sebelum `generate_image` langsung.

### Langkah persis (pipeline: concept framework → casting → scene → 4K render → surgical tweaks → text)
1. Kumpulkan input; load `/thumbnail-generation/references/thumbnail-frameworks`; brainstorm ≥5 konsep (16 framework, prinsip information gap). **Gate teks**: default render bersih tanpa teks; bake teks hanya atas permintaan eksplisit. **Gate karakter**: wajah/karakter yang diberikan selalu di-Identity-Lock; tanpa foto → tanya sekali (diri sendiri / orang generated / tanpa orang). **Gate jumlah varian**: tawarkan ~4.
2. Referensi thumbnail: tanya sekali **Match** atau **Unique take**; analisis dengan vision sendiri ke JSON kontrak; referensi tidak pernah masuk `medias`.
3. Upload wajah/logo (`media_upload_widget` / `media_upload`+PUT+`media_confirm`).
4. Logo 3D (opsional): `generate_image` `gpt_image_2_6`, `resolution:"4k"`, `aspect_ratio:"1:1"`, `quality:"high"`.
5. Susun satu prompt per varian dari blok 1–11; 6. Submit paralel satu `generate_image` per varian: `model:"nano_banana_pro"`, `resolution:"4k"` (jangan `count`).
7. Post-render check (identitas, teks liar, terbaca di ~120px; maks 2 re-render).
8. Tweak: `seedream_5_5` `resolution:"2k"` i2i (fallback `seedream_v4_5` `quality:"high"`).
9. Teks overlay deterministik: `bake_text_overlay.mjs` di `sandbox_exec` (gaya `beast` default, `fire`, `neon-lime`, `clean-glass`, `marker`; 2–6 kata).

### Template prompt (verbatim, inti)
- **Blok 1 Frame contract:** `Bold, punchy YouTube-thumbnail composite — poster-grade, photoreal and high-impact, NOT a muted cinematic movie still, <ratio note>, single unified frame — no split-screen, no diagonal divide, everything blends smoothly and organically across the same continuous shot.`
- **Blok 3 default:** `No text, no readable UI labels, no watermark.`
- **Blok 10 Lighting rig:** `signature YouTube thumbnail lighting rig on the subject — a strong KEY LIGHT sculpting the face with crisp highlights and controlled falloff, a soft dreamy DREAM LIGHT fill lifting the shadows with a subtle cinematic glow, and a defined BACK LIGHT + HAIR LIGHT tracing a clean bright rim along the hair, shoulders and silhouette, separating the subject sharply from the background.`
- **Blok 11 Grade:** `vivid high-impact color grade, punchy high contrast, bright clean exposure, rich saturated colors that pop off the screen, deep blacks and bright highlights, crisp and glossy, poster-punchy, cohesive as one image. <ratio>.`
- **Identity Lock:** `CHARACTER N: the person from attached face reference #K — IDENTITY LOCK: reproduce this exact person with a photographic identity match — same bone structure, eye shape, nose, lips, jawline, skin tone, hairline and hair texture as the reference photo. Do NOT beautify, do NOT average with other faces, do NOT restyle the face; it must be recognizably the same person at a glance. Expression: <emotion phrase>.`
- **3D logo (GPT Image 2.6):** `Transform the attached 2D logo into a premium 3D logo render: extrude the exact logo shapes into glossy dimensional volumes, keep every letterform, proportion and brand color EXACT, high-end CGI product-render finish with soft studio reflections, subtle bevels, crisp edges, floating on a clean dark neutral studio background with a soft contact shadow. Centered, generous margins, no extra text, no watermark.`
- Blok lengkap 1–11, split frames, 11 emosi, alternate takes, surgical tweaks: `raw/workflows/thumbnail-generation.md`.
- Framework #11 **Product**: produk sebagai SUBJECT (hero, tajam, label sendiri dikecualikan) — produk menjadi jawaban atas pertanyaan judul.

### Larangan
- `nano_banana_2` (tier Flash) atau resolusi default 1k; `count:N` untuk varian.
- Referensi thumbnail di `medias`; mengganti wajah yang diberikan dengan orang asing; generate orang sebagai default diam-diam.
- Bake teks hanya karena framework berteks terpilih otomatis; logo/brand jaringan asli di BAKED UI.
- Seedream tidak punya 4:5 → turunkan tweak ke 3:4 dan beri tahu.

---

## 7. Workflow `/brand-asset-creation`

### Kapan dipakai
Logo, identitas visual, brand kit, brandbook, mockup, merchandise, packaging, signage, grafis sosial, poster, banner, deck branded; juga recolor/export logo SVG/PNG resmi meski tanpa generate.

### Langkah persis
1. Klasifikasi: `apply-existing` / `extend-partial` / `create-identity` (hanya jika diminta eksplisit).
2. Baca state: `sandbox_exec` → `python3 ${HF_WORKFLOWS}/brand-asset-creation/scripts/brandkit.py state --action get_status` (restore snapshot percakapan dulu sesuai `handoff`).
3. Intake (`intake`), 4. analisis & kunci aset resmi (`asset-analysis`, `lock_authoritative_*`, `set_visual_axes`).
5. Slot minimum: logo-only → logo; teks sosial/packaging/poster/signage → logo + palette + typography; brandbook/deck → ketiganya.
6. Bangun slot yang kurang (Design Brain, concept boards); urutan logo baru interaktif: **palette options → pilih → `approve_palette` → 3 kandidat logo** (Recraft, via logo prompt enhancer).
7. Review gabungan HTML (opsional) → 8. lanjutkan deliverable awal → 9. load modul output (logo, palette, typography, brandbook, deck, sosial, poster, packaging, signage, merch, mockups) → 10. QA & `approve_brandbook_element` setelah approval eksplisit.
- Upload: reserve `media_upload` dulu → restore → render/export → `curl -f` PUT dalam **satu** `sandbox_exec` → `media_confirm` (SVG/HTML/JSON/PDF/PPTX sebagai `type:"file"`; PNG/JPG `type:"image"`). Batas command 128.000 karakter.

### Invariant & larangan
- Salin nilai Brand Lock verbatim (hex, font, radius, spacing) ke setiap prompt; jangan turunkan tiap aset sendiri-sendiri.
- Jangan redraw logo upload; pakai SVG Recraft yang disetujui persis; recolor hanya via `brandkit.py logo-export` (`single_color` untuk satu warna).
- Jangan menjalankan prompt enhancer/Recraft bila logo resmi ada.
- Grafis sosial: GPT Image 2.6 dengan referensi logo + typography; jangan compose dengan Pillow/sandbox; tidak disebut editable.
- Jangan mengarang misi, nilai, harga, klaim, statistik; jangan narasikan proses internal ke user (maks satu kalimat status per batch).
- Kegagalan Recraft/preview → retry sekali lalu stop; geometry mismatch logo-export → stop, tanpa fallback generatif.

---

## 8. Workflow `/ai-influencer`

### Kapan dipakai
Membuat karakter AI Influencer (character sheet) lewat chat.

### Langkah persis
1. Perintah kosong → `ai_influencer_prepare({})` (server mengacak tier + grup karakter). Trait spesifik → `ai_influencer_get_options({})`, map ke option ID, quote dengan `selection` (+ `tier` hanya jika diminta). Contoh → `ai_influencer_list_presets({})`; reuse → `ai_influencer_get_settings({job_id})` lalu quote dengan `randomize:false`.
2. Quote mengembalikan `params` + `credits` tanpa membuat job. Laporkan desain & harga; lanjut kecuali preview-only/budget terlampaui. `ai_influencer_generate` dengan `params` **tanpa diubah** dan `max_credits` = harga quote (atau budget user lebih rendah).
3. `jobs_wait({jobs:[{index:0,job_id}],timeout_seconds:15})`; jangan resubmit saat timeout; jangan panggil display tambahan.
4. Tawarkan animasi **Genjutsu**; setelah setuju dan karakter dipilih → `get_presets` `{"source":"genjutsu","category":"genjutsu","initial_inputs":{"character_sheet":[{"id":"<completed image job UUID>","type":"image_job"}]}}`. User memilih preset & klik Generate sendiri.
- Free gens: hanya atas permintaan eksplisit, `free_gens_remaining` diketahui > 0, `use_free_gens:true`, `max_credits:0`; tidak pernah fallback ke credits.

### Larangan
`generate_image` untuk sheet, prompt character-sheet karangan, membuka builder UI, melatih Soul; re-randomize antara quote dan submit; memanggil `generate_video`/`execute_preset` setelah galeri Genjutsu dibuka.

---

## 9. Workflow `/website-builder-flow` (konteks produk/SaaS)

### Kapan dipakai
Landing page, web app, browser game. Wajib sebelum `create_website`/`website_repo_access`/`deploy_website`/`website_db`/`website_secrets`/`publish_website`.

### Langkah persis
1. Tentukan `type` (pilihan user): `website` (produk mandiri, **tanpa** AI generation & tanpa integrasi Higgsfield, brand independen, Tailwind/CSS custom), `app` (Sign in with Higgsfield + fnf SDK, UI Quanta, template `studio`/`preset`/`app-detail`), `game` (multiplayer rooms, `category` genre). **Generasi media apa pun = selalu `app`.** Di pesan pertama yang sama tanyakan juga publish ke community feed (ya/tidak).
2. Website: wajib tanya **Animated (recommended)** vs **Non-animated** → `template:"scroll-scrub"` atau tanpa template.
3. Selalu set `subdomain` (>4 karakter, huruf kecil/angka/tanda hubung tunggal, mudah diingat).
4. Ikuti satu flow penuh: `references/website-flow.md` atau `references/app-flow.md` (atau `game-flow.md`).
5. Cover + metadata **selalu** bagian build (`app/src/app-meta.json`: `og_title`, `og_description`, `favicon_url`, `og_image_url`, `marketplace_cover_url`) — tanpa pengecualian "simple app"; video cover hanya dengan izin.

### Larangan
Menawarkan "bring your own image/video API" di website; import `@higgsfield/quanta/*` pada `type:"website"`; badge "Powered by Higgsfield"; bahasa teknis (git, commit, push, deploy pipeline) ke user non-teknis; minta nilai secret di chat; menulis file berulang (turn economy).

> Catatan audit: 37 referensi website-builder-flow dan 23 referensi brand-asset-creation **tidak** diunduh dalam audit ini (di luar fokus produk/ads); daftar presetnya ada di bagian "Available references" pada file raw masing-masing.

---

## 10. Aturan lintas-workflow (berlaku di semua)

- **`use_unlim`** hanya bila user eksplisit meminta; kirim flag tanpa pre-gate; parameter terkunci di luar `Unlim configs` → tanya (pakai nilai tercakup atau bayar credits); jangan turunkan diam-diam; `unlim_trial_available` → `show_plans_and_credits`; `unlim_choice` → tanyakan pesannya, submit ulang tidak berubah dengan pilihan user. (Blok lengkap: `raw/workflows/ugc-video.md`.)
- **Media**: lampiran lokal → `media_upload_widget` sebagai satu-satunya tool di giliran itu; URL → `media_import_url`; output sandbox → reserve `media_upload` sebelum `sandbox_exec`, PUT di command yang sama, `media_confirm` hanya setelah HTTP 200.
- **Sandbox**: semua ffmpeg/python/download lewat `sandbox_exec`; skrip bundel di `$HF_WORKFLOWS/<workflow>/scripts/` (jangan dibaca ke percakapan, jangan ditulis ulang).
- **Polling**: `jobs_wait` `timeout_seconds:15`, hormati `poll_after_seconds`; timeout/unknown ≠ gagal → jangan submit ulang.
- **Model terkunci**: jangan ganti diam-diam; laporkan slug yang tidak kompatibel dan hentikan fase itu.
- **Kejujuran**: jangan mengarang klaim, harga, statistik, sertifikasi, review, endorsement.

## 11. Kesalahan fatal yang paling sering (checklist)

1. Melewati cleanup Seedream 5.5 pada board UGC (memakai board mentah).
2. Prompt product-photoshoot tanpa `resolution: 2k` di akhir atau dengan nama fotografer.
3. `4:5` di Ads Studio (pakai `3:4`); generate Ads Studio sebelum produk `completed`/sebelum "ya" atas harga.
4. Ad Multiplier: sumber di luar 4–30 dtk, caption dihapus otomatis, pakaian orang lama dipertahankan, final tanpa audio sumber.
5. Thumbnail: render 1k / `nano_banana_2`, teks dibake tanpa permintaan, referensi thumbnail masuk `medias`.
6. Testimoni sintetis / klaim tidak di-allowlist pada UGC.
7. Polling loop (Ads Studio) atau resubmit job pending (semua workflow).
8. `count:N` untuk varian berbeda (product-photoshoot, thumbnail).
9. Website type `website` dengan fitur generasi AI (harus `app`).
10. Recipe: mengetik ulang master prompt alih-alih `{"ref":"preset:/<id>#1"}`; mengirim selfie asli sebagai start frame kedua pada recipe Halloween.
