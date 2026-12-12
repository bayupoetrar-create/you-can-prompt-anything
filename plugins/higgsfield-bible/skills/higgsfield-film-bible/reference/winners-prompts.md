# Bab 06 — Data 34 film pemenang (prompt dan metode asli)

Sumber: aset proyek publik tiap pemenang di Higgsfield, dibaca 12 Des 2026 (14 film Global Film Festival, 20 film Talent Contest). Totalnya 9.758 klip video dan 21.744 gambar, lengkap dengan prompt, model, durasi, lampiran dan Elements. Data mentah per proyek ada di `raw/winners/*.json.gz`; ringkasannya di `raw/winners/_summary_34_winners.json`. Dashboard: https://claude.ai/artifact/UvMgsrD29sWMxxwCXZ6KkX

**Bab ini mengoreksi Bab 00 dan Bab 05** di tempat keduanya bertentangan dengan data ini.

## 1. Temuan utama

- **Tidak ada satu metode yang menang.** Juara 1 Festival (Listen to Meh) memakai Elements di 99% klip. Juara 1 Talent (ANTHROPY) tidak memakai Elements sama sekali dan melampirkan sekitar 4 gambar referensi per klip.
- **Gambar referensi adalah cara paling umum**: 23 dari 34 film memakainya di separuh klip atau lebih. Still adegan dilampirkan sebagai gambar referensi ("exact same location and lighting as reference image"), bukan sebagai start frame.
- **Elements** dipakai di separuh klip atau lebih oleh 18 film. Penamaan berpola: `char_`, `loc_`, `prop_`.
- **Start frame jarang** (3 film di 10% klip atau lebih). **End frame hampir tidak dipakai** (2 film di 5% klip atau lebih).
- **Menyambung adegan** dilakukan dengan melampirkan klip sebelumnya sebagai referensi video dan menulis bahwa klip baru mulai dari frame terakhirnya. 8 film memakainya di 20% klip atau lebih. Ini berbeda dari aturan "extend maksimal satu sambungan" di workflow short-drama.
- **Referensi video juga dipakai untuk memperbaiki klip**: menghapus objek, mengisi potongan, mengunci frame di luar rentang yang diubah.
- **Seedance 2.5 membuat sekitar 94% klip video.** Audio menyala di 98% klip. Resolusi: 33% klip di 480p, 33% di 720p, 30% di 1080p.
- **Durasi klip** nilai tengahnya 15 detik. **Prompt video** nilai tengahnya 6.250 karakter per film. Banyak tim menulis dalam bahasa Mandarin atau Jepang.
- **69% generasi adalah gambar.** Model gambar terbanyak: Seedream 5.0 Pro, Seedream 5.5, Nano Banana Pro, Soul Cinematic, Soul Location, GPT Image.
- **Jumlah generasi per film**: nilai tengah 655, dari 59 sampai 3.104. Kredit nilai tengah sekitar 15.200.

Catatan cara ukur: "multi-shot" dan "dialog" dideteksi dari kata-kata di prompt, jadi angkanya perkiraan. "Sambung" dihitung bila klip punya referensi video dan prompt-nya menyebut lanjutan atau frame terakhir.

## 2. Tabel metode (persen klip video)

| Film | Penghargaan | Elements | Gbr ref | Sambung | Vid ref | Start | End | Multi-shot | Dialog | Klip (dtk) | Prompt (kar) | Generasi | Kredit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [Listen to Meh](https://higgsfield.ai/@nue_nue/projects/listen-to-meh) | GFF: 1st place | 99 | 30 | 0 | 0 | 2 | 0 | 28 | 12 | 10 | 4719 | 1158 | 60980 |
| [Fukushima](https://higgsfield.ai/@aist/projects/fukushima) | GFF: 2nd place | 67 | 36 | 19 | 40 | 0 | 0 | 0 | 15 | 17 | 3118 | 3104 | 48014 |
| [The Field Agent](https://higgsfield.ai/@zackmmurray/projects/@id__ccd279bf-4e96-47a5-b127-d366babaaceb) | GFF: 3rd place | 85 | 39 | 14 | 32 | 0 | 0 | 26 | 84 | 8 | 2718 | 877 | 11322 |
| [The Tortoise and the Hare](https://higgsfield.ai/@benhamin/projects/the-tortoise-and-the-hare) | GFF: Audience Choice | 0 | 91 | 3 | 6 | 0 | 0 | 35 | 57 | 10 | 6308 | 821 | 22980 |
| [BALLAST](https://higgsfield.ai/@studio141/projects/ballast) | GFF: Honorable mention | 94 | 61 | 15 | 16 | 0 | 0 | 64 | 16 | 20 | 10296 | 638 | 345 |
| [FIX](https://higgsfield.ai/@production_pi/projects/fix) | GFF: Honorable mention | 71 | 55 | 3 | 8 | 6 | 0 | 48 | 15 | 6 | 5720 | 767 | 17609 |
| [ROAR ](https://higgsfield.ai/@vermeer_ice_9000/projects/roar) | GFF: Honorable mention | 64 | 93 | 7 | 7 | 3 | 0 | 31 | 40 | 6 | 4613 | 651 | 7010 |
| [Soulless ](https://higgsfield.ai/@yoav_yariv/projects/soulless) | GFF: Honorable mention | 93 | 11 | 0 | 0 | 0 | 0 | 45 | 17 | 9 | 4519 | 1908 | 25599 |
| [THE COAT](https://higgsfield.ai/@davidacfilm/projects/the-coat) | GFF: Honorable mention | 84 | 77 | 2 | 9 | 0 | 0 | 0 | 41 | 20 | 7190 | 1578 | 5580 |
| [Morek](https://higgsfield.ai/@lovii/projects/morek) | GFF: Honorable mention | 57 | 62 | 8 | 33 | 3 | 0 | 23 | 58 | 21 | 10455 | 249 | 17778 |
| [Lullaby](https://higgsfield.ai/@keigo_matsumaru/projects/lullaby) | GFF: Honorable mention | 86 | 8 | 16 | 49 | 27 | 5 | 83 | 54 | 30 | 8616 | 1225 | 37123 |
| [GIRLS / DEMONS](https://higgsfield.ai/@tambv/projects/girls-demons) | GFF: Honorable mention | 0 | 100 | 61 | 89 | 0 | 1 | 61 | 76 | 15 | 13809 | 468 | 3812 |
| [The Elevator](https://higgsfield.ai/@curious_media/projects/the-elevator) | GFF: Honorable mention | 91 | 2 | 2 | 10 | 6 | 0 | 82 | 61 | 14 | 14425 | 1948 | 14646 |
| [HUNGER](https://higgsfield.ai/@sssacccade/projects/hunger-ai-short-film) | GFF: Honorable mention | 96 | 14 | 32 | 32 | 0 | 0 | 1 | 24 | 12 | 9889 | 427 | 3146 |
| [ANTHROPY](https://higgsfield.ai/@kasheev/projects/anthropy) | Talent: 1st place | 0 | 100 | 4 | 4 | 0 | 0 | 53 | 60 | 20 | 8873 | 584 | 6540 |
| [Googly](https://higgsfield.ai/@machinamachina/projects/googly) | Talent: 2nd place | 28 | 98 | 1 | 1 | 8 | 1 | 58 | 3 | 15 | 8723 | 644 | 33131 |
| [And first place and $200,000 goes to…](https://higgsfield.ai/@shestak/projects/and-first-place-and-200-000-goes-to) | Talent: 3rd place | 0 | 99 | 0 | 0 | 1 | 1 | 48 | 77 | 20 | 5243 | 1125 | 28909 |
| [OUT OF CHARACTER](https://higgsfield.ai/@avaren/projects/out-of-character) | Talent: Audience Choice | 93 | 38 | 15 | 15 | 0 | 0 | 68 | 80 | 16 | 5578 | 491 | 63917 |
| [Locker](https://higgsfield.ai/@reel_akz/projects/locker) | Talent: Audience Choice | 99 | 9 | 53 | 100 | 0 | 0 | 79 | 79 | 17 | 10758 | 242 | 4744 |
| [Hands Are Funny Little Things](https://higgsfield.ai/@lindohabie/projects/hands-are-funny-little-things) | Talent: Nomination: Wild Card | 0 | 64 | 2 | 3 | 57 | 5 | 5 | 10 | 10 | 2806 | 2296 | 42731 |
| [Cardboard Kingdom](https://higgsfield.ai/@swannyoann/projects/cardboard-kingdom) | Talent: Nomination: Art Direction | 70 | 93 | 0 | 0 | 0 | 0 | 87 | 70 | 22 | 8855 | 1988 | 134836 |
| [You're Here - I'm Not](https://higgsfield.ai/@davidacfilm/projects/you-re-here-i-m-not) | Talent: Nomination: Art Direction | 66 | 69 | 24 | 55 | 0 | 0 | 0 | 28 | 14 | 9146 | 1947 | 21543 |
| [Little Boy](https://higgsfield.ai/@tambv/projects/little-boy) | Talent: Nomination: World Concept | 0 | 99 | 58 | 84 | 0 | 0 | 32 | 61 | 15 | 5436 | 1107 | 47695 |
| [WHO AM I?](https://higgsfield.ai/@h8888m/projects/who-am-i) | Talent: Nomination: Wild Card | 0 | 99 | 9 | 9 | 0 | 0 | 33 | 66 | 20 | 12475 | 816 | 31874 |
| [Hold Your Horses](https://higgsfield.ai/@myrzakhan/projects/hold-your-horses) | Talent: Nomination: Character Performance | 99 | 8 | 1 | 1 | 0 | 0 | 67 | 55 | 10 | 9328 | 785 | 11939 |
| [Hit by history](https://higgsfield.ai/@sergeysoboleff/projects/hit-by-history) | Talent: Nomination: Wild Card | 0 | 93 | 23 | 52 | 0 | 0 | 0 | 73 | 15 | 3428 | 658 | 27682 |
| [DESERTA](https://higgsfield.ai/@andreatrias/projects/deserta) | Talent: Nomination: World Concept | 0 | 100 | 3 | 4 | 0 | 0 | 8 | 7 | 15 | 6894 | 577 | 7530 |
| [Seventh](https://higgsfield.ai/@luchy1/projects/talent-contest-dream) | Talent: Nomination: World Concept | 0 | 99 | 0 | 0 | 0 | 0 | 65 | 60 | 20 | 3662 | 506 | 915 |
| [Spare Change](https://higgsfield.ai/@vumster/projects/spare-change) | Talent: Nomination: Character Performance | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 71 | 20 | 1310 | 451 | 2081 |
| [The Shoulder's Story](https://higgsfield.ai/@transformingapple_pure/projects/@id__ec4d4230-9004-43ee-a315-35704f74376c) | Talent: Nomination: Storytelling | 0 | 81 | 0 | 5 | 15 | 0 | 0 | 0 | 10 | 3134 | 377 | 2116 |
| [Are You Okay, Sweetheart?](https://higgsfield.ai/@issproduction/projects/are-you-okay-sweetheart) | Talent: Nomination: Storytelling | 98 | 3 | 85 | 96 | 1 | 0 | 87 | 87 | 18 | 13636 | 343 | 580 |
| [10,000 hours](https://higgsfield.ai/@anime-revised/projects/10-000-hours) | Talent: Nomination: Art Direction | 0 | 97 | 0 | 91 | 1 | 0 | 0 | 85 | 15 | 4863 | 321 | 856 |
| [FLORES LA CANDELA](https://higgsfield.ai/@seeyousoonx/projects/flores-la-candela) | Talent: Nomination: Character Performance | 8 | 92 | 30 | 41 | 0 | 0 | 28 | 11 | 30 | 3211 | 307 | 15763 |
| [Not a Christmas Movie](https://higgsfield.ai/@mjay_ia/projects/not-a-christmas-movie) | Talent: Nomination: Storytelling | 0 | 87 | 0 | 0 | 0 | 0 | 49 | 69 | 30 | 6195 | 59 | 8023 |

## 3. Per film: stack, Elements, folder, contoh prompt asli

ID Element di prompt diganti dengan @nama. Prompt panjang dipotong di 3.200 karakter; teks lengkap ada di file mentah.

### Listen to Meh (Global Film Festival, 1st place · $500,000)

- Proyek: https://higgsfield.ai/@nue_nue/projects/listen-to-meh · pembuat @nue_nue (Manuel Montes de oca)
- Cerita: The story follows a gaucho whose daily routine is repeatedly interrupted by a sheep that keeps returning to the roof of his house.
- Durasi film 5:30 · 1158 generasi · 60980 kredit · 629 klip video · 547 gambar
- Model: Seedance 2.5 618, Seedream 5.0 Pro 446, Cinematic Studio Image 88, GPT Image 2.0 3, Soul Cinematic 2, GPT Image 2.5 1
- Kombinasi lampiran terbanyak: elements 69%, elements+still_ref 28%, elements+start_frame 1%, still_ref 1%, elements+still_ref+start_frame 1% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 2.9
- Elements (60): `char_gaucho` (character, 685×), `char_oveja_3` (character, 303×), `char_pingo` (character, 236×), `char_oveja` (character, 137×), `loc_campo` (environment, 94×), `loc_arbol_2` (environment, 69×), `loc_casa` (environment, 66×), `loc_arbol` (environment, 60×), `loc_living` (environment, 55×), `char_char_gaucho` (character, 44×), `loc_campo_tormenta_2` (environment, 41×), `loc_campo_atras_2` (environment, 29×), `loc_barn_5` (environment, 28×), `prop_casa` (prop, 27×)
- Folder: ESC 1 (72), ESC 2 (73), ESC 3 (60), ESC 4 (32), ESC 5 (4), ESC 6 (190), ESC 6 - B (27), ESC 6B Vuelta (23), ESC 7 LLEGADA (124), ESC 8 (5), ESC 9 (3), FRAMES (18), Inserts (3), Locacion (215), arbol (1), Barn (30), Casa (23), Corral (15), Int Cuarto (28), Interiores (15), Techo (2), OVEJA (51), Oveja (36), Personaje (10)
- Judul bagian yang berulang di prompt: `[VISUAL]`, `STYLE`, `CAMERA`, `CONSTRAINTS`, `[AUDIO]`, `LIGHTING`, `RESTRICCIONES`, `ONE SINGLE CONTINUOUS HANDHELD SHOT`, `ESTILO`, `PHYSICS`
- Contoh edit gambar pendek: "Eliminar todos los personajes" · "Aleja la camara y que se vea el borde del pozo en un desierto" · "Eliminar todos los personajes, deja solo el caballo " · "Close up shots de <<<73b3b92f-b0f8-4ef4-a088-9b208e8f55a0>>>"

**Prompt video** · seedance_2_5 · 15 dtk · elements · Elements: loc_campo_tormenta, char_gaucho
````text
[VISUAL]

Plano medio, cámara en mano desde el arranque, muy desprolija y con temblor constante, siguiendo a @char_gaucho mientras camina desde adentro del galpón hacia afuera, en @loc_campo_tormenta — tormenta nocturna cerrada, lluvia intensa, viento fuerte. A lo largo de todo el plano, el cielo pulsa repetidamente en brillo — se ilumina con destellos difusos desde adentro de las nubes, como relámpagos internos sin descarga visible, ningún rayo cayendo al piso, solo el cielo entero brillando más fuerte por un instante y volviendo a oscurecerse, esto sucede varias veces a lo largo del plano de forma irregular, y cada vez que sucede, esa luz golpea directamente sobre el personaje, iluminándolo con más fuerza por un instante antes de volver a la oscuridad.

@char_gaucho: gaucho de campo, camina desde adentro del galpón hacia la puerta abierta, avanzando hacia el exterior.

UN SOLO PLANO CONTINUO, SIN CORTES
Arranca en plano medio, la cámara en mano ya temblando y desprolija desde el primer fotograma, adentro del galpón, encuadrando a @char_gaucho de espaldas o de perfil mientras camina hacia la puerta abierta. A través de la puerta, desde este ángulo específico —el que corresponde a la salida del galpón, no a la salida de la casa— se ve la casa a la distancia, con su chimenea silueteada contra el cielo tormentoso, y su techo completamente cubierto de siluetas de animales amontonados de forma desordenada — varias ovejas y un caballo, todos parados sobre el techo, apretados unos contra otros, sus formas leyéndose como siluetas negras contra el cielo iluminado detrás. El galpón en sí, al ser el punto de partida, nunca queda visible como estructura de fondo una vez que la cámara avanza hacia afuera.

La cámara lo sigue de cerca durante toda su caminata, con sacudidas visibles, correcciones bruscas, un temblor físico real que nunca se estabiliza. En el instante exacto en que él cruza el umbral hacia afuera, el viento lo golpea con fuerza —ya está lloviendo intensamente desde ese mismo instante, sin transición. Mientras camina y luego se queda afuera, el cielo comienza a pulsar en brillo repetidamente, iluminando su cuerpo y su cara con más intensidad cada vez que esto sucede, y en esos mismos destellos los animales amontonados sobre el techo de la casa se recortan con más claridad contra el cielo, antes de volver a hundirse en la oscuridad de la tormenta.

Él lucha por un segundo contra la ráfaga, tambaleándose, pero enseguida su expresión cambia: sonríe, y en vez de resistir la tormenta, empieza a disfrutarla. Salta emocionado, levanta los brazos al cielo, grita de alegría, girando y disfrutando la lluvia que lo empapa, la cámara siguiéndolo de cerca en este momento de euforia, temblando con más energía aún, mientras el cielo sigue pulsando y golpeándolo con esos destellos de luz intermitentes. En medio de todo lo que el viento arrastra por el aire —hojas, tierra suelta— una pequeña rama, fina y liviana, vuela con fuerza y le golpea la cabeza de costado. Él pierde el equilibrio de inmediato y se desmaya, cayendo al piso, inconsciente, la cámara en mano dando un sacudón brusco en ese instante y luego sosteniéndose, temblorosa, sobre su cuerpo caído …
````

**Prompt video** · seedance_2_5 · 6 dtk · elements+still_ref · Elements: char_gaucho, char_oveja_3 · lampiran: image
````text
[VISUAL]

Daytime, exact same framing and composition as reference image — the gaucho seen from behind in the near foreground, out of focus, looking up at the roofline, @char_oveja_3 standing on the roof ridge in the background, clear blue sky above, warm sunlight.

@char_gaucho: weathered older gaucho, dark beret, seen from behind, blurred in the near foreground, same identity as reference image.
@char_oveja_3: grotesque black sheep, matted dark wool, small crooked horns, blank glassy gaze, standing on the roof ridge.
@loc_techo: rust-brown corrugated tin roof, stone chimney, wooden porch below, clear sky background.

ONE SINGLE CONTINUOUS UNBROKEN SHOT
Handheld shot, exact same framing as the reference image, with a subtle natural sway and drift throughout. @char_oveja_3 stands on the roof ridge, its body showing continuous natural movement — weight rocking gently from leg to leg, ears twitching, wool shifting slightly, head turning a little side to side, never fully static. Early in the shot, it lets out a soft "meeehh," mouth parting, a brief natural sound, then settles back into its calm, restless small movements, gazing off to the side. In the foreground, the gaucho stands watching the sheep, his body settling into small natural shifts of weight from one foot to the other, his shoulders rising and falling gently with quiet breathing, his head tilting slightly as he studies the sheep. After the bleat and a beat of this natural watching, he turns and begins walking away, moving diagonally forward and to the left of frame, his blurred silhouette receding out of the shot as he exits toward the lower left corner, leaving the sheep alone on the roof, still moving naturally, unchanged.

CAMERA
Handheld, subtle natural sway and drift throughout, same angle and framing as the reference image, no deliberate push or pan, just the gentle imperfection of a held camera.

STYLE
Matching the reference image exactly — clear pale blue sky, warm direct sunlight, rust-brown tin roof and stone chimney rendered in sharp focus, gaucho in soft foreground blur. ARRI Alexa anamorphic aesthetic, natural film grain, no lens flare.

CONSTRAINTS
No dialogue. No music, no score. No cartoon proportions. No plastic skin. The sheep's "meeehh" happens early in the shot, followed afterward by the gaucho's exit — this order matters. Sheep's body shows continuous natural real-world movement throughout — weight shifts, wool sway, ear twitches, small head turns — never a rigid frozen stance, before, during, and after the bleat. Sheep never looks at camera or the gaucho. Gaucho stays blurred and out of focus in the foreground throughout but must show natural subtle body movement while watching — breathing, weight shifts, slight head tilt. His exit walk is diagonal toward the lower left of frame, natural walking pace, happening only after the bleat. Camera sway stays subtle and natural, not shaky or exaggerated. No text, no watermark.

[AUDIO]
Faint wind, a soft "meeehh" from the sheep early in the shot, footsteps on dirt receding as the gaucho walks away afterward.
````

**Prompt video** · seedance_2_5 · 25 dtk · elements+start_frame+multi_shot · Elements: char_gaucho, char_oveja_3, char_pingo · lampiran: start_image
````text
Style: 8K cinematic. Photorealistic — no 3D render, no game engine, no game-cutscene aesthetic.
Cinematography: naturalistic master cinematography.
Lighting: Natural light only — contre-jour backlight, camera on shadow side, atmospheric haze. Key light from sky and windows only.
Color: 60:30:10 — dominant / secondary / accent.
Camera: Physical cine lens. 180° shutter motion blur.
Skin: Pore-level realism — vellus hair, asymmetric moles, capillary flush, pore-shadow matching on-set light.
Acting: top-tier cinematic — micro-pauses before reactions, precise eye-line, wet living eyes with catch-lights, visible breath and chest rise.
Physics: Gravity and inertia respected — mass has real weight, correct contact shadows. No floating props.
Composition: Rule of thirds + golden ratio. Every person moving from frame one.
Continuity: Characters, props, environment identical across every cut. No identity drift.
Technical: 24fps smooth motion. 8K detail. No jitter.
Audio: Environmental SFX only. No music. No subtitles.

SUBJECT — @char_gaucho (matches input 100%), starting from the exact pose and framing of the reference still — aiming the rifle from behind, out into the storm, toward the distant roof where the flock of white sheep and @char_pingo (matches input 100%) are silhouetted, exactly as seen in the reference still; @char_oveja_3 (matches input 100%) appearing only in the final overhead shot. WB 5600K. MULTISHOT — disbelief lowering his guard into a dark ironic laugh, then pushing him forward through violent chaos, a sudden violent blow with a lingering fall, and finally a quiet, uncertain approach from above.

LOCATION — The entire shot begins AT the reference still itself as frame zero — same exact framing, same exact pose, same distant house with the flock of sheep and @char_pingo silhouetted on its roofline. Nothing beyond what's directly seen in that still needs describing. STYLE REFERENCE ONLY, not a fixed keyframe beyond that starting point.

ACTION — MULTISHOT sequence. SHOT 1 is one continuous handheld take with no internal cuts, opening exactly on the reference still. Hard cuts only between SHOT 1→2 and SHOT 2→3. Total chaos throughout SHOT 1: driving rain, ferocious wind, repeated lightning flashes, debris flying everywhere.
SHOT 1 (0:00–0:17):
BEAT 1 (0:00–0:02) — Frame opens held on the exact pose of the reference still: @char_gaucho seen from behind, rifle raised and aimed out at the storm, the flock of white sheep and @char_pingo clearly silhouetted on the distant roofline; wind already ferocious, rain hammering sideways, lightning flashing repeatedly and rapidly.
BEAT 2 (0:02–0:04) — He lowers the rifle slowly, arm dropping to his side, still staring out at the roofline in disbelief.
BEAT 3 (0:04–0:06) — With the rifle already down, he lets out a short, unsettling, ironic laugh, about 2 seconds long, still staring at the roofline.
BEAT 4 (0:06–0:10) — He begins advancing slowly and incredulously toward the house, leaning hard into the wind, visibly struggling to push forward; loose debris — straw, leaves, small objects — tears past him and across the frame in the gale; lightning keeps flashing, strobing the chaos.
BEAT 5 (0:10–0:1…
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
Use the uploaded image as the STRICT and ABSOLUTE CHARACTER REFERENCE.

Create a split-panel professional character reference sheet with two images side by side on a neutral medium-gray seamless studio background.

The SAME CHARACTER must appear in both panels with absolute consistency in identity, facial anatomy, age, skin tone, body proportions, wardrobe and styling.

--------------------------------------------------
LEFT PANEL — FULL BODY
--------------------------------------------------

Full-body shot of the exact same elderly rural Argentine gaucho from the reference image, approximately 65–75 years old.

He stands naturally, facing slightly off-camera, with his arms relaxed at his sides.

Show his COMPLETE BODY from the very top of the beret to the bottom of the alpargatas.

Do not crop the hat, legs or feet.

Neutral standing pose, designed as a clean professional character reference.

WARDROBE:

- Preserve the same traditional BLACK GAUCHO BERET from the reference image.
- Dark, worn, coarse cotton work shirt in a faded charcoal / very dark earthy brown tone.
- The shirt is loose, aged and visibly weathered from years of rural work.
- Traditional wide leather faja / gaucho belt around the waist in aged medium brown leather.
- Traditional loose bombachas de campo.
- IMPORTANT: the bombachas must be CLEARLY LIGHTER than the shirt.
- Bombachas in a dusty taupe, faded beige-gray, stone or light earthy brown tone.
- The shirt and trousers MUST NOT be the same color.
- There must be clear visual separation between the upper and lower garments.
- Traditional Argentine canvas ALPARGATAS on his feet.
- Alpargatas in faded beige / gray canvas with a natural jute rope sole.
- Clothing should feel old, sun-faded, dusty, practical and genuinely used.

COLOR HIERARCHY:

The outfit must NOT look monochromatic.

Darkest element: black beret.
Dark upper body: charcoal / dark earthy shirt.
Medium warm element: aged brown leather faja.
Lighter lower body: dusty beige / taupe / stone bombachas.
Light neutral footwear: worn canvas alpargatas.

The difference between the DARK SHIRT and LIGHTER TROUSERS must be immediately visible while remaining natural and historically be…
````

**Prompt gambar (location)** · seedream_v5_pro
````text
[VISUAL]
Single still photograph, styled as an aged vintage keepsake photo, warm intimate interior moment, evening.
@char_gaucho: same facial identity as reference — hooked nose, same bone structure — but a younger version of him: smooth unlined skin, full dark mustache with no grey, thick dark hair under the beret, upright posture, none of the stooped weariness of his older self. Dark button-up shirt, wide leather belt. Seated, torso leaning gently forward, expression soft and unguarded.
@char_oveja: same dark matted wool texture and blank glassy gaze as the reference, but rendered at newborn-lamb scale — small enough to cradle in one forearm, soft rounded body, oversized floppy ears, wobbly thin legs tucked in, unmistakably a baby, not the adult size of the reference.
@loc_loc_cuarto: dim interior bedroom, iron bed frame, small window with fading evening light, oil lamp on the nightstand lit, warm low glow.

FRAME / BLOCKING
The young gaucho sits on the edge of the bed, holding the lamb cradled against his chest with one arm, the lamb's head tilted up toward a small glass baby bottle he holds steady with his other hand, teat resting in the lamb's mouth. His gaze is down on the lamb, focused and gentle. Composition centered on the two of them, mid-torso up.

OPTICS
Medium close shot, FOV 29°, soft natural background separation.

CAMERA
Static, eye-level with the pair, locked off, no movement — a single held photographic frame.

LIGHTING
Warm oil-lamp key light from the nightstand, low and soft, catching the side of his face and the lamb's wool; cool faint blue window spill behind them as fill, weak and receding.

STYLE
Aged analog photograph aesthetic — sepia-warm muted tones, soft vignette, worn photo-paper texture, faint scratches and grain, slightly faded contrast as if the print has yellowed with age. 60% muddy brown, 30% dark olive, 10% amber accent underneath the sepia toning.

CONSTRAINTS
No motion, no cuts, single static frame only. No cartoon proportions. No plastic skin. Gaucho reads clearly younger than the reference — smooth skin, no grey in mustache, upright posture. Lamb stays calm and still throughout, feeding calmly. No text, no watermark, no vi…
````

### Fukushima (Global Film Festival, 2nd place · $200,000)

- Proyek: https://higgsfield.ai/@aist/projects/fukushima · pembuat @aist (AI company)
- Cerita: At Fukushima Daiichi, a veteran engineer believes the plant can withstand the disaster — until the catastrophe proves otherwise.
- Durasi film 3:24 · 3104 generasi · 48014 kredit · 255 klip video · 2849 gambar
- Model: Seedream 5.0 Pro 2031, GPT Image 2.0 430, GPT Image 2.5 291, Seedance 2.5 252, Nano Banana Pro 96, Higgsfield Genjutsu - Object Swap 3, Seedream 4.5 1
- Kombinasi lampiran terbanyak: elements 38%, elements+still_ref 22%, video_ref 21%, still_ref+video_ref 11%, elements+video_ref 4% · gambar referensi per klip (tengah) 2 · Elements per klip (rata-rata) 2.8
- Elements (34): `prop_helmet` (prop, 162×), `char_engineer-final` (character, 107×), `prop_temp_test_02` (prop, 84×), `loc_wide-shot-control-roomxxx_cl` (environment, 65×), `char_engineer-wet` (character, 63×), `flashlight` (prop, 61×), `loc_wide-shot-control-room1` (environment, 49×), `loc_wide-shot-fukusima` (environment, 42×), `loc_parkingxxx` (environment, 41×), `char_girl` (character, 35×), `prop_carin` (prop, 25×), `prop_fish` (prop, 24×), `prop_gcarlight` (prop, 16×), `loc_wide-shot-control-roomxxx` (environment, 16×)
- Folder: Animation (263), Sc_01 (8), Sc_02 (14), Sc_03 (22), Sc_03_b_01 (16), Sc_03_b_02 (6), Sc_04 (25), Sc_05 (12), Sc_06 (14), Sc_07 (68), Transition (54), Сleanup (39), characters (488), engineer1 (342), FIN (0), GIRL (116), locations (1574), BASEMENT (311), control room (314), fin (0), corridor (326), revers (16), Nuclear power plant (59), fin (0)
- Judul bagian yang berulang di prompt: `ENGINEER`, `IMPORTANT COMPOSITION`, `WORKER`
- Contoh edit gambar pendek: "удали фиолетовую зону, остальное сохрани" · "удали фиолетовую зону, остальное сохрани" · "удали фиолетовую зону, остальное сохрани" · "удали фиолетовую зону, остальное сохрани"

**Prompt video** · seedance_2_5 · 21 dtk · elements · Elements: loc_parkingxxx, prop_carin, char_engineer-final, prop_helmet, char_girl
````text
参考资产：

@char_girl控制年轻女员工的身份、脸部、发型、身材和蓝色工作服。

@char_engineer-final控制工程师的身份、脸部、身材和蓝色工作服。与他交谈的男员工穿同款工作服。

@loc_parkingxxx是室外环境和空间地理的唯一依据：保留厂房、左侧一楼带照明雨棚的出口、二楼玻璃走廊、停车场、海岸、防波堤、阴沉天气，以及红色汽车的外观、尺寸、停车位置和朝向。女员工从@loc_parkingxxx左侧一楼清楚可见的同一扇门跑出来。海啸撞击之前，汽车保持原位，车头朝海面和防波堤，车尾朝厂房。保持原始地理关系，不镜像环境，不交换车头车尾，不生成第二辆红色汽车。

@prop_carin控制红色汽车的全部内部结构。严格保留方向盘、驾驶座、前排乘客座、仪表台和中央控制台的对应位置。方向盘正后方始终是驾驶座，驾驶座外侧紧邻的前排车门始终是女员工进入的同一扇门。忽略参考图中的灰色背景，车窗外连接@loc_parkingxxx中的停车场，前挡风玻璃面向海面。

@prop_helmet控制安全帽的白色材质、红银条纹、红色标志和黑色系带。女员工、工程师和其他厂区员工最初都佩戴同款安全帽。女员工进入汽车以后摘下安全帽。

风格与连续性：

写实灾难电影质感，低饱和冷灰蓝调，阴沉自然光。

女员工的表演有三个清楚的连续阶段：上车和启动汽车时，她紧张、急躁、拼命赶时间，呼吸短促，动作迅速；看见近在眼前的海啸时，她突然完全僵住，身体和呼吸短暂冻结；海水撞上她以后，冲击打破僵直，她立刻开始拼命挣扎逃生，但始终无法脱困。

全片是一个连续长镜头，没有剪辑、隐藏剪辑、时间跳跃或瞬移。摄影机从走廊穿过出口进入停车场，再通过敞开的驾驶座车门进入汽车，始终沿连续可见的空间路线移动。曝光调整、人物、门框和运动模糊都不能成为转场。

只进行一组光学变焦：推进二楼玻璃后的工程师，再连续拉远回到汽车。其余摄影机运动均为真实的空间移动。

动态描述：

摄影机从厂房内部走廊开始，紧跟在戴着@prop_helmet安全帽的@char_girl女员工身后。她突然用力推开出口，冲向室外。这是@loc_parkingxxx左侧一楼带照明雨棚的同一扇门，从室内看到它的背面。

门打开时，曝光短暂调整，门框和女员工的轮廓始终可见。她先跨过门槛，摄影机紧跟着穿过同一个门口，完整显示从走廊到停车场的连续运动。

到达室外以后，摄影机以短促的连续弧线绕到她的前侧，拍到她紧绷的脸和急促的呼吸。她迅速跑向红色汽车，脚步急促，身体前倾，注意力牢牢集中在汽车上。奔跑段落短促紧迫。

摄影机与女员工共同到达驾驶座外侧，停在她即将打开的同一扇前排车门旁。此时这扇驾驶座车门就是距离摄影机最近的车门。女员工停在门旁，急忙用机械钥匙打开车锁。她肩膀紧绷，呼吸没有平复。清楚听见钥匙转动和锁舌弹开的声音，她立刻拉开车门。

车门开始打开时，背景中的二楼玻璃走廊进入构图。女员工继续专注于打开车门和迅速上车。

摄影机保持停车场地面位置，快速光学推进二楼玻璃后的@char_engineer-final工程师。透过大面积玻璃清楚看到他的脸和腰部以上身体。他戴着@prop_helmet安全帽，站在封闭的室内走廊中。玻璃有轻微反光，面部仍然可辨。

走廊里几名员工匆忙经过。工程师正在结束与一名男员工的工作讨论，用最后一个简短手势交代完事情。对方随即离开执行。工程师朝玻璃外下方的红色汽车投去短暂一瞥。摄影机略作停留，让观众认出他的脸，随后他转身离开。

摄影机立即连续光学拉远，回到刚才同一扇敞开的驾驶座车门。女员工正在通过这扇门坐进汽车，身体向驾驶座落下。

拉远结束时，敞开的门框、驾驶座和位于这个座位正前方的方向盘同时清楚可见。女员工正在落座的就是方向盘正后方的座位。最近的敞开车门直接通向驾驶座，方向盘就在她面前。

摄影机立即紧跟女员工，通过这个仍然敞开的门口进入车厢。她先进入，摄影机沿同一入口跟随她的肩膀穿过门框；她向座位深处坐稳，为摄影机留下经过身体外侧的空间。摄影机进入时可以连续看到门框从镜头边缘经过、她的肩膀以及同一个方向盘。其他车门始终关闭。

进入车厢以后，摄影机从她肩膀外侧向前上方移动，升到方向盘上缘以上，沿方向盘上方的空间到达前挡风玻璃内侧附近。摄影机始终留在车内，从高于方向盘的位置转向女员工的脸，形成正面近景。整个过程避开方向盘和她的身体，沿清楚可见的空隙完成。

此时前挡风玻璃在摄影机后方，镜头朝向女员工。我们正面看到她紧绷的脸和急促起伏的胸口。她动作很快，急忙解开安全帽系带，双手将@prop_helmet安全帽完整摘下，露出@char_girl中的头发和脸，随即把安全帽匆忙放到身旁的乘客座上。摄影机在正面位置减速，让摘下和放置的完整动作清楚可见。

女员工和摄影机都进入以后，刚才那扇驾驶座车门在画面外关闭，只听见一次自然的关门声。此后所有车门保持关闭。

安全帽放下以后，摄影机继续沿同一条弧线移动，从她正前方移向乘客座一侧，形成清楚的三分之四近景。前挡风玻璃仍然在取景范围之外。

女员工立即拉出安全带，使带子清楚斜跨胸口，再迅速将卡扣插入锁扣。听见明确的扣合声。她动作急促，嘴唇微张，呼吸短而快。扣好的安全带持续固定在她胸前。

摄影机沿乘客座一侧继续向后滑动，经过中央控制台上方和两个前排座椅之间的空间，逐渐移动到她肩膀后方。女员工在这段运动中急忙用同一把机械钥匙启动发动机。仪表亮起，发动机启动，她马上把双手放到方向盘上，准备离开。

车内运动始终是一条连续弧线，动作与构图依次对应：正面拍摄摘下并放好安全帽；三分之四角度拍摄扣好安全带；摄影机继续移向她身后时，她启动发动机。每个动作完整结束以后才进入下一个动作，摄影机随之推进到下一个位置。

摄影机接近她身后时，外面突然传来近在车头的巨大轰鸣。她抬起头看向前方，瞬间陷入恐惧造成的僵直：肩膀停止起伏，呼吸卡住，双手僵硬地停在方向盘上，眼睛睁大，嘴微微张开。她像被钉在座位上一样，一时做不出任何动作。

摄影机完成最后一段移动，到达女员工肩膀后方、略靠两个座椅之间的位置。她的头部和肩膀留在画面边缘，镜头越过她的肩膀，第一次揭示前挡风玻璃。

玻璃出现时，浑浊的海啸已经扑到引擎盖上，厚重的灰褐色浪头正迎面压向玻璃。女员工仍然僵在座位上，双手停在方向盘上。

几乎就在前挡风玻璃进入画面的同时，浪头重重撞上汽车。摄影机随撞击猛然震动，玻璃外的视野瞬间被不透明的灰褐色泥水覆盖。水体混合着泥沙、白色泡沫、海藻和细小碎屑。

前挡风玻璃在压力下向内弯曲，密集裂纹迅速爬满玻璃，形成清楚的蛛网。持续的水压使其中一片开裂区域向内塌陷，打开一道不规则的破口。其余玻璃仍然挂在窗框上，表面布满裂纹。

第一股浑水从破口猛烈喷入，打在仪表台、方向盘和女员工的脸上。冲击打破她的僵直。她猛地缩起身体，抬臂护住脸，随即开始拼命挣扎。

紧随其后的水流使汽车失去平衡，整辆红色汽车朝自身右侧——驾驶座所在的车身一侧——翻倒九十度。摄影机保持与车厢的相对位置，随车身一起倾转。窗外地面升到驾驶员侧窗旁，松开的安全帽跌向低处，右侧车身伴随沉重巨响砸在地面上。汽车停在右侧车身上，只翻倒一次。

撞击后的第一阵飞溅落下，车厢内部重新变得清楚。女员工被安全带固定在较低的驾驶座上。开裂的前挡风玻璃和局部破口持续漏入灰褐色泥水，水沿着倾斜的仪表台流向车厢低处，逐渐积聚。

水位缓慢而持续地上涨。镜头清楚显示积水从低处一点点漫上座椅，再逐渐淹到她的身体。水中混合着泥沙、细小碎屑和漂浮的泡沫，水线始终可见。

女员工急切地摸索安全带锁扣，反复按压并扯动带子，但卡扣没有松开。她又抓住身旁的车门把手，用力拉动并顶门，贴着地面的驾驶座车门始…
````

**Prompt video** · seedance_2_5 · 17 dtk · elements · Elements: char_engineer-wet, loc_cor_car_03, prop_helmet
````text
21:9超宽画幅，写实电影质感，实时动作，一个连续长镜头。全段使用紧密近景与极近景，摄影机持续有强烈、不规则的手持震动、摇摆和真实惯性。摄影机的主体路线连贯明确，震动叠加在连续运动上。摄影机始终保持移动，没有突然刹停、静止等待或停下后重新启动。无可见剪辑、跳机位或穿模。

@loc_cor_car_03确定最新走廊、窗户、警报灯、窗外洪水、前方建筑及红色汽车。它是环境与空间参考，不是必须复制的开场构图。@char_engineer-wet确定湿透工程师的身份、脸、眼镜和蓝色工作服。@prop_helmet确定他全程戴着的白色安全帽，保留准确的红银条纹、标志与佩戴结构。即使人物参考没有安全帽，影片中也必须始终戴着。红车沿水流前进方向的前方是@loc_cor_car_03中的建筑，建筑是真实碰撞目标，不是汽车背后的装饰背景。

开场工程师正在从一条相接的侧廊急转弯，冲进这条有窗的走廊。摄影机在转角近距离接住他的脸，随他的转弯连续调整路线，立即在他前方倒退跟跑。人物占画面约90%，主要是湿脸、眼镜、安全帽边缘和少量肩膀；转角墙边从背景快速掠过，交代他刚刚转入这里，不为了展示转角拉成全景。

走廊里还有两三名穿工作服的员工：一名在他后方匆忙穿过路口，另一名在走廊深处奔跑。他们在脸部周围狭窄的背景中自然出现，让空间有真实的逃生与应急活动，不挤到镜头前长时间遮住他。远近传来模糊急促的日语喊声。

正面倒退跟拍时，窗户在画面左侧。工程师全身湿透，脸颊流着水，湿衣领贴着脖子，眼镜片上有不均匀水珠，眼睛仍然可见。他急促呼吸，肩膀随奔跑冲击起伏。摄影机紧紧跟住湿脸，强烈颠簸中持续修正位置，不使用平稳滑轨效果。

固定红色警报灯内部的反射器持续旋转，红色扫光掠过墙壁、安全帽与湿脸；上方灯具不规则闪烁。冷灰窗光保持面部与环境可读。走廊已有损坏和地面杂物，过程中没有东西从天花板掉下来。

工程师起初一直看着前方的行进路线，专注于奔跑，不看镜头，也不提前盯着侧面的窗户或汽车。头部基本朝向前进方向，急促而沉重地呼吸，表现出此前已经跑了很远的疲惫。

跑动途中，窗外移动的红色汽车进入他的余光，他这时才注意到它。先是眼睛向窗口转动，随后头逐渐跟着转过去，目光锁住刚刚发现的东西。认出异常之后他才开始减速，不是在开场就一边跑一边持续看窗外。

他的减速分布在连续几个步伐中，步幅逐渐缩短，速度逐渐降低，没有突然刹停。摄影机同时逐渐减缓倒退，并持续缩短与他脸部的距离，从极近的湿脸慢慢逼近眼镜。人物减速和摄影机靠近同步发生，是一个连续过程，没有突然冲向眼镜或停下来等他。

临近停下时，他仍向前迈出几步缓慢、沉重的小步，身体保留前冲惯性。他一直喘着粗气，胸口与肩膀随呼吸起伏，嘴微张，不能突然屏息或变得平静。目光越来越专注，眉间逐渐绷紧，让观众看出他已经意识到窗外发生了悲惨的事情。

直到摄影机已经非常接近一只眼睛和湿眼镜片时，才让红车的反射变得可辨。先前的镜片只有自然的环境反光，不提前持续展示汽车。随着最后几步缓慢前行、头部角度和摄影机距离的变化，浑浊水面中一小块红色车顶逐渐出现在镜片反射里，让观众短暂看清后再离开。

反射很小、半透明，属于真实窗外环境在镜片上的反光，不是贴上的汽车图像。眼睛仍在镜片后方可见，曲率与水珠使反射局部弯曲和遮挡，不让每颗水珠都复制一辆车，不让反射发光、铺满镜片或像视频屏幕。工程师自然完成减速，在窗边停下，仍然沉重喘息；摄影机始终保留细微位移与强烈手持摇晃，没有完全停住。

只有在摄影机到达湿眼镜的极近距离、观众已经短暂辨认出红色车顶之后，摄影机才开始缓慢向画面左侧转向，朝他正在看的窗户连续摇摄。不要在接近眼镜途中提前向左转，也不要省略反射被辨认的短暂瞬间。靠近眼镜与随后向左转向自然衔接，中间没有静止等待。不绕过头部，不经过耳朵，不移动到肩后。工程师的脸逐渐从画面右侧退出，窗玻璃自然进入画面。主体转向缓慢连续，同时始终保留强烈、不规则的手持震动与摇摆。缓慢的是摄影机转向路线，不是动作慢放。

转向过程中，焦点先短暂落在近处窗玻璃的裂纹、水珠和少量污水痕上。裂纹位于右上角或画面外缘，作为次要前景，不占据中心，不挡住窗外运动路径。随着向左转向继续，焦点从近处玻璃连续转移到窗外被洪水推动的汽车。不是停下来展示玻璃再重新开始移动。摄影机始终留在室内，不穿窗，不切换室外角度。

窗外运动方向明确固定：红车位于画面右侧，作为碰撞目标的建筑混凝土墙位于它前进方向的左侧。汹涌的褐色水流从画面右侧涌向左侧，推动同一辆红车沿画面从右向左移动约五米，连续缩短它与左侧墙面的距离。不要让车向右移动、原地摇摆或突然改变方向。

汽车几乎完全沉在浑浊水下，只露出极小的一块红色车顶边缘，其余车顶、车窗、车门、引擎盖、后备厢和车轮全部被水遮住。不能出现完整汽车轮廓，也不能让车辆升起露出完整车身。通过这一小块红色车顶辨认它就是参考中的同一辆车。

一股从右向左推进的浪涌压过并覆盖汽车，露出的车顶边缘被水间歇遮住又短暂显露，同时持续向画面左侧位移。覆盖汽车的浪与推动汽车的水流是同一股运动。周围泡沫与杂物沿同一主流方向经过，强调车顶相对固定建筑的真实移动。汽车不是停在原地上下晃动，也不是一块脱落车顶独自漂浮；它始终是整辆车几乎完全浸没后唯一可见的部分。

洪水把几乎完全浸没的汽车从右向左猛烈推撞在左侧建筑的混凝土墙上。碰撞瞬间，那一小块可见的红色车顶边缘在墙根突然停止向左移动，剧烈震颤并局部折皱，伴随同步的沉重金属压溃声。汽车主体和主要接触部位始终隐藏在水下，不为了展示撞击而露出车窗、车门或整个车顶。

紧随其后的浪继续从右向左压来，覆盖剩余的红色车顶。通过车顶边缘的连续左移、突然撞停和局部变形，让观众清楚理解水下汽车狠狠撞上建筑。不能在接触前长时间完全遮住车顶，也不能只表现水浪撞墙而汽车没有位移。撞击后更多水覆盖它，露出的部分进一步减少。无爆炸、火球、穿墙、玩具式反弹或慢动作。

背景只有少量灰、银、白色汽车被水推移，其中一两辆与障碍物或其他车辆挤撞，不能抢走红车的主体位置。摄影机观察时持续移动、强烈震动与摇摆，但小块红色车顶、前进路径和建筑位置仍然可辨。裂纹留在边缘失焦，不在撞击时重新抢走焦点。

撞击之后，工程师从画面侧边进入这个仍朝着窗户的构图，先看见他近距离的侧脸。他仍望着水下汽车撞击的位置，湿眼睛绷住，嘴唇微张，沉重的呼吸变得不均匀。摄影机不绕回去寻找他，而是在他进入画面的同时，将焦点从窗外转移到他的脸。窗外洪水退入背景，他的湿脸、眼镜和安全帽边缘成为近景主体。这个焦点变化与他的入画动作连续发生，摄影机始终保持移动与手持摇晃。

他强迫自己离开窗口，沿刚才奔跑的原方向继续前进，不掉头。摄影机随着他的起跑转向并跟上，让他从近距离侧面构图向前跑过，随后自然落到他的背后。整个过程依靠他的前进和摄影机的跟随完成，不绕着他做圆弧展示，不停下来重新构图。

背后跟拍时窗户自然在画面右侧，对应开场正面跟拍时的画面左侧，建筑空间不镜像。摄影机保持极近距离，主要看见安全帽后部、湿脖颈和湿背。奔跑震动持续，摄影机逐渐追近，湿蓝色工作服越来越大，最终背部完全遮住镜头。结束在真实衣料全遮挡与持续运动中，不停步、不定格、不人工淡出，不提前显示控制室。

真实皮肤、湿衣料、水珠和自然面部比例，克制的变形宽银幕镜头特征。避免全身镜头和宽阔环境展示。声音包括急促呼吸、湿脚步、警报、员工模糊喊声、洪水及接触同步的沉重金属压溃声。无额外清晰台词、配乐、字幕、旁白或转镜whoosh音效。 
````

**Prompt video** · seedance_2_5 · 28 dtk · elements+still_ref · Elements: flashlight, prop_temp_test_02, loc_wide-shot-control-room1, char_engineer-wet, loc_wide-shot-control-roomxxx_cl, prop_helmet · lampiran: image, image, image
````text
Serious grounded disaster drama, natural colors and lighting, realistic industrial environment, handheld but controlled camera movement. Urgent pace throughout. No cuts. The engineer is @char_engineer-wet. He is wet, wearing a safety hat (@prop_helmet) in a rush and trying to maintain an image of confidence despite the circumstances slipping out of control. His flashlight is @flashlight 1. The atomic power plant control room is @loc_wide-shot-control-roomxxx_cl and @loc_wide-shot-control-room1. The staff in the control room are all worried and operating with urgency mixed with subdued fear. NO MUSIC, SFX ONLY

 

00:00 – 00:10: START ON COMPLETE BLACK. The black screen is actually created by the ENGINEER'S dark back and shoulder filling the entire frame extremely close to camera. The Engineer is already moving quickly away from camera, rushing forward into the control room. As he runs, CAMERA RISES AND SLIDES OUT FROM DIRECTLY BEHIND HIS SHOULDER. The image gradually opens from black as the camera emerges from behind his body, revealing the control room ahead. For the first moment we see almost nothing except the Engineer's back. Then, during one continuous forward camera movement, his shoulder moves out of the way and the entire busy control room is revealed. CAMERA MOVEMENT — ONE CONTINUOUS 360° ORBIT:

The Engineer continues moving FORWARD across the control room in a straight path toward the distant control panel.

The Engineer NEVER turns around and NEVER changes his direction of travel.

While he continues walking quickly forward, the CAMERA performs one complete 360-DEGREE ORBIT AROUND THE MOVING ENGINEER.

This is a physical camera orbit around the Engineer, NOT the Engineer spinning and NOT a stationary camera panning 360 degrees.

The Engineer remains the central anchor of the shot while the CAMERA itself travels in a circular path around his moving body.

The camera begins DIRECTLY BEHIND the Engineer, looking over his shoulder as he moves forward.

It then accelerates sideways around his LEFT SIDE.

It passes into a LEFT-SIDE PROFILE view of the Engineer.

It continues moving ahead of him until the camera is MOVING BACKWARDS IN FRONT OF THE ENGINEER, looking directly at his face while he continues advancing forward.

During this frontal part of the orbit, the chaotic control room behind the Engineer becomes clearly visible: workers on telephones, workers studying technical diagrams, workers arguing over control procedures, people moving urgently between consoles.

The camera DOES NOT STOP in front of him.

It continues the same circular movement around his RIGHT SIDE, passing through a RIGHT-SIDE PROFILE view.

Finally, the camera completes the full orbit and returns DIRECTLY BEHIND THE ENGINEER.

The entire movement is ONE smooth continuous 360-degree orbit:

BEHIND → LEFT SIDE → FRONT → RIGHT SIDE → BEHIND.

Throughout the entire orbit, the Engineer continues moving forward toward the same destination.

By the exact moment the camera returns behind his shoulder, the Engineer is arriving at the WORKER standing beside the REACTOR TEMPERATURE indicator.

The orbit ends naturally in an over-the-shoulder tracking position behind the …
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
SCENE: A photorealistic full-body CHARACTER REFERENCE SHEET (turnaround), generated without any reference image. A single Japanese man is shown TWICE in the same frame at identical scale: the LEFT figure is a straight-on FRONT view facing the camera; the RIGHT figure is a straight-on BACK view facing away. It is the same individual in both, in the exact same uniform, pose and proportions.

SUBJECT: Japanese man, about 33 years old, average height and medium build, short neat black hair, clean-shaven, calm neutral expression, healthy natural skin. Standing upright at ease, shoulders level, arms relaxed straight down at the sides, hands open, feet together pointing forward, looking straight ahead in the front view.

GARMENT — a Japanese electric-utility two-piece work uniform: a short waist-length work blouson jacket with matching trousers; regular, slightly relaxed work fit; matte flame-retardant cotton twill with a fine diagonal weave.

COLOUR MAP (use exactly these two blues, identical on both figures, no drift between views):
- LIGHT PERIWINKLE BLUE #7C99D6 = jacket main body (front, back, most of the sleeves), collar, front placket, cuffs, and the banded waist hem.
- ROYAL COBALT BLUE #3A57B0 = the shoulder-yoke bands and the side panels of the jacket, AND the entire trousers.

JACKET DETAIL:
- Length: short, ending at the natural waist with a banded blouson hem.
- Collar: a soft folded shirt-style (camp) collar in light #7C99D6.
- Shoulder yoke: a royal #3A57B0 yoke band caps both shoulders, running from the collar seam across the top of each shoulder and onto the upper sleeve, present on BOTH front and back as one continuous band over the shoulder line.
- Side/sleeve panels: a royal #3A57B0 vertical panel runs down each side of the torso along the underarm/side seam and continues along the outer sleeve toward — but not including — the cuff. Sleeves end in LIGHT #7C99D6 buttoned cuffs (adjustable, button + buttonhole tab). All remaining body and sleeve surface is light #7C99D6.
- Front closure: a light #7C99D6 fly placket down the centre front closed with CONCEALED SNAP fasteners (no exposed zipper on the front). At the top, a small light-blue throat-latch t…
````

**Prompt gambar (location)** · seedream_v5_pro
````text
EDIT — from the FRONT figure (left, front-facing) remove the PERSON entirely but keep the clothing exactly as worn, as a professional "ghost mannequin / invisible mannequin" product shot. The garments must keep the same filled, worn 3D shape as if an invisible body were still inside them — do NOT flatten, lay flat, fold, or turn them into a hanging/empty outfit.

REMOVE completely: the man's head, neck, hands and any visible skin — no face, no hair, no body parts anywhere. Where skin was visible (neck opening inside the collar, wrists at the cuffs), show the hollow dark inner space of the garment, so it reads as empty but still shaped.

KEEP 100% IDENTICAL (do not restyle, recolour or redesign): the jacket and trousers exactly as in the reference — same light periwinkle-blue #7C99D6 body with royal cobalt-blue #3A57B0 shoulder-yoke, side panels and trousers; same folded shirt-style collar, front snap placket, two zippered chest pockets, two lower slash pockets, buttoned cuffs, banded blouson hem; the white rounded-square chest patch with its red four-dot diamond emblem; same fabric, twill weave, seams, topstitching, folds, drape and creases. Keep the full-length standing silhouette, same pose/shape, same proportions and scale, same position in frame.

BACKGROUND & LIGHT: keep the same flat neutral light-grey seamless studio background and the same soft, even, neutral-white lighting; add only natural soft self-shadowing inside the collar and cuff openings so the hollow reads correctly; no colour cast, colours true to the original.

Photorealistic, sharp, high-resolution. Only ONE outfit, front view, full length. No person, no mannequin visible, no text, no watermark, no props.
````

### The Field Agent (Global Film Festival, 3rd place · $100,000)

- Proyek: https://higgsfield.ai/@zackmmurray/projects/@id__ccd279bf-4e96-47a5-b127-d366babaaceb · pembuat @zackmmurray
- Cerita: He's the drive-in's biggest movie fan, and he finally has a mission of his own.
- Durasi film 6:17 · 877 generasi · 11322 kredit · 384 klip video · 493 gambar
- Model: Nano Banana Pro 409, Seedance 2.5 384, GPT Image 2.0 38, Nano Banana Pro Unlimited 15, Soul Cinematic 14, Cinematic Studio Soul Location 7, Nano Banana 3, Nano Banana 2 2
- Kombinasi lampiran terbanyak: elements 32%, elements+still_ref 28%, elements+video_ref 24%, still_ref 8%, video_ref 5% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 1.1
- Elements (8): `char_sctux` (character, 126×), `char_scnotie` (character, 90×), `loc_drivein-empty` (environment, 86×), `char_clark-stone` (character, 61×), `char_crooksnew` (character, 58×), `char_scarecrow` (character, 33×), `loc_drivein` (environment, 17×), `Crooks` (character, 1×)
- Folder: CLARK STONE (38), Crooks (120), Opening (50), SCARECROW (18), Scarecrow Imagination (6), Watermarks (4)
- Contoh edit gambar pendek: "create a waist-up portrait of him in a field" · "create a waist-up portrait of him in a field" · "make the scarecrow look more weathered. more visible hay as hair" · "make him look more weathered and hay-filled"

**Prompt video** · seedance_2_5 · 4 dtk · elements · Elements: char_crooksnew
````text
[Reference roles] @char_crooksnew defines the two crooks — their exact faces, builds, and clothing: the skinny wiry leader and the big heavyset one.

Cinematic live-action feature film footage, photoreal: real night exterior, deep blue-black darkness, dim cool moonlight, deep true shadows. Fine film grain, subtle night haze. No screen, no projection building in frame.

This is a POV: the scarecrow's own view from where he stands in the tree's deep shadow — the camera at his eye height, nearly still, only the faintest handheld breath. — the view looking out past it across the open gravel.

The shot: across a good stretch of dark gravel — some forty or fifty yards off — the two CROOKS at an old parked SEDAN: a four-door passenger car, dark and ordinary, sitting alone on the gravel. Both men are bent to its door, small at this distance, absorbed in BREAKING INTO IT — heads down, working at the lock, a small flashlight glow pooled on the door around their hands — their backs and sides this way, faces buried in the work, never looking over. The night still around them. The video ends holding there, them working, unaware. in the far distance, more corn fields. 

AUDIO: quiet night — crickets, wind in the leaves overhead; a slow quiet breath close to the camera; and across the gravel, faint with distance: a thin metallic scraping at the lock, a low mutter too far to make out, a shoe scuffing. No music.

The car is an old SEDAN — a regular four-door passenger car — NEVER a truck, never a pickup, never their truck, no truck anywhere in frame. The crooks are FORTY TO FIFTY YARDS away — small figures across the lot, never close, never large in frame. They never look toward the camera, never turn this way — absorbed in the door, the flashlight at the lock. The tree trunk edges the frame's left side only, out of focus. No scarecrow visible — this is his view. Photoreal live-action throughout — never animated.
````

**Prompt video** · seedance_2_5 · 4 dtk · elements · Elements: char_sctux, char_crooksnew
````text
[Reference roles] @char_sctux defines the scarecrow — CONSTRUCTION ONLY; he appears from BEHIND in this shot: the back of his head, hat, and one shoulder. He wears his oversized cobbled tux jacket and his crooked rag bow tie.. @char_crooksnew defines the two crooks — their exact faces, builds, and clothing. In the rest of this prompt, "the scarecrow," "the tree," and "the crooks" mean these.

Cinematic live-action feature film footage, photoreal: real night exterior — the scarecrow standing in the DEEP BLACK SHADOW under the big tree, the dark lot opening out beyond it. Deep blue-black darkness, dim cool moonlight, deep true shadows. Fine film grain, subtle night haze. No screen, no projection building in frame.

OVER-THE-SHOULDER SHOT: the camera behind the scarecrow — the back of his head, hat, and one shoulder soft in the near foreground at the frame's LEFT edge, partially cut off, dark in the tree's shadow — and past him, out across the open gravel, toward the frame's RIGHT side: the two CROOKS at a parked SEDAN a modest distance away — close enough to reach, far enough to be safe — both men bent to the car, absorbed in BREAKING INTO IT: heads down at the door, working at the lock, a small flashlight glow pooled on the door around their hands — their backs and sides to the scarecrow, faces down in their work, never looking his way — completely unaware of the dark figure watching from the tree's shadow. He watches them, still. The video ends holding there, him watching, them working.

AUDIO: quiet night — crickets, wind; his slow quiet breath close to camera; and across the gravel: the small sounds of their work at the car — a thin metallic scraping at the lock, a low muttered word or two too faint to make out, a shoe scuffing gravel. No music.

The scarecrow appears only from behind — head, hat, one shoulder at the left edge, never his face. The crooks stay at the sedan on the frame's right side, bent to the door, absorbed — they NEVER look toward the scarecrow or the tree, never turn his way, never notice anything: their attention buried in the car, the flashlight at the lock. The distance between them is modest — across a stretch of open gravel, near enough to matter — never far across the whole lot. The scarecrow stands in the tree's deep shadow, a dark shape. Photoreal live-action throughout — never animated.
````

**Prompt video** · seedance_2_5 · 4 dtk · elements+video_ref · Elements: char_scnotie · lampiran: video
````text
[Reference roles] @char_scnotie defines the scarecrow — CONSTRUCTION ONLY. NO hands, NO fingers, NO gloves, NO mittens — his arms end in bare blunt straw stumps, and the arm in this shot ends in bare straw. In the rest of this prompt, "the scarecrow" means this character.

Photoreal live-action, night, continuing the scene's lighting. STATIC CAMERA, locked off, the whole video: CLOSEUP on the old handmade rag bow tie lying on the ground — a beat — and the scarecrow's arm reaches DOWN INTO FRAME FROM ABOVE: a bare straw STUMP, no hand on it, only rough blunt straw — and it picks the tie up, the tie catching on the rough straw as the stump lifts it up and out of the top of frame. The camera never moves. The video ends on the empty ground.

AUDIO: quiet night, crickets; the soft rustle of the straw stump, the small drag of fabric lifting off the dirt. No music.

The arm ends in BARE STRAW — NO hand, NO fingers, NO glove, NO mitten, no hand-shape of any kind, in any frame. The camera is STATIC the entire time — never moving, never reframing. Photoreal — never animated.
````

**Prompt gambar (location)** · nano_banana_2
````text
Create one frame from this cinematic film:
SCENE: Character reference portrait, waist-up, eye level, facing camera nearly straight-on with a slight natural turn — calm, present, a small hopeful warmth in his expression. A living scarecrow: very humanoid proportions, head made of aged burlap sackcloth with visible weave, fine fraying, and honest wear. Eyes are two large sewn buttons — dark vintage buttons with worn thread X-stitches, each holding a single soft specular glint that reads as life. Eyebrows are faded painted strokes, angled gently upward at a slightly hopeful tilt. Nose is a small triangle of stitched-on fabric. Mouth is a stitched seam curved in a faint, earnest almost-smile. Long straw hair spills from under a floppy wide-brimmed farm hat, individual straw strands with a few flyaways; ragged straw fringe at the neck. Worn patched field clothes — faded flannel shirt and a threadbare old work jacket with visible mending stitches — straw bristling from the cuffs, hands formed of bundled straw with a few thicker strands suggesting rough fingers. Clean, even, soft neutral lighting — bright diffuse key with gentle fill, minimal shadow, every material fully readable: burlap weave, thread, straw, fabric. Plain dark neutral background, softly out of focus, no environment detail.
STYLE: Cinematic live-action feature film still, photoreal. The scarecrow is a practical, tangible creature — real burlap fiber detail, real straw, real stitching, fabric weave at pore-level fidelity, soft material imperfection everywhere; never CG-smooth, never plastic, never cartoon proportions, never Pixar-style, not an animated render. Physically accurate soft lighting, true material response, subtle fine film grain. Natural filmic color, clean and neutral. Timeless quality — could be any era. 3:4 portrait. No captions, no onscreen text.
````

**Prompt gambar (prop)** · nano_banana_2
````text
Edit this image. Keep everything exactly the same except replace the bow tie with a proper men's formal bow tie shape: a compact, structured, symmetrical horizontal bow — two small folded wings with a tight center knot, sitting snug against the closed collar. No hanging tails, no ribbon ends, no drooping fabric below the knot, not a gift bow, not a ribbon bow — strictly the classic tuxedo bow tie silhouette, small and neat in proportion to the collar. Keep the aged character: sun-faded soft charcoal-black fabric, lightly frayed edges, slightly softened with wear, the knot a touch imperfect.
````

### The Tortoise and the Hare (Global Film Festival, Audience Choice · $100,000)

- Proyek: https://higgsfield.ai/@benhamin/projects/the-tortoise-and-the-hare · pembuat @benhamin
- Cerita: A rabbit expedition enters a forbidden tomb in search of the Golden Tortoise. Believing they know their enemy may be their greatest mistake.
- Durasi film 3:55 · 821 generasi · 22980 kredit · 391 klip video · 430 gambar
- Model: Seedance 2.5 357, Seedream 5.0 Pro 310, GPT Image 2.0 112, Higgsfield Genjutsu - Object Swap 22, Seedance 2.0 9, Nano Banana Pro 4, Higgsfield Genjutsu - Motion Transfer 3, Nano Banana 2 Lite 3
- Kombinasi lampiran terbanyak: still_ref 85%, text_only 9%, still_ref+video_ref+video_edit 6% · gambar referensi per klip (tengah) 5 · Elements per klip (rata-rata) 0.0
- Folder: AUDIO (36), IMAGES (253), SCENE_01 (68), SCENE_02 (44), SCENE_03 (142), SCENE_04 (89), Watermarks (4)
- Judul bagian yang berulang di prompt: `IMPORTANT`, `ABSOLUTE RULES`, `CRITICAL`, `ENVIRONMENT`, `ONLY DIEGETIC SOUND`, `ONLY`, `FINAL FEELING`, `CAMERA LANGUAGE`, `SOUND DESIGN`
- Contoh edit gambar pendek: "당근이 더 깊숙히 꽃혀있는 느낌이여야하고 당근에 밧줄이 묶인채 밑으로 떨어져있는것 처럼해줘 " · "당근이 더 깊숙히 꽃혀있는 느낌이여야하고 당근에 밧줄이 묶여있는 것 처럼해줘 " · "당근이 더 깊숙히 꽃혀있는 느낌이여야하고 당근에 두껍고 튼튼한 밧줄이 묶인채 밑으로 떨어져있는것 처럼해줘 " · "당근이 더 깊숙히 꽃혀있는 느낌이여야하고 당근에 밧줄이 묶여있는 것 처럼해줘 "

**Prompt video** · seedance_2_5 · 22 dtk · still_ref+multi_shot · lampiran: image, image, image, image, image, image
````text
Create an EXACTLY 22-second, 16:9 ultra-cinematic dark-fantasy adventure sequence using the attached rabbit characters as STRICT visual references. Preserve their exact faces, fur, proportions, clothing colors, carrot rifles, and the FAT GREEN-CLOTHED RABBIT’s large body shape.

EVERY RABBIT carries a carrot rifle throughout. The BLUE rabbit, PINK rabbit, FAT GREEN rabbit, and about 20 BLACK-CLOTHED subordinate rabbits must all be visibly armed.

NO MUSIC. NO BGM. Sound only: powerful cliff wind, cloth and fur movement, loose pebbles, rifle mechanics, heavy braided-rope strain and creaks, footfalls, distant ravine echoes, and hollow cave ambience.

━━━━━━━━━━━━━━━━━━━━
0.0–5.0 sec — THE CLIFF ARMY / THE QUESTION
━━━━━━━━━━━━━━━━━━━━

Begin with a dramatic drone shot rising from the dark ravine far below, revealing the rabbit expedition gathered along a narrow windswept cliff ledge. The blue, pink, and fat green rabbits stand at the front. Behind them, approximately TWENTY BLACK-CLOTHED RABBIT SUBORDINATES form a deep armed rear formation, each carrying a carrot rifle. The ravine is enormous and lethal.

Cut with a fast whip-pan into a frontal close-up of the BLUE-CLOTHED RABBIT. He raises his rifle and squints toward a far-away target.

In elegant slow motion, he pushes a full orange carrot with NO leafy top into the open muzzle. The carrot’s thick rear end is tightly wedged inside the dark circular rifle barrel, while its pointed orange tip protrudes straight forward. A THICK, HEAVY-DUTY BRAIDED CLIMBING ROPE is tightly and securely knotted around the rear of the carrot; the rope coils heavily across the cliff floor.

Cut to the PINK-CLOTHED RABBIT, rifle in hand, looking doubtfully toward the fat green rabbit. She says with clear, natural lip-sync:

“You’re sure it was a golden turtle?”

Cut to an extreme facial close-up of the FAT GREEN-CLOTHED RABBIT. Rather than scratching himself, he calmly adjusts and re-seats his strange face mask with both hands, as if making sure it is fitted correctly. His eyes show reassuring confidence behind the gesture.

━━━━━━━━━━━━━━━━━━━━
5.0–8.5 sec — THE ORDER / THE SHOT
━━━━━━━━━━━━━━━━━━━━

Use a slow circular orbit around the fat green rabbit as he lowers his hands from the mask, holds his own rifle, and gives the blue rabbit a small, decisive chin-forward nod: fire.

Cut to an over-the-shoulder view behind the blue rabbit: the approximately 20 black-clothed subordinates fill the background in soft focus, their rifles held ready, while the massive ravine and distant target remain visible beyond.

The blue rabbit fires immediately. Use a brief high-speed slow-motion moment as the rope-tethered carrot launches out of the muzzle. Then snap into a fast projectile-following camera move racing alongside the carrot as it flies hundreds of meters across the ravine, dragging the thick braided rope behind it.

Extreme-impact close-up: the carrot embeds deeply and firmly into a massive rounded rock formation shaped unmistakably like a turtle shell, beside a black cave entrance on the far cliff. The rope violently uncoils, then becomes completely taut.

━━━━━━━━━━━━━━━━━━━━
8.5–16.5 sec — THE IMPOSSIBLE ROPE CROSSI…
````

**Prompt video** · seedance_2_5 · 18 dtk · still_ref+multi_shot · lampiran: image, image, image, image, image, image
````text
Create an EXACTLY 18-second, 16:9 ultra-cinematic dark-fantasy adventure sequence using the attached rabbit characters as STRICT visual references. Preserve their exact faces, fur, proportions, clothing colors, carrot rifles, and the FAT GREEN RABBIT’s large body shape.

EVERY RABBIT MUST CARRY A CARROT RIFLE throughout the entire sequence, including while crossing the rope and entering the cave.

NO MUSIC. NO BGM. Sound only: high-altitude wind, loose gravel, fabric and fur movement, heavy rope creaks, distant ravine echoes, rifle mechanism clicks, and cave ambience.

0.0–3.8 sec — THE CLIFF / DOUBT  
Start with a dramatic aerial-wide shot: the armed rabbit group stands on a narrow, windswept cliff ledge above a vast, bottomless ravine. Fast cut to the BLUE-CLOTHED RABBIT in frontal close-up, holding his carrot rifle and squinting one eye at a distant target.

He inserts a full orange carrot with NO leafy top into the open muzzle of his rifle. The carrot’s thick rear end is tightly wedged inside the dark barrel opening; its pointed tip protrudes forward. A THICK, heavy-duty braided climbing rope is securely tied around the carrot’s rear and coils across the cliff floor.

Cut to the PINK-CLOTHED RABBIT, rifle held at her side, looking suspiciously at the FAT GREEN-CLOTHED RABBIT. She says with clear lip-sync:
“You’re sure it was a golden turtle?”

Cut to the fat green rabbit holding his own carrot rifle. He scratches the side of his neck, then gives a calm, confident eye expression, as if silently saying, “Trust me.”

3.8–6.5 sec — FIRE  
Cut wide from the side: the enormous ravine dominates the frame, showing the cliff team on one side and a distant turtle-shell-shaped rock formation near a black cave entrance on the other.

The fat green rabbit steps toward the blue rabbit, still holding his rifle, and makes a brief decisive chin-forward nod: fire. The blue rabbit fires instantly. A sharp launch cut: the tethered carrot streaks hundreds of meters through the air, pulling the thick braided rope rapidly from its coil.

Extreme close-up: the carrot impacts and embeds firmly into the rounded turtle-shell-shaped rock. The rope snaps taut across the abyss.

6.5–13.5 sec — THE LONG CROSSING  
Cut to a vertigo-inducing overhead wide shot: the rope spans an extremely long distance over a sheer, bottomless cliff drop. Nothing but mist, sharp rock walls, and darkness far below.

Use rapid cinematic cut transitions:
- close-up of rabbit paws gripping the thick braided rope;
- a wide side silhouette of the rabbits inching across;
- a low angle from below, showing their bodies suspended above the ravine;
- close-up of the rope twisting and swaying in the violent wind.

Each rabbit carefully crosses by holding the rope with both hands while keeping their carrot rifle secured against their body with a shoulder strap or one arm. They move slowly and cautiously, one after another. The rope visibly shakes, bends, and sways under their weight.

The FAT GREEN-CLOTHED RABBIT struggles heavily near the rear, gripping the shaking rope while carrying his rifle. A BLACK-CLOTHED RABBIT follows too close behind. The fat green rabbit looks back in irritation and gives …
````

**Prompt video** · seedance_2_5 · 7 dtk · text_only
````text
Duration: EXACTLY 6 seconds.
Aspect ratio: 16:9.
Ultra-cinematic PSYCHOLOGICAL DARK FANTASY HORROR inside an IMPOSSIBLY MASSIVE ANCIENT CASTLE.
The chamber is overwhelmingly enormous — colossal stone pillars disappear upward into absolute darkness, endless arches recede hundreds of meters into blackness, and the far end of the castle cannot be seen.
NO MUSIC.
NO BGM.
NO visible speaker.
NO visible monster.
EVERY VOICE comes from EXTREMELY FAR AWAY, somewhere deep inside the unseen sections of the castle.
━━━━━━━━━━━━━━━━━━━━
VOICE IDENTITY — ABSOLUTELY CRITICAL
━━━━━━━━━━━━━━━━━━━━
The voices must sound MONSTROUS, BIOLOGICALLY WRONG, and completely NON-HUMAN.
They must NOT all sound male.
They must NOT all sound female.
The multiplying voices contain an UNSETTLING MIXTURE of:
deep masculine-like voices,
higher feminine-like voices,
androgynous voices,
voices whose gender cannot be identified,
voices that strangely fluctuate between masculine and feminine resonance WITHIN THE SAME SENTENCE.
The gender characteristics should feel unstable.
A voice may begin with a deep masculine resonance—
then suddenly produce a thin feminine-like vowel—
then collapse into an inhuman guttural texture.
Another may begin almost feminine—
then reveal an impossibly deep secondary voice underneath it.
Some voices contain BOTH masculine-like and feminine-like resonances simultaneously.
It should become impossible to determine:
HOW MANY CREATURES ARE SPEAKING,
WHAT SEX OR GENDER THEY ARE,
OR EVEN WHETHER THESE CREATURES POSSESS HUMAN-LIKE VOCAL ANATOMY AT ALL.
━━━━━━━━━━━━━━━━━━━━
PRONUNCIATION — IMPERFECT AND DISTURBING
━━━━━━━━━━━━━━━━━━━━
DO NOT make every voice pronounce:
“Know your enemy.”
with clean, perfect English diction.
The pronunciation should be SLIGHTLY WRONG.
Uneven.
Malformed.
As though creatures WITHOUT HUMAN VOCAL ORGANS are attempting to imitate human language.
The sentence must remain recognizable overall—
but individual voices pronounce it differently.
Some clearly whisper:
“Know your enemy...”
Others distort the consonants:
“Nnnohh... yor en'my...”
Others stretch unnatural vowels:
“Knoooow... yuurrr... enemyyy...”
Others almost swallow entire syllables:
“Know'r... en'my...”
Some fail to fully articulate the words:
“Nnh... yrr... eneh...”
Others produce strange clicking interruptions BETWEEN syllables.
Do NOT make the distortion so extreme that the sentence becomes completely unintelligible.
The audience should gradually realize:
THEY ARE ALL TRYING TO SAY THE SAME THING.
“Know your enemy.”
━━━━━━━━━━━━━━━━━━━━
0.0–1.0s — ONE DISTANT VOICE
━━━━━━━━━━━━━━━━━━━━
Near-total silence.
Then—
from somewhere EXTREMELY FAR inside the castle—
ONE faint, biologically impossible voice begins:
“Nnnohh...”
It almost sounds like:
“Know...”
But the pronunciation is slightly wrong.
The voice initially contains a low masculine-like resonance—
but underneath it is a faint, strangely feminine overtone.
The two textures seem to come from ONE throat.
The voice is hundreds of meters away.
Its long reverberation travels slowly through the gigantic architecture.
━━━━━━━━━━━━━━━━━━━━
1.0–2.0s — ANOTHER SEX / ANOTHER VOICE
━━━━━━━━━━━━━━━━━━━━
From another extremely distan…
````

**Prompt gambar (character sheet)** · gpt_image_2
````text
Design ONE completely original anthropomorphic RABBIT warrior belonging to an unknown rabbit civilization.
16:9 HIGH-END CINEMATIC CHARACTER SHEET.
Clean off-white background.
The character has HUMAN-LIKE BODY PROPORTIONS:
approximately 7.5 heads tall,
long legs,
narrow waist,
lean torso,
long arms,
realistic weight distribution.
However, the HEAD must be a radically redesigned biological rabbit head.
━━━━━━━━━━━━━━━━━━━━
FACE — HIGHEST PRIORITY
━━━━━━━━━━━━━━━━━━━━
Create a rabbit face that does NOT resemble any familiar rabbit character from animation, games, fantasy films or existing franchises.
Do not simply place a realistic rabbit head on a human body.
DESIGN THE SKULL ITSELF.
The upper skull is unexpectedly broad while the muzzle becomes extremely compact.
The cheek structures project slightly outward beneath the eyes.
The bridge between the eyes and nose forms an unfamiliar shallow concave plane.
The eyes sit slightly farther apart than a normal rabbit's and are subtly different in size.
One eye is marginally deeper-set.
The nose is unusually small and vertically narrow.
The mouth line is almost invisible beneath dense short facial fur.
Whiskers emerge in irregular asymmetric clusters.
One ear rises almost vertically while the second bends slightly backward halfway up.
The ears are unusually long and thin with visible veins beneath translucent skin.
Different fur lengths grow across different anatomical regions:
extremely short velvet fur around the eyes,
coarser cheek fur,
long isolated strands beneath the jaw,
irregular ear-edge hairs.
The result must feel:
RABBIT
→ intelligent
→ biologically believable
→ unfamiliar
→ slightly uncanny
→ beautiful in a strange sculptural way.
NO human face.
NO bunny-girl features.
NO cute expression.
NO oversized cartoon eyes.
NO buck teeth.
NO mascot proportions.
━━━━━━━━━━━━━━━━━━━━
COSTUME
━━━━━━━━━━━━━━━━━━━━
Create an elegant rabbit expeditionary uniform from an unknown civilization.
Color palette:
weathered ivory,
dusty pink,
faded terracotta,
smoky charcoal,
aged bronze,
small muted red accents.
Long asymmetric fabric layers move around the legs.
Complex but restrained fastening system around the waist.
Fine engr…
````

**Prompt gambar (location)** · gpt_image_2
````text
Design a completely original MASSIVE CLIFF ENVIRONMENT for a high-end cinematic fantasy film.

16:9 aspect ratio.

NO characters.
NO rabbits.
NO weapons.
ENVIRONMENT DESIGN ONLY.

The location will later serve as the staging point where an anthropomorphic rabbit army prepares to descend into the enormous territory below.

━━━━━━━━━━━━━━━━━━━━
CORE CLIFF DESIGN
━━━━━━━━━━━━━━━━━━━━

Create an extraordinarily high natural cliff unlike a conventional mountain overlook.

The cliff rises thousands of meters above an immense valley and distant ocean-like basin.

Its upper surface forms a long, irregular natural platform large enough for a small military unit to gather, prepare equipment and organize a descent.

The cliff must NOT look like a convenient flat stage.

Instead, create believable geological irregularity:

fractured stone shelves,
uneven elevation,
narrow ridges,
deep cracks,
eroded rock steps,
small isolated standing stones,
loose gravel,
weathered exposed roots,
patches of short alpine vegetation,
tiny wind-bent flowers growing between rocks.

The OUTERMOST EDGE is extremely dramatic.

Parts of the rock project outward over the abyss like enormous naturally formed stone balconies.

Several sections are partially collapsed, exposing vertical layers of ancient sediment beneath them.

Loose stones sit dangerously close to the edge.

━━━━━━━━━━━━━━━━━━━━
UNIQUE SILHOUETTE
━━━━━━━━━━━━━━━━━━━━

Give the cliff an instantly recognizable silhouette.

The main ridge gradually narrows as it approaches the abyss before separating into THREE enormous staggered rock projections at different heights.

The highest projection acts as the primary observation point.

Below it, a second narrow shelf protrudes diagonally outward.

Farther beneath, a partially hidden third shelf emerges through atmospheric mist.

This creates enormous vertical depth:

UPPER CLIFF
→ LOWER ROCK SHELF
→ DEEP ABYSS
→ DISTANT LANDSCAPE.

Avoid symmetrical fantasy architecture.

Everything must feel naturally created through millions of years of erosion.

NO buildings.
NO castle.
NO statues.
NO artificial platforms.
NO obvious bridges.

━━━━━━━━━━━━━━━━━━━━
DESCENT DETAILS
━━━━━━━━━━━━━━━━━━━━

The…
````

### BALLAST (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@studio141/projects/ballast · pembuat @studio141 (Art Director)
- Cerita: A hermit crab builds wings from washed-up litter to fly with the seabirds he envies
- Durasi film 7:06 · 638 generasi · 345 kredit · 187 klip video · 454 gambar
- Model: Seedance 2.5 182, Soul Cinematic 143, Nano Banana Pro 103, Cinematic Studio Soul Location 70, Nano Banana 2 68, Seedream 5.0 Pro 52, Recraft V4.1 11, Higgsfield Soul V2 4
- Kombinasi lampiran terbanyak: elements+still_ref 45%, elements 33%, elements+still_ref+video_ref 14%, tanpa lampiran 4%, still_ref 2% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 3.6
- Elements (34): `seabird_adult` (character, 100×), `sean` (character, 98×), `clickety` (character, 86×), `seabird_juvenile` (character, 83×), `sixpack_rings` (prop, 49×), `plastic_bag_strip` (prop, 47×), `driftwood_perch` (environment, 38×), `crushed_can` (prop, 36×), `loc_storm_beach` (environment, 30×), `kite_fragment` (prop, 21×), `seaweed_strand` (prop, 19×), `sean_winged_damaged` (character, 18×), `reeds` (prop, 17×), `sean_winged` (character, 16×)
- Folder: Bloc 1 - Fail (45), Bloc 1 - Intro (11), Bloc 2 - Idea (4), Bloc 3 - build (79), Bloc 4 - Flight (1), Bloc 5 - crash (18), Bloc 6 - rescue (10), Bloc 7 - New Life (19), Bloc 8 - End (15), Movie poster (22), Scene 1 (12), Testing shots (5), Watermarks (4)
- Judul bagian yang berulang di prompt: `AUDIO`, `SCENE CONTEXT`, `ACTIVE REFERENCES`, `OUTPUT SETTINGS`, `POSITIVE LOCKS`, `STYLE`, `FORMAT MODE`, `FIRST FRAME / BLOCKING`, `LIGHTING`, `LOCATION MAP`
- Contoh edit gambar pendek: "generate a birds eye view of this beach" · "generate a birds eye view of this beach" · "generate a birds eye view of this beach" · "generate the image again but remove the rear legs from all the views"

**Prompt video** · seedance_2_5 · 5 dtk · elements+still_ref · Elements: clickety, loc_storm_beach · lampiran: image
````text
SCENE CONTEXT

A five-second stylized 3D animated storm-beach insert. Sean lies on the sand with his broken handmade wings still attached while Clickety stands close on Sean’s right side. Through the storm wind, they hear small natural juvenile-seabird distress chirps from somewhere off-screen toward the ocean, search for the source and finish looking toward the same unseen location.

ACTIVE REFERENCES

@loc_storm_beach: established coastal beach during the active storm, with dark grey sky, rough surf, windblown sand, cold diffuse illumination and visible shoreline landmarks. Preserve the established soft stylized 3D art direction. Do not add an offshore rock.

<<<image_1>>>: small orange hermit crab lying sand-dusted after his crash, still wearing his natural stone-tan spiral shell and complete damaged wing rig. His anatomical-right green-and-blue kite panel is folded and torn but tethered, the right reed is snapped but retained by olive lashings, the yellow-green hub is partially torn but connected, and the anatomical-left grey-blue tarp remains whole and attached.

@clickety: small purple speckled hermit crab with pale cream legs and underbelly, wearing a closely fitted weathered red plastic bottle cap with a shallow cylindrical profile, ribbed rim and visible pale-grey crack #9A9A94.

LOCATION MAP

Foreground: storm-darkened sand, shallow crash impressions and fast-moving grains crossing close to the camera.

Midground: Sean lies center-left with his damaged rig spread unevenly around his shell. Clickety stands one body length away on Sean’s right side, at center-right, angled toward Sean.

Background: rough grey ocean, wind-driven foam and a fully overcast charcoal-grey storm sky. The unseen juvenile’s chirps originate from the off-screen seaward direction. The visible frame contains only Sean and Clickety.

FIRST FRAME / BLOCKING

The first frame is already moving. Wind drives sand screen-left to screen-right. Sean remains low in his crash mark while the intact grey-blue tarp and broken kite components rattle in the gusts. Clickety braces on Sean’s right side with lowered legs and both eyestalks directed toward Sean.

FORMAT MODE

One continuous five-second shot. The camera remains uncut throughout.

OPTICS

Low medium-wide two-character composition, rectilinear 47° FOV with no FOV drift. Sean remains on the left side of the composition and Clickety remains on the right. Both characters and the complete attached damaged rig stay sharply readable against the storm-darkened beach.

CAMERA

Camera stays approximately five centimetres above the sand on the characters’ shadow side. Begin locked in a balanced two-shot, then push forward at 1 km/h after the first chirp. Add restrained 1–2 centimetre buffeting from the storm wind while maintaining both characters in focus.

ACTION

0.0s to 0.8s — Sean braces one claw in the sand and begins lifting the front of his body. Clickety remains close on Sean’s right side. A small distant juvenile-seabird distress chirp comes from off-screen toward the ocean.

0.8s to 1.6s — Both crabs freeze. Sean’s eyestalks snap upward. Clickety straightens his front legs and raises both eyestalks. They hold still an…
````

**Prompt video** · seedance_2_5 · 10 dtk · elements+still_ref · Elements: driftwood_perch, clickety · lampiran: image, image
````text
SCENE CONTEXT
A ten-second cinematic stylized 3D close-up of Clickety watching Sean’s flight, loss of control and crash entirely offscreen. The whole event unfolds through Clickety’s changing expression, his tracking eyes, tiny reflections in their glossy surfaces, a passing shadow and natural sound.

Never show Sean directly. Stay on Clickety’s face for the entire generation.

ACTIVE REFERENCES
@clickety: authoritative reference for Clickety’s purple speckled face, pale cream details, expressive eyestalks and closely fitted weathered red bottle cap with its ribbed edge and pale-grey crack.

<<<image_2>>>: Sean’s appearance, used only for the tiny airborne reflection in Clickety’s eyes. Sean never appears directly in the composition.

<<<image_1>>>: silhouette and construction of Sean’s attached handmade wings, visible only within the tiny eye reflections.

@driftwood_perch: the only location reference. Use its coastal lighting and environmental colors. Background scenery remains indistinct and out of focus.

FIRST FRAME / BLOCKING
Clickety is already looking upward toward screen-right, following Sean’s low flight.

Frame his face tightly, with both eyes, the bases of his eyestalks and part of his red bottle cap visible. Leave enough space for his eyestalks to move without cropping.

Sean is outside the frame throughout.

FORMAT MODE
Exactly ten seconds.
One continuous facial close-up.
No cuts, inserts, reverse angles or reveal of the flight or crash.

CAMERA & ACTION
0–3s — WONDER
Clickety follows Sean’s successful glide from screen-right toward screen-left with a slow, continuous eye movement.

A tiny reflected silhouette of Sean beneath his handmade wings travels across the curved glossy eye surfaces. Keep the reflection small and naturally distorted by the eye curvature.

Clickety’s eyestalks gradually rise. His expression opens into quiet amazement, with bright natural catchlights and a subtle lift of his face. Allow this admiration time to register.

3–5.5s — SOMETHING IS WRONG
The tiny reflected winged silhouette begins to wobble and tilt. Clickety’s gaze makes small corrective movements as he follows the instability.

His delighted expression falters. His eyes widen slightly and his mouth tightens. His body becomes still while his eyestalks continue tracking.

A soft winged shadow sweeps right to left across his face and bottle cap as Sean passes through the sunlight. The shadow changes shape briefly with the unstable wings, then leaves his face.

5.5–7s — THE FALL
Clickety’s gaze follows a continuous downward arc toward screen-left as Sean loses height. His eyestalks lower and angle after the descent; he leans forward a fraction.

The tiny reflection tilts and drops toward the lower edge of the glossy eyes, then disappears naturally as Sean falls outside their reflected view.

Clickety’s expression shifts into worried anticipation. His mouth parts slightly and his posture tightens. Keep his eyeline coherent with the same offscreen landing point.

7–8s — OFFSCREEN IMPACT
At approximately 7 seconds, hear one heavy, dull impact into damp sand, followed by attached reeds and fabric collapsing and a brief scatter of grit.

On the impact, …
````

**Prompt video** · seedance_2_5 · 16 dtk · elements+multi_shot · Elements: plastic_bag_strip, sixpack_rings, crushed_can, clickety, loc_beach_day3, seabird_adult, sean
````text
SCENE CONTEXT

A stylized 3D animated sequence on a heavily polluted beach during bright clear daytime. Human
presence is represented exclusively by realistic moving shadows projected across the sand toward
the ocean. After the shadows pass, a muted yellow-green aluminum can flies into the bird area and
strikes the sand. The same impact frightens Sean, makes Clickety compress into the litter and
startles the flock of six adult seabirds and one smaller juvenile.

The Sean and Clickety close-ups are parallel reaction inserts showing the same instant from
different positions. The sequence ends on Clickety settling after his reaction.

ACTIVE REFERENCES

@loc_beach_day3: bright west-facing beach, warm dry sand, blue ocean,
pale blue sky, established rocks and dune landmarks. Preserve the lighting character and
environment geometry. 100% matches the reference.

@sean: small orange hermit crab with expressive orange
eyestalks and a natural stone-tan spiral shell with muted brown-grey growth bands, dry and clean.
100% matches the reference.

@clickety: small purple speckled hermit crab with pale cream legs
and underbelly, using a weathered red plastic bottle cap as an improvised shell. The cap fits
closely around his body, with a ribbed circular rim, shallow cylindrical profile and one visible
pale-grey crack line #9A9A94. 100% matches the reference.

@seabird_adult: adult coastal seabird with off-white feathers #F2F0EB,
charcoal-black wingtips #2B2B2B and warm ochre beak and feet #E8A33D. Duplicate as exactly six
individually animated adult birds; add one visibly smaller juvenile with the same coloring and
markings, scaled down, for seven birds total. 100% matches the reference for all seven.

@crushed_can: dented aluminum drink can in muted yellow-green
#C2CC6E, weathered and unlabeled. 100% matches the reference.

@plastic_bag_strip: torn weathered plastic strip in muted blue #3D6FA8.
100% matches the reference.

@sixpack_rings: weathered plastic six-pack rings in muted yellow-green
#C2CC6E. 100% matches the reference.

LOCATION MAP

Use @loc_beach_day3 as the single environment reference across every
cut. Preserve its shoreline, rocks, dunes, horizon and beach geometry.

Foreground: low sand ridges, partially buried litter and out-of-focus fragments close to the
camera.

Midground: a dense irregular litter field containing @plastic_bag_strip,
@sixpack_rings, two crushed transparent cups, faded food wrappers,
short straws, torn clear film, synthetic cord, small blue plastic fragments and sun-bleached
packaging.

Far midground toward the ocean: six adult seabirds and one smaller juvenile, individually spaced
several body lengths apart. They stand safely away from the unseen beachgoers and search among
the same continuous field of litter.

Background: ocean and open pale-blue sky.

The unseen beachgoers are positioned inland, outside the camera's field. Their projected shadows
enter from the inland foreground and travel diagonally toward the ocean and the birds.

Clickety's litter drift is screen-left. Sean occupies the central geographic zone beside a
protective rock. The flock occupies the seaward midground and screen-right.

FIRST FRAME / BLOCKI…
````

**Prompt gambar (character sheet)** · nano_banana_2
````text
Make a detailled character sheet of this crab keep the artstyle no text just the crab remove all the decorations on it's shell
````

**Prompt gambar (location)** · nano_banana_2
````text
generate this character sheet again but make the bottle cap shell a little worn out slightly damaged and aged remove the blue traces on it's body only keep the purple parts we don't see the interior of the shell the crab has fully made it it's home and it's containing it well
````

### FIX (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@production_pi/projects/fix · pembuat @production_pi (AI Generates We Direct from Seoul)
- Cerita: In a world folded from paper, real pushpin gives an anxious middle school vocalist the power to fix anything in place.
- Durasi film 6:53 · 767 generasi · 17609 kredit · 319 klip video · 447 gambar
- Model: Seedream 5.0 Pro 422, Seedance 2.5 291, Cinematic Video Editor 17, GPT Image 2.0 10, Nano Banana 2 8, Nano Banana Pro 6, Kling O3 Video (Frames) 5, Kling v3.0 5
- Kombinasi lampiran terbanyak: elements 35%, elements+still_ref 33%, still_ref 22%, start_frame+video_ref+video_edit 4%, elements+video_ref 3% · gambar referensi per klip (tengah) 2 · Elements per klip (rata-rata) 2.6
- Elements (94): `char_seoyun` (character, 96×), `char_all-friends` (character, 82×), `char_taeo_guitar` (character, 60×), `push_pin` (prop, 55×), `char_minji_bass` (character, 54×), `poster` (prop, 53×), `char_seoyun_bag` (character, 51×), `play` (environment, 42×), `char_dodam_drum` (character, 38×), `push_pin_box` (prop, 35×), `char_taeo` (character, 34×), `char_dodam` (character, 30×), `char_taeo_bag` (character, 26×), `loc_out` (environment, 25×)
- Folder: #1 축제준비분위기 (19), #1-2 밴드부실 (39), #2 복도 (3), #3 야외게시판 (19), #4 축제 준비 복도 (6), #5 야외게시판 (13), #6 축제야외부스 (4), #7 밴드부실 (14), #8 축재내부부스 (33), #9 무대세팅 (17), #10 리허설 (10), #11 공연 (51), #12 폭우 (102), #크레딧 (4), CHARACTER (99), LOCATION (93), PROP (52), Watermarks (4)
- Judul bagian yang berulang di prompt: `REFERENCES`, `FINAL LOCKS`, `CAMERA`
- Contoh edit gambar pendek: "우측에 FINAL VERSION UPDATE 태그를 톤에 맞춰서 붙여줘. 강조가 잘 되도록! 종이 테이프 재질이면 좋을듯." · "이미지 왼쪽 무대뒤쪽에 우산들고 있는 사람과 우산을 없애줘" · "핀의 위치 구름 한가운데로 바꿔줘" · "핀의 위치 구름 한가운데로 바꿔줘"

**Prompt video** · seedance_2_5 · 6 dtk · elements+multi_shot · Elements: loc_out_poster3, char_seoyun_bag
````text
@loc_out_poster3 @char_seoyun_bag

SEEDANCE — 6 SECONDS, 16:9, HANDMADE PAPER-CRAFT STOP-MOTION, 2 CUTS, SCHOOLYARD NOTICE BOARD

STYLE (LOCKED): handmade paper-craft stop-motion on a physical miniature set with real practical lights. Fibrous recycled paper and felt on every surface, torn and layered cut-paper construction, visible paper fiber and cut edges, matte with no gloss except the plastic pin heads. Miniature diorama scale, shallow depth of field, warm afternoon sunlight raking across the scene. Organic frame-to-frame jitter. NO 3D CG smoothness, no plastic sheen, no clay texture. Real-time throughout — no slow motion, no ramping.

REFERENCE LOCKS — 100% MATCH, NEVER REDESIGN
@char_seoyun_bag — black paper bob, thick angry paper brows, grey hooded jacket over white shirt with orange tie, navy pleated skirt, navy crossbody satchel worn over one shoulder, white sneakers. Expression baseline: irritated, brows down, mouth flat.
@loc_out_poster3 — the schoolyard notice board: cream layered-paper frame and legs, mint-green backing panel, the single "HONEY KILLER / THE LAST SHOW" poster held by four red push pins, paving stones with moss and grass, blurred school building behind. One red push pin is driven down through the flat paper footing of the board's right-hand leg into the ground, anchoring it.

CRITICAL — CHARACTER SCALE: standing at full height beside the board, @char_seoyun_bag's head reaches about THREE QUARTERS of the board's total height — the top of her paper bob just below the board's roofline. Keep this proportion; she never grows toward the board's height and never becomes a giant foreground figure.

CRITICAL — LAYOUT AND 180 RULE: on screen the BOARD occupies the LEFT side of frame and @char_seoyun_bag is on the RIGHT side of frame, facing LEFT toward the board. This left-right relationship holds in BOTH cuts and the camera never crosses that line. In Cut 2 her eyeline still runs off frame LEFT — never right, never at camera.

CRITICAL — HER MOVEMENT IS BACKWARD, NOT SIDEWAYS: when she rises she steps STRAIGHT BACK away from the board, retreating toward the camera along the same line she was working on. She does not walk sideways, does not slide to screen right, does not circle around the board. The board-left / character-right layout comes from the camera's framing, not from her moving across the ground.

CRITICAL — HAIR RULE (BOTH CUTS): the wind moves her hair as a whole shape — the black paper bob lifts, sways and streams BACKWARD and to one side, away from her face. NO strand ever crosses, covers, overlaps or falls across her face. Forehead, brows, eyes, nose, cheeks and mouth stay completely unobstructed at every frame. The bangs may lift at the hairline but never sweep sideways over the features.

--------------------------------------------------
CUT 1 — 0:00 to 0:04 — WIDE SHOT, WIDER THAN THE BOARD
Framing: pull back wider than @loc_out_poster3's own reference framing. The entire notice board — roof, frame, panel, both legs and footings — sits in the LEFT portion of frame with margin around it, and open paving fills the RIGHT portion, leaving room for her to end up there without leaving frame. Do not crop the boar…
````

**Prompt video** · seedance_2_5 · 12 dtk · elements+still_ref+multi_shot · Elements: char_all-friends · lampiran: image, image, image, image, image, image, image
````text
REFERENCES

<<<image_5>>> — Original character identities, costumes, stage design, school background, and rainy color palette.
<<<image_6>>> — Expanded venue layout, colorful umbrella audience facing the stage, school buildings, tents, disrupted chairs, performer positions, and two helpers sheltering amplifiers with BLACK umbrellas.
<<<image_2>>> — Exact vocalist face, black bob, grey hoodie, microphone design, and rain detail. For this sequence, the microphone is already removed from its stand and held in her RIGHT hand.
<<<image_1>>> — Exact curly-haired guitarist: face, braces, white shirt, orange tie, dark trousers, strapped yellow SIX-STRING electric guitar, and reference footwear. NO added vest.
<<<image_3>>> — Exact drummer: face, short hair, broad build, costume, TWO drumsticks, and complete drum kit.
<<<image_4>>> — Exact bassist: face, glasses, long black hair, costume, and flame-pattern FOUR-STRING bass.
@char_all-friends — Exact audience students’ faces, hairstyles, proportions, and clothing. Use these identities for the students beneath the colorful umbrellas.

Create EXACTLY FOUR SHOTS showing the ending of a heartfelt soft-rock performance in the rain.
16:9 handmade paper-puppet stop-motion.
Visible paper fibers, layered hair, folded clothing, and articulated hands.

Let the sung phrasing determine the timing.
Give the final sustained note and closing extreme wide shot room to breathe.
Natural-speed movement, with hard cuts between shots.


EXACT FINAL LYRIC

The vocalist sings exactly:

“끝까지 / 끝까지 / 진짜 끝까지~”

The slashes indicate short musical phrase breaks and are not spoken.
Sing the first “끝까지” gently but clearly.
Give the second “끝까지” more warmth and conviction.
Build into “진짜 끝까지~” and sustain the final “지” before a natural vocal release.

This is a melodic SOFT-ROCK ending.
Use expressive, phrase-matched mouth shapes.
Do not force rapid mouth movement during the sustained final vowel.
No shouting, extra lyrics, or spoken closing remarks.


MICROPHONE — ALREADY HANDHELD AND WIRED

From the first frame, the vocalist holds the microphone in her RIGHT hand.
The microphone is already detached from the stand.
Do not show another removal action.

The EMPTY microphone stand remains upright at CENTER stage.
Preserve its empty clip, pole, and circular base.
The vocalist stands slightly beside and in front of it.
She does not carry or drag the stand.

One black cable remains plugged into the REAR END of the microphone, opposite the mesh grille.

Preserve the continuous connection:
microphone → rear connector → hanging cable below her RIGHT hand → loose cable on the stage floor.

Her hand grips above the connector so the cable attachment remains exposed.
Keep the connector and hanging section readable in close shots.
Preserve the trailing cable in wider views.

The cable moves naturally with her hand and retains generous slack.
Never turn the microphone wireless.
No disappearing cable, detached connector, or cable attached only to the stand.

Her LEFT hand is free.
Her hands and shoes are unpinned.


ENVIRONMENT / PERFORMERS

<<<image_6>>> fixes the complete venue layout.
<<<image_5>>> preserves the original scene continuity.

From …
````

**Prompt video** · seedance_2_5 · 4 dtk · elements+still_ref · Elements: loc_play_play, char_taeo_guitar · lampiran: image
````text
@char_taeo_guitar @loc_play_play  <<<image_1>>>

SHOT 25 ONLY — 16:9 handmade paper-puppet stop-motion, bright neutral 3 PM daylight, stage lamps on. Visible fibres, layered cardstock, folded joints. Only the pushpins are photoreal. No dialogue, no subtitles, no BGM.

REFERENCES: @char_taeo_guitar controls the exact yellow sneakers, laces, white socks, dark trouser hems and paper construction. @loc_play_play controls the black felt stage deck, the amplifier and cables in the background.  is the exact photoreal red pushpin. <<<image_1>>> is the reference for the two shoes pinned through their white TOE CAPS into the deck — match that pin placement and scale.

FRAMING — EXTREME CLOSE-UP, TIGHTER THAN A NORMAL FOOT SHOT: 100mm equivalent, lens almost resting on the deck surface, pushed in very close. The frame contains ONLY the two sneakers, the white sock feet, the ankles and the very bottom of the dark trouser hems. Knees, torso, arms, guitar and face are ALL cropped out above the top of frame and never enter it. The two shoes fill a large part of the frame at clearly different depths: the FRONT sneaker is very large in the near foreground, its white toe cap and the red pin head reading in sharp macro detail, its nearest edge falling slightly soft; the BACK sneaker sits behind it, smaller but still substantial, sharp. Background: the black felt deck, a blurred amplifier and cable run, warm raking sunlight and cast shadows.
Camera locked off — no pan, no tilt, no zoom, no dolly, only a 2 cm handheld breathing drift.

WHITE SOCKS: under the sneakers his feet wear short WHITE PAPER SOCKS with a soft ribbed cuff at the ankle. When each foot leaves its shoe a white sock foot is revealed — never a bare foot, never visible toes, never skin.

THE ACTION, in order:
1) Already in motion on frame one: he is off balance, pitching forward. The trouser hems whip and the ankles strain as his weight pulls toward SCREEN-RIGHT, in the direction the feet already point. Both pinned sneakers stay stuck flat to the deck.
2) THE FRONT FOOT (near foreground): his weight carries him forward and the sock foot slides FORWARD AND OUT of the front sneaker — heel lifting first, the ankle rolling forward, the foot drawn out through the shoe's opening in a low natural arc. A slipping-out motion, not a yank: it does NOT snap straight up, does not fly, does not jerk vertically. The empty shoe stays behind, still pinned to the deck, its tongue tipping open and its laces slackening. THE FRONT PIN STAYS EMBEDDED in the deck through the toe cap — it never comes out. The empty shoe rocks once and settles.
3) THE BACK FOOT (behind): at least 8 frames later, the back sock foot slides out the same way — forward and low, heel first, drawn along by the falling body. But THIS shoe does NOT stay: as the foot leaves, the trailing weight tips the sneaker over and the pushpin is PULLED OUT OF THE DECK with it. The back sneaker tumbles away low and forward with the red pushpin STILL EMBEDDED in its white toe cap — pin and shoe travelling together as one object, laces flopping — out of frame toward screen-right. A tumble along the deck, not a high launch.
4) THE DRAG — BODY STAYS OUT OF FRAME:…
````

**Prompt gambar (character sheet)** · gpt_image_2
````text
Create a character model sheet for a Korean middle school girl, matching the exact art style of the attached reference image: quirky hand-drawn 2D animation concept art, rough delicate sketch linework with slightly imperfect wobbly contours, flat muted gouache colors, subtle paper grain texture, slightly oversized head with elongated stylized legs, off-white plain background.

CHARACTER: The tall girl from the left side of the reference. Messy black chin-length bob with wispy flyaway strands, thick angled eyebrows, large expressive eyes, pale skin with rosy blushed cheeks, very long thin legs.

OUTFIT — keep identical to the reference except for the noted changes: oversized muted blue-gray school blazer, cream dress shirt, dark charcoal pleated skirt, cream knee socks, cream and black slip-on shoes, dark backpack worn on one shoulder.
- The necktie must be SOLID ORANGE with no stripes and no pattern at all — a single flat orange color.
- REMOVE the embroidered badge from the blazer chest pocket. The pocket should be completely blank.

LAYOUT — one single sheet, arranged as follows:
- TOP ROW: three full-body turnaround views of the same character at identical height, evenly spaced, all standing in a neutral relaxed pose — front view, side profile view, and back view. Keep proportions, costume details, and hairstyle consistent across all three.
- BOTTOM ROW: four head-and-shoulders expression studies of the same character, evenly spaced in a horizontal line, each labeled beneath in small handwritten lettering — nervous (fidgeting, eyes darting sideways, tense small mouth), wary (narrowed suspicious eyes, chin tucked, guarded), worried (raised inner eyebrows, downturned mouth, anxious gaze), and neutral (blank calm expression, flat mouth, relaxed brows).

Do not include a chibi or miniature version of the character. Keep the composition clean and evenly balanced with generous white space. Aspect ratio 3:2, landscape orientation.
````

**Prompt gambar (location)** · gpt_image_2
````text
Create a character turnaround model sheet based on @keyboard, matching the exact art style of @keyboard: quirky hand-drawn 2D animation concept art, rough delicate sketch linework with slightly imperfect wobbly contours, flat muted colors with dry brush shading, subtle paper grain texture, slightly oversized head with very long elongated legs, off-white plain background.

CHARACTER: The tall gloomy girl from @keyboard. Keep her face, glasses, and overall proportions exactly as they appear in @keyboard — round wire-rimmed glasses, narrow half-lidded eyes with a cold sideways glare, thin angular eyebrows, a small flat unsmiling mouth, NO nose drawn at all with the nose area left completely blank, pale skin, sharp unapproachable standoffish impression.

CHANGES from @keyboard:
- Hair: long straight jet-black hair falling to her chest, blunt and heavy, center-parted with strands hanging over her face.
- Blazer: same oversized open blazer shape as @keyboard but in DARK GRAY, with the badge on the chest REMOVED — the chest area must be completely blank, no emblem, no logo.
- Necktie: SOLID ORANGE, no stripes and no pattern at all, a single flat orange color.
- Bottom: replace the trousers with a long DARK GRAY pleated skirt reaching down to mid-calf. Not trousers, not a short skirt.

KEEP from @keyboard: pale yellow knit vest over a white dress shirt, dark shoes, plain dark backpack.

LAYOUT — one single sheet: three full-body turnaround views of the same character at identical height, evenly spaced in a horizontal row, all standing in the same neutral relaxed pose — front view, side profile view, and back view. Keep proportions, hair length, costume details, and skirt length perfectly consistent across all three. The back view should show the long straight hair falling down her back.

Do not include a chibi or miniature version, and do not include expression studies. Keep the composition clean and evenly balanced with generous white space. Aspect ratio 3:2, landscape orientation.
````

### ROAR  (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@vermeer_ice_9000/projects/roar · pembuat @vermeer_ice_9000
- Cerita: A father-daughter duo in a wondrous dino park  - revealing how beautiful memories and moments of wonder can shape an entire life.
- Durasi film 3:15 · 651 generasi · 7010 kredit · 121 klip video · 530 gambar
- Model: Seedream 5.0 Pro 422, Seedance 2.0 111, Nano Banana Pro 38, Seedream 4.5 32, Wan 2.2 Image 10, Soul Cinematic 6, Higgsfield Soul V2 6, Seedream 5.0 Lite 6
- Kombinasi lampiran terbanyak: elements+still_ref 58%, still_ref 31%, start_frame 3%, elements+video_ref 2%, elements+still_ref+video_ref 2% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 1.6
- Elements (3): `char_dad` (character, 402×), `daughter` (character, 320×), `charactersizeref` (character, 150×)
- Folder: Bones scene (25), final images (3), Videos (3), Bronco etetés (23), Final images (3), Videos (2), Closing scene (20), Flying dinos (9), Locker scene (14), Mező (0), Refernce materials (6), Scene - Flying (0), Scene 1 - Bus (22), Drafts (17), Images (2), Scene 2 - Busstop (14), Scene 2 - Frontgate (0), Scene x - Underwater (73), Splashart / Posters (5), Trailer (2), Walking montage (31), Draft Images (0), Draft videos (4), Final Images (8)
- Judul bagian yang berulang di prompt: `MOTION RULES`

**Prompt video** · seedance_2_0 · 6 dtk · elements+still_ref+multi_shot · Elements: char_dad · lampiran: image
````text
THE STAFF DOOR — 2-SHOT SEQUENCE (6 seconds)

(assets: @char_dad = character sheet — STRICT identity, adult man, 
short stubby cartoon fingers, no added detail. The attached dusk 
park gate image is the visual REFERENCE for the location, wall, 
camera angle, style, palette and late-sunset light — NOT a start 
frame)

hand-painted watercolor animation — transparent washes, granulating 
pigment, loose searching pencil lines, white paper as light, dense 
halftone dots in the deepening shadows; deep rose and amber sky, 
cooled violet-teal concrete; colored shadows only, never grey, 
never black.

FACE CANON — CRITICAL: @char_dad keeps the eyes from his sheet in 
every frame — two tiny dark DOT eyes under the huge bushy brows, no 
whites, no iris, no highlights, never enlarged; expression comes 
from BROWS, MOUTH and BODY only.

MOTION RULES:
— NORMAL natural speed, NO slow motion
— gentle watercolor boil in the washes; the halftone dots stay 
STATIC
— STATIC CAMERA in both shots: no pans, no zooms, no shake
— hard cut between the shots, no dissolve
— NOT 3D, NOT CGI, NOT smooth digital animation

──────────────────────────────

[SHOT 1 — HE CROSSES TO THE DOOR, 0.0-3.5s]
The wide dusk view of the closed park entrance as in the reference, 
camera static. The forecourt is empty, the turnstiles dark, the 
kiosk shuttered.

@char_dad walks across the frame from the centre toward the RIGHT, 
seen from behind at a three-quarter angle — short heavy rolling 
steps, shoulders dropped, his round mass leaning slightly forward 
with tiredness; he passes the main entrance without even turning 
his head toward it and keeps going, heading for the plain STAFF 
DOOR set into the wall at the right, half in shadow under its small 
warm lamp.

As he walks his hand goes to his hip and unclips the KEYRING — the 
keys swinging and catching the last light, turning over in his 
stubby fingers as he picks one out without looking.

He reaches the door, stops, and settles his weight; his shoulders 
rise and fall with one long breath.

[SHOT 2 — CLOSE ON THE DOOR, 3.5-6.0s]
HARD CUT to close: the plain grey staff door filling most of the 
frame, its small sign plate at eye height reading "STAFF ONLY" in 
simple dark capitals — the only legible text; the warm lamp glowing 
just above it, the dusk sky deep behind; @char_dad's shoulder and 
the back of his head dark in the near foreground, his hand entering 
frame with the key.

He puts the key in the lock, turns it with a small twist of his 
wrist, and pushes the handle down; the door swings inward with a 
soft complaint and a thin line of cool interior light widens across 
his hand and sleeve. He pockets the keys with one practised motion.

He steps through — his dark shape crossing the threshold and moving 
out of frame into the interior. The door swings slowly back behind 
him and settles, not quite latching, the "STAFF ONLY" plate holding 
in the lamplight.

Hold on the closed door for a beat.

──────────────────────────────

EVERYTHING ELSE ALIVE: the last band of light at the horizon 
narrowing and cooling; the lamp's warm glow steady; dust drifting …
````

**Prompt video** · seedance_2_0 · 4 dtk · elements+still_ref · Elements: char_dad, daughter, charactersizeref · lampiran: image
````text
THE PARK GATE — SHE DRAGS HIM IN (single shot, 4 seconds)

(assets: @char_dad, @daughter = character sheets — STRICT identity, 
both clearly adults, short stubby cartoon fingers on him; 
@charactersizeref = height relationship — @daughter is a FULL HEAD 
TALLER than @char_dad. The attached image is a visual REFERENCE 
ONLY for the location, camera angle, style, palette and bright 
backlit morning light — NOT a start frame)

hand-painted watercolor animation — transparent washes, granulating 
pigment, loose searching pencil lines, white paper as light, quiet 
halftone dot texture in the shadows; pale washed cream sky, 
near-white sunlit concrete, warm timber, deep chestnut-teal 
entrance void; colored shadows only, never grey, never black; 
bright hazy backlit morning, high-key and airy.

FACE CANON — CRITICAL: both keep the eyes from their sheets in 
every frame — two small dark DOT eyes each, no whites, no iris, no 
highlights, never enlarged; expression comes from BROWS, MOUTH and 
BODY only.

MOTION RULES:
— NORMAL natural speed, NO slow motion
— gentle watercolor boil in the washes; the halftone dots stay 
STATIC
— STATIC CAMERA: no pans, no zooms, no shake — they move through 
and out of frame themselves
— one continuous shot, no cuts
— NOT 3D, NOT CGI, NOT smooth digital animation

═══ WHAT HAPPENS — ONE SIMPLE ACTION ═══

@daughter comes RUNNING IN FROM THE LEFT EDGE of the frame, leaning 
hard forward, her arm stretched back behind her — PULLING 
@char_dad after her by the hand; he is hauled into frame a beat 
later, tugged off balance, his round mass rocking, short legs 
breaking into a fast rolling shuffle to keep up, his free hand up 
in a small "steady, steady" flick, huge brows lifted in comic 
protest, the crooked smile already there.

They cross the forecourt without stopping — she glances back at him 
once over her shoulder, grinning, her hair-cloud swinging and 
settling a beat late, her overshirt billowing; he shakes his head 
once as he goes, the keyring bouncing at his hip.

She hauls him straight in UNDER THE CANOPY and into the dark 
entrance: the canopy's shadow sweeps across them, their bright 
rim-lit edges cool and vanish, and their forms sink into the black 
void — she swallowed first, then him — and they are gone.

The empty sunlit forecourt holds for a beat: the canopy, the 
lettering, the shuttered kiosk, the black rectangle of the 
entrance, nothing moving.

═══ EVERYTHING ELSE ALIVE ═══
their long shadows sweep across the pale concrete as they cross; 
the foliage blobs in the planters stir once as they pass; dust 
drifts in the bright air; the dark glazing holds a faint shifting 
sky reflection; the pale washes shimmer with the watercolor boil; 
the entrance void stays absolutely black and still

═══ AVOID ═══
no stopping, no pausing, no pointing at the sign — one continuous 
run-through; no camera movement; no slow motion; no other people; 
no visible dinosaurs; no readable text except "ROAR DINO PARK"; no 
logos; no realistic or long fingers on him; no enlarged eyes; no 
@char_dad taller than @daughter; no 3D render, no CGI, no digital 
painti…
````

**Prompt video** · seedance_2_0 · 13 dtk · still_ref+multi_shot · lampiran: image, image, image, image
````text
THE FINAL SCENE — THE SIGN AND THE MOP (3-shot sequence)

(assets: @char_dad = character sheet — STRICT identity, adult man, 
short stubby cartoon fingers, no added detail; @daughter = 
character sheet, for her portrait on the sign only. The two 
attached images are visual REFERENCES ONLY for the hall, the 
skeleton, the spotlight, the cart, the sign, the style, palette and 
light — NOT start frames)

hand-painted watercolor animation — transparent washes, granulating 
pigment, loose searching pencil lines, white paper as light, dense 
halftone dot texture in the deep shadows; warm cream spotlight, 
pale ochre bone, deep chestnut-teal darkness; colored shadows only, 
never grey, never black.

FACE CANON — CRITICAL: @char_dad keeps the eyes from his sheet in 
every frame — two tiny dark DOT eyes under the huge bushy brows, no 
whites, no iris, no pupil detail, no highlights, never enlarged; 
all expression comes from his BROWS, his MOUTH and his BODY. Same 
for @daughter's face in the portrait on the sign.

MOTION RULES:
— everything at NORMAL natural speed, NO slow motion
— gentle watercolor boil in the washes; the halftone dots stay 
STATIC while the paint lives around them
— STATIC CAMERA in EVERY shot: absolutely no pans, no zooms, no 
tilts, no shake — the cuts do all the moving; he enters and leaves 
frame himself
— hard cuts only, no dissolves, no morphing
— the skeleton NEVER moves
— NOT 3D, NOT CGI, NOT smooth digital animation

PERFORMANCE RULE — CRITICAL: he must ACT, not stand about. Every 
beat carries a full-body movement AND a small postural detail 
underneath it — a breath, a shift of weight, a brow, a hand finding 
something to do. He is alone; his body does all the talking. He is 
tired, unhurried, and entirely at home here.

──────────────────────────────

[SHOT 1 — HE COMES IN AND CROSSES TO THE SIGN, 0.0-7.0s]
AS THE FIRST ATTACHED IMAGE — the wide dark hall, the lit 
triceratops skeleton, the spotlight pool on the floor, the 
information sign standing to the right. Camera static.

The hall is empty. @char_dad pushes his cleaning cart IN FROM THE 
LEFT EDGE of the frame — short heavy rolling steps, the wheels 
squeaking and wobbling, the mop handle swaying in its bucket; he 
crosses the dark floor into the spotlight pool and stops near the 
plinth.

He parks the cart with a small shove, straightens, takes one long 
breath — shoulders rising and falling. He pulls a rust-coloured 
cloth from the cart, gives it one shake, and sets off again — 
walking unhurriedly across the lit floor toward the information 
sign on the right, the keyring swinging at his hip.

He reaches the sign and stops in front of it, settling his weight, 
and raises the cloth.

[SHOT 2 — CLOSE ON THE SIGN, 7.0-13.0s]
HARD CUT to close — AS THE SECOND ATTACHED IMAGE: the information 
panel seen from above and slightly to the side, the triceratops 
diagram on the left, the row of small portraits on the right, 
@char_dad's forearm and hand entering from the lower left with the 
cloth. Camera static.

He wipes the panel with slow, unhurried, circular strokes — first 
the dusty corner, then th…
````

**Prompt gambar (character sheet)** · seedream_v4_5
````text
CHARACTER SHEET — "THE GIRL" (adult woman, dino enthusiast — 
self-contained, deliberately imperfect hand-made version)

rough hand-painted gouache illustration, loose sketchbook energy, 
artist's working character sheet — NOT a polished final render; the 
charm comes from the imperfections

═══ IMPERFECTION — CRITICAL, THIS DEFINES THE STYLE ═══

deliberately imperfect hand-made drawing: slightly ASYMMETRICAL face — 
one eye a touch larger or higher than the other, smile pulling more to 
one side, hair clip sitting crooked; wobbly confident linework that 
misses and overshoots; anatomy loosely drawn, not corrected — one 
shoulder higher, sleeves uneven in length, proportions eyeballed not 
measured; paint applied quickly with visible decisions left in — 
color bleeding slightly over an edge, a stroke of the wrong tone left 
uncorrected, patchy uneven coverage; the different views on the sheet 
are allowed to vary slightly, like an artist drawing the same 
character on a good day; everything feels drawn by a human hand in 
one sitting, warm and alive, not cleaned up

═══ SHEET LAYOUT ═══

character sheet on warm cream paper washed with sunlight, paper grain 
everywhere, a few stray pencil smudges and paint spots on the sheet 
itself:
- full body front, three-quarter, side and back views
- 3 head sketches: wide-eyed open-mouth dino wonder / big laughing 
  grin / soft shy sideways glance
same character and outfit throughout, hand-drawn consistency (close 
but not mechanical)

═══ BRUSHWORK ═══

fast confident gouache strokes, scaled per surface: hair in rough 
strand-group strokes with flyaway hairs scratched in thinly on top; 
skin in short warm patchy dabs, never blended; clothes in broad 
dry-brush swipes with ragged skipping edges; underlayer colors 
peeking through stroke gaps; underpainted areas where the paper 
breathes; matte, chalky, opaque

═══ EDGES & LINES ═══

soft painted edges; lost edges where sunlight eats her shoulder and 
hair-top; sparse rust-brown line accents that wobble, overshoot 
corners and stop short — sneaker soles, bag strap, a few folds; never 
a clean full outline

═══ LIGHT ═══

warm sunlight from upper right, background glowing to…
````

**Prompt gambar (location)** · seedream_v4_5
````text
CHARACTER SHEET — "THE GIRL" v2 (adult woman, dino enthusiast — 
expressive watercolor with masking, salt and ink-drop techniques, 
no outlines, self-contained)

traditional watercolor painting on cold-press paper, loose, wet and 
alive — an artist's expressive character study using the full 
watercolor toolkit; NOT a polished render, NOT digital; forms built 
from color, tone and the white of the paper, no line work

═══ FACE — CRITICAL, SPECIFIC FEATURES, NOT GENERIC-CUTE ═══

her face is INDIVIDUAL and instantly recognizable: LONG OVAL face 
with a high forehead and a narrow chin — NOT a round cute face; 
THICK strong natural eyebrows, slightly uneven, one higher; a 
LONGER narrow nose with a slight upturned break at the tip, stated 
by one warm shadow-shape, not a dot; MEDIUM-sized 
human-proportioned eyes, warm hazel washes with one spot of 
untouched white paper as highlight, upper lids as a darker value; 
a WIDE mouth almost too big for her face — and when she grins, a 
visible small GAP between her front teeth; the grin pulls to one 
side; freckles as tiny pigment specks dropped into damp skin wash; 
she is striking and charming because her face is SPECIFIC — a real 
person you'd recognize across a street, not a pretty template

═══ TECHNIQUE A — MASKING, SALT, GRANULATION (structure & light) ═══

sharp white NEGATIVE shapes preserved with masking fluid and left 
as pure untouched paper: individual flyaway hair strands crossing 
the darker hair mass, a crisp light-edge along her sunlit cheek and 
shoulder, the dino print on her shirt partially reserved in white; 
granulating pigments settling into the paper valleys in the shadow 
washes; SALT texture blooms scattered in the larger washes — 
star-like organic crystal patterns in the background field and on 
the overshirt; hard edges only where dry paper met brush, soft lost 
edges everywhere else; highlights are always UNPAINTED paper, never 
white paint

═══ TECHNIQUE B — INK DROPS & DIRECTED BLEEDS (life & energy) ═══

wet-in-wet ink and pigment drops exploding softly where energy 
lives: the TIPS of her hair dissolve into loose chestnut-and-rust 
bleeds running slightly downward; her cheek blush is a d…
````

### Soulless  (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@yoav_yariv/projects/soulless · pembuat @yoav_yariv
- Cerita: A driverless car wrecks a jazz pianist's hands. A robo dog named Maxwell gets him playing again. Growing fear of AI turns their bond deadly.
- Durasi film 18:39 · 1908 generasi · 25599 kredit · 551 klip video · 1326 gambar
- Model: Seedream 5.0 Pro 974, Seedance 2.5 466, GPT Image 2.0 230, Topaz Video 105, Nano Banana Pro 48, Nano Banana 2 44, Recraft V4.1 16, Seedance 2.0 8
- Kombinasi lampiran terbanyak: elements 87%, elements+still_ref 6%, still_ref 5%, text_only 1%, tanpa lampiran 1% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 2.5
- Elements (86): `char_maxwell-healthy` (character, 255×), `char_hero-in-hospital` (character, 194×), `char_hero-casual-clothes` (character, 185×), `char_maxwell-robot` (character, 86×), `loc_hospital-bench-wide` (environment, 68×), `loc_hospital-bench-closeup` (environment, 68×), `loc_hospital-room` (environment, 66×), `loc_house-inside-organized` (environment, 65×), `loc_house-attic` (environment, 58×), `char_gf-work-final` (character, 56×), `loc_hospital-hallway-piano` (environment, 53×), `char_gf-casual` (character, 53×), `loc_house-attic-door-entrance` (environment, 50×), `loc_house-outside-look` (environment, 46×)
- Folder: Charcter sheets (10), Hospital design (64), Last scene - Maxwell melting (278), Last scene - Maxwell melting - Video assets (30), NEW phsithoeray and ignoring maxwell (23), NEW physiotherapy (10), Physiotherapy With Maxwell (33), Physiotherapy with MAxwell - Video assets (14), Scene 1 - Factory (54), Scene 1 - Factory - Video assets (7), Scene 2 - Bar (50), Scene 4 - News room (26), Scene 7 - Accident (60), Scene 7 - Accident video assests (8), Scene 10 - Piano (15), Scene 10 - Piano - Video assests (7), Scene 11 - Montaeg pre maxwell (61), Scene 11 - Montage pre Maxwell - Video assests (13), Scene 12 - Maxwell unboxing (75), Scene 12 - Maxwell unboxing - Video assets (13), Scene 14 - GF garden (44), Scene 14 - GF garden - Video Assests (7), Scene 14 & 15 fixes (22), Scene 15 - GF Video assests (17)
- Judul bagian yang berulang di prompt: `AUDIO`, `SCENE CONTEXT`, `FORMAT MODE`, `LIGHTING`, `POSITIVE CONSTRAINTS`, `ACTIVE REFERENCES`, `PHYSICS`, `LOCATION MAP`, `ACTION TIMING`, `FIRST FRAME AND SPATIAL BLOCKING`
- Contoh edit gambar pendek: "I want to get a the reverse over the shoulder shot" · "make steam come out from the dog" · "make steam come out from the dog" · "make steam come out from the dog"

**Prompt video** · seedance_2_5 · 4 dtk · elements · Elements: char_hero-casual-clothes, prop_garden-sunflower, loc_house-garden
````text
SCENE CONTEXT
A young man crouches in a garden and looks upward at a grey sky. A sunflower is planted in the dirt next to him.
ACTIVE REFERENCES
@char_hero-casual-clothes for character reference — young adult lean male, casual clothes, bandaged hands, blonde hair, crouching. Silent. 100% matches the reference.
@loc_house-garden for location reference — take only the geography and the materials. Do not use as a starting frame, do not inherit the composition, the angle or the grade. Ignore the flat even lighting in the reference; it is a neutral base plate for geography and materials only. Do not inherit the powder-blue sky.
@prop_garden-sunflower for prop reference — young sunflower, planted in the dirt. 100% matches the reference.
LOCATION MAP
Garden at the yellow wall. Grey overcast sky, clouds readable, not a blank field, not a studio void. He crouches on the ground. The sunflower is next to him, stem in the dirt.
FIRST FRAME AND SPATIAL BLOCKING
Medium, camera fixed. He is already crouching. The sunflower is already planted in the dirt next to him, stem in the ground. He looks upward. Exactly one instance of him exists in this frame. Exactly one sunflower exists in this frame.
FORMAT MODE
Single continuous take. Real-time. No subtitles. No music. No cuts.
OPTICS
Medium. Camera fixed.
CAMERA
Dirty foreground: none. Camera static. No one looks into the camera.
ACTION TIMING
SHOT 1 — 0:00 to 0:04
Medium, camera fixed. Dirty foreground: none. He is crouching. The sunflower is planted in the dirt next to him. Exactly one instance of him exists in this frame. Exactly one sunflower exists in this frame.
First action: he looks upward at the grey sky.
Camera static.
PHYSICS
He crouches on the ground. Gravity. Ground pressure. His head tilts up. The sunflower has weight. Stem in the dirt. Dirt around the stem. Contact with the soil. The plant is not in the air.
LIGHTING
Ignore the flat even lighting in the reference; it is a neutral base plate for geography and materials only. Grey overcast daylight. Grey sky, clouds readable, not a blank field, not a studio void. Fast falloff. No flat front light, no beauty fill, no studio light. Wet catch-lights.
AUDIO
Environmental SFX. Open garden air, light wind. No dialogue. No offscreen voices. No music. No subtitles.
CHARACTER ACTING
@char_hero-casual-clothes crouches and looks up at the sky. Eyes up, not into the lens.
STYLE
1990s Japanese theatrical anime, OVA cel animation, bold ink linework, hand-painted cel shading. Natural living flesh skin. Wet catch-lights.
POSITIVE CONSTRAINTS
Exactly one instance of him exists in every frame. He is crouching. Exactly one sunflower exists in every frame. The sunflower is planted in the dirt next to him, stem in the ground. Grey sky. No labels, no logos, no brand markings, no posters, no photographs, no readable text anywhere in the frame.
````

**Prompt video** · seedance_2_5 · 6 dtk · elements · Elements: char_hero-casual-clothes, loc_house-garden
````text
SCENE CONTEXT
A young man in a garden looks up at a grey sky. He holds still. Then he laughs.
ACTIVE REFERENCES
@char_hero-casual-clothes for character reference — young adult lean male, casual clothes, bandaged hands, blonde hair. Silent. 100% matches the reference.
@loc_house-garden for location reference — take only the geography and the materials. Do not use as a starting frame, do not inherit the composition, the angle or the grade. Ignore the flat even lighting in the reference; it is a neutral base plate for geography and materials only. Do not inherit the powder-blue sky.
LOCATION MAP
Garden at the yellow wall. Grey overcast sky, clouds readable, not a blank field, not a studio void. Close on his face.
FIRST FRAME AND SPATIAL BLOCKING
Close on his face, camera fixed. He is already in frame. He looks up. Exactly one instance of him exists in this frame.
FORMAT MODE
Single continuous take. Real-time. No subtitles. No music. No cuts. One camera. One shot from 0:00 to 0:06.
OPTICS
Close on his face. Camera fixed.
CAMERA
Dirty foreground: yellow wall, out of focus, left. Camera static. Wet catch-lights in the eyes. No one looks into the camera.
ACTION TIMING
SHOT 1 — 0:00 to 0:06
Close on his face, camera fixed. Dirty foreground: yellow wall, out of focus, left. Exactly one instance of him exists in this frame. Same camera the whole clip. No cut.
First action: 0:00 to 0:03 he holds still, eyes up at the grey sky.
Hold.
Second action: 0:03 to 0:06 he laughs.
Camera static.
PHYSICS
Small motion on a close-up. The still holds, then the laugh starts in the eyes and the breath, not a big head toss.
LIGHTING
Ignore the flat even lighting in the reference; it is a neutral base plate for geography and materials only. Grey overcast daylight. Grey sky, clouds readable, not a blank field, not a studio void. Fast falloff. No flat front light, no beauty fill, no studio light. Wet catch-lights.
AUDIO
Environmental SFX. Open garden air, light wind. One quiet laugh. No dialogue. No offscreen voices. No music. No subtitles.
CHARACTER ACTING
@char_hero-casual-clothes looks up and holds, then laughs. Eyes up, not into the lens. On the close-up, only the eyes and the breath move until the laugh.
STYLE
1990s Japanese theatrical anime, OVA cel animation, bold ink linework, hand-painted cel shading. Natural living flesh skin. Wet catch-lights.
POSITIVE CONSTRAINTS
Exactly one instance of him exists in every frame. Same camera from 0:00 to 0:06. No cut. Grey sky. No labels, no logos, no brand markings, no posters, no photographs, no readable text anywhere in the frame.
````

**Prompt video** · seedance_2_5 · 14 dtk · elements+still_ref+multi_shot · Elements: char_hero-in-hospital, loc_hospital-hallway-piano · lampiran: image
````text
SCENE CONTEXT
A young hospital patient stands at an upright piano in an empty corridor and tries to press a key with one bandaged hand. The hand comes off the keyboard every time. Some attempts are day. Some attempts are night. The pain arrives from the hand. The face receives it. Nobody speaks. Nobody else is there.

ACTIVE REFERENCES
@char_hero-in-hospital: young adult lean male patient standing at a piano, hospital gown, both hands thickly bandaged, healing marks on his face, blond hair in a low ponytail, right hand raised over the keys and already shaking, left hand down at his side. Silent in this clip, he does not speak. 100% matches the reference.
@loc_hospital-hallway-piano for location reference — take only the space, the geography and the materials: the corridor, the upright piano with the keys open, the sheet of paper and the vase on the lid. Do not use as a starting frame, do not inherit the composition, the angle, the grade, or the lighting.

LOCATION MAP
A grey brutalist hospital corridor. The upright piano stands against the far wall, fallboard open, keys exposed. The corridor runs screen-left to screen-right behind him. He is the only person in the corridor. He stands at the keyboard in every shot where his body is visible. The piano bench is pushed in and empty. Only his right hand is ever over the keys. Any grey field in the location reference beyond the windows is studio set dressing and is not the world. There is no grey backdrop, grey field, grey void or blank surround anywhere in this clip. Day shots: windows show real daylight sky, colours fully saturated, shapes still recognisable, never white, never grey, never blank. Night shots: windows show black night sky and one distant amber light thrown far out of focus, still readable as night — not grey, not fog, not daytime.

FIRST FRAME AND SPATIAL BLOCKING
The first visible frame already contains him standing at the piano in daylight, torso three-quarter to camera, face readable, the bandaged right hand hovering above the keys and already shaking. No empty establishing frame. He stays on his feet. The left hand stays at his side.

FORMAT MODE
Controlled multi-shot sequence. Two 3-second shots, then four 2-second shots. HARD CUT at 0:03, 0:06, 0:08, 0:10 and 0:12. Real-time motion. No fade, no crossfade, no dissolve. No subtitles, no captions, no music, no dialogue.

OPTICS
Shot 1: 47° diagonal field of view, standard normal character, camera 3 metres from him, three-quarter from his right, natural human-eye perspective, zero distortion.
Shot 2: 29° diagonal field of view, short telephoto detail character, camera 4 metres from the hand, close framing achieved through lens reach.
Shot 3: 29° diagonal field of view, short telephoto detail character, camera 4 metres above the keyboard.
Shot 4: 29° diagonal field of view, short telephoto detail character, lens at keyboard level.
Shot 5: 18° diagonal field of view, classic telephoto character, camera 8 metres down the corridor, strong background compression, only the subject sharp.
Shot 6: 29° diagonal field of view, short telephoto detail character, camera 4 metres from the hand in profile.

CAMERA
All shots locked off. No hand…
````

**Prompt gambar (character sheet)** · gpt_image_2
````text
A character reference sheet of one young man, three panels in a row on a plain flat grey background, even spacing, same character in all three panels.

Left panel: large three-quarter close-up of his face, head turned slightly off camera, not straight-on. Center panel: full body from the back, head to shoes, standing straight, arms at his sides. Right panel: full body from the front, head to shoes, standing straight, arms at his sides, cropped above the neck so no face is shown.

Face: take the face from the first reference image, the second face in the top row. Keep that face exactly — same bone structure, same eyes, same nose, same mouth. His hair is blonde and pulled back, a few loose strands at the temples.

Outfit: take the outfit from the second reference image, the second figure from the left. Warm golden-yellow long-sleeve dress shirt, collar buttoned, tucked in. High-waist black trousers with a clean break. Black leather shoes. No tie, open collar. Red Y-back suspenders — two straps over the front, joining into a single Y between the shoulder blades, clearly visible in the back panel.

Slim build. Slightly long slim fingers. No jewelry. Natural living flesh skin. Wet catch-lights in the eyes.

1990s Japanese theatrical anime, OVA cel animation, bold ink linework, hand-painted cel shading.

Plain even studio light on the face and the background, flat and neutral, no scene lighting, no colored rim light, no cast shadows on the backdrop. Palette 60% soft powder blue, 30% warm golden yellow, 10% red. No captions, no numbers, no text.
````

**Prompt gambar (location)** · cinematic_studio_image
````text
Style:
Photoreal cinematic live-action, contemporary drama film still, natural skin detail, shallow depth of field, subtle film grain, not illustration, not anime, not CGI cartoon

Shot:
Medium wide, eye-level, 35mm, young man and dog fully in frame, soft outdoor depth behind them

Character:
20-year-old young man, casual everyday clothes, warm quiet smile, standing outdoors beside a cute fluffy golden retriever, dog looking up at him affectionately, relaxed natural body language

Lighting:
Soft late-afternoon key light from camera-left, gentle fill, natural rim from sky, soft feathered shadows, no harsh bloom

Location:
Quiet city park path, trees and open sky, soft bokeh background

Palette:
Dominant soft yellow and soft blue complementary grade, white glow for tonal separation, soft blue shadows, yellow warm accents, punchy but natural colors, not black-and-white, not muted

Aspect:
16:9
````

### THE COAT (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@davidacfilm/projects/the-coat · pembuat @davidacfilm (Writer-Director)
- Cerita: A coat knitted by a mother is the strongest thing there is, so strong that sometimes it can be... hard to let go.
- Durasi film 9:21 · 1578 generasi · 5580 kredit · 487 klip video · 1091 gambar
- Model: Seedream 5.0 Pro 566, Seedance 2.5 486, Nano Banana Pro 465, Nano Banana 2 38, Seedream 4.5 13, GPT Image 2.0 9, Cinematic Video Editor 1
- Kombinasi lampiran terbanyak: elements+still_ref 55%, elements 21%, still_ref 15%, elements+still_ref+video_ref 8%, elements+video_ref 1% · gambar referensi per klip (tengah) 2 · Elements per klip (rata-rata) 4.4
- Elements (63): `prop_dinosaur_toy` (prop, 274×), `char_teo_adult` (character, 138×), `char_teo_kid_v2` (character, 129×), `char_mila` (character, 113×), `prop_sweater` (prop, 111×), `char_mom_elder` (character, 111×), `prop_bike_teo` (prop, 85×), `char_coco` (character, 82×), `char_mom_young` (character, 81×), `char_hana` (character, 79×), `char_beto_v2` (character, 75×), `char_simon` (character, 72×), `char_teo` (character, 70×), `loc_office` (environment, 69×)
- Folder: Characters (21), Locations (38), One-Sheet (19), Props (31), SCENE 1 (85), SCENE 2 (30), SCENE 3 (49), SCENE 4 (13), SCENE 5 (35), SCENE 6 (19), Watermarks (4)
- Contoh edit gambar pendek: "quita a los personajes de la mujer y del hombre de la escena" · "quita a los personajes de la mujer y del hombre de la escena" · "<<<be7f1511-7469-42ac-9106-295b2132e1fb>>>  make this scene night" · "change the kid for the man <<<image_1>>>"

**Prompt video** · seedance_2_5 · 9 dtk · elements+still_ref · Elements: char_teo · lampiran: image
````text
【风格总纲·油画笔触V3·真实与笔触的混合】电影级真实的三维体积、真实的光影物理与景深——所有表面的质感由可见的手绘油画笔触构成：墙面、木地板、布料、纸张、金属、皮肤、头发上都有方向性的厚涂笔触brushstrokes、颜料肌理与画布纹理，笔触顺着形体结构走向；光影过渡处笔触明显如厚涂油画impasto；边缘保持绘画性的柔和笔触收边，一切物体的边缘由笔触与笔触的相接自然形成。整体如一幅会动的写实油画：真实的空间、真实的光、绘画的皮肤，全部表面为哑光的颜料质感，亮部为厚涂上去的亮色笔触。本风格是画面的最高法则：参考图只提供身份信息（面部特征、身材比例、发型剪影与服装样式）与场景布局信息，其材质、光泽与渲染方式由本风格取代——角色与场景以油画笔触语言绘制呈现，角色适应风格。

【动画技法·顿挫感·喜剧节奏】混合帧率：3D角色为基底，2D效果ON TWOS（12fps）顿挫感；逐姿势keyframe、STEPPED顿挫，能看清每个姿势；SNAPPY节奏（慢预备→快速snap→settle）；关键姿势HOLD定格带细微moving-hold微动。本片段是经典的肢体喜剧节奏：动作干脆利落、一气呵成——喜剧感来自干脆的物理与短促的停顿，动作本身克制而真实。表情与动作变化时，表面的笔触随形体流动变形、始终顺着结构走向。摄影机稳定流畅，与顿挫的角色形成对比。

【动画原则·十二法则】本片段的表演遵循经典手工动画的十二原则：一、挤压与拉伸——身体与织物在受力时压缩、在腾起时舒展，但体积守恒：纵向拉长时横向变窄、压扁时变宽，绝不变成橡皮；二、预备动作——每个大动作之前都有一个小而清晰的反向蓄力姿势；三、舞台呈现——每个瞬间只有一个表演焦点，构图为它服务；四、逐姿势——关键姿势清晰可读，每个姿势都能定格成一幅完整的画；五、跟随与重叠——头发、衣摆、四肢末端在主体停止后仍以惯性延续片刻、再回落；六、缓入缓出——一切运动从慢加速、到慢减速；七、弧线——一切运动轨迹皆为自然的弧线；八、次要动作——主动作之外始终有细小的伴随表演；九、节奏——重物慢、轻物快，停顿短促而精准；十、夸张——比真实更鲜明一点，但始终以真实物理为根；十一、扎实的形体——身体始终有重量、有体积、有重心；十二、魅力——每个姿势都富有性格的可爱感。

【色彩法则·固有色与中性白光·白平衡】画面的白平衡为严格中性：白色就是白色，没有黄色、琥珀色或绿色的色罩。画面曝光正常：亮部不过曝、暗部有真实的分量、画面不发白、无灰雾。两层色彩：第一层固有色——场景中每件物体的固有色与<<<image_1>>>完全一致，保有自己真实的颜色，色相对比真实丰富；第二层光——白日窗光洒在这些固有色上、使其清晰饱满、不改变本色、不染金黄。阴影为中性暖灰、以厚涂色层分层、层次丰富、影中固有色可辨。

【技术规格】横画幅16:9，10秒，4个镜头，全片只使用两个真实机位：机位A（全景）与机位B（楼梯脚下的仰拍机位），镜头1与镜头4使用同一个机位A、同一个取景框；镜头3为主观想象段落、沿用机位B的观看角度。

【场景】<<<image_1>>>是本片唯一的真实场景：温馨朴素的家宅客厅，白日，窗光柔和，场景的布局、家具与光向与<<<image_1>>>完全一致——楼梯由画面深处的二楼向下延伸到客厅一角，扶手木轨顺楼梯而下、最下端立着木质圆球柱头，楼梯脚下是客厅敞开的木地板空间，画面深处是通往里屋的门。镜头3的想象空间不是真实场景：那是他脑海里的画面——同一条扶手木轨笔直地向上无限延伸，栏杆的立柱一根接一根以完全相同的形状不断重复，一直伸向画面深处永远到不了的消失点。

【机位A·全景定义】机位A就是<<<image_1>>>的取景：与<<<image_1>>>完全相同的机位、相同的视角、相同的取景框，固定不动。机位A在镜头1与镜头4中完全相同，一毫不动。

【机位B·楼梯脚下的仰拍定义】机位B位于楼梯的最下端、紧靠着扶手最下端的木质圆球柱头旁边，略低于扶手的高度，镜头沿着木轨的坡度朝斜上方仰望整条扶手与楼梯。从这个位置看过去：@char_teo是反坐在木轨上、屁股朝着镜头的方向、正朝着镜头一路滑下来的——镜头看到的是他的后背与后脑；他的脸抬起来朝着相反的方向、也就是画面深处的二楼方向，因此他的面部完全背对镜头、一帧也不出现在画面里。他越滑越近、在画面中越来越大，他身后（也就是画面前景处）就是那颗等着他的圆球柱头。

【角色】角色为@char_teo，形象、发型与衣着与@char_teo完全一致，其材质、光泽与渲染方式由本风格取代。@char_teo的面部在全片中一帧也不出现：镜头始终看到的是他的背影与后脑。他的性格基调：冒失、笨拙、鲁莽、无所畏惧、精力充沛。他在本片段的行进方向全程唯一且不变：从二楼向下、朝客厅地面下降、再朝画面深处的里屋门方向跑去。

【本段光线】白日窗光射入客厅，方向固定：真实的定向光洒在楼梯、扶手与木地板上，光斑如厚涂的暖色颜料块、边缘为绘画性的笔触收边；空气中的尘埃以细碎笔触绘成，缓缓漂浮；受光面的笔触被高光点亮、颜料肌理在光中清晰。画面边缘沉入以厚涂色层分层的中性暖灰暗部，影中固有色可辨。

镜头1（0-1秒）·机位A全景：@char_teo的背影从画面上方的二楼方向出现，正连蹦带跳地向下冲下楼梯、一级一级朝客厅地面降低，两级一跨，无所畏惧。每一步落脚时身体微微压缩、蹬起时舒展（挤压与拉伸），双臂随步伐画着自然的弧线前后摆动（次要动作、弧线），发丝与衣摆在每步落地后延续半拍才回落（跟随与重叠），脚步在木台阶上敲出杂乱结实的顿挫声。本镜embellishment：台阶上如厚涂颜料块的光斑、楼梯间的大气纵深；物理：每级台阶向下落脚的冲劲与压缩回弹、重心的左右摇摆、发丝衣摆的滞后惯性。

镜头2（1-2秒）·机位B楼梯脚下仰拍：镜头从楼梯最下端、圆球柱头旁边沿着木轨朝斜上方仰望——@char_teo在楼梯中段刹住（缓出减速的两小步），身体先微微下蹲蓄力一瞬（预备动作），随即敏捷地侧身一撑，反着坐上扶手的木轨：他坐上去之后，屁股朝着镜头的方向、也就是朝着楼梯脚下的下坡方向；他的脸抬起来朝着画面深处的二楼方向，完全背对镜头。落座时身体轻轻一压又弹正（挤压与settle），肩膀神气地一挺，坐稳的瞬间就屁股朝前、朝着镜头的方向开始下滑，起滑从慢到快（缓入加速），画面里他的背影渐渐变大，发梢与衣角在起滑时向上飘扬（跟随与重叠）。本镜embellishment：扶手木轨上被窗光点亮的厚涂高光笔触；物理：下蹲蓄力的压缩、跃上木轨的弧线、落座的压缩回弹、顺坡缓入起滑的加速。

镜头3（2-5秒）·主观想象段落·空间无限延展：沿用机位B的观看角度——镜头依旧在木轨的下端、沿坡道朝斜上方仰望，@char_teo反坐着、屁股朝镜头、脸朝画面深处，一路朝镜头方向滑下来；镜头与他保持固定的相对距离、始终在他前方的下坡处等着他，不做任何倾斜、不做任何旋转、不转弯。想象的内容是空间本身：他身后那条扶手木轨笔直地朝画面深处向上无限延伸、没有起点，栏杆的立柱一根接一根以完全相同的间距与完全相同的形状不断重复地从他身后掠向远方，木轨的透视线被不断向上拉长、拉长、再拉长，消失点始终遥不可及——他一直在飞速地滑、身后的木轨却永远无穷无尽。画面呈现的是无限循环的下降：重复的立柱、拉伸的透视、永远滑不完的长轨。他反坐的姿态几乎不变（扎实的形体），衣摆与发丝被下滑的风持续向上拉成流动的弧线（跟随与重叠、次要动作），两侧重复的立柱与楼梯被速度拉成流动模糊的竖直色带（速度虚化），一道道光斑以完全相同的节奏周期性地扫过他的背影。整段是想象中的极速与无尽。本镜…
````

**Prompt video** · seedance_2_5 · 14 dtk · elements · Elements: char_hana, char_teo_adult, char_rafa, char_pili, loc_parking_lot, char_bruno
````text
【风格总纲·油画笔触V3·真实与笔触的混合】电影级真实的三维体积、真实的光影物理与景深——所有表面的质感由可见的手绘油画笔触构成：沥青地面、车漆、金属、玻璃、布料、皮肤、头发上都有方向性的厚涂笔触brushstrokes、颜料肌理与画布纹理，笔触顺着形体结构走向；光影过渡处笔触明显如厚涂油画impasto；边缘保持绘画性的柔和笔触收边。整体如一幅会动的写实油画：真实的空间、真实的光、绘画的皮肤，全部表面为哑光的颜料质感，亮部为厚涂上去的亮色笔触。本风格是画面的最高法则：参考图只提供身份信息（面部特征、身材比例、发型剪影与服装样式）与场景布局信息，其材质、光泽与渲染方式由本风格取代。

【光的法则·光是真实的】本片为夜景，光不是画出来的笔触、光是真实的照明：路灯的光束为真实的物理体积光——穿过夜间空气中真实的薄雾而可见、有真实的衰减、柔和的光缘与空气中的散射；光落在何处、何处的厚涂笔触与颜料肌理就被真实地照亮——被照亮的表面是画、光本身不是画。真实的定向光在人物身上产生真实的受光面、背光面、投影与逆光轮光；真实的景深产生真实的光学虚化。

【镜头的法则·虚化压过笔触】摄影机是一台真实的镜头：焦点之内、厚涂笔触与颜料肌理清晰锐利；焦点之外、真实的镜头光学接管一切——失焦处被光学虚化溶成柔软模糊的色团，任何笔触与绘画的痕迹都在失焦中被溶化、不再可辨；失焦的人影为边缘模糊的柔软身影、失焦的光化成柔软的圆形bokeh；离焦点越远、溶得越软。

【同光法则·一个画面一种光】每一个镜头里只存在一种光的现实：画面中的所有人物与环境永远浸在同一套光里——同一个方向、同一个颜色、同一套hex。同一个画面里的几个人，他们的受光面是同一个颜色、背光面是同一个颜色、与背景的光色同族。

【肤色法则·夜光下的皮肤】参考图中的摄影棚肤色不进入本画面：画面中所有角色的皮肤完全由所在镜头的光决定颜色——受光侧为路灯冷白暖芯的亮笔触、背光侧沉入夜蓝的暗色层、笔触始终顺着脸与身体的结构走向。角色适应风格、皮肤适应光。

【动画技法·顿挫感·速度曲线】混合帧率：3D角色为基底，2D效果ON TWOS（12fps）顿挫感；逐姿势keyframe、STEPPED顿挫，能看清每个姿势；SNAPPY节奏（慢预备→快速snap→settle）；关键姿势HOLD定格带细微moving-hold微动。面部表演为核心：眉毛、眼睑、嘴角、脸颊作为独立的表演部件逐姿势变化。本片段大量使用速度曲线：中段的行走段落全部为明显的升格慢动作（极慢、每个姿势都看得清清楚楚、织物与头发在慢速中缓缓飘荡），结尾干脆利落地弹回实时速度，快慢反差强烈。摄影机稳定流畅。

【动画原则·十二法则】本片段的表演遵循经典手工动画的十二原则：挤压与拉伸（体积守恒，绝不变成橡皮）、预备动作、舞台呈现、逐姿势、跟随与重叠（头发、衣摆、四肢末端在主体停止后仍以惯性延续片刻再回落，在慢动作中尤其明显）、缓入缓出、弧线、次要动作、节奏、夸张（以真实物理为根）、扎实的形体、魅力。

【色彩法则·夜的封闭色族·锚定hex】画面的每个像素只属于以下色族：一、夜蓝基底——深夜蓝#1B2434、夜空#0F1622、沥青蓝灰#2A3444；二、路灯的光——冷白暖芯#F2E4C4、光池边缘的暖黄#C9A05E、被照亮的沥青浅灰#8E8C82；三、中性——旧混凝土#6B6A64、玻璃的暗反#3A4657；四、画面中唯一的暖色重音：那辆敞篷车柔和的旧黄色车漆。其余一切物体保持低饱和。暗部永远是有颜色的夜蓝、绝不是灰黑。禁止紫色系与绿色系的偏色。

【技术规格】横画幅16:9，13.5秒，9个镜头硬切。

【场景】@loc_parking_lot是本片唯一场景：夜晚的公司停车场，场景的布局、建筑、路灯的位置与光向与@loc_parking_lot完全一致——空旷的沥青停车场、几盏高杆路灯在地上投下一个个明亮的光池、停着几辆车、远处是低矮的办公楼与它顶上的招牌、夜空低垂。那辆敞篷车与@loc_parking_lot中的完全一致：柔和旧黄色的车漆、敞开无顶，它停在一盏路灯正下方的光池中央。

【角色】@char_rafa、@char_pili、@char_hana、@char_bruno与@char_teo_adult的形象、面部特征、发型与衣着分别与各自的参考完全一致，衣着完全以各自的参考为准。@char_bruno的体格明显比其他人高大魁梧。行走段落中的站位固定：@char_pili、@char_hana与@char_bruno三人并排走在前面，@char_teo_adult始终跟在他们身后几步远的地方。

【本段光线】夜晚的停车场：高杆路灯是唯一的光源，每一盏在地面上洒下一个边缘清晰的椭圆光池；灯下有真实的体积光锥穿过夜间的薄雾，光锥中有细小的飞虫与尘埃；人物走进光池时被自上而下的冷白暖芯光照亮、头顶与肩膀最亮、眼窝落下阴影，走出光池时整个人沉入夜蓝的暗部。远处办公楼的窗口有零星的暖黄小方块。

镜头1（0-2.5秒）·实时速度：美式中景（膝上景），平视，50mm——@char_rafa的背影站在一个路灯光池的边缘，面朝着车的方向；他先停住一拍（HOLD），随后转过身来朝向镜头的方向：他的视线并不看镜头，而是越过镜头、落在画面外身后的同伴们身上（面部表演：眉毛一挑、嘴角扬起一个坏笑）。接着他做了一个大幅度的"都跟上"手势：整条手臂先向外侧远远地伸展开（预备动作），随后画着一道宽阔的弧线把手臂朝自己的胸前一收、手掌朝内地招了两下（快速snap）——紧接着他竖起大拇指、越过自己的肩膀朝身后车的方向一比，下巴跟着朝那个方向一扬（第二个snap与settle）。本镜embellishment：路灯的真实体积光锥与光锥中漂浮的细小微粒、地面光池的边缘；物理：转身的重心移动、手臂划弧的自然轨迹与终点的停顿、衣摆的滞后惯性。

镜头2（2.5-3.7秒）·升格慢动作：大特写，贴地低角度，85mm，浅景深——焦点落在前景：@char_pili、@char_hana与@char_bruno三双并排前行的鞋子，每一次落脚都在极慢的升格中展开：鞋底缓缓压上地面、鞋面的皮革与布料被压出褶皱、脚跟慢慢抬起、一粒粒被踩起的细小沙尘在光里悬浮着缓缓落下（挤压与跟随）；裤脚与裙摆在慢速中优雅地摆动。在他们身后几步远的纵深处，@char_teo_adult的一双鞋也在跟着走——他完全处于焦外，被真实的镜头光学溶成一团柔软模糊的身影。本镜embellishment：贴地视角下地面光池的边缘线、被踩起悬浮的细小沙尘、鞋面上被点亮的厚涂高光、纵深处柔软的失焦色团；物理：极慢的落脚压缩与抬起、沙尘的缓慢悬浮下落、裤脚裙摆的滞后飘动。

镜头3（3.7-5秒）·升格慢动作：美式中景，平视微仰，50mm，缓慢后退跟拍，浅景深——焦点落在前排的三个人：@char_pili、@char_hana与@char_bruno并排朝镜头方向缓缓走来，微微仰拍让他们显得高大而有气场：他们的头发在慢动作中一缕缕地缓缓飘起又落下，衣摆在身后慢慢地荡开，每一个跨步都被拉长成一个清晰可读的姿势（逐姿势）；三个人扬着下巴、嘴角带笑、目光笔直望向镜头之外的前方（面部表演）。在他们身后几步远的地方，@char_teo_adult的身影跟在纵深处、完全处于焦外，被镜头光学溶成一团柔软模糊的人形。本镜embellishment：一盏盏路灯的体积光锥、头顶被照亮的发丝轮光、夜雾中的微粒、纵深处柔软的失焦人影与光斑bokeh；物理：慢速中头发与衣摆的缓慢飘动与滞后回落、行走时重心的从容左右转移。

镜头4（5-6.…
````

**Prompt video** · seedance_2_5 · 15 dtk · still_ref · lampiran: image, image, image, image, image
````text
【风格总纲·ABRIGO】@estilo为全片唯一的风格母版，画面的一切服从它。角色的头发由低多边形块面构成，块面边缘柔和圆润；身体与四肢为大而平滑的简约几何体面，无碎面。每一个面的内部以手绘水粉笔触填充——可见的方向性笔触、颜料层次与画布颗粒，每个块面内有微妙色彩变化与干刷质感。画面中一切表面均以可见笔触绘制：木头以顺木纹的方向性笔触、墙纸以松散的水粉色块、织物以细密的干刷纹理。光为绘制的体积光：光束以笔触画出。背景是绘画的色块团块，比角色更松散、更低饱和，带大气纵深。整体为哑光手工质感，这是披着绘画外皮的3D。

【动画技法·顿挫感·变速节奏】混合帧率：3D角色为基底，2D效果ON TWOS（12fps）顿挫感；逐姿势keyframe、STEPPED顿挫，能看清每个姿势；SNAPPY节奏（慢预备→快速snap→settle）；关键姿势HOLD定格带细微moving-hold微动。全片采用速度曲线剪辑节奏：摇镜段落为恒定的缓慢速度，角色段落以急促的爆发速度切入，关键动作处有明确的变速（加速冲刺→升格慢放→瞬间回到实时速度），快慢对比强烈而干脆。这是整部短片的开场，一切发生得干脆利落。

【色彩法则·锚定hex·全暖环境】整个环境为纯粹温暖色系，所有墙面、阴影与光线均保持暖调。60%温暖昏影基底：陈年奶油色#E5DCC8、暖灰褐#8A7E6E、深木褐#3A2F26的阴影（阴影为有颜色的暖碳褐，层次丰富）；30%光：白日暖阳#C98E4A、高光#F2D2A0；9%中性：象牙白#E5DFD0、旧木#413022。全画面保持低饱和的暖调和谐，各物体保有自己的固有色，玩具为褪色的低饱和玩具色。

【技术规格】横画幅16:9，17秒，6个镜头硬切。

【场景】<<<image_1>>>是本片唯一场景：二楼狭长走廊，白日，右侧两扇奶油色木门保持关闭状态，左墙碎花墙纸与深木色条案桌，走廊尽头是向下的木楼梯，楼梯口上方的窗透入白日阳光，纯白薄纱窗帘轻透光线。地板上散落着各处的玩具：木积木、玩具恐龙、小汽车、一颗软球，分布在走廊中段的行进路线上。左墙上的相框由以下三张照片取代<<<image_1>>>原有的墙上照片：墙上恰好挂着三个深木色相框，按位置命名为左一、左二、左三。左一框内的照片只与<<<image_3>>>一致；左二框内的照片只与<<<image_4>>>一致；左三框内的照片只与<<<image_5>>>一致。三张照片的内容彼此完全不同，<<<image_3>>>的画面在整面墙上只出现一次，<<<image_4>>>的画面只出现一次，<<<image_5>>>的画面只出现一次。三张照片的材质、光泽与渲染方式由@estilo的风格取代。<<<image_1>>>的构图、光向与固有色全程保持一致。

【角色】角色为<<<image_2>>>，形象、发型与衣着与<<<image_2>>>完全一致，其材质、光泽与渲染方式由@estilo的风格取代。<<<image_2>>>在全部镜头中始终背对镜头：画面自始至终只呈现他的背影与后脑，摄影机永远位于他身后。他的性格基调：冒失、笨拙、鲁莽——跑起来跌跌撞撞、横冲直撞，完全不看脚下。

【本段光线】白日阳光从走廊尽头楼梯口上方的窗射入，穿过薄纱窗帘，方向固定：由纵深向镜头铺来。地板上有拉长的平涂浅色光斑#F2D2A0，空气中悬浮手绘微粒尘埃，窗口处一道以细笔触绘出的柔和体积光。近处走廊沉入暖碳褐#3A2F26昏影。

镜头1（0-4秒）：大特写，平视，85mm，恒定缓慢速度的横移摇镜沿左墙从左一滑向左三：先经过左一框（内容为<<<image_3>>>），继续滑到左二框（内容为<<<image_4>>>），最后停在左三框（内容为<<<image_5>>>）——摇镜路径上每个相框只经过一次，每张照片各不相同。照片内部的水粉笔触、颜料层次与画布颗粒在特写中清晰可见，深木色画框以顺木纹的方向性笔触绘出，玻璃上各有一线窗光的平涂浅色色块。前三秒一切静谧安宁：尘埃在光中缓缓漂浮，相框纹丝不动，只有屋子的宁静。第4秒：远处传来杂乱脚步声的先兆，三个相框开始轻轻颤动、以顿挫节奏轻碰墙面，玻璃上的光色块微微晃动。本镜embellishment：玻璃上的平涂窗光色块、静谧漂浮的手绘尘埃、特写下的笔触与画布颗粒；物理：相框由完全静止转入颤动，带follow-through惯性的逐格摇晃。

镜头2（4-8秒）：低角度贴地虫视镜头，24mm，摄影机置于走廊地板高度，以恒定缓慢速度横移摇镜扫过散落一地的玩具——木积木的方向性笔触、玩具恐龙的褪色漆面、小汽车、软球，逐一从浅景深中滑过，纵深处楼梯口的亮窗遥遥可见。前三秒玩具静止安宁，与镜头1的宁静相互呼应。第8秒前的最后一瞬：脚步声逼近，地板微微震动，玩具们跟着轻轻颤动、原地微跳。本镜embellishment：地板光斑#F2D2A0缓缓掠过玩具、悬浮尘埃；物理：玩具由静止转入细微颤动，各自带不同的惯性小跳。

镜头3（8-10秒）：同一贴地虫视机位不动——速度骤变：<<<image_2>>>从镜头极近处慌慌张张地冲入画面，只见他的鞋子以爆发速度踏出杂乱急促的步伐，跌跌撞撞地在玩具之间横冲直撞，差点绊到又勉强稳住，朝纵深方向跑远。全程只见他的背面。本镜embellishment：被脚步搅动的尘埃在光斑中翻卷；物理：杂乱脚步的顿挫冲击、踉跄的重心摇摆、跑动带起的气流掀动地板上的光尘。

镜头4（10-13秒）：低角度镜头，28mm，摄影机仍在地板高度、位于<<<image_2>>>斜后方仰视他的背影——他横冲直撞地跑着，突然脚尖碰到一块木积木：速度微微一顿（微变速：动作卡住半拍）——他猛地抬起那只脚，单脚蹦跳着用手揉了揉，整个背影纠成一团滑稽夸张的姿态，东倒西歪地原地蹦了两下——随即放下脚，看也不看，立刻以更冲的速度莽莽撞撞继续往前跑。被碰到的积木旋转着滑向墙角。一切发生得极快。本镜embellishment：体积光在纵深处渐亮，蹦跳时尘埃卷成小小的螺旋；物理：脚尖碰积木的急停顿挫、单脚蹦跳的东倒西歪、积木滑走的摩擦减速、重新起跑的爆发。

镜头5（13-15秒）：全景，平视略仰，28mm，固定机位在走廊后段——<<<image_2>>>的背影以全速冲向楼梯口，步子越迈越大越冲（速度曲线：持续加速），衣摆和发丝甩向后方，背影被尽头亮窗的#F2D2A0光镶出一圈浅色轮廓边。最后一步重重踏地——飞身跃向楼梯口。本镜embellishment：冲刺全程穿过体积光束，光斑扫过背影，扬起的尘埃在光中翻滚；物理：加速冲刺的重心前倾、蹬地起跳的爆发、衣摆与发丝的强烈拖尾惯性。

镜头6（15-17秒）：全景，位于楼梯顶端<<<image_2>>>身后向下拍摄，24mm——他的背影腾空跃下楼梯：升格慢放半拍，悬空的背影在昏影楼梯间里被上方窗光描边，衣摆在空中完全展开，姿态莽撞而无所畏惧——速度瞬间回到实时：落在下段台阶上，收不住冲劲连着踉跄几步，一路扶着扶手跌跌撞撞继续向下狂奔，越下越小，没入楼梯下方的暖褐光影中；摄影机缓慢下摇跟随后归于静止，台阶上的光斑在他身后依次归于平静。本镜embellishment：楼梯间的大气纵深与画布颗粒、慢放瞬间悬停在光束中的尘埃、最后一缕体积光扫过台阶；物理：腾空的抛物线轨迹、慢放中衣摆的缓慢展开、回到实时后的落地冲劲与连环踉跄、被扰动的尘埃缓缓落回。

【连续性法则】<<<image_2>>>的形象、发型与衣着全程与<<<image_2>>>完全一致；<<<image_2>>>在每一个镜头中都始终背对镜头，摄影机永远位于他身后，画面自始至终只呈现他的背影与后脑；…
````

**Prompt gambar (character sheet)** · gpt_image_2
````text
Generate multiple characters on a character sheet, with different 2D illustration styles, book style, fine line art strokes, warm colors, the character should be a fair-skinned man, black hair, handmade red coat, black pants, brown belt, brown shoes, long limbs, big hands, big feet, small head. 
````

**Prompt gambar (location)** · nano_banana_2
````text
using the reference coat in second panel, and create a 3D animated movie prop sheet, single isolated garment extracted from the reference image: the exact same oversized chunky hand-knitted wool coat worn by the character in the reference — preserve its identity completely: same deep crimson red color, same tall folded knit collar, same thick vertical ribbed knitting pattern, same fuzzy bouclé wool fiber texture, same proportions and silhouette, same slightly too-long sleeves. Do not redesign, do not reinterpret, do not change the garment in any way — only remove the character. No person, no mannequin, ghost-mannequin volume as if worn by an invisible body. The coat hangs OPEN at the front, unbuttoned, front panels relaxed and slightly apart exactly as worn in the reference, interior lining subtly visible through the opening. Floating centered on a pure white seamless background, front view, full garment visible from collar to hem, soft warm studio lighting, soft subsurface scattering on the wool, visible individual yarn loops and stitches, clean prop reference presentation, no text, no labels
````

### Morek (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@lovii/projects/morek · pembuat @lovii (Filmmaker & Visual Artist)
- Cerita: The story of a boy trying to prove himself, set in a hand-painted, war-torn world where love and violence share the same breath.
- Durasi film 8:09 · 249 generasi · 17778 kredit · 132 klip video · 117 gambar
- Model: Seedance 2.5 125, Seedream 5.0 Pro 111, Cinematic Video Editor 7, Seedream 4.5 3, Nano Banana Pro 2, GPT Image 2.0 1
- Kombinasi lampiran terbanyak: still_ref 38%, elements+video_ref 23%, elements+still_ref 20%, elements 9%, elements+still_ref+video_ref 4% · gambar referensi per klip (tengah) 4 · Elements per klip (rata-rata) 1.7
- Elements (26): `char_iri` (character, 27×), `char_rowan` (character, 27×), `char_ciliz` (character, 26×), `loc_taverna` (environment, 26×), `char_rose` (character, 24×), `char_morek_p3_v4` (character, 22×), `char_mother` (character, 12×), `char_morekkosarken` (character, 11×), `char_morek_p2` (character, 9×), `char_morek_kanli` (character, 9×), `char_linnet` (character, 8×), `random-bicak` (prop, 7×), `char_morekadultt2` (character, 7×), `loc_sazlik_gece` (environment, 6×)
- Folder: Character (30), Cover - Poster (4), Items (9), Music - SFX (6), Places (15), PT-1 (7), PT-2 (7), PT-3 (13), PT-4 (4), PT-5 (6), PT-6 (44), PT-7 (21), Watermarks (4)
- Judul bagian yang berulang di prompt: `DEVAMLILIK`, `ANIMATION`, `STYLE`, `VISUAL AND TEXTURE CONSISTENCY`, `CAMERA AND LENSES`, `SOUND`, `HANDHELD CAMERA BEHAVIOR`, `KAMERA`, `SAHNE VE KARAKTERLER`, `PHYSICAL LENS INTERACTION`
- Contoh edit gambar pendek: "<<<image_1>>> Burayı gece vakti yap.  tarzı bozma" · "<<<image_1>>>  mekanı kuş bakışı tepeden oluştur. tarzını bozma" · "kulağındaki çiçeği kaldır" · "bu atın kafasındaki zırh olmasın ve epey cılız olsun. "

**Prompt video** · seedance_2_5 · 17 dtk · still_ref · lampiran: image, image, image, image, image, image, image
````text
*STYLE:*

8K IMAX cinematic animation created as three-dimensional character and environment animation covered with hand-painted 2D textures. The result looks like a moving oil painting with photographic lighting, physical camera behavior, and realistic optical response: natural exposure, grounded shadows, atmospheric depth, volumetric marsh mist, cinematic contrast, and believable light interaction. Use rough painterly brushstrokes, dry-brush details, matte gouache surfaces, visible paint marks, and subtly imperfect painted edges. Preserve dimensional depth while avoiding glossy plastic materials, polished CGI surfaces, game-engine aesthetics, and photorealistic live-action characters.

*VISUAL AND TEXTURE CONSISTENCY:*

Keep <<<image_1>>>’s identity, facial features, anatomy, proportions, clothing, colors, and silhouette unchanged throughout the sequence. Maintain the same color palette, lighting direction, environment layout, scale, boar design, and painterly treatment in every shot. All painted textures must remain firmly locked to their surfaces and follow the movement of the underlying forms correctly. No texture warping, stretching, sliding, melting, crawling, flickering, smearing, loss of detail, style drift, character morphing, unstable anatomy, or random changes between frames.

*ANIMATION:*

Play the sequence at a true 24 fps with smooth frame-by-frame animation on ones, preserving a handcrafted traditional-animation feeling without reducing the frame rate. Movement follows restrained classical animation principles: natural ease-in and ease-out, clean motion arcs, subtle anticipation, believable weight, momentum, gravity, follow-through, overlapping action, and secondary movement. Use only minimal squash and stretch where physically appropriate, such as facial tissue, clothing, hair, and soft impact reactions. Avoid exaggerated deformation, rubbery limbs, cartoon bouncing, floaty movement, motion stutter, skipped frames, duplicated frames, frame blending, ghost frames, and artificial interpolation.

*HANDHELD CAMERA BEHAVIOR:*

All camera movement must feel physically operated by a real handheld camera operator present inside the marsh. Use restrained, organic handheld movement shaped by the operator’s breathing, balance, footsteps, body weight, inertia, and attempts to keep up with the action. The camera may gently rise, fall, sway, lag behind, or make small corrective reframing movements, but the action must always remain clear and intentionally composed.

Camera energy must respond naturally to the scene. Running creates slightly stronger vertical footstep impact, lateral sway, momentum, and imperfect tracking. Slower moments produce calmer breathing-driven movement and controlled micro-instability rather than becoming digitally locked or perfectly static. Sudden danger produces brief reactive reframing and tense handheld instability without chaotic shaking. Avoid mechanical camera motion, artificial procedural shake, excessive vibration, random jitter, violent wobbling, weightless floating, or perfect gimbal stabilization.

*CAMERA AND LENSES:*

Begin with a playful, energetic front-tracking handheld shot using a 24mm full-fram…
````

**Prompt video** · seedance_2_5 · 6 dtk · elements+video_ref · Elements: char_morekkosarken · lampiran: video
````text
REFERANS VİDEO — BİREBİR KORU:

<<<video_1>>> Eklenen videoyu sahnenin tamamı için BİREBİR ana referans olarak kullan.

Sahneyi yeniden yorumlama, yeniden yönetme veya yeni bir aksiyon üretme.

Referans videodaki:
- çocuğun tüm beden hareketleri
- hareket hızı ve ritmi
- kafa hareketleri
- kol ve el hareketleri
- bakışlar
- yüz ifadeleri ve mikro ifadeler
- nefes ve duygusal performans
- hareketlerin tam zamanlaması
- kamera açısı ve kamera hareketleri
- kadraj ve lens hissi
- focus davranışı
- motion blur
- suyun görünümü ve hareketi
- suyla gerçekleşen fiziksel etkileşim
- sıçramalar, dalgalanmalar ve su yüzeyindeki hareketler
- mevcut painterly / motion efektleri
- mekan, ışık, renk paleti ve atmosfer

mümkün olduğunca KARE KARE aynı kalmalıdır.

Yapılacak TEK temel değişiklik:
<<<video_1>>> Referans videodaki çocuğu verilen @char_morekkosarken karakter referans görselindeki MOREK ile değiştir.

Bunun dışında hiçbir şeyi değiştirme.


MOREK — KARAKTER KİMLİĞİ:

 Morek tamamen verilen @char_morekkosarken karakter referans görselindeki tasarıma sahip olmalıdır.

Aynen koru:
- yüz kimliği ve yüz anatomisi
- kısa siyah saç
- saçın önündeki karakteristik beyaz bölge
- doğal beyaz cilt pigmentasyonu
- büyük kulaklar
- küçük ve cılız vücut oranları
- aynı kıyafetler ve renkler
- yelek ve çizgili iç kıyafet
- eldivenler ve aksesuarlar
- sargılı sakat bacak
- asimetrik alt bacak tasarımı

@char_morekkosarken Morek'in yüzünü <<<video_1>>> referans videodaki çocuğa benzetme.

Karakter kimliği tüm video boyunca tamamen stabil kalmalıdır.


YÜZ — TAMAMEN TEMİZ:

Morek'in yüzü TEMİZ olmalıdır.

Yüzünde:
- toz YOK
- kir YOK
- çamur YOK
- kan YOK
- kurumuş kan YOK
- dudakta kan YOK
- dudak yarası YOK
- kesik veya çizik YOK
- açık yara YOK
- göz morluğu YOK
- göz çevresinde şişlik YOK
- darbe izi YOK

<<<video_1>>> Referans videodaki çocuğun yüzünde bulunan herhangi bir kir veya yaralanmayı @char_morekkosarken Morek'e AKTARMA.

Morek'in yüzündeki beyaz bölgeler doğal CİLT PİGMENTASYONUDUR.

Bu bölgeleri yara, morluk, kir veya hasar olarak yorumlama.

Morek'in yüzü karakter referans görselindeki temiz haliyle korunmalıdır.


PARMAKLARDA ÇOK AZ KAN:

Yalnızca bazı parmaklarda, karakter referans görselindeki gibi ÇOK HAFİF kan lekeleri bulunabilir.

Birkaç parmak ucunda veya parmakların küçük bölgelerinde hafif kırmızı bulaşmalar yeterlidir.

Kan miktarı karakter referans görselindeki seviyeyi AŞMAMALIDIR.

Eller kana bulanmış görünmemelidir.

Yoğun kan YOK.
Kan akışı YOK.
Kan damlaması YOK.
Kan sıçraması YOK.
Avuç içini kaplayan kan YOK.
Bileğe veya kola yayılan kan YOK.

Suyla temas gerçekleşiyorsa kanı dramatik biçimde suya yayma veya suyu kırmızıya dönüştürme.

Sadece referans karakterdeki küçük ve kontrollü parmak lekelerini koru.


OYUNCULUK — BİREBİR:

MOREK'İN GÖRÜNÜŞÜ = karakter referans görseli.
MOREK'İN PERFORMANSI = referans video.

Referans videodaki çocuğun oyunculuğunu mümkün olduğunca KARE KARE eşleştir.

Aynı:
- beden duruşu
- kafa yönleri
- kafa hareketleri
- bakış yönleri
- göz hareketleri
- göz kırpmaları
- göz kapağı hareketleri
- kaş hareketleri
- ağız ve dudak hareketleri
- yüz kaslarındaki gerilim
- nefes
- kol ve el hareketleri
- ağır…
````

**Prompt video** · seedance_2_5 · 25 dtk · elements+still_ref · Elements: char_morek_kanli, char_mother · lampiran: image
````text
STYLE:
8K IMAX cinematic animation created as three-dimensional character and environment animation covered with hand-painted 2D textures. The result looks like a moving oil painting with photographic lighting, physical camera behavior, and realistic optical response: natural exposure, grounded shadows, atmospheric depth, subtle nighttime mist, cinematic contrast, and believable light interaction.
Use rough painterly brushstrokes, dry-brush details, matte gouache surfaces, visible paint marks, and subtly imperfect painted edges. Preserve dimensional depth while avoiding glossy plastic materials, polished CGI surfaces, game-engine aesthetics, and photorealistic live-action characters.
The entire sequence must preserve this painterly cinematic style without visual drift.
VISUAL AND TEXTURE CONSISTENCY:
The entire scene takes place outside , the stone rural house and its front garden.
Keep the house architecture, stone walls, wooden door, fences, rocks, vegetation, terrain, pathways, surrounding landscape, scale, and overall composition consistent with .
Keep @char_mother, @char_morek_kanli  completely consistent with their respective character references. Preserve their identity, facial features, anatomy, proportions, clothing, colors, silhouettes, hairstyles, and distinguishing features throughout every shot.
All painted textures must remain firmly locked to their surfaces and correctly follow the underlying three-dimensional forms during movement.
No texture warping, stretching, sliding, melting, crawling, flickering, smearing, loss of detail, style drift, character morphing, unstable anatomy, costume changes, or random visual changes between shots.
NIGHT LIGHTING AND ATMOSPHERE:
It is deep nighttime.
The dominant environmental illumination is cold blue moonlight. Bright white moonlight softly illuminates the garden, terrain, fences, vegetation, roof edges, and silhouettes of the characters.
The night must remain genuinely dark.
Several hanging gas lanterns attached to the stone walls of the house emit warm orange light, creating localized pools of warm illumination around the entrance and stone walls.
Maintain a strong but natural contrast between:
cold blue-white moonlight outside
and
warm orange gas-lantern light close to the house.
The two light sources interact physically with the characters as they move through the environment. Skin, clothing, hair, and painted textures must naturally inherit the surrounding color temperature.
Do not artificially brighten faces.
Characters standing farther from the lanterns become increasingly dominated by cold moonlight.
The final distant shot should emphasize the tiny warm house surrounded by an enormous cold blue night.
ANIMATION:
Play the sequence at a true 24 fps with smooth frame-by-frame animation on ones, preserving a handcrafted traditional-animation feeling without reducing the frame rate.
Movement follows restrained classical animation principles: natural ease-in and ease-out, clean motion arcs, subtle anticipation, believable weight, momentum, gravity, follow-through, overlapping action, and secondary movement.
Use only minimal squash and stretch where physically appropriate, such as facial …
````

**Prompt gambar (character sheet)** · gpt_image_2
````text
<<<image_1>>>  character reference sheet, close-up portrait, front view, 
neutral plain gray background, studio lighting, head and 
shoulders framing, neutral facial expression, looking directly 
at camera, even soft lighting, no shadows on background, 
high detail face, consistent character design
````

**Prompt gambar (location)** · seedream_v5_pro
````text
A wide coastal marsh landscape in a loose painterly illustration style: tall golden-tan reeds and dry grasses fill the foreground and midground, a shallow calm stream channel cuts through the grass with a clear accessible bank of smooth flat stones at the water's edge, suitable for washing laundry, still pale gray water reflecting the overcast sky. A dark line of pine and deciduous trees runs along the horizon, hazy distant dunes fading into the mist, overcast pale gray sky with soft heavy clouds, muted moody autumn atmosphere. Wide horizontal landscape composition, no birds, no people. Rendered as a loose painterly digital illustration with visible sketchy ink underdrawing mixed with soft painted color blocks, dry textured brush strokes, uneven imperfect edges, and semi-transparent color layering that lets rough pencil lines show through. Warm soft overhead light creates pale highlights, with cool gray-blue shadow tones in the grass and water. Muted, low-saturation, earthy dusty color palette. Rough black ink linework accents scribbled quickly over the paint on grass blades, tree silhouettes, stones and water edges, giving it the imperfect, hand-made feel of a concept artist's rough painted sketch. Wide 3:2 landscape aspect ratio.
````

### Lullaby (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@keigo_matsumaru/projects/lullaby · pembuat @keigo_matsumaru
- Cerita: An animated fantasy about Iris, who must return three living swords to the earth and say goodbye to the family she grew up with.
- Durasi film 21:00 · 1225 generasi · 37123 kredit · 437 klip video · 690 gambar
- Model: Seedream 5.0 Pro 686, Seedance 2.5 430, Topaz Video 99, MiniMax H3 Max 5, GPT Image 2.5 4, Seedance 2.0 1
- Kombinasi lampiran terbanyak: elements+video_ref 39%, elements 25%, elements+start_frame 13%, video_ref 5%, start_frame 5% · gambar referensi per klip (tengah) 3 · Elements per klip (rata-rata) 6.0
- Elements (101): `iris-sheet` (character, 264×), `roland-sheet` (character, 192×), `longsword` (prop, 156×), `backpack` (prop, 150×), `fragarach` (prop, 147×), `teardrop-pendant` (prop, 137×), `roland-loaded` (character, 106×), `fragarach-sheath-02` (prop, 83×), `altar-great-tree-ruin` (prop, 81×), `caliburn` (prop, 73×), `dyrnwyn` (prop, 69×), `env-sanctuary` (environment, 59×), `fx-light-pillar-streaks` (environment, 54×), `iris-child-sheet` (character, 52×)
- Folder: 01 References (560), Characters (171), Creatures and Fauna (32), Locations (253), Props (104), 02 Storyboards (73), 03 Previs (52), 04 Scenes and Blocks (468), B01 - Departure and Legend (92), B02 - Campfire and Royal Mission (21), B03 - Monster Ambush (5), B04 - Dyrnwyn and the Crater (33), B05 - Journey and Rolands Voice (19), B06 - Caliburn and the Lake (30), B07 - Stone Giant and Wind Blade (14), B08 - Confession and First Meeting (67), B09 - The Final Prayer (28), B10 - Truth and Plea (27), B11 - Farewell and Ascent (90), B12 - Epilogue and Renewal (42), 05 Audio (88), 01 Seedance - Extracted Dialogue (12), 02 Higgsfield Canvas - Voice References (21), 01 Full Sequences (14)
- Contoh edit gambar pendek: "この画像から中央に映る女性、および女性が持っている物体だけを消してください。そして、解像度を全体的に上げてください。" · "この画像から中央に映る女性、および女性が持っている物体だけを消してください。そして、解像度を全体的に上げてください。" · "この画像の真ん中にある剣を消して、3つの鞘が束になっているだけの画像にしてください。" · "この画像の真ん中にある剣を消して、3つの鞘が束になっているだけの画像にしてください。"

**Prompt video** · seedance_2_5 · 30 dtk · elements+video_ref+multi_shot · Elements: env-epilogue-tree70, teardrop-pendant, shot-12b-children-curly-pink, shot-12b-children-orange-pair, iris-elder-sheet, shot-12b-ending-child-order, env-epilogue-shrine70 · lampiran: video
````text
# 12-B 後半・風を見送り、物語をつなぐ

## 基本設定

プリビズ動画から継承するのはカメラの大筋・移動経路・タイミング・カット尺だけ。子供の外見と相対配置は今回の画像、イリスの視線は以下の演技指定を優先し、プリビズの旧配置・固定頭部に従わない。プリビズは空間と時間を示す設計図であり、完成映像の外観見本ではない。プリビズの簡略形状・ポリゴン面・材質・色・陰影・照明は一切継承しない。外見・造形・色は各画像リファレンスと本文を正とし、人物・小道具・建築・樹木・草花・地形のすべてを手描きアニメとして新たに描き起こす。簡略モデルへ輪郭線や絵画フィルターを重ねるだけの処理にはしない。参照間で外観が競合したら、画像と本文の手描き指定を優先する。

登場するのは老イリス1人と子供A〜Fの6人のみ。動物・虫・仮想生物や追加人物は全カットで出さない。カメラ直前に枝葉を置かず、葉による前景遮蔽を作らない。背景の大樹本体・樹冠・木漏れ日・草花は維持する。

生成範囲はこの後半30秒だけ。A・B・Cの3人はすでにイリスの前に立っており、駆け寄る動作や最初のお願いを繰り返さない。直前の前半末尾と同じ超低位置の超ロングから開始する。

全編を手描き2.5Dシネマティック・アニメーションの単一レイヤーで描く。人物も背景も不透明なガッシュの色面と整理された3段のセル影で統一し、子供だけ異なる画風にしない。六十年後の大樹の還り座。屋根のない円形神殿の南の入口に三段の階段があり、老イリスが腰掛けている。地平線まで豊かな緑と色とりどりの花畑が広がり、南には遠い海、左右には緑の山がある。風は葉・草花・髪・布の揺れとして伝わる。

登場人物は老イリス1人と子供A〜Fの6人、合計7人。駆け寄って会話するのはA・B・Cの3人で、D・E・Fは周囲の草地に残る。主眼は子供たちの日常の幸福と、風を通して静かに何かを感じ取るイリスの対比。BGMは無し。独白・ナレーションは生成しない。

神殿入口は南、大樹はその北。老イリスは南の入口階段に座って南の子供を見る。会話のカメラは人物軸の東側を基本とし、南側の正面ショットへは同じ半空間内で切り替える。神殿の東から西を見る真横の画では、大樹が右、入口と子供が左、イリスの体が左向き。左右反転や座る場所の変更はしない。

動くもの（全カット必須）：老イリスの前髪・後れ毛・三つ編みの先とショールが風に揺れる。子供の髪・袖・裾も揺れる。草と花は風に波打ち、葉と枝先が揺れて木漏れ日が動く。雲は流れ、海の反射は変わる。人物は自然に呼吸し瞬く。固定するのは大樹の幹・石造物・人物の同一性であり、画面を静止画にしない。

## 主要被写体

老イリス：

- リファレンス: `@iris-elder-sheet（今回の老いた顔・白銀の髪・三つ編み・衣装・皺・装飾を厳密に参照。白背景、複数ビュー、表情集の枠と文字は転写しない）`
- 温かな象牙色の肌、年齢相応の皺、薄い菫色の瞳。淡い紫を含む白銀の髪を本人の左肩へ一本に編み、金のリボンと紫の花飾りを付ける。若返らせない。
- 生成りの長いワンピース、薄紫の縁取りと模様のある紫のショール、深い藍の帯、茶の低い革靴。三色石のブローチと薄緑の雫石は別物。右手首の三色の紐も保持。衣服の細部は新しいシートを正とする。
- 声：高めで細く柔らかな年老いた女性の声。わずかな息と年齢の擦れ、明瞭で穏やかな言葉。誰にも分け隔てなく優しく、疑問の語尾を跳ね上げない。低い男性声、幼い少女声、長いエコーや震えすぎる声にしない。
- 演技：階段に腰掛け、骨盤と脚を動かさず、子供たちへ柔らかく微笑む。風を見送るときも立ち上がらない。後半の髪を耳へかける手は本人の左手、正面画でカメラから見て右側の手だけ。首だけを真後ろへ折らず、必要な範囲で肩をわずかに追従させて斜め上を見る。 風のカメラに追い越される瞬間、まっすぐ目を見開いてレンズを見つめ、目と口をわずかに開いてハッとする。その後は見上げるようなしぐさで上方へ遠ざかる同じカメラを見続け、足と骨盤は座った場所に残す。
- 全カットで顔・皺・瞳・片編み・ショール・首の雫石を同一デザインに固定。手指は各手5本で、増殖・融合・髪や衣服への貫通を起こさない。

子供A・子供B・子供C：

- リファレンス: `@shot-12b-children-orange-pair（右手前の橙髪・生成りの服が子供A。左奥は別人の子供Dで、Aを複製しない。外見のみを参照し、走るポーズや花畑の構図は転写しない）`
- リファレンス: `@shot-12b-ending-child-order（3人とイリスの相対配置を厳密に参照。イリスが右手前にいるこの画角では、子供は左からC＝金髪・青、A＝橙髪・生成り、B＝黒髪・オリーブ。前の場面からこの並びを保持し、別の子へ交換しない。開始フレームや固定カメラ構図としては使わない）`
- 子供A：橙色の短い髪、緑の瞳。生成りの身頃・杏色の袖、茶の腰紐、濃茶の短いズボン、茶の靴。声は明るく素直な高めの男児声。歯切れよく元気で、大人声・怒鳴り声・過度な赤ちゃん言葉にしない。
- 子供B：黒に近い濃茶の短い髪、緑の瞳。オリーブ色の身頃、生成りの袖、焦げ茶の帯、暗い短ズボン、黄土色の靴。声はAより少し高く丸い幼い声で、親しみ深く自然に話す。大人声や怒鳴り声にしない。巻き毛の緑服の子供Fとは別人。
- 子供C：金髪を低く結び、青い瞳、くすんだ青の長袖ワンピース。画像にない白い前掛けを足さない。声は澄んだ明るい女児声。大人声・低い声・長いエコーにしない。
- 3人はイリスの足元から少し離れた南の花畑で止まり、彼女を見上げる。並びの基準画像と同じ向きで見た順序は左からC・A・B。カメラが南側へ移れば投影上の左右は自然に変わるが、人物そのものを入れ替えたり鏡像化しない。既存プリビズに違う並びがあれば、この画像の配置を優先する。A・B・Cは全画像を通して同じ3人であり、重複させない。

子供D・子供E・子供F：

- 子供Dは橙髪の二人の画像の左奥。赤橙色の跳ねた短髪、緑の瞳、黄土色のベスト、生成りの袖。Aとは髪型・服を混ぜず、別人として保つ。
- リファレンス: `@shot-12b-children-curly-pink（左が子供F＝濃茶の丸い巻き毛・緑の上着、右が子供E＝茶髪の左右二つ結び・菫色の瞳・くすんだ桃色の服。外見だけを参照し、花を指すポーズと近景の構図は転写しない）`
- D・E・Fは周囲の花畑に残る3人で、イリスの前のA・B・Cの位置へ割り込まない。聞き取れる発話は追加しない。画像に見えない背面と足元も既存の服の意匠から自然につなぎ、別人の服色を借りない。全6人をイリスと同じ手描きの画風で統一し、髪型・服色・人数を固定する。

ペンダント：

- リファレンス: `@teardrop-pendant（小さな薄緑の雫石・銀の留め具・細い銀鎖だけを参照。卓上展示や白背景を転写しない）`
- 老イリスの首から下がる1個だけ。呼吸と風でわずかに揺れる。後半の寄りで一度だけ弱くキラッと反射する。反射そのものに音は付けない。首から外さず、鎖を引かず、手で石を握らない。最初から発光し続けない。

神殿・大樹と花の平原：

- リファレンス: `@env-epilogue-shrine70（三段の入口階段・屋根のない円形神殿・列柱・折れたアーチ・空の中央台座・根の形を参照。画像の俯瞰構図を転写せず、指定された側面や正面から描く）`
-…
````

**Prompt video** · seedance_2_5 · 8 dtk · elements+audio_ref+multi_shot · Elements: prop-crayon-drawing, caliburn, iris-child-sheet, env-sanctuary · lampiran: audio
````text
# クレヨンの落書き——ルラバイ 第6景 回想③後半

## 基本設定

全編を手描き2.5Dシネマティック・アニメーションの単一レイヤーで描く——キャラクターも背景も、輪郭線をほぼ持たない不透明なガッシュの色面と、浅い2段のセル影で構築する（実写化・3DCG化しない）。**記憶の画調**: 全体を白っぽい高キーへ寄せ、彩度は本編の6割、コントラストを落とし、画面の四隅がほのかに紙の余白へ溶ける。舞台は王国の聖堂の間——白い石の高い天井と尖頭アーチの窓、温白の光が斜めに差す広間。床に直径12mの銀白の円の結界（薄い水のような透明の幕が円筒に立つ）、その中の三段の壇に台座が3つ、それぞれの上に聖剣が柄を下・剣先を上にして約40cm浮いている。登場人物は7歳の幼いイリス一人。

主眼は「三本の前で、三本を描く子供」——約2秒・1.4秒・1.2秒・0.6秒・2.8秒の5カットを、説明ではなく気分として積む。カリバーンの柄越しに、結界の外の陽だまりに座って真剣に白い紙へクレヨンを走らせる小さな全身——その背後は聖堂の入口。紙の視点から見上げた、青いクレヨンを近づけてくる真剣な顔。青い剣を描く手元。静かに浮くカリバーン。そして、紙を持ってにっこり笑い、くるっと反転して描いた絵をこちらへ見せる顔——真ん中に楽しそうな女の子、左に赤い剣、右に青い剣と緑の剣。台詞はなく、鼻歌とクレヨンの音だけ。**画面の向き**: カメラは終始「剣の側」にいる——**画角に入る剣はカリバーン1本だけ**（結界の内側・中央の台座）。イリスは結界の外側・入口側の床に座って剣たちの方を向くので、剣の後ろから撮ればイリスはこちらを向き、**その背後には聖堂の入口（扉と列柱）が映る——イリスの奥に剣・台座・壇は絶対に映らない**。紙の位置から撮れば見下ろす顔と天井が映る。以後反転禁止。**カリバーンは全カットで、剣先を上・柄を下にして台座の真上に垂直に浮く**（横倒し・斜め・逆さ禁止）。**剣は光らない・喋らない**。

**動くもの（全カット必須・固定化禁止）**: 人物が止まっているカットでも、固定されるべきでないものは常に動く——①**髪**（おさげの先・前髪・後れ毛）と**衣装**（襟・袖・裾・リボン）は動きに一拍遅れて追従し、たえずわずかに揺れる。②窓の光の中の**埃の粒**はゆっくり漂う。③**クレヨンの粉**は紙の上で散り、手が払うと舞う。④3本の剣は一定のリズムでゆっくり上下に浮き沈みする。⑤人物は静止していても呼吸で肩と胸がわずかに上下し、瞬きをする。背景が静止画のように止まったまま人物だけが動く映像は禁止。各カットの本文で、その画角に映る動くものを必ず1つ以上名指しで動かす

## 主要被写体

幼いイリス：

- リファレンス: `@iris-child-sheet（三面図・表情集から顔・髪・衣装を参照。シート内の文字・枠線・白背景は転写しない。顔は表情集の描き方を正とする）`
- 身長115cm前後、7歳の小柄な体。薄いラベンダーグレーの髪を菫色のリボンでおさげ二本に結ぶ。薄い菫色の大きな瞳（中心に温かい金）、温かい象牙色の肌、頬にほのかな赤み。白い見習いの服に菫色の襟、裾にアイリスの刺繍、革のサンダル。右手首に赤・青・緑の三色の紐のブレスレット（手首に少し大きい）。右手の指先はクレヨンの粉で青と赤に少し汚れている
- リファレンス（音声）: `@irischildvoice_short（幼イリスの声質を定義。音声内の台詞内容は転写しない）`
- 声: 女の子。7歳の幼女らしい、とても高くあどけない声。この動画では**台詞なし**——描きながらの小さな鼻歌（言葉にならない・音程は適当・息まじり）と、末尾のうれしそうな短い笑い声（「えへへ」）だけ。声は乾いた近接収録で、エコー・リバーブは一切かけない
- 演技: Cut 1〜3 は**結界の幕のすぐ外側**（中には入れない・入らない）の陽だまりの床に**女の子座り**（両膝を折って横に流す）で座り、上体を前に倒して、床に置いた白い紙に**真剣な顔**でクレヨンを走らせる——眉をきゅっと寄せ、口を小さく結んだ集中の顔（舌は出さない）。右手に青いクレヨンを握りしめ（グーで握る子供の持ち方）、左手で紙の端を押さえる。Cut 5 は座ったまま上体を起こし、**完成した落書きを両手で胸の前に持って**——最初は**絵を自分の側に向けて眺め**（カメラには紙の白い裏面が見える）、**にっこり笑う**（目を細め、頬が上がり、歯が少し見える）。それから**紙をくるっと反転させ、描いた絵をカメラ（＝剣たち）へ向けて見せる**——両手で紙の左右を持ち、顔の横〜胸の高さで、絵の面がこちらに正対する。見せたまま、うれしそうな笑顔。立たない・泣かない・結界の中に入らない
- 全カットで菫色のリボンのおさげ二本・菫色の瞳・白い見習いの服と菫の襟・三色の紐のブレスレットを同一デザインに固定する

落書きとクレヨン（小道具）：

- リファレンス: `@prop-crayon-drawing（白い紙に描かれた幼イリスの落書きの正——真ん中に下手くそな女の子、左に赤い剣、右に青い剣と緑の剣。色のはみ出し・震える線・いびつな形をそのまま参照。紙の外の背景は転写しない）`
- 落書き: A4 ほどの厚手の白い紙に、クレヨンで描かれた**7歳の子供の絵**。真ん中に**女の子**——丸い顔に点の目と大きな三日月の口、頬に赤いぐるぐる、薄紫のぎざぎざの線でおさげ二本、白い服に菫色の襟のつもりの塗り、棒のような手足、**とても楽しそうな顔**。**左に赤い剣**（赤とオレンジではみ出す）、**右に青い剣と緑の剣**（青と緑のぎざぎざの細長い形に黄色い十字の柄）。剣は「細長い三角に十字」の子供の記号で、大きさが揃わず傾く。**色は輪郭からはみ出し、線は震え、形はいびつ**——けれど塗りは一生懸命で紙いっぱいに大きい。Cut 1・3 では**描きかけ**（女の子と赤い剣は塗り終わり、青い剣を描いている途中、緑の剣はまだ無い）、Cut 5 では**完成**（反転してこちらへ見せる面が `@prop-crayon-drawing` そのもの）。上手い絵・大人の絵・整った線画にしない
- クレヨン: 紙巻きの無い**剥き出しの無地のクレヨン**（ラベル・文字・ロゴ無し）、太さ1cm・長さ7cmほど、先が丸く減っている。赤・青・緑・白・黒・オレンジ・紫・ピンク・黄の9色前後を、紙の右横の床に**バラバラに転がして**並べる（箱無し）。イリスが握るのは**青**。使った色の粉が紙の周りに少し散っている

カリバーン（水の聖剣・中央の台座の上に浮く・喋らない・光らない）：

- リファレンス: `@caliburn（中央の台座の上に浮く細身の直剣——青みの銀の刃、中心を貫く水色の宝石線、非対称の巻き波の銀鍔、深青の柄、真珠の雫の柄頭）`
- 姿勢: 結界の内側、列の**中央**の台座の上に、柄を下・剣先を上にして約40cm浮き、**上下にふわふわとゆっくり浮き沈み**する（周期約3秒・振幅数cm）。何にも触れない。鞘はない。Cut 1 ではこの剣の**柄の真後ろ**にカメラを置き、手前に大きくぼやけた深青の柄と真珠の柄頭と巻き波の鍔、その奥にイリス。Cut 4 は結界の外側からの柄付近のクローズアップ——真珠の柄頭・深青の柄・巻き波の鍔・刃の根元の水色の宝石線を鮮明に
- 声: **この動画では喋らない・光らない**（真珠も宝石線も静か）。人の声（…
````

**Prompt video** · seedance_2_5 · 30 dtk · elements+start_frame+multi_shot · Elements: env-epilogue-tree70, teardrop-pendant, shot-12b-children-curly-pink, shot-12b-children-orange-pair, iris-elder-sheet, shot-12b-ending-child-order, env-epilogue-shrine70 · lampiran: start_image
````text
# 12-B 後半・風を見送り、物語をつなぐ

## 基本設定





全編を手描き2.5Dシネマティック・アニメーションの単一レイヤーで描く。人物も背景も不透明なガッシュの色面と整理された3段のセル影で統一し、子供だけ異なる画風にしない。六十年後の大樹の還り座。屋根のない円形神殿の南の入口に三段の階段があり、老イリスが腰掛けている。地平線まで豊かな緑と色とりどりの花畑が広がり、南には遠い海、左右には緑の山がある。風は葉・草花・髪・布の揺れとして伝わる。

登場人物は老イリス1人と子供A〜Fの6人、合計7人。駆け寄って会話するのはA・B・Cの3人で、D・E・Fは周囲の草地に残る。主眼は子供たちの日常の幸福と、風を通して静かに何かを感じ取るイリスの対比。BGMは無し。独白・ナレーションは生成しない。

神殿入口は南、大樹はその北。老イリスは南の入口階段に座って南の子供を見る。会話のカメラは人物軸の東側を基本とし、南側の正面ショットへは同じ半空間内で切り替える。神殿の東から西を見る真横の画では、大樹が右、入口と子供が左、イリスの体が左向き。左右反転や座る場所の変更はしない。

動くもの（全カット必須）：老イリスの前髪・後れ毛・三つ編みの先とショールが風に揺れる。子供の髪・袖・裾も揺れる。草と花は風に波打ち、葉と枝先が揺れて木漏れ日が動く。雲は流れ、海の反射は変わる。人物は自然に呼吸し瞬く。固定するのは大樹の幹・石造物・人物の同一性であり、画面を静止画にしない。

## 主要被写体

老イリス：

- リファレンス: `@iris-elder-sheet（今回の老いた顔・白銀の髪・三つ編み・衣装・皺・装飾を厳密に参照。白背景、複数ビュー、表情集の枠と文字は転写しない）`
- 温かな象牙色の肌、年齢相応の皺、薄い菫色の瞳。淡い紫を含む白銀の髪を本人の左肩へ一本に編み、金のリボンと紫の花飾りを付ける。若返らせない。
- 生成りの長いワンピース、薄紫の縁取りと模様のある紫のショール、深い藍の帯、茶の低い革靴。三色石のブローチと薄緑の雫石は別物。右手首の三色の紐も保持。衣服の細部は新しいシートを正とする。
- 声：高めで細く柔らかな年老いた女性の声。わずかな息と年齢の擦れ、明瞭で穏やかな言葉。誰にも分け隔てなく優しく、疑問の語尾を跳ね上げない。低い男性声、幼い少女声、長いエコーや震えすぎる声にしない。
- 演技：階段に腰掛け、骨盤と脚を動かさず、子供たちへ柔らかく微笑む。風を見送るときも立ち上がらない。後半の髪を耳へかける手は本人の左手、正面画でカメラから見て右側の手だけ。首だけを真後ろへ折らず、必要な範囲で肩をわずかに追従させて斜め上を見る。 風のカメラに追い越される瞬間、まっすぐ目を見開いてレンズを見つめ、目と口をわずかに開いてハッとする。その後は見上げるようなしぐさで上方へ遠ざかる同じカメラを見続け、足と骨盤は座った場所に残す。
- 全カットで顔・皺・瞳・片編み・ショール・首の雫石を同一デザインに固定。手指は各手5本で、増殖・融合・髪や衣服への貫通を起こさない。

子供A・子供B・子供C：

- リファレンス: `@shot-12b-children-orange-pair（右手前の橙髪・生成りの服が子供A。左奥は別人の子供Dで、Aを複製しない。外見のみを参照し、走るポーズや花畑の構図は転写しない）`
- リファレンス: `@shot-12b-ending-child-order（3人とイリスの相対配置を厳密に参照。イリスが右手前にいるこの画角では、子供は左からC＝金髪・青、A＝橙髪・生成り、B＝黒髪・オリーブ。前の場面からこの並びを保持し、別の子へ交換しない。開始フレームや固定カメラ構図としては使わない）`
- 子供A：橙色の短い髪、緑の瞳。生成りの身頃・杏色の袖、茶の腰紐、濃茶の短いズボン、茶の靴。声は明るく素直な高めの男児声。歯切れよく元気で、大人声・怒鳴り声・過度な赤ちゃん言葉にしない。
- 子供B：黒に近い濃茶の短い髪、緑の瞳。オリーブ色の身頃、生成りの袖、焦げ茶の帯、暗い短ズボン、黄土色の靴。声はAより少し高く丸い幼い声で、親しみ深く自然に話す。大人声や怒鳴り声にしない。巻き毛の緑服の子供Fとは別人。
- 子供C：金髪を低く結び、青い瞳、くすんだ青の長袖ワンピース。画像にない白い前掛けを足さない。声は澄んだ明るい女児声。大人声・低い声・長いエコーにしない。
- 3人はイリスの足元から少し離れた南の花畑で止まり、彼女を見上げる。並びの基準画像と同じ向きで見た順序は左からC・A・B。カメラが南側へ移れば投影上の左右は自然に変わるが、人物そのものを入れ替えたり鏡像化しない。既存プリビズに違う並びがあれば、この画像の配置を優先する。A・B・Cは全画像を通して同じ3人であり、重複させない。

子供D・子供E・子供F：

- 子供Dは橙髪の二人の画像の左奥。赤橙色の跳ねた短髪、緑の瞳、黄土色のベスト、生成りの袖。Aとは髪型・服を混ぜず、別人として保つ。
- リファレンス: `@shot-12b-children-curly-pink（左が子供F＝濃茶の丸い巻き毛・緑の上着、右が子供E＝茶髪の左右二つ結び・菫色の瞳・くすんだ桃色の服。外見だけを参照し、花を指すポーズと近景の構図は転写しない）`
- D・E・Fは周囲の花畑に残る3人で、イリスの前のA・B・Cの位置へ割り込まない。聞き取れる発話は追加しない。画像に見えない背面と足元も既存の服の意匠から自然につなぎ、別人の服色を借りない。全6人をイリスと同じ手描きの画風で統一し、髪型・服色・人数を固定する。

ペンダント：

- リファレンス: `@teardrop-pendant（小さな薄緑の雫石・銀の留め具・細い銀鎖だけを参照。卓上展示や白背景を転写しない）`
- 老イリスの首から下がる1個だけ。呼吸と風でわずかに揺れる。後半の寄りで一度だけ弱くキラッと反射する。反射そのものに音は付けない。首から外さず、鎖を引かず、手で石を握らない。最初から発光し続けない。

神殿・大樹と花の平原：

- リファレンス: `@env-epilogue-shrine70（三段の入口階段・屋根のない円形神殿・列柱・折れたアーチ・空の中央台座・根の形を参照。画像の俯瞰構図を転写せず、指定された側面や正面から描く）`
- リファレンス: `@env-epilogue-tree70（神殿よりはるかに大きな幹と緑の樹冠、花の平原、南の海、左右の山の関係を参照。終景以外へ俯瞰構図を強制しない）`
- 全程同じ場所。神殿は大樹の南側にあり、入口と階段も南。柱の数・段・アーチの欠損・台座の丸穴を維持。空の台座に何も追加しない。大自然は地平線へ連続し、突然の崖や高い海岸壁を作らない。
- 画面に読める文字・字幕・ロゴを描かない。

---

## 雰囲気と画質

### スタイル

ここでの2.5Dは、手描き2Dの前景・中景・遠景に視差と遠近感を与える表現だけを指す。人物にも背景にも3Dメッシュの外観を残さない。顔・手指・髪・衣服は自然な作画の輪郭と細部、樹木・岩・建築は有機的な筆致で描き、不透明なガッシュの色面と意図して描き分けたセル影で統一する。奥行きと動きは維持し、表面の三角形の面割りや角張った段階陰影へ置換しない。

人物と背景を同じ手描きの色面で統一する。顔・指・服の重なりには局所色の繊細な線を使う。10億円予算の劇場版アニメの終幕として、皺…
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
VARIABLE SCENE BLOCK

SCENE:
The sanctuary hall where the three holy swords rest, seen at the hour when their living lights glow softly: a quiet stone hall of a fantasy kingdom, the childhood refuge of a girl who talks to swords. No people present.

GEOGRAPHY AND TERRAIN:
Interior. A long rectangular hall of pale warm sandstone with a smooth flagstone floor. At the far end, a low raised dais of three broad steps.

STRUCTURES AND PROPS:
On the dais stand exactly three stone pedestals in a row, each holding one sword upright, point down in a carved socket: left, a massive near-black flamberge greatsword with a glowing crimson core and a ruby-set flame guard; center, a slender silver sword with a straight light-blue gem line down its center and a water-curl guard with a pearl pommel; right, a large silver greatsword with a long triangular blade, a dark green fuller, and a wing-feather guard set with green stones. Above each sword floats one soft round orb of light with no hard outline — red-gold over the left sword, clear blue over the center, green-white over the right — each about the size of a head, glowing gently. Tall narrow arched windows along one side wall; simple round columns; a few unlit brass candle stands; no furniture, no banners with text.

TIME, WEATHER, AND AIR:
Late afternoon, still air, faint warm dust haze in the window light.

LIGHT:
Warm high-key daylight falling in soft slanted shafts from the tall windows onto the dais; the three orbs add gentle local color to the pedestals and floor beneath them. Shadows lavender and warm gray, never black.

COLOR PALETTE:
Dominant warm sandstone ivory and cream; secondary pale gray floor, dusty blue window shadow; accents red-gold, clear blue, green-white for the three lights. Not allowed: pure black, saturated neon, stained-glass color riot.

COMPOSITION AND CAMERA:
Wide 16:9 eye-level shot from the middle of the hall looking straight at the dais, symmetrical, the three swords and their lights centered in the middle distance with open floor in the foreground where a small child could stand or kneel. Horizon at the pedestal base.

MOOD:
Serene, tender, secret, gently magical — a place of childhood friendsh…
````

**Prompt gambar (location)** · seedream_v5_pro
````text
VARIABLE CHARACTER BLOCK

CHARACTER:
Iris, a 17-year-old human girl, the kingdom's priestess who returns the holy swords to the land; a gentle non-combatant who alone hears the swords' voices. Petite, tender-hearted, quick to tears, with a quiet core of resolve.

FACE:
Softly rounded oval face. Large expressive eyes with a clear upper eyelid; irises pale wisteria violet with a thin warm gold ring around the pupil, faintly moist. Warm ivory skin, soft blush. Thin soft eyebrows sloping slightly down. Small nose; small closed mouth in a faint gentle smile. No markings. Age 17.

HAIR OR HEAD DESIGN:
Misty pale lavender-gray hair, waist-length, in one loose braid draped forward over her left shoulder. Softly parted bangs, a few short strands at the temples. Exactly one small cloth iris flower with an old-gold center tied at the braid's end.

BODY AND PROPORTIONS:
About 155 cm, slight and slender, roughly 6.5 heads tall. Narrow shoulders, slim arms, small delicate hands and feet. Posture slightly inward, shoulders gently drawn, weight on one foot. Mild stylization.

COSTUME:
Ankle-length ivory long-sleeved dress, thin old-gold embroidered band at the hem. Short hooded travel mantle in dusty iris violet ending above the hip, one small old-gold clasp at the chest. Wide deeper-violet fabric sash. Dark brown leather short boots with wrapped leggings. No harness, no straps across the chest.

ACCESSORIES:
Exactly one small old-gold pendant shaped like an iris petal on a thin cord at her throat; exactly one small brown leather pouch at the sash. Nothing else.

WEAPON OR PRIMARY PROP:
None. She carries no sword, no scabbard, no staff, no bag on her back. Empty-handed.

POSE AND COMPOSITION:
Full-body standing, three-quarter view facing slightly left, weight on the right foot, both hands loosely clasped in front of her waist, gaze to the viewer with a soft, slightly tired smile. Eye-level camera, full figure head to feet, centered.

COLOR PALETTE:
Dominant ivory and dusty iris violet; secondary pale lavender-gray hair, dark brown leather; accents old gold; shadows muted lavender and warm gray. Not allowed: pure black, saturated primaries, neon, bright red or bright blue on her…
````

### GIRLS / DEMONS (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@tambv/projects/girls-demons · pembuat @tambv (artist)
- Cerita: GIRLS / DEMONS is a 90s-inspired anime short about desire, trust and hidden darkness, blending romance, horror and neon-soaked nightlife
- Durasi film 7:47 · 468 generasi · 3812 kredit · 94 klip video · 374 gambar
- Model: Soul Cinematic 272, Seedance 2.0 75, GPT Image 2.5 52, GPT Image 2.0 25, Higgsfield Soul V2 20, Cinema Studio 4.0 15, Seedream 5.0 Pro 4, Seedance 2.5 3
- Kombinasi lampiran terbanyak: still_ref+video_ref 88%, still_ref 11%, still_ref+end_frame+video_ref 1% · gambar referensi per klip (tengah) 2 · Elements per klip (rata-rata) 0.0
- Folder: AUDIO/MUSIC (22), CHARACTERS (144), CLIPS (94), COVERS (58), PROPS (12), SCENARIOS (155), Watermarks (4)
- Judul bagian yang berulang di prompt: `EXACT 15-SECOND TIMELINE`, `ROMAJI`, `SOUND`, `STRICT HAND-DRAWN 2D JAPANESE ANIME`, `FINAL EMOTIONAL TARGET`, `CAMERA LANGUAGE`, `VISUAL STYLE`, `STYLE CONSTRAINTS`, `CONTINUITY`, `MEANING`

**Prompt video** · seedance_2_0 · 15 dtk · still_ref+video_ref · lampiran: image, image, image, video, video
````text
FINAL MASTER PROMPT — 15.00 SECONDS
“NO.”

SHADOW NETWORK → SELF-RECOGNITION → CENTRAL QUESTION → ACCEPTANCE → INK RETRACTS → FIRST HINT OF THE ROOFTOP MEMORY

NATIVE 4K — 16:9 — 24 FPS
STRICT HAND-DRAWN 2D JAPANESE ANIME
LATE 1990s / VERY EARLY 2000s
PSYCHOLOGICAL DRAMA / EXISTENTIAL MELANCHOLY / SELF-RECOGNITION / QUIET CATHARSIS

NO MUSIC.
ONLY WIND, ASH, CLOTH, BREATHING, SUBTLE INK-LIKE TEXTURES AND JAPANESE DIALOGUE.

NO TRIUMPHANT RESOLUTION.
NO MAGICAL HEALING.
THIS IS ONLY THE FIRST MOMENT OF TRUE ACCEPTANCE.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONTINUITY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

START EXACTLY FROM THE FINAL FRAME OF THE PREVIOUS SEQUENCE.

Same ASHEN LIMBO / endless gray valley.

The adult blond protagonist stands at the center of a large symbolic BLACK INK NETWORK spread across the pale-gray ground.

ADULT:

— tall, slim adult male
— messy blond hair
— amber-brown eyes
— dusty charcoal pinstripe suit
— white shirt dulled by ash
— loose burgundy tie
— dark trousers
— dusty black leather shoes
— tired, emotionally guarded expression
— slightly lowered shoulders

Several meters away stands his YOUNGER ADULT SELF, clearly age 18+:

— clean white university shirt
— sleeves rolled
— loose burgundy tie
— dark trousers
— black loafers
— messy youthful blond hair
— clear amber-brown eyes
— calm, open expression

Around the adult are approximately 4–6 ABSTRACT BLACK SHADOW SILHOUETTES created from the same ink network.

They remain almost completely still.

One thin black branch has just reached the adult’s shoe.

BEGIN FROM THIS EXACT IMAGE.

Do not repeat previous dialogue.
Do not repeat memories.
Do not reset the environment.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CORE IDEA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

For the first time, the adult protagonist stops seeing every dark symbol as something completely separate from himself.

He begins to understand that part of what he carries comes from:

fear,
pride,
avoidance,
emotional distance,
unresolved memories,
choices he made over time.

The message is NOT:

“Everything that happened was his fault.”

Some things genuinely happened TO him.

But his later choices belonged to him.

The emotional shift is:

FROM:

“Everything came from outside me.”

TO:

“Some of this also belongs to me.”

The younger self does not judge him.

He asks one simple question.

The adult finally answers honestly:

「……違う。」

“…No.”


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VISUAL STYLE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STRICT AUTHENTIC HAND-DRAWN 2D ANIME.

1997–2002 psychological OVA / theatrical anime feeling.

24 FPS master.

Character animation mostly ON 2s / 3s.

Approximately 8–12 meaningful drawings per second maximum.

Use:

— strong held poses
— minimal in-betweens
— restrained facial animation
— subtle line boil
— slight cel jitter
— hand-painted backgrounds
— multiplane parallax
— optical push-ins
— hard cuts
— 1–2 frame inserts
— graphic shadow transitions

No modern glossy look.

No overly smooth interpolation.

The black ink movement must also feel hand-drawn:

pattern A
→ HOLD
→ smaller pattern B
→ HOLD
→ branch retracts
→ HOLD.

Never fluid simulation.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
ASHEN LI…
````

**Prompt video** · seedance_2_0 · 15 dtk · still_ref+video_ref+multi_shot · lampiran: image, image, image, video, video
````text
FINAL MASTER PROMPT — 15.00 SECONDS
“THE SHADOWS WERE NEVER SEPARATE”

BLACK STAINS CONNECT → FAMILIAR SHAPES EMERGE → HIS OWN IMAGE APPEARS WITHIN THEM → YOUNGER SELF ASKS THE CENTRAL QUESTION

NATIVE 4K — 16:9 — 24 FPS
STRICT HAND-DRAWN 2D JAPANESE ANIME
LATE 1990s / VERY EARLY 2000s
PSYCHOLOGICAL DRAMA / EXISTENTIAL MELANCHOLY / SELF-CONFRONTATION

NO MUSIC.
ONLY WIND, ASH, CLOTH, BREATHING, DRY INK TEXTURES AND ONE QUIET JAPANESE LINE.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CONTINUITY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

START EXACTLY FROM THE FINAL FRAME OF THE PREVIOUS SEQUENCE.

Same ASHEN LIMBO / endless gray valley.

The adult blond protagonist stands near center-left:

— tall, slim adult male
— messy warm blond hair
— amber-brown eyes
— dusty charcoal pinstripe suit
— wrinkled jacket
— white shirt muted by ash
— collar partly open
— loose burgundy tie
— dark trousers
— dusty black leather shoes
— tired, emotionally guarded expression

Several meters away stands his YOUNGER ADULT SELF, clearly age 18+:

— clean white university shirt
— sleeves rolled
— loose burgundy tie
— dark trousers
— black loafers
— messy youthful blond hair
— clear amber-brown eyes
— calmer, more open expression

At the adult’s feet:

a large BLACK INK-LIKE STAIN.

Several branches already extend through the pale-gray ground.

Other isolated black patches exist farther away.

The previous shot ended with ONE branch beginning to reach another stain.

BEGIN FROM THAT EXACT MOVEMENT.

Do not repeat previous memories.
Do not repeat previous dialogue.
Do not reset the environment.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CORE IDEA
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This is the visual revelation.

Throughout the story, the protagonist treated the recurring dark figures as something completely separate from himself.

Now he begins to understand that these forms are connected to:

fear,
pride,
avoidance,
emotional distance,
unresolved memories,
repeated choices,
his tendency to push people away.

Do NOT explain this literally.

Do NOT say everything was imagined.

The shadow forms may still be real inside the film’s universe.

Keep the ambiguity.

The important realization is:

THEY RESPOND TO WHAT HE CARRIES WITHIN HIM.

The black marks from the previous sequence begin connecting.

Their shapes slowly become familiar.

And for brief frames, the adult sees traces of HIMSELF inside them.


━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VISUAL STYLE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STRICT authentic hand-drawn 2D anime.

Production feel:
1997–2002 serious psychological OVA / theatrical animation.

24fps master.

Character and shadow-form animation mostly ON 2s / 3s.

Approximately 8–12 meaningful drawings per second maximum.

Use:

— strong held drawings
— limited in-betweens
— graphic silhouette changes
— abrupt key-pose transitions
— slight line boil
— subtle cel-registration instability
— painterly backgrounds
— multiplane parallax
— optical push-ins
— hard cuts
— 2-frame inserts
— hand-drawn black brush shapes

VERY IMPORTANT:

The black material must NOT behave like modern fluid simulation.

Animate it in discrete stages:

shape A
→ HOLD
→ shape B
→ HOLD
→ sudden extension
→ HOLD.
…
````

**Prompt video** · seedance_2_0 · 15 dtk · still_ref · lampiran: image
````text
15s opening scene, hyper-emotional melancholic anime intro
Create a 15-second opening sequence in a hand-drawn 2D anime style, inspired by the emotional tone of 90s / early 2000s psychological anime, with a melancholic, mature, cinematic feeling. The animation must feel frame-by-frame and slightly choppy, never too fluid, never glossy modern anime, and absolutely no 3D, no CGI, no plastic look. The movement should come mainly from the camera language, lensing, focus shifts, parallax, drifting light, atmospheric particles and layered backgrounds, just like classic anime where the image breathes through cinematography more than through over-animation.
Visual style: moody nocturnal Tokyo, emotional loneliness, urban melancholy, subtle noir romance, greenish Wong Kar-wai-inspired lighting, soft neon spill, sodium streetlights, fluorescent reflections, damp streets, deep shadows, creamy bokeh, strong depth of field, soft halation, slight film grain, atmospheric haze, occasional foreground blur, delicate bloom on highlights, and a nostalgic hand-painted cel anime feeling. The protagonist is the same blond young man from the reference character sheet: elegant, slim, beautiful but emotionally distant, wearing his black pinstripe suit, white shirt and dark red tie. Keep his face consistent with the reference.
The entire scene should feel like the emotional opening of a tragic anime film. It must create instant empathy and sadness. He is walking alone through Tokyo at night, emotionally numb, speaking quietly in Japanese as if confessing his thoughts to himself. His delivery must feel low, intimate, tired, wounded, almost whispering. No music at all. Only ambient sound design: distant traffic, city hum, soft footsteps, faraway train rumble, light wind, faint neon buzz, occasional pedestrian crossing beep, fabric movement, breath.
Dialogue (Japanese, with dramatic pauses and lipsync)
He says, slowly and emotionally:
「あの日からずっと、何かに引きずられている気がする……
心に、深く刺さったままの棘みたいに。
もう……前の俺には戻れない。
もし時間を巻き戻せたなら……。」
The pauses are extremely important. He should not rush. Let the silence hurt.
Shot structure / timeline
0.0s – 2.5s
Start with a very cinematic extreme close-up side profile of the blond protagonist walking through Tokyo at night. Frame him from the cheekbone, eye, nose and lips area in profile. The background is a sea of out-of-focus green, cyan and dirty yellow city lights. His expression is hollow and melancholic. Tiny movements only: hair slightly moving, blinking, breath, soft parallax from walking. Begin the first line here. Rack focus from blurred neon foreground to his eye.
2.5s – 5.0s
Cut to a low-angle medium tracking shot as he walks alone under neon signs and street lamps. Wet pavement reflecting greenish light. Slight handheld anime-camera feeling, but elegant. People pass as blurred silhouettes in foreground. He feels isolated even in the city crowd. Continue the second line. His coat and tie move subtly with his steps.
5.0s – 7.5s
Go into detail shots: his polished shoes stepping through reflected neon, his hand in his pocket tightening slightly, the knot of his tie, a profile close-up of his eye looking down. Use strong depth of field and layered f…
````

**Prompt gambar (character sheet)** · soul_cinematic
````text
Create a highly detailed professional 2D ANIME CHARACTER MODEL SHEET / CHARACTER TURNAROUND using the PROVIDED REAL PORTRAIT as the strict facial identity, hairstyle, facial-proportion and physical-reference source.

The final character must unmistakably be the SAME young man from the provided portrait, translated faithfully into the exact raw hand-drawn anime visual language of the supplied anime references.

DO NOT redesign his identity.
DO NOT turn him into a generic anime boy.
DO NOT substantially change his face shape, nose, eyes, eyebrows, lips, jaw, hairline, hairstyle or overall proportions.
The goal is to interpret the real young man as if he had originally been designed and animated inside this specific gritty independent anime universe.

────────────────────────────────
CHARACTER IDENTITY — FACE
────────────────────────────────

Young adult male, early-to-mid twenties.

Preserve the recognizable proportions of the photographed face:

— elongated slim oval face
— relatively narrow facial width
— subtly prominent cheekbones
— lean cheeks, not round or childish
— narrow lower face
— defined but elegant jaw rather than an exaggerated square superhero jaw
— moderately pointed chin
— long straight-to-slightly-convex narrow nose
— clearly defined nasal bridge
— realistic nose length preserved from the reference
— naturally full but restrained lips
— slightly fuller lower lip
— long almond-shaped eyes
— slightly heavy / relaxed upper eyelids
— mature gaze rather than cute manga eyes
— thick dark eyebrows with a mostly straight natural shape
— eyebrows positioned fairly close to the eyes
— subtle natural under-eye definition translated into 2D linework
— ears proportional and understated
— clean-shaven / extremely subtle natural facial definition only

Avoid beautifying the character into an idealized bishōnen archetype.

He should still retain the slightly unusual, elegant, elongated facial geometry visible in the real reference.

Anime adaptation should simplify the anatomy without losing identity.

────────────────────────────────
HAIR — EXTREMELY IMPORTANT
────────────────────────────────

Preserve the EXACT overall hairstyle concept visible in the portrai…
````

**Prompt gambar (location)** · soul_cinematic
````text
Create a WIDE CINEMATIC ESTABLISHING SHOT of an opulent underground CASINO at night, rendered in the EXACT SAME RAW 2D HAND-DRAWN ANIME VISUAL LANGUAGE as the supplied reference images.

THIS IMAGE IS PURELY AN ENVIRONMENT / ATMOSPHERE SHOT.

DO NOT INCLUDE THE MAIN PROTAGONISTS.
DO NOT CREATE A HERO CHARACTER IN THE FOREGROUND.
The casino itself, its crowd, lighting and decadent atmosphere are the subject.

Every visible person is clearly an ADULT, approximately mid-20s to 50s.

────────────────────────────────
CORE SCENE
────────────────────────────────

A large, expensive, slightly sinister private casino packed with people.

The room feels exclusive, decadent and somewhat dangerous rather than like a bright commercial Las Vegas casino.

It should look like a place where wealthy businessmen, criminals, models, socialites and powerful people spend money late at night.

The casino is crowded but visually organized.

Multiple blackjack and roulette tables extend through the room.

Groups of attractive adult women circulate around the tables and lounge areas.

Several wealthy businessmen are gambling, drinking, talking privately or watching the tables.

The atmosphere should immediately communicate:

MONEY,
SEX APPEAL,
POWER,
EXCESS,
NIGHTLIFE,
UNDERGROUND LUXURY,
and subtle danger.

────────────────────────────────
ADULT WOMEN — IMPORTANT
────────────────────────────────

Fill the casino with many exceptionally attractive ADULT women, all obviously in their twenties or older.

They have a glamorous / alternative / nightlife aesthetic.

They should be sexy and dressed in revealing but fashionable nightclub / casino outfits.

Examples distributed naturally throughout the scene:

— tiny fitted black dresses
— short red cocktail dresses
— cropped tops with exposed midriff
— mini skirts
— fitted low-rise shorts
— leather skirts
— elegant corset-inspired tops
— fitted sleeveless tops
— thigh-high boots
— heels
— black stockings
— cropped leather jackets
— small evening dresses
— sleek monochrome clubwear

Tastefully provocative rather than explicit.

Visible:
bare legs,
shoulders,
midriffs,
backs,
waists,
necklines.

NO NUDITY.
NO EXPOSED NIPPLES.
NO TRANSPARENT CLOTH…
````

### The Elevator (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@curious_media/projects/the-elevator · pembuat @curious_media (AI Ads Strategist and Filmmaker)
- Cerita: A man's elevator ride spirals through nine increasingly surreal floors, each one pulling him closer to a reckoning he can't see coming.
- Durasi film 9:05 · 1948 generasi · 14646 kredit · 131 klip video · 2041 gambar
- Model: Nano Banana Pro 575, Cinematic Studio Soul Location 351, Soul Cinematic 298, Seedream 5.0 Pro 276, Cinematic Studio Soul Cast 212, Seedance 2.5 123, Higgsfield Soul V2 24, GPT Image 2.0 22
- Kombinasi lampiran terbanyak: elements 89%, start_frame+video_ref+video_edit 6%, video_ref 3%, elements+still_ref 2%, elements+video_ref 1% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 4.5
- Elements (90): `man-basement` (character, 266×), `higgsfield_watermark` (prop, 92×), `loc_flr7_whitevoid` (prop, 81×), `loc_elevator_interior` (environment, 74×), `signage` (prop, 49×), `char_flr2_samurai` (character, 44×), `loc_elevator_interior_panelframe` (environment, 43×), `prop_elevator_buttons` (prop, 41×), `loc_flr2_shrine_anglea` (environment_ip_verified, 33×), `loc_flr2_shrine_angleb` (environment, 32×), `char_flr4_guardian_main` (character, 28×), `elevator-basement` (environment, 27×), `char_flr8_woman` (character, 26×), `creature_behemoth` (character, 24×)
- Folder: BASEMENT (321), CHARACTERS (147), Cover (40), FLOOR 1 (181), FLOOR 2 (267), FLOOR 3 (87), FLOOR 4-6 (274), FLOOR 7 (26), FLOOR 8 (83), FLOOR 9 (44), HOSPITAL (50), INTRO RACING (187), Music (67), TITLE (130), Watermarks (4)
- Judul bagian yang berulang di prompt: `OPTICS`, `ACTION TIMING`, `ASSETS`, `GEOMETRY MAP`

**Prompt video** · seedance_2_5 · 17 dtk · elements+multi_shot · Elements: loc_elevator_interior, man-basement, loc_flr7_whitevoid_scale, loc_flr7_whitevoid
````text
3 shots. Total 15 seconds — shot 1 runs 0.0–5.0s, shot 2 runs 5.0–10.0s, shot 3 runs 10.0–15.0s. Hard cuts between shots, no transitions, no dissolves. All footage real-time, no slow motion, no overcranking, no ramping, no speed change anywhere. Cuts fall between complete lines and never inside a spoken word.

Style: 8K, photorealism, real organic film grain and halation, high dynamic range, shot on large-format film. NOT a 3D render, NOT a game engine, NOT a game-cutscene aesthetic, NOT a cartoon, NOT anime cel-shading.

Operating style: restrained large-format realism, quiet observational coverage, patient held frames, minimal camera movement, enormous negative space contrasted against intimate human reaction, photochemical rendition. The scene becomes progressively more focused on the Man without ever losing the spatial emptiness around him.

Texture: the white plane remains matte and non-reflective with only microscopic surface information immediately beneath physical contact. Brushed stainless steel on the distant elevator remains tactile and real. Organic film grain, no digital gloss, no plastic sheen.

Skin: pore-level realism, visible pores, fine vellus hair, natural asymmetry, natural facial modelling, no smoothing, no retouching.

Technical: 8K, real-time 24fps, true 180-degree shutter with a real 1/48 second exposure on every frame, genuine photographic motion blur, each frame blending smoothly into the next. Smooth stable motion, no flicker, no warping, no morphing, no frame interpolation, no frame blending, no ghosting, no double-imaging, no high-shutter video crispness.

NO ON-SCREEN TEXT — CRITICAL: no on-screen text of any kind anywhere in frame at any point. No captions, no subtitles, no burned-in dialogue, no auto-captions, no karaoke text, no lower thirds, no titles, no title cards, no credits, no watermarks, no logos, no timecode, no UI overlays, no social-media overlays, no interface elements, no Chinese characters, no Korean characters. The frame is clean of all overlay graphics from first frame to last.

THE SCRIPT — CRITICAL: these are the only words spoken in this sequence. Nothing improvised, added, paraphrased or skipped.

@man-basement: "Hello?"

@voice_MOTHER: "You're doing so good. Better than you know."

@man-basement: "Who are you?"

@voice_MOTHER: "I'm right here. I'm not going anywhere."

@man-basement: "You can't hear me, can you?"

The Man speaks naturally and quietly, beginning cautious and exploratory, then becoming more direct as he realizes the replies are unrelated to his questions. The unseen female voice is warm, intimate, affectionate and unhurried. She never reacts to his words and never changes delivery because of anything he says.

THE DISCONNECT — CRITICAL: this must never play as an actual conversation. The unseen female voice cannot hear the Man. Her lines happen independently and only coincidentally sound emotionally relevant. She never pauses because he speaks, never acknowledges a question, never changes tone in reaction to him and never directly answers him. By the final line, the Man recognizes the pattern.

THE VOICE HAS NO SOURCE — CRITICAL: @voice_MOTHER i…
````

**Prompt video** · seedance_2_5 · 21 dtk · elements+multi_shot · Elements: loc_elevator_interior, man-basement, prop_elevator_buttons_flr7, loc_flr7_whitevoid_scale, loc_flr7_whitevoid
````text
5 shots. Total 20.5 seconds — shot 1 runs 0.0–1.5s, shot 2 runs 1.5–8.0s, shot 3 runs 8.0–11.0s, shot 4 runs 11.0–15.5s, shot 5 runs 15.5–20.5s. Hard cuts between all shots, no transitions, no dissolves. All shots real-time, no slow motion, no overcranking, no ramping, no speed change anywhere in this sequence.

Style: 8K, photorealism, real organic film grain and halation, high dynamic range, shot on large-format film. NOT a 3D render, NOT a game engine, NOT a game-cutscene aesthetic, NOT a cartoon.

Operating style: large-scale realism with restrained, patient camera work, tactile textures, shallow depth of field on the face, documentary framing, photochemical look.

Texture: matte non-reflective surfaces, brushed steel and pale terrazzo in the elevator, a seamless matte-white surface in the void, organic 65mm film grain, no digital gloss, no plastic sheen.

Skin: pore-level realism — visible pores, fine vellus hair, natural asymmetry, no smoothing, no retouching.

Technical: 8K, real-time 24fps, true 180-degree shutter with a real 1/48 second exposure on every frame, genuine photographic motion blur, each frame blending smoothly into the next. Smooth stable motion, no flicker, no warping, no morphing, no frame interpolation, no frame blending, no ghosting, no double-imaging, no high-shutter video crispness.

NO ON-SCREEN TEXT — CRITICAL: no on-screen text of any kind anywhere in frame at any point. No captions, no subtitles, no burned-in dialogue, no auto-captions, no karaoke text, no lower thirds, no titles, no title cards, no credits, no watermarks, no logos, no timecode, no UI overlays, no social-media overlays, no interface elements, no Chinese characters, no Korean characters. The frame is clean of all overlay graphics from first frame to last.

THE SCRIPT — CRITICAL: these are the only words spoken in this entire sequence, and nothing is spoken at any other point. Nothing improvised, added, paraphrased or skipped.
MAN, inside the elevator, deadpan and worn: "They really ran out of ideas up here."
(several seconds of near-total silence — nobody speaks)
VOICE, unseen, warm and unhurried: "Hey. Hey, you... I know. It's a lot right now."
The man speaks his one line naturally in his own deadpan register, his mouth forming every word. The Voice is heard only — never seen, no mouth, no face, no body anywhere in frame — and her words arrive with no visible source. Outside these two lines: footsteps, breath, and the faint warm static bloom that precedes her, nothing else spoken by anyone.

THE TONE — CRITICAL: this plays as dry comedy-thriller wonder, never horror. The reveal lands as deadpan absurdity, not dread — his face shows tired disbelief and mild irritation at his own bad luck, the exact register of a man rolling his eyes at one more inconvenience, not a man afraid. The stillness before the Voice is curious and open, not tense or braced. When the Voice speaks, her warmth is immediate and comforting, and his freeze reads as arrested attention, not fear. Bright, even, shadowless light throughout keeps the space reading as strange and clean, not sinister.

THE GEOMETRY — CRITICAL: the void has no boundary anywhere i…
````

**Prompt video** · seedance_2_5 · 5 dtk · video_ref+multi_shot · lampiran: video
````text
3 shots. Total 4 seconds. Shot 1 runs 0.0–1.1s, shot 2 runs 1.1–3.0s, shot 3 runs 3.0–4.0s. Hard cuts between them, no transitions, no dissolves. All shots real-time, no slow motion, no overcranking, no ramping, no speed change anywhere in this sequence.

Style: 8K, photorealism, real organic film grain and halation, high dynamic range, shot on large-format film. NOT a 3D render, NOT a game engine, NOT a game-cutscene aesthetic, NOT a cartoon.
Operating style: large-scale realism, in-camera feel, tactile brushed-metal textures, shallow depth of field on the subject, photochemical look.
Texture: matte brushed stainless steel with fine linear grain, lived-in fingerprint haze near the buttons, worn grey speckled floor, no digital gloss, no plastic sheen.
Skin: pore-level realism, visible pores, fine vellus hair, natural asymmetry, no smoothing, no retouching.
Technical: 8K, real-time 24fps, true 180-degree shutter with a real 1/48 second exposure on every frame, genuine photographic motion blur, each frame blending smoothly into the next. Smooth stable motion, no flicker, no warping, no morphing, no frame interpolation, no frame blending, no ghosting, no double-imaging, no high-shutter video crispness.

NO ON-SCREEN TEXT — CRITICAL: no on-screen text of any kind anywhere in frame at any point. No captions, no subtitles, no lower thirds, no titles, no title cards, no credits, no watermarks, no logos, no festival laurels, no timecode, no UI overlays, no interface elements, no Chinese characters, no Korean characters. The frame is clean of all overlay graphics from first frame to last.

THE BUTTON IS 3 — CRITICAL: in shot 2 the hand presses the button engraved "3" and ONLY the button engraved "3". The "3" button sits in the vertical column between the "2" button below it and the "4" button above it, fourth from the bottom counting the "0" button as first. The fingertip lands dead centre on "3". The moment it is pressed, the ring around "3" lights up warm amber-orange and STAYS LIT through the end of shot 2. The "0" button stays completely UNLIT, dark and matte, for the entire shot. Buttons "1", "2", "4", "5", "6", "7", "8" and "9" stay unlit for the entire shot. Exactly one button glows at the end of shot 2: "3".

THE DISPLAY STAYS AT 2 — CRITICAL: the orange segmented digital display at the top of the panel reads "2" from the first frame of shot 2 to the last frame of shot 2. It never reads "0", never changes, never flickers, never counts up, never shows "3". The man is on the second floor and the elevator has not moved yet. Only the button light changes, never the floor display.

THE REFERENCE IS THE EDIT BASE — CRITICAL: shot 1 and shot 3 match @Video 1 exactly in framing, blocking, performance, timing and light. Shot 2 matches @Video 1 exactly in camera, framing, lens, light and hand path, with only two changes: the display reads "2" for the whole shot, and the finger presses and lights "3" instead of "0".

Assets:
@Video 1 = the sequence reference. The elevator: long cabin of brushed stainless steel wall panels with a steel handrail running along both side walls, grey speckled floor, a flush ceiling light panel, doors open at …
````

**Prompt gambar (character sheet)** · soul_cinematic
````text
Isolated turnaround reference, three panels on a plain neutral grey backdrop: front 3/4, straight side profile, rear 3/4. Generic common 90s four-door family sedan silhouette — boxy, rounded edges typical of early-to-mid 90s mass-market cars, no badging or brand-identifying details, chrome bumper and trim, factory steel wheels with plain hubcaps. Solid red paint, factory gloss, minor realistic wear (light dust, one small door ding) rather than showroom-perfect. Even neutral studio lighting to preserve real shadow and depth under the wheel wells and bumper — avoid flat, shadowless lighting on this one so the model reads it as a real dimensional object rather than a flat cutout.
````

**Prompt gambar (location)** · text2image_soul_v2
````text
A hyper-realistic, extreme close-up, front-facing portrait captures a working-class man in his early-30s with direct eye contact and a neutral, relaxed expression. The subject's facial structure is defined by a strong and slightly prominent brow ridge, a nose featuring a subtle old break with faint asymmetry, a square, defined jawline with a slight, natural underbite, deep-set dark brown eyes, and thick, straight dark eyebrows. His face presents faint permanent creases both at the outer eyes and on the forehead, suggesting many years of outdoor or manual labor. The skin's appearance offers realistic textural details—visible pores, mild weathering, and fine wrinkles with no digital smoothing or airbrushing. The hairstyle is functional and simple, cut short with a 90s-style working man’s side part, appearing clean and unstyled with a matte finish and no hair product shine present. The entire portrait is set against a seamless, neutral grey studio background devoid of props, environmental context, or distractions. Lighting is even, soft, and shadowless from either side, providing flattering, gentle illumination without harsh contrast or specular highlights. The color palette emphasizes natural skin tones, various shades of brown in the hair and eyes, and the cool, neutral grey of the backdrop. Taken head-on at eye-level with a locked-off camera, using a 50mm-equivalent lens for natural portrait compression (no wide-angle distortion), and captured in digital photorealism at 8K with precise sharp focus on the subject’s gaze and skin texture. The mood is matter-of-fact, honest, and direct, conveying subtle dignity.
````

### HUNGER (Global Film Festival, Honorable mention · $10,000)

- Proyek: https://higgsfield.ai/@sssacccade/projects/hunger-ai-short-film · pembuat @sssacccade (AI-powered film production studio)
- Cerita: A surreal short film about hyperconsumption. As Lora keeps buying, Yoki feeds on what she discards — growing larger and hungrier.
- Durasi film 4:03 · 427 generasi · 3146 kredit · 207 klip video · 220 gambar
- Model: Seedance 2.5 207, Seedream 5.0 Pro 186, Nano Banana Pro Unlimited 24, Nano Banana Pro 7, Seedream 4.5 2, Cinematic Studio Soul Cast 1
- Kombinasi lampiran terbanyak: elements 56%, elements+video_ref 27%, elements+still_ref 10%, elements+still_ref+video_ref 3%, video_ref 2% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 3.2
- Elements (41): `char_lora_v2` (character, 97×), `char_yoki_v1` (character, 80×), `loc_flat_v1` (environment, 76×), `lora_v1` (character, 66×), `char_yoki_v3` (character, 52×), `char_yoki_v2` (character, 49×), `char_yoki_v4` (character, 43×), `lora_v3` (character, 38×), `loc_shop` (environment, 37×), `loc_zakhlamlennaya-faza-iz-kukhni` (environment, 35×), `loc_street` (environment, 32×), `loc_flat-empty` (environment, 31×), `vkhodnaya-dver` (environment, 28×), `prop_rekvizit` (prop, 28×)
- Folder: _AUDIO (73), generated audio files (68), misc (59), music (9), mix (1), stems (3), _CAST (13), _LOCATIONS (20), _POSTER (2), _SCENES (33), _SCRIPT (1), _TESTS (25), Watermarks (4)
- Judul bagian yang berulang di prompt: `ELEMENT MAP`, `HARD CONSTRAINTS`, `ACTION / TIMELINE`, `FOCUS / OPTICS`, `CRITICAL`, `LIGHTING`, `CAMERA BEHAVIOR`, `SCENE FUNCTION`, `SHOT SIZE / CAMERA POSITION`, `SOUND / AUDIO`

**Prompt video** · seedance_2_5 · 12 dtk · elements · Elements: 8, vkhodnaya-dver, char_lora_v2, 7, loc_hall, char_yoki_v1
````text
Seedance 2.5, 12 seconds, horizontal 16:9, 24 fps, hyperrealistic live-action documentary footage, one continuous locked-off shot.

ELEMENT MAP:

Use @char_lora_v2 as the EXACT and ONLY Lora identity and wardrobe reference.

Preserve exactly:
her identity,
face,
hair,
hairstyle,
body proportions,
green jacket,
red top,
metallic silver skirt layer,
black trousers with red stripe,
red socks,
black shoes,
burgundy crossbody bag.

Do NOT redesign her.
Do NOT change her outfit.
Do NOT mix her with any other Lora Element.

Use @char_yoki_v1 as the EXACT and ONLY Yoki reference.

CRITICAL:
This is SMALL STAGE-1 YOKI only.

Preserve his exact:
identity,
anatomy,
face,
body proportions,
surface,
and small scale.

Yoki is approximately 35–45 cm tall.

Exactly ONE Yoki exists in the shot.

No other Yoki stages.
No duplicate Yoki.
No morphing.
No growth.

Use @loc_hall as the EXACT PRIMARY LOCATION AND SPATIAL GEOGRAPHY reference.

Use @vkhodnaya-dver only as SECONDARY continuity reference for Lora’s apartment entrance / door geometry.

--------------------------------------------------
DOOR GEOMETRY — ABSOLUTE PRIORITY
--------------------------------------------------

Preserve the apartment door as a normal hinged residential door.

CRITICAL:

The HINGE SIDE is the FIXED PIVOT SIDE.

The HANDLE / LOCK SIDE is the MOVING EDGE.

When Lora opens the door:

the edge with the HANDLE and LOCK moves first,
swinging away from the closed position.

The HINGE SIDE remains attached to the frame and acts only as the pivot axis.

The door must NOT begin opening from the hinge side.

The hinge side must NOT detach, slide, or move outward.

Correct physical logic:

FIXED HINGE SIDE
+
MOVING HANDLE / LOCK EDGE
+
DOOR ROTATES AROUND HINGES.

The lock and handle remain on the same moving edge throughout the shot.

Do NOT mirror the door geometry during motion.

Do NOT swap hinge side and handle side.

Do NOT reverse the door after it begins opening.

DO NOT make the door slide.

DO NOT make both sides move.

--------------------------------------------------
NO DOOR CLOSER
--------------------------------------------------

ABSOLUTE PRIORITY:

There is NO metal door closer mounted at the top of the apartment door.

NO hydraulic closer.

NO articulated metal arm.

NO metal box above the door.

NO automatic closing mechanism.

NO commercial-door hardware.

The top portion of the door is clean and plain.

The apartment entrance should look like an ordinary residential door,
not an office,
shop,
hotel,
or institutional fire door.

--------------------------------------------------
SHOPPING CONTINUITY
--------------------------------------------------

Lora has just returned from her first shopping sequence.

She carries approximately 2–3 modest purchases.

Use @8 and @7 if needed only for shopping continuity.

This is still EARLY consumption.

Do NOT overload her with bags.

--------------------------------------------------
ABSOLUTE CAMERA RULE
--------------------------------------------------

ONE SINGLE FIXED CAMERA POSITION FOR THE ENTIRE SHOT.

The camera is mounted HIGH in one corner of the corridor,
like a building surveillance camera observing the hallway.

Camera…
````

**Prompt video** · seedance_2_5 · 6 dtk · elements+video_ref · Elements: loc_flat_v1, char_yoki_v2, lora_v4, kvartira-ot-pola-zakhlamlennaya, kvartira-ot-pola · lampiran: video
````text
Seedance 2.5, 6 seconds, horizontal 16:9, 24 fps, hyperrealistic live-action early-digital documentary footage, one continuous shot.

NO KEYFRAMES.

This is PART 2 of a four-part circular passage-of-time sequence.

The final edit will connect this clip with Circle 1 and Circle 3 so that all four circles feel like one continuous time-passage camera movement.

---

## ELEMENT MAP

Use @lora_v4 as the EXACT and ONLY Lora reference.

Preserve:
her exact identity,
face,
hair,
hairstyle,
body proportions,
wardrobe,
shoes,
accessories,
and styling already contained in the Element.

Do NOT redesign Lora.
Do NOT mix her with other Lora Elements.

Exactly ONE Lora exists.

---

Use @char_yoki_v2 as the ONLY Yoki reference.

CRITICAL:

Use @char_yoki_v2 for YOKI IDENTITY ONLY.

Preserve:
the same recognizable Yoki,
same species,
same face identity,
same ears,
same dark surface,
same overall visual character.

IMPORTANT:
In this Circle 2 shot, Yoki must be an INTERMEDIATE TRANSITIONAL FORM BETWEEN STAGE 2 AND STAGE 3.

He must remain unmistakably the SAME Yoki,
but his body must now be visibly larger and fuller than stage 2,
while still clearly smaller and less extreme than full stage 3.

Exactly ONE Yoki exists.

Do NOT use any other Yoki stage.
Do NOT duplicate Yoki.

---

## LOCATION

Use @kvartira-ot-pola as the EXACT PRIMARY apartment geography and camera-axis reference.

Use @loc_flat_v1 and @kvartira-ot-pola-zakhlamlennaya only as SECONDARY continuity references for the same apartment world, clutter logic, and consumer-object accumulation.

CRITICAL:

Preserve the exact same apartment geography as Circle 1:

same walls,
same kitchenette,
same window,
same door positions,
same sofa,
same low table,
same room proportions.

Do NOT redesign the apartment.

This is the SAME apartment on another day.

The only difference is that there are now more purchases and more clutter than in Circle 1.

Do NOT generate the final heavily cluttered apartment yet.

---

## SCENE FUNCTION

This is the SECOND cycle of the repeated unpacking ritual.

Another day has passed.

Lora is again sitting / crouching in the same unpacking area.

She opens another purchase,
removes the object,
briefly looks at it,
puts it aside,
and discards the packaging.

Yoki again eats the discarded packaging.

But now two things must be clearly visible:

1. the apartment contains more accumulated purchases than before
2. Yoki is visibly larger and fuller than before

This is still a functioning symbiosis:

Lora gets the objects.
Yoki gets the packaging.

Nothing is aggressive yet.

---

## CAMERA MOVEMENT — ABSOLUTE PRIORITY

Perform exactly ONE COMPLETE 360-DEGREE CLOCKWISE ORBIT around Lora.

ONE FULL CIRCLE.

Lora remains the central spatial pivot.

Camera radius:
approximately 2.8–3.0 meters.

Camera height:
approximately 120–130 cm.

Lens:
approximately 40–45mm full-frame equivalent.

Start from approximately the SAME frontal three-quarter camera relationship used in Circle 1,
BUT the shot must BEGIN with a FULL-FRAME BOX WIPE / BOX SHUTTER.

CRITICAL START TRANSITION:

At the very beginning, the entire frame is COMPLETELY blocked by cardboard boxes very close to the lens.
These boxes f…
````

**Prompt video** · seedance_2_5 · 9 dtk · elements+still_ref · Elements: mall, char_razmer, char_lora_v2, char_yoki_v2 · lampiran: image
````text
Seedance 2.5, 8 seconds, horizontal 16:9, 24 fps, hyperrealistic live-action documentary footage, one continuous shot.

ELEMENT MAP:

Use @char_lora_v2 as the exact Lora identity and wardrobe reference.
Preserve her exact face, hairstyle, body proportions and wardrobe.
Do not redesign or reinterpret her.

Use @char_yoki_v2 as the exact Yoki stage-2 identity and anatomy reference.
Preserve this exact slightly grown version of Yoki.
He must still clearly feel like the same creature from , only larger.

Use @char_razmer only as the scale-continuity reference.
Yoki is now approximately 80–90 cm tall relative to Lora.
Do not make him human-sized.
Do not make him gigantic.

Use @mall as the exact shopping-mall location and photographic-world reference.

Preserve:
the same multi-level mall,
glass storefronts,
escalators,
bright retail interiors,
ordinary shoppers,
mixed fluorescent and storefront lighting,
slight green contamination,
soft early-digital optics,
low contrast,
mild noise and compression.

Do not redesign the mall into a futuristic or luxury environment.

SCENE FUNCTION:

This shot establishes the next stage of Lora and Yoki’s routine.

Yoki has grown slightly since the apartment scene.

Now he confidently moves through the shopping mall beside Lora.

They walk together through the mall, slowly looking at store windows and displays.

The relationship should feel habitual now:
they are used to being together,
Yoki follows naturally,
Lora is comfortable with his presence.

No dramatic event happens yet.

The purpose of the shot is observation, routine and consumer environment.

SHOT SIZE / CAMERA POSITION:

Wide / full-body observational two-shot inside the mall.

Lens: approximately 35mm full-frame equivalent.

Camera height: around 145–155 cm.

Camera position:
from the opposite side of the mall corridor,
slightly diagonal to Lora and Yoki’s walking direction.

We see their full bodies and enough surrounding architecture to understand the shopping environment.

They should not dominate the entire frame.
The mall and other shoppers remain important.

Allow foreground elements such as:
a glass railing,
passing shoppers,
store display edges,
or a pillar
to partially obstruct the view occasionally.

This should feel like somebody happens to be watching them from across the corridor.

CAMERA BEHAVIOR:

Handheld documentary observation.

No stabilization.
No gimbal.
No polished tracking shot.
No dolly.
No artificial push-in.
No zoom.

The camera loosely follows their movement from a distance.

Small handheld sway.
Micro-jitter.
Occasional slight delayed reframing.
The operator may momentarily let them drift toward the edge of frame and then gently correct.

Do not keep them perfectly centered.

ACTION / TIMELINE:

0.0–2.0 s:

Lora and Yoki walk side by side through the mall corridor.

Lora moves at an ordinary relaxed shopping pace.

Yoki walks close beside her, slightly behind or beside her leg, but no longer tiny.

Other shoppers pass naturally in foreground and background.

2.0–4.0 s:

As they pass a brightly lit storefront, Lora turns her head toward the display window.

Her pace slows slightly.

Yoki notices her attention and also turns …
````

**Prompt gambar (character sheet)** · nano_banana_2
````text
Create a continuity character sheet of the exact same heroine. Preserve exact facial identity, haircut, pale skin, thin bleached brows, red hair clip, outfit, proportions and silhouette. Show front view, left profile, right profile, back view, and two close portrait views. Neutral background, continuity-friendly presentation, realistic anatomy.
````

**Prompt gambar (location)** · nano_banana_2
````text
A young East Asian woman, about 25–28 years old, standing in a contemporary dense Asian city. She should feel like an ordinary but magnetic urban girl living inside consumer culture, convenience stores, late-night shopping and online delivery, not like a model or influencer.
Short dark hair or a very simple slightly messy cropped haircut, natural skin, minimal makeup, intelligent tired eyes, emotionally distant expression, slim natural build, subtle fragility, understated beauty, lonely in a crowded city.
She wears simple casual clothes: a worn dark jacket, a faded T-shirt, loose jeans or practical trousers, worn sneakers, and a small crossbody or shoulder bag. The styling should feel real, slightly tired, and lived-in, not fashionable in a glossy way.
The framing should feel spontaneous and observational, with soft low-fidelity image texture, slight blur, green-yellow fluorescent undertones, muted contrast, and imperfect handheld presence.
Use the late-1990s / early-2000s Hong Kong urban arthouse mood, but not as polished cinema — as emotionally charged lo-fi handheld footage.
No camcorder interface, no timestamp, no battery icon.
Set in a dense contemporary East Asian city at night, with emotional intimacy, urban loneliness, consumer melancholy, cramped interiors, fluorescent light, humid air, tactile everyday life, and the restless atmosphere of late-1990s / early-2000s Hong Kong arthouse cinema.
The image should not look like a polished modern film frame. It should feel like raw lo-fi early-digital cinema or casual handheld footage shot spontaneously by a friend: strong handheld instability, imperfect framing, occasional reframing, the subject sometimes drifting toward the edge of the frame, autofocus lag, slight focus breathing, soft optics, slight motion smear, faded color, low contrast, subtle digital noise, mild compression artifacts, slight highlight bloom, occasional mild overexposure, no stabilization, no modern glossy color grading.
Important: do not add any literal camcorder overlay. No timestamp, no battery icon, no REC symbol, no VHS or MiniDV text on screen.

No timestamp overlay, no battery icon, no REC symbol, no VHS HUD, no MiniDV text, no fak…
````

### ANTHROPY (Talent Contest, 1st place · $200,000)

- Proyek: https://higgsfield.ai/@kasheev/projects/anthropy · pembuat @kasheev (AI Director)
- Cerita: ANTHROPY is a short film exploring parental attention, emotional absence, and the growing role of technology in family life.
- Catatan juri: The strongest film overall. The cinematography is great, with color used to carry each part of the story. It has an emotionally driven story that keeps you curious about how it unfolds, very nice character interaction, and a solid structure. Above all, it has something to say: a metaphor about how technology and AI could change the way we interact as human beings, delivered with a Black Mirror-like edge.
- Durasi film 7:00 · 584 generasi · 6540 kredit · 178 klip video · 406 gambar
- Model: Seedance 2.5 178, Cinematic Studio Soul Cast 121, Cinematic Studio Soul Location 113, Seedream 5.5 111, Soul Cinematic 56, Nano Banana 2.1 5
- Kombinasi lampiran terbanyak: still_ref 96%, still_ref+video_ref 4% · gambar referensi per klip (tengah) 4 · Elements per klip (rata-rata) 0.0
- Folder: assets (71), locations (168), Music (0), Video (148), Watermarks (4)
- Judul bagian yang berulang di prompt: `REFERENCE CONTROL`, `AUDIO`, `LIGHTING`, `WEATHER AND LIGHT`
- Contoh edit gambar pendek: "Сделай ее свитер бордового цвета, больше ничего не меняй в фото." · "Сделай ее свитер бордового цвета, больше ничего не меняй в фото." · "Удали коробку из кадра, больше ничего не меняй." · "Убери патчи у нее под глазами, больше ничего не меняй в кадре."

**Prompt video** · seedance_2_5 · 20 dtk · still_ref+multi_shot · lampiran: image, image, image, image
````text
VIOLENTLY HANDHELD THROUGHOUT. The handheld frame shakes hard from the first frame to the last of every shot, including close-ups and pauses in the action. The operator's hands, breathing and weight shifts drive strong, irregular jolts, sway, bounce and sudden rolls. The intensity varies unpredictably while the frame stays in motion. The operator overshoots and snaps back, briefly losing and catching the subject when the action allows. Critical action stays readable through the shaking. NEVER smooth, NEVER gimbal, NEVER stabilised, NEVER a tripod, NEVER a static hold.
LOOK, do not deviate: shot on 35mm film, spherical lenses, Kodak Vision3 250D. Lighting follows the specified time of day, weather, location, and reference images. Use physically plausible light sources appropriate to the scene: direct sunlight, overcast skylight, window light, practical lamps, fire, or other explicitly established emitters. Sources may be outside the frame when their position and direction are established. Natural ambient light and reflected bounce follow the environment, materials, and source intensity. Preserve consistent source direction and physically coherent shadows as characters and camera move. Exposure, contrast, shadow depth, and color temperature follow the actual lighting conditions. No automatic face brightening or unmotivated beauty lighting. Soft highlight roll-off, gentle organic bloom around bright highlights, restrained saturation with scene-appropriate colors. HEAVY VISIBLE 35MM GRAIN across the whole frame. Soft image, gentle diffusion, shallow depth of field, imperfect focus. 24fps, 180 degree shutter, natural motion blur, no digital smoothing. Physical, photochemical documentary realism.
A quiet nighttime scene in Mary’s bedroom. A mother makes a difficult decision while sitting beside her unresponsive daughter. Unhurried cuts, restrained performances, long enough pauses to observe thought and hesitation. The camera remains restless throughout, while the characters’ movements stay slow and small. No acceleration of editing or emotional intensity.
REFERENCE CONTROL:
Image 1 defines only the bedroom: wooden bed, rumpled gray bedding, children’s drawings, bookshelf below the snowy window, desk and warm practical lamp beside the window.
Image 2 defines the mother’s identity and wardrobe: tired face, loose untidy dark hair, burgundy knitted sweater, gray sweatpants.
Image 3 defines Mary’s identity, long dark hair, cheek mole and pale striped pajamas.
Image 4 defines the device’s exact proportions, thin curved blue-gray body and metallic contact pads. One physical device only. No packaging, duplicate devices, reference-sheet layouts or white face masks.
BLOCKING:
Mary sits upright on her bed facing the window, her back toward the opening camera position on the room side. Her mother sits immediately beside her, on Mary’s left, also initially facing the window. The device rests in the mother’s hands above her lap.
Mary maintains exactly the same seated position and forward gaze throughout. Her hands rest motionless in her lap. She does not turn her head, shift her eyes, follow her mother, smile, speak or respond to movement beside her. Her eyes re…
````

**Prompt gambar (location)** · soul_cinematic
````text
Create one 16:9 cinematic diptych with two side-by-side panels separated by a thin vertical seam. Both panels show the exact same woman at the same moment in the same office at night. Match her face, age, hairstyle, blouse and lighting across both panels. No captions, lettering or borders.

She is in her early-to-mid forties, with a slightly elongated oval face, dark natural brows, a straight nose and thick, shoulder-length dark chestnut hair in loose waves. A few strands fall across her forehead and cheek. She wears a loose ivory blouse with fine vertical pintucks, an open neckline and sleeves rolled to the elbows. She looks down with quiet, tired concentration.

LEFT PANEL: A tight head-and-shoulders close-up from a slight front three-quarter angle. Her chin is lowered, her eyes are on the page, and her lips are gently pressed together. Keep her facial features readable through the loose strands and soft shadow.

RIGHT PANEL: A wide shot from the office aisle. Show her seated behind the entire desk, leaning forward and writing with her right hand while her left holds a loose sheet. Uneven stacks of papers and folders fill the desk. Unoccupied workstations and dark monitors recede toward large windows with faint blue-green city lights.

In both panels, the same low rectangular desk lamp on the woman's right casts warm light over the papers, her sleeves and one side of her face. Keep the shadows consistent with the lamp's position. Shot on 35mm Kodak Vision3 250D with spherical lenses, heavy visible 35mm grain across the whole image, gentle diffusion, shallow depth of field, soft highlight roll-off, restrained color and photochemical documentary realism.
````

**Prompt gambar (prop)** · seedream_5_5
````text
Edit Image 1 in place. Change only the woman’s hairstyle and clothing. Preserve the exact diptych layout, panel split, camera angles and crops: full-length view on the left, extreme facial close-up on the right. Keep her face, age, skin texture, expression, gaze, pose and body proportions intact. Preserve the dark background, cool light on the left, warm side light on the right, exposure, shadows, soft focus and visible 35mm film grain.

Style her dark chestnut hair with a neat side part, tucked behind the ears and gathered into a low bun at the nape. Dress her in a tailored charcoal blazer and matching straight-leg trousers, a deep-red office shirt fully buttoned up to the collar, and black leather loafers. In the right panel, show only the portions of the new hairstyle and clothing that naturally fall within the original crop.
````

### Googly (Talent Contest, 2nd place · $150,000)

- Proyek: https://higgsfield.ai/@machinamachina/projects/googly · pembuat @machinamachina (Film Studio)
- Cerita: When a pair of googly eyes fall off a boy's homemade rocket, they hijack anything they can to catch up... until something better appears.
- Catatan juri: It hooks you from the first scene. A clear intro, journey and resolution fit into four minutes, with a handmade-animation look, a cool edit and great music.
- Durasi film 4:08 · 644 generasi · 33131 kredit · 329 klip video · 316 gambar
- Model: Seedance 2.5 326, Nano Banana Pro 229, Seedream 5.5 83, Topaz Video 3, Seedance 2.5 Flash 3
- Kombinasi lampiran terbanyak: still_ref 64%, elements+still_ref 25%, still_ref+start_frame 4%, elements+still_ref+start_frame 2%, still_ref+end_frame 1% · gambar referensi per klip (tengah) 3 · Elements per klip (rata-rata) 0.3
- Elements (7): `dad` (character, 59×), `squirrel` (character, 34×), `eyes` (prop, 6×), `rocket` (prop, 3×), `son` (character, 2×), `train` (prop, 2×), `squirrel-reveal` (character, 1×)
- Folder: Characters (22), Locations (13), Misc (35), Music (6), Objects (15), Screen Grabs (10), Sound (4), Used Shots (59), Watermarks (4)
- Judul bagian yang berulang di prompt: `COUNTS`, `LIGHT`, `ANIMATION`, `WORLD RULE`, `CINEMATOGRAPHY AND GRADE`, `REFERENCES AND ROLES`, `ACTION`, `SOUND`, `PHYSICS AND TIMING`, `HARD CUT`

**Prompt video** · seedance_2_5 · 15 dtk · still_ref+multi_shot · lampiran: image, image
````text
SHOT 5B: THE SEARCH. A 15-second cinematic sequence of two shots, joined by a hard cut. The audio is raw location sound only, recorded on set in the forest. In the forest at golden hour, the living leaf hurries out from behind the big mossy tree trunk it was peeking from and races off through the forest to catch up with its rocket. As it runs fast along the forest floor, it searches the trees high above it, turning its whole body from side to side to look up to the left and up to the right, its googly eyes searching all around the canopy. Then it sees exactly what it was looking for high up toward SCREEN RIGHT, and it gradually slows to a stop, looking up. Handcrafted big-budget stop-motion puppet film, 15 seconds, 21:9, 24 fps. Everything plays in real time.

WORLD RULE
The whole world is a vast, ultra-detailed stop-motion set built at large scale by a master art department: every tree, fern, mushroom, log, root and leaf is sculpted, carved, painted and flocked by hand. The googly eyes are real craft objects: real plastic toy googly eyes.

REFERENCES AND ROLES
- <<<image_2>>>: the leaf character and its googly eyes. Take the leaf's exact shape, size, russet-brown colour, painted finish, speckles, veins, its single stem and the placement of its eyes exactly. Take how it stands, on the tips of two lower lobes with its stem sticking out to the side, from the standing panel. Never take its grey background or studio lighting.
- <<<image_1>>>: the style, materials and lighting quality of the stop-motion forest set. Take its look only, never its composition or the position of its sun.

CHARACTERS
- The leaf: exactly as <<<image_2>>>, standing exactly as in its standing panel. A solid 3D object, never a flat cut-out, always the right way up. It stands upright like a person on its two lower lobes, with no arms and nothing added. It has exactly one stem, sticking out to the side, which never touches the ground and is never used as a leg. It never has extra lobes. It leans, turns and bends its whole body to look.
- The googly eyes: two separate, ordinary real toy googly eyes, tiny, at their true scale on the leaf, side by side, not touching, exactly where they sit on <<<image_2>>>. Clear plastic domes with white behind and a round black pupil inside each. Nothing is added to them: no eyebrows, no markings. Both pupils always sit in exactly the same position inside their eye, so both eyes always look in exactly the same direction. The pupils move quickly and decisively when searching but never shake. The pupils never change size. The eyes never blink.

LEGS: CRITICAL
The leaf's two lower lobes are its legs, and they move exactly like a person's legs. Each lobe bends where it joins the leaf, like a hip, and flexes along its length, like a knee. They move separately, one after the other, never together:
- Walking: one lobe swings forward and its tip plants on the ground while the other lobe pushes back behind, then they swap, left, right, left, right, the upper leaf staying upright and rocking gently side to side with each step.
- Running: the same alternating stride, very fast and long, a flat-out sprint, the lobes scissoring rapidly forward and back pas…
````

**Prompt video** · seedance_2_5 · 15 dtk · still_ref+multi_shot · lampiran: image, image
````text
SHOT 5B: THE SEARCH. A 15-second cinematic sequence of three shots, joined by hard cuts. The audio is raw location sound only, recorded on set in the forest. In the forest at golden hour, the living leaf hurries out from behind the big mossy tree trunk it was peeking from and runs off through the forest to catch up with its rocket. As it runs along the forest floor, it searches the trees high above, its googly eyes looking up and all around the canopy. Then it sees exactly what it was looking for high up toward SCREEN RIGHT, and it gradually slows to a stop, looking up. Handcrafted big-budget stop-motion puppet film, 15 seconds, 21:9, 24 fps. Everything plays in real time.

WORLD RULE
The whole world is a vast, ultra-detailed stop-motion set built at large scale by a master art department: every tree, fern, mushroom, log, root and leaf is sculpted, carved, painted and flocked by hand. The googly eyes are real craft objects: real plastic toy googly eyes.

REFERENCES AND ROLES
- <<<image_2>>>: the leaf character and its googly eyes. Take the leaf's exact shape, size, russet-brown colour, painted finish, speckles, veins, its single stem and the placement of its eyes exactly. Take how it stands, on the tips of two lower lobes with its stem sticking out to the side, from the standing panel. Never take its grey background or studio lighting.
- <<<image_1>>>: the style, materials and lighting quality of the stop-motion forest set. Take its look only, never its composition or the position of its sun.

CHARACTERS
- The leaf: exactly as <<<image_2>>>, standing exactly as in its standing panel. A solid 3D object, never a flat cut-out, always the right way up. It stands upright like a person on its two lower lobes, with no arms and nothing added. It has exactly one stem, sticking out to the side, which never touches the ground and is never used as a leg. It never has extra lobes. It leans, turns and bends its whole body to look.
- The googly eyes: two separate, ordinary real toy googly eyes, tiny, at their true scale on the leaf, side by side, not touching, exactly where they sit on <<<image_2>>>. Clear plastic domes with white behind and a round black pupil inside each. Nothing is added to them: no eyebrows, no markings. Both pupils always sit in exactly the same position inside their eye, so both eyes always look in exactly the same direction. The pupils move quickly and decisively when searching but never shake. The pupils never change size. The eyes never blink.

LEGS: CRITICAL
The leaf's two lower lobes are its legs, and they move exactly like a person's legs. Each lobe bends where it joins the leaf, like a hip, and flexes along its length, like a knee. They move separately, one after the other, never together:
- Walking: one lobe swings forward and its tip plants on the ground while the other lobe pushes back behind, then they swap, left, right, left, right, the upper leaf staying upright and rocking gently side to side with each step.
- Running: the same alternating stride, much faster and longer, the lobes scissoring forward and back past each other, each tip pushing off the ground and reaching forward to strike again, the upper leaf bobbing slig…
````

**Prompt video** · seedance_2_5 · 30 dtk · elements+still_ref+multi_shot · Elements: dad, squirrel · lampiran: image, image, image, image, image, image, image, image
````text
SHOT 6: THE TRAILHEAD. A 30-second cinematic sequence of hard cuts. The audio is raw location sound only, recorded on set in the forest. The googly eyes, now over the red squirrel's own eyes, test their new body: lifting and flexing its front paws like arms, a few uncertain hops. Then, with somewhere to be, the squirrel runs hard through the woods and bursts out at the edge of a trailhead car park, just in time to see the father and son, far away, climb into their red 4x4 and drive off. The squirrel panics and looks around, then spots an old faded powder-blue station wagon parked alone at the other side of the car park. It sprints to it, leaps onto the bonnet and shakes its head: the googly eyes pop off and land neatly in the centre of the windscreen, like stickers, harmlessly. The squirrel, its normal self again, scampers away. Handcrafted big-budget stop-motion puppet film, 30 seconds, 21:9, 24 fps. Everything plays in real time.

WORLD RULE
The whole world is a vast, ultra-detailed stop-motion set built at large scale by a master art department: every tree, fern, rock and stone is sculpted, carved, painted and flocked by hand. The squirrel is a handmade stop-motion puppet with real fur. The cars are hand-built set pieces, sculpted, painted and weathered with real craft materials. The people are handmade stop-motion puppets dressed in real fabric, wool and felt. The googly eyes are real craft objects: real plastic toy googly eyes. The eyebrows are the one exception: flat 2D graphic lines superimposed over the image.

REFERENCES AND ROLES
- @squirrel: the red squirrel, exactly as its sheet: fur colour, ear tufts, tail, proportions and face. Never take its background or lighting.
- <<<image_1>>>: the faded powder-blue station wagon. Take its exact design. Never take its studio background or studio lighting.
- <<<image_2>>>: the father's red 4x4. Take its exact design. Never take its studio background or studio lighting.
- <<<image_3>>>: the trailhead car park. Take its geography exactly: the trail entrance and wooden sign at SCREEN LEFT, the gravel car park, the log barriers and boulders, the dirt road leaving at SCREEN RIGHT, and the low golden sun at SCREEN RIGHT. Never copy its framing for every shot.
- <<<image_4>>>: the googly eye expression sheet. Use only the panels labelled CURIOUS and FEAR, and take only the exact shape and style of their eyebrows (smooth, tapered, flat charcoal-grey 2D lines). Where the pupils look is set by the action below, never by the sheet. Never take its grey background, its labels, its other panels or the size or shape of its eyes.
- <<<image_5>>>: the son puppet, exactly as his sheet. Never take its plain background or flat lighting.
- @dad: the father puppet, exactly as his sheet. Never take its plain background or flat lighting.
- <<<image_6>>>: the googly eyes on the wagon's windscreen. Take their exact tiny size relative to the windscreen and their position on it. Never take its background or lighting.

CHARACTERS AND OBJECTS
- The red squirrel: exactly as @squirrel. Until the head shake, a googly eye sits over each of its eyes, covering them completely, and the googly eyes are in control. After the shak…
````

**Prompt gambar (character sheet)** · nano_banana_2
````text
A character sheet of a handmade collectible figurine of a man: three studio photographs of the same physical figurine arranged side by side on a flat neutral warm-grey backdrop. Full body front view on the left, full body back view in the middle, head and shoulders close-up on the right. The same figurine in all three, consistent across panels.

Style: the figurine is sculpted and painted entirely by hand, an artist's one-off piece photographed with a real macro lens. The face is matte hand-painted resin with soft visible brush strokes, subtle mottled skin tones, tiny sculpting marks and slight asymmetry. The proportions are idiosyncratic and elegant: a long, slender figure with a long neck, a narrow face, a long nose and large, expressive hands. The eyes are small, narrow and painted blue-grey, with a single soft glint. The hair and stubble are fine flocked fibres. Every garment is a real miniature textile, hand-sewn, with visible weave, fibres, seams and wear.

The man is in his early forties, tall and slim, with a long face, a strong straight brow, a straight nose, faint lines across his forehead, light brown stubble greying at the chin, and tousled light brown hair swept back and up. His expression is easy and warm.

Wardrobe, consistent in all panels: a navy blue hooded puffer jacket, zipped up, with the hood down, horizontal quilted baffles, a soft nylon sheen and a plain chest. Under it, slim grey trousers in a fine woven fabric, white low-top trainers with plain leather panels and gum soles, and a navy baseball cap with a plain front. A black backpack is worn on both shoulders.

On the left he stands straight facing the camera, arms relaxed at his sides, full figure head to feet. In the middle the same standing pose is seen from behind, the backpack clearly visible. On the right a close-up of his face and shoulders, a calm, warm half-smile.

Soft directional warm key light from one side with a gentle cool fill, soft shadow falloff, shallow macro depth of field, rich tactile detail.
````

**Prompt gambar (location)** · seedream_5_5
````text
A vehicle sheet of a handmade stop-motion model: three studio photographs of the same model car on a flat neutral warm-grey backdrop. Front three-quarter view on the left, full side view in the middle, rear three-quarter view on the right. The same model in all three, consistent across panels.

The model is a boxy 1990s family station wagon with square headlights, a long flat roof with a roof rack, chunky plastic bumpers and steel wheels with simple hubcaps. It is painted a faded sage green with sun-bleached patches on the roof and bonnet, a small dent in the rear door, mud splashed along the sills and a cracked wing mirror. Plain unbranded bodywork, blank number plates. Clear windows show a simple interior with a takeaway coffee cup in the cup holder.

Style: matching the attached style reference, a real handmade stop-motion model photographed in a studio, built from painted wood and resin with brushed paint, tiny tool marks, weathering, fine dust and slight imperfections. Soft directional warm studio light, gentle shadow falloff, shallow macro depth of field.
````

### And first place and $200,000 goes to… (Talent Contest, 3rd place · $100,000)

- Proyek: https://higgsfield.ai/@shestak/projects/and-first-place-and-200-000-goes-to · pembuat @shestak
- Cerita: A satire about AI film contests and the people who bet everything on them. He put a piece of his soul into it. They wanted the rest…
- Catatan juri: Satirizing the contest it entered was a bold choice, and the film delivers on it in its acting, storytelling, editing and visuals, making a clear, confident statement.
- Durasi film 6:59 · 1125 generasi · 28909 kredit · 313 klip video · 812 gambar
- Model: Seedream 5.5 350, Seedance 2.5 311, Higgsfield Soul V2 159, GPT Image 2.6 99, Soul Cinematic 92, Seedream 5.0 Pro 76, Cinematic Studio Soul Cast 12, Nano Banana 2 12
- Kombinasi lampiran terbanyak: still_ref 99%, start_frame+end_frame 1% · gambar referensi per klip (tengah) 4 · Elements per klip (rata-rata) 0.0
- Folder: !_VIDEO (309), Characters (264), final_characters (30), final_location (14), final_props (7), location (240), logo (1), posters (91), props (127), stills (1), Watermarks (4)
- Judul bagian yang berulang di prompt: `REFERENCES`, `CHARACTERS`, `TIMELINE`, `HARD CUT`, `AUDIO`

**Prompt video** · seedance_2_5 · 15 dtk · still_ref · lampiran: image, image, image, image, image, image
````text
REFERENCES:
<<<image_1>>> = Mephistopheles' face, hair and costume ONLY; ignore its sheet layout, studio light and grey background.
<<<image_2>>> = the room ONLY: dark doorway, old dresser, wardrobe, worn floor, a blade of daylight on the floor.
<<<image_3>>> = the green snake with amber eyes ONLY.
<<<image_4>>> = the walking cane ONLY: dark carved wood spiraled with scales, a lime-green snake-head handle with amber eyes; ignore the chair and wall.
<<<image_5>>> = the two kittens in martial-arts uniforms ONLY: a white kitten in a black gi with a white belt, a black kitten in a white gi with a black belt.
<<<image_6>>> = the tiny toy-sized sword held by the kitten ONLY, as the reference for the sword; ignore the kitten, its armor and cape.
From <<<image_1>>>, <<<image_3>>>-<<<image_6>>> take only the characters and objects, never their studio lighting or backgrounds.

GOAL: A satirical magic beat in the dark room: Mephistopheles melts with tenderness, then panics, pulls up a snake, makes it cough up a tiny toy sword, turns the snake into his cane, hooks the camera with it and announces kung fu kittens; two kittens fight kung fu in Matrix-style bullet time. Single continuous handheld take, no cuts.

AUDIO POLICY: No music, no BGM, no score, no song, no melody, no instrumental bed, no synth pad, no drone pad, no risers, no whooshes, no stingers, no trailer hits, no stylized sound-design impacts. Only synchronous diegetic sound from what is visible or physically present in the scene. No narration, no subtitles.

GLOBAL STYLE: widescreen 2.39:1, 24fps. Shot on 16mm color negative, Kodak Vision3 500T pushed two stops: coarse living grain that thickens in the shadows, thin smoky blacks, low contrast, muddy tungsten warmth against cold monitor light. Vintage Soviet lenses with visible flaws: swirly bokeh, spherical aberration glow, red-orange halation around every light, veiling glare, soft smeared corners. Nervous handheld operator, gate weave, focus that searches and misses. Straight lines bend near the frame edges. The image feels found, damaged and alive.
NOT clean digital, NOT HDR, NOT oversharpened, NOT plastic skin, NOT glossy CGI, NOT gimbal-smooth.

CHARACTERS:
MEPHISTOPHELES, 100% matches <<<image_1>>>. No glow or fire on anyone except him.
LIVING FIRE (constant while he is on screen): his hair, eyebrows and mustache smolder like embers in a dying fireplace — thin grey smoke curling up, tiny orange sparks drifting off, ember-red glow breathing along the charred tips. His curls lift and flutter when he moves, shedding sparks. His eyes glow molten orange; in close-ups living fire swirls behind the iris, flowing and distorting like flame seen through thick glass. Fiery veins show through the skin of his face, temples, neck and hands: molten blood moves inside them, pulsing, flickering, slowly dimming and brightening again — alive, never a steady LED glow.
THE SNAKE from <<<image_3>>>, THE CANE from <<<image_4>>>, THE TWO KUNG FU KITTENS from <<<image_5>>>.

TIMELINE (one continuous handheld take):
0-1s: Medium shot of Mephistopheles in the room from <<<image_2>>>; the handheld camera creeps toward him.
1-3s: He looks down at something at his f…
````

**Prompt video** · seedance_2_5 · 6 dtk · start_frame+end_frame · lampiran: start_image, end_image
````text
Seamless looping flat 2D vector logo animation. Keep the start image exactly: an acid lime green apple-shaped icon with a short stem and a small leaf on a pure white background, and a black zigzag snake lying on the apple. The camera is completely static and locked off: no zoom, no pan, no camera movement. The apple itself stays perfectly still and keeps its exact shape and color. Motion: the snake comes alive and slithers forward head first in smooth zigzag S-waves. It crawls off the front of the apple over the right edge, follows the outline of the apple and slides behind it, so its body is hidden by the apple while it passes behind. Then it reappears from behind the left edge, slithers back onto the front of the apple in the same zigzag waves and settles into exactly its original position and pose, so the last frame matches the first frame perfectly. Its tiny forked tongue flicks once. As the snake passes behind near the top, the stem and the little leaf sway gently back and forth, then come to rest in their original position. The style stays flat 2D vector: only acid lime green and near-black on pure white, no shading, no gradients, no 3D, no texture, no extra objects, no text. Smooth playful motion-graphics timing, steady speed, perfect loop.
````

**Prompt gambar (character sheet)** · soul_cinematic
````text
Character sheet, three stills of the same man side by side on one sheet — full-body front view on the left, full-body back view in the middle, and a tight head-and-shoulders close-up portrait of his face on the right, identical outfit and proportions across all three panels, standing neutrally with relaxed empty hands, seamless neutral mid-grey studio backdrop, full figure in frame head to feet in the left and middle panels, identical original character on all views, professional character sheet presentation, 27-year-old Northern European man, very pale skin with a greyish indoor pallor, long narrow face, hollow cheeks, prominent cheekbones, straight nose, dry lips, deep dark circles under tired grey-blue eyes with a dreamy faraway look, naturally muted catchlights, no oversized specular glare in the iris, sparse light eyebrows, greasy unwashed ash-blond hair grown out to the shoulders, flat oily strands with a dirty darker sheen at the roots, middle parting, sparse patchy light-brown beard with bare gaps on the cheeks and chin, weeks of neglect rather than a styled beard, visible fine skin texture with natural pores and subtle asymmetries, tall very thin lanky build around 192 cm, narrow sloping shoulders, slight forward computer hunch, wardrobe head to toe: stretched-out white crew-neck cotton t-shirt gone yellowish-grey from weeks of wear, sagging collar, faint yellowish sweat stains under the armpits, over it an unbuttoned worn tobacco-brown corduroy overshirt, shiny at the elbows, sleeves pushed up, a small black 35mm film canister in the chest pocket, large plain black over-ear headphones hanging around the neck, faded grey cotton sweatpants with baggy stretched-out knees, grey socks, black rubber slide sandals, no bag, no jewelry, a once-stylish film photographer who has not left his apartment for three weeks, neglected but not homeless, colour palette only off-white, grey and warm browns, soft even diffused studio lighting with gentle key and fill, no harsh shadows, cinematic realism, unretouched 35mm photographic look, sharp focus, 4K, no text, no watermark, no logos, no frame borders, exactly one person per panel, no extra people, no props, no furnitur…
````

**Prompt gambar (location)** · soul_cinematic
````text
Character reference sheet, three photographs of the same man side by side on one image: on the left a full-body front view, in the middle a full-body back view, on the right a tight close-up portrait of his face and shoulders. Same man, same clothes, same proportions in all three. He stands straight and neutral, arms hanging loosely, empty hands. Seamless plain mid-grey studio backdrop, soft even diffused studio light with gentle key and fill, full figure visible from head to feet in the left and middle panels. He is a 30-year-old Eastern European man, very tall and very thin, bony, narrow sloping shoulders, slight stoop from months of sitting at a computer. Sallow pale skin, gaunt angular face, sunken cheeks, sharp cheekbones, slightly crooked nose, chapped lips, dark circles under tired hazel eyes, a dreamy hungry gaze. Greasy unwashed light-brown hair, the ashy dark-blond typical of Slavic men, grown out and messy, falling over the forehead and covering the ears, clumped into oily strands. Unkempt light-brown eyebrows. Thin patchy uneven light-brown beard with bare gaps on the cheeks, the beard of neglect, not a styled one. Real skin texture with visible pores. His clothes, and nothing else on him: a stretched-out plain white cotton crew-neck t-shirt gone yellowish-grey from weeks of wear, sagging collar showing a bare neck and collarbones, faint yellowish sweat stains under the armpits; over it an unbuttoned faded burgundy-brown plaid flannel shirt, sleeves rolled to the elbows, frayed cuffs; faded grey cotton sweatpants with baggy stretched knees; grey socks; plain black rubber slide sandals. Bare neck, bare wrists, bare hands. He looks like a man who has not left his apartment for three weeks, neglected but not homeless. Cinematic realism, unretouched 35mm photographic look, natural skin, sharp focus, exactly one person in each panel.
````

### OUT OF CHARACTER (Talent Contest, Audience Choice · $50,000)

- Proyek: https://higgsfield.ai/@avaren/projects/out-of-character · pembuat @avaren (Film Creator)
- Cerita: What happens when an AI actress goes off-script? A cinematic fantasy comedy about identity, free will, and breaking the rules of reality.

- Durasi film 7:00 · 491 generasi · 63917 kredit · 303 klip video · 188 gambar
- Model: Seedance 2.5 302, Seedream 5.5 84, Seedream 5.0 Pro 74, GPT Image 2.6 29, Ideogram 4.6 1, Seedance 2.0 1
- Kombinasi lampiran terbanyak: elements 47%, elements+still_ref 32%, elements+video_ref 14%, still_ref 6%, video_ref 1% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 2.3
- Elements (19): `miracasual` (character, 151×), `eli` (character, 94×), `room` (environment, 63×), `dragon1` (character, 62×), `orc` (character, 60×), `miraloge` (environment, 45×), `miraknight` (character, 44×), `miracyberpunk` (character, 40×), `minotaure` (character, 38×), `aaron` (character, 33×), `miracowgirl` (character, 22×), `backstage` (environment, 18×), `stage1` (environment, 17×), `bike` (prop, 9×)
- Folder: Act 1 (57), Act 2 (23), Act 3 (19), Alternate ending (4), Characters (34), Credits (12), Cuts / Bloopers (24), Intro (26), Location (17), Visuals (75), Watermarks (4)
- Judul bagian yang berulang di prompt: `SOUND`, `REFERENCES`, `CAMERA`, `CONTINUITY`, `LIGHTING`, `STRICT`, `PERFORMANCE`, `SETTING`, `FINAL TONE`, `DELIVERY`

**Prompt video** · seedance_2_5 · 30 dtk · elements+audio_ref+multi_shot · Elements: miraknight · lampiran: audio
````text
SEEDANCE 2.5 — 30 SECONDS | 9 SHOTS | 2.39:1 | 24 FPS

ARRI ALEXA 35, Panavision anamorphic lenses (35mm / 50mm / 75mm / 100mm macro). Ultra-photorealistic live-action, premium cinematic fantasy. Natural shoulder-mounted HANDHELD throughout, intimate framing, slow motivated camera movements, precise rack focus / refocus.

MUSIC: FALSE. DIEGETIC AUDIO ONLY.

CHARACTER:
@miraknight — STRICT identity, facial features, blonde hair, medieval armor and costume continuity.
<<<audio_1>>> — STRICT Mira voice reference.

ENVIRONMENT:
A LARGE EXTERIOR MEDIEVAL CASTLE COURTYARD, with weathered stone walls, towers, open space and gravel-covered ground. The environment progressively dissolves into an infinite, seamless WHITE VOID.

SHOT 01 — 00:00–00:03 | INTERRUPTION
50mm — HIGH-ANGLE MEDIUM CLOSE-UP, HANDHELD.

Mira is already laughing wholeheartedly, head slightly tilted back, shoulders naturally moving.

Suddenly, a deep spatial distortion interrupts her laughter. She stops, confused, glancing around.

Behind and around her, the wide castle courtyard begins dissolving into microscopic luminous technological particles.

SHOT 02 — 00:03–00:07 | DISINTEGRATION
35mm — SLOW HANDHELD ORBIT, MEDIUM-WIDE.

Camera slowly arcs around Mira as the large exterior courtyard progressively disintegrates.

Stone walls, towers, gravel and distant architecture fragment into countless tiny shimmering digital particles, drifting and dissolving into the air.

An INFINITE WHITE VOID emerges behind the disappearing environment.

Mira slowly looks around in astonishment.

Natural daylight transitions smoothly into soft, multidirectional white illumination, with changing highlights across her face and armor.

SHOT 03 — 00:07–00:12 | THE VOICE
75mm — INTIMATE HANDHELD CLOSE-UP, SLOW RACK FOCUS.

The courtyard has completely vanished. Mira stands alone in the infinite white void.

Camera gently refocuses on her face as she looks around, silently absorbing the emptiness.

She hears something faint and distant.

Her eyes pause. She tilts her head VERY SLIGHTLY, curious, as though recognizing a familiar voice.

MIRA (uncertain whisper):
"The same voice..."

Brief pause.

MIRA (gently calling into the distance):
"Hello?"

Natural, restrained performance. Her voice carries softly into the silence.

SHOT 04 — 00:12–00:15 | WAITING
50mm — THREE-QUARTER MEDIUM SHOT, SUBTLE HANDHELD DRIFT.

Mira remains alone in the white void, listening for a response.

Her eyes search the empty space ahead.

Two to three seconds of silence. No answer.

SHOT 05 — 00:15–00:18 | APPARITION
65mm — OVER-THE-SHOULDER, SLOW HANDHELD PUSH-IN.

Several meters directly ahead of Mira, slightly above her eye level, a SMALL ETHEREAL PRESENCE materializes.

A delicate, translucent wisp of spectral smoke, floating in midair, gently pulsing and continuously reforming.

At its center, a tiny warm-white luminous core.

Beautiful, fragile, mysterious.

Mira notices it, fascinated.

SHOT 06 — 00:18–00:22 | APPROACH
50mm — SIDE-PROFILE MEDIUM CLOSE-UP, SLOW HANDHELD ARC.

Mira cautiously takes one small step closer.

Curious and mesmerized, never frightened.

She slowly raises her arm, extending her GLOVED INDEX FINGER towa…
````

**Prompt video** · seedance_2_5 · 30 dtk · elements+multi_shot · Elements: miraknight
````text
SEEDANCE 2.5 — 30 SECONDS | 9 DISTINCT SHOTS | 2.39:1 | 24 FPS

ARRI ALEXA 35, Panavision anamorphic lenses (28mm / 35mm / 50mm / 75mm / 100mm macro). Ultra-photorealistic live-action, premium cinematic fantasy, intimate emotional realism, physically operated shoulder-mounted HANDHELD cinematography.

MUSIC: FALSE. DIEGETIC AUDIO ONLY.

CHARACTER:
@miraknight — STRICT medieval character identity and costume continuity. Preserve her exact facial features, blonde hair, proportions, eyes and clothing.

ENVIRONMENT:
An exterior medieval castle courtyard, weathered stone architecture, gravel-covered ground, ancient walls and open sky.

The sequence begins with Mira already standing in this courtyard.

VISUAL INTENTION:
A gradual transition from familiar medieval reality into an infinite, seamless white void.

The atmosphere shifts from playful laughter to mysterious, intimate wonder.

The camera remains deeply connected to Mira's emotional experience.

SHOT 01 — 00:00–00:03 | THE INTERRUPTION
50mm — LOW-ANGLE MEDIUM CLOSE-UP, HANDHELD.

START IMMEDIATELY with Mira in the middle of genuine, joyful laughter.

Her head is slightly tilted back, shoulders moving naturally with her laughter.

Suddenly, a deep, unnatural REALITY DISTORTION interrupts the moment.

A low-frequency spatial tremor ripples through the air.

Her laughter stops.

Mira's expression shifts into genuine confusion. Her eyes move sideways, searching for the source of the disturbance.

Behind her, the first fragments of the castle architecture begin silently dissolving into microscopic, luminous technological particles.

Subtle handheld reaction, natural operator inertia.

SHOT 02 — 00:03–00:07 | REALITY UNRAVELS
35mm — SLOW HANDHELD ORBIT, THREE-QUARTER MEDIUM-WIDE SHOT.

The camera slowly arcs around Mira, revealing the exterior courtyard progressively DISINTEGRATING around her.

Ancient stone walls, towers, gravel and distant architecture dissolve into countless tiny, intricate, shimmering digital particles.

The particles detach organically from solid surfaces, drifting and evaporating into the air.

Beyond the disappearing architecture: an INFINITE, PURE WHITE EXPANSE.

Mira slowly turns her head, looking around her in astonishment.

The transformation expands across the environment, gradually erasing the entire courtyard.

LIGHTING TRANSITION:
Natural medieval daylight progressively gives way to beautiful, soft, multidirectional white illumination.

Realistic changing highlights travel across Mira's face, hair and clothing as the surrounding world disappears.

No harsh exposure jump. Elegant, physically convincing lighting continuity.

SHOT 03 — 00:07–00:12 | THE VOICE
75mm — INTIMATE HANDHELD CLOSE-UP, SLOW REFOCUS.

Mira now stands completely alone in an infinite white void.

The last drifting particles disappear behind her.

The camera gently settles on her face through a subtle rack focus.

She looks upward and around her, silently absorbing the impossible emptiness.

Her breathing is delicate and audible.

After a moment, she hears something extremely faint and distant.

Her eyes pause.

She tilts her head VERY SLIGHTLY, with the curious, attentive expression of someone re…
````

**Prompt video** · seedance_2_5 · 5 dtk · elements+still_ref+audio_ref · Elements: miraloge, miracasual · lampiran: image, audio
````text
SEEDANCE 2.5 — 5 SECONDS | SINGLE SHOT | 2.39:1 | 24 FPS
ARRI ALEXA 35, 75mm anamorphic, intimate shoulder-mounted HANDHELD, ultra-photorealistic live-action. MUSIC: FALSE.

REFERENCES:
<<<image_1>>> — Starting composition, Mira's seated position and dressing-room environment.
@miracasual — STRICT MIRA IDENTITY AND CASUAL COSTUME.
<<<audio_1>>> — Mira's voice, natural American accent.
@miraloge — Dressing-room environment.

00:00–00:05 | FRONTAL CLOSE-UP — ONE CONTINUOUS SHOT

A direct FRONTAL CLOSE-UP of Mira, seated in her chair, facing forward.

The camera films her face directly from the front at seated eye level.

Mira looks naturally JUST PAST THE CAMERA, toward a point slightly beside the lens, never making direct eye contact with the viewer.

Only Mira is visible in frame.

She appears thoughtful, slightly troubled, quietly processing something unsettling.

MIRA (soft, natural, slightly hesitant):
"Something strange happened today."

As she finishes speaking, she naturally turns her head and upper body toward HER RIGHT (FRAME-LEFT), where Aaron is seated offscreen.

She LEANS slightly forward toward him, subtly shifting her seated posture as if preparing to continue explaining.

Hold briefly on her attentive, slightly troubled expression.

CAMERA:
One uninterrupted frontal close-up. Subtle physical handheld breathing, shallow depth of field, natural micro-reframing.

STRICT:
Direct frontal camera angle, NOT a reflection or mirror shot.
Mira looks JUST PAST CAMERA at the beginning, never directly into the lens.
Mira stays seated throughout.
She turns toward HER RIGHT (FRAME-LEFT), leaning slightly toward Aaron.
Aaron remains completely OFFSCREEN.
Natural understated acting, coherent physical movement.
No additional dialogue, no cuts, no music.
````

**Prompt gambar (character sheet)** · gpt_image_2_6
````text

SHEET: Create a photorealistic cinematic character reference sheet of ONE original small floating sci-fi companion robot. Single 16:9 landscape canvas, clean near-white studio cyclorama, multiple organized panels separated by thin white gaps, no text or labels.

PANEL LEFT (45%): Large detailed three-quarter hero view of the entire robot hovering approximately 60cm above the ground, with all mechanical components fully visible.

PANEL CENTRE (30%): Three precise full-body turnaround views of the IDENTICAL robot: front, strict side profile and rear, showing its complete silhouette, propulsion system and mechanical construction.

PANEL RIGHT (25%): Four macro detail studies showing the optical eye, articulated manipulator claws, exposed propulsion assemblies and weathered metal surfaces.

SUBJECT: Small autonomous floating companion robot, approximately 45cm tall and 38cm wide, compact rounded industrial body, slightly asymmetrical construction, utilitarian futuristic design with subtle personality. One large circular optical eye mounted centrally inside a recessed mechanical housing, dark optical glass with a movable internal iris and a small cyan indicator.

CONSTRUCTION: Off-white painted aluminum shell with rounded beveled armor plates, exposed graphite-colored mechanical joints, brushed titanium reinforcement rings, small recessed ventilation grilles, visible screws, rubber seals and intricate internal components. Subtle scratches, chipped paint, dust accumulation and naturally aged surfaces.

ANATOMY: No legs, no wheels, no humanoid head or face. Exactly two small retractable mechanical arms beneath the main body, each ending in a three-pronged precision manipulator. Compact counter-rotating ducted propulsion fans integrated beneath the chassis, partially concealed by protective housings. Physically believable weight distribution and mechanical articulation.

SILHOUETTE: Distinctive compact rounded body with a single oversized circular eye, short retractable arms and two small lateral stabilizer fins. Instantly recognizable even in shadow.

PERSONALITY: Quietly curious, slightly awkward and unintentionally amusing. Expressiveness comes exclusively from the …
````

**Prompt gambar (location)** · seedream_5_5
````text
REFERENCE LOCKS: <<<image_1>>> is Mira, preserve her exact facial identity, blonde hair, blue eyes and established cowboy outfit. <<<image_2>>> is the Orc, preserve his exact facial anatomy, tusks, olive-grey skin, braided hair, massive proportions and medieval leather-and-fur armor. No redesign.

SCENE: A beautifully composed, ultra-photorealistic live-action Western comedy film still. A dusty 19th-century frontier town, warm late-afternoon sunlight, weathered wooden saloons, hitching posts and distant horses.

COMPOSITION: Cinematic medium-wide two-shot, framed from mid-thigh upward, 40mm anamorphic lens, camera slightly below chest height, subtle 5-degree Dutch angle. Mira stands in the LEFT foreground, occupying the left third of the frame, turned three-quarters toward the Orc on her right. The enormous Orc stands in the RIGHT midground, half a step behind her, towering over her by nearly half a meter. Both faces clearly visible and sharply focused, generous negative space between them, softly blurred Western buildings behind.

MIRA: Her revolver remains holstered. Her right arm extends across her body, index finger pointing directly at the Orc beside her, as if presenting the most ridiculous thing she has ever seen. She turns her head toward someone just past the camera, breaking the fourth wall slightly. Strong but believable deadpan comedic expression: one eyebrow raised significantly higher than the other, opposite eyebrow lowered, eyes widened in exhausted disbelief, mouth visibly half-open, jaw slightly slack, lips forming a silent "ARE YOU FUCKING SERIOUS?!" Her shoulders sag with utter disappointment. She looks profoundly fed up, disgusted and completely baffled by the Orc's presence.

ORC: Standing awkwardly beside her in his full medieval fantasy armor, completely out of place in the Western environment. His left hand scratches the back of his head, elbow raised, while his right arm hangs loosely at his side. Slightly hunched shoulders, confused narrowed eyes, brows furrowed, mouth subtly open beneath his tusks. He looks around the town with genuine, almost innocent bewilderment, as though he has absolutely no idea where he is or how he got there. …
````

### Locker (Talent Contest, Audience Choice · $50,000)

- Proyek: https://higgsfield.ai/@reel_akz/projects/locker · pembuat @reel_akz
- Cerita: Every wish comes true. Every wish has a shift.
- Catatan juri: Its character journey keeps you invested, moving through a clear opening and development to a satisfying resolution, carried by expressive characters.
- Durasi film 6:55 · 242 generasi · 4744 kredit · 145 klip video · 97 gambar
- Model: Seedance 2.5 145, Seedream 5.5 91, Seedream 5.0 Pro 6
- Kombinasi lampiran terbanyak: elements+video_ref 90%, elements+still_ref+video_ref 9%, video_ref 1% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 3.7
- Elements (37): `loc_locker` (environment, 81×), `joon-water` (character, 78×), `prop_phone-headphones` (prop, 40×), `joon-grey-jacket` (character, 34×), `loc_yard` (environment, 29×), `joon-paris` (character, 18×), `loc_corridor` (environment, 15×), `loc_fast-food` (environment, 14×), `yuna-kassir` (character, 14×), `loc_booth` (environment, 13×), `loc_street` (environment, 13×), `joon-white-suit` (character, 12×), `burger-tips` (prop, 12×), `joon-clone-jacket` (character, 12×)
- Folder: Begining NEW (71), Characters (71), Covers (2), Ending (28), Locations (23), Middle NEW (43), Props (2), Watermarks (4)

**Prompt video** · seedance_2_5 · 11 dtk · elements+video_ref+multi_shot · Elements: joon-brown, joon-water, loc_locker · lampiran: video
````text
ABSOLUTELY NO MUSIC IN THIS VIDEO — no score, no soundtrack, no melody, no background music of any kind; only the natural sounds of the place and the voice.
THE VIDEO STARTS IN SILENCE: from the very first frame there is NO music — no musical intro, no sting, no jingle, no riser.

[Creatives Description]
@joon-brown — character: the REAL Joon, in his mustard velour lounge jacket half-zipped over a black T-shirt, a thin gold chain, matching mustard velour trousers with thin cream side stripes, black fluffy slippers over white socks, gold taped glasses. He wears this mustard suit in EVERY shot he is in — never the uniform.
@joon-water — character: Joon's COPY made by the locker: the same face, glasses and hair, but in the waiter uniform — the cream short-sleeved wrap work jacket, the crimson apron, the towel at the hip. Every copy wears the uniform.
@loc_locker — scene: the staff locker room: two rows of teal lockers facing each other across an aisle, a wooden bench down the middle, fluorescent tubes, a mirror on the end wall. Stages 1–2.
<<<video_1>>> — the previz: grey box figures (the MUSTARD box is the real Joon, the CRIMSON boxes are his copies in the uniform, the cyan spikes at the door seam are the magic moment; from second 7 the black page with six panels is the comic page). Copy from it the camera, the framing, where everyone is, how they move, the cuts, the panel layout and the timing. Do not copy the boxes or the flat colours.

Based on the uploaded images, strictly maintain the consistency of the faces, hair, glasses and clothes of @joon-brown and @joon-water, and strictly lock the camera, the framing, the panel layout and the cut timing of <<<video_1>>>.

THE VIDEO HAS EXACTLY 3 SHOTS, in this order, each shown once, with nothing added between them:
1 low dutch from the floor: the ninja hand sign and "Double shift!" (0–3s) → 2 high diagonal from under the ceiling: the burst, ten copies step out (3–7s) → 3 a comic-book page: six panels pop in, the copies at six jobs (7–11s).
SPOKEN WORDS: only the real Joon, once, in Stage 1: "Double shift!" Nothing else is spoken; the copies never speak.

[One-sentence summary]
In the locker room @joon-brown in his mustard velour suit folds his fingers into a ninja hand sign and declares "Double shift!", the locker bursts with light and ten copies of him in the waiter uniform march out one after another, and a comic-book page snaps together panel by panel showing the copies slaving away at six different jobs — a living, hand-finished 3D animated film, fast and funny.

[Specific plot description]
Stage 1: 0-3s [Determined] — "Double shift!"
➕ A low wide shot from the floor, 18mm, a strong dutch tilt, static, as in <<<video_1>>>: @joon-brown in his mustard velour lounge jacket half-zipped over a black T-shirt, a thin gold chain, matching mustard velour trousers with thin cream side stripes, black fluffy slippers over white socks stands in the middle of the locker room, towering over us against the fluorescent tubes. At second 0.4 he brings his hands up and folds his fingers into a ninja hand sign in front of his chest — both index and middle fingers raised and crossed — dead serious, like the cartoon…
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
Character reference sheet, 3 panels side by side — the same layout as <<<image_1>>>.
<<<image_1>>> — SHAPE reference: a grey clay maquette of this character in three panels (head and shoulders front, full body front, full body back).
Copy the shape from <<<image_1>>> exactly in every panel: the head shape, the shaggy hair silhouette with its pointed fringe clumps, the eyebrows, the downturned outer eye corners, the nose, the wide mouth, the scar on the upper lip, the body proportions, the pose, and every piece of the outfit in the same place.
Do NOT copy the grey clay material, the blank clay eyes or the dark background. Replace the clay with the finished painted character described below.

WHO HE IS:
Joon — a Korean man, 23–25 years old, a waiter in a cheap Asian diner. A likeable underdog: kind, tired, a little funny. A grown man, NOT a teenager, NOT a boy.
Make him read as an adult: a defined jaw and chin, a visible Adam's apple, faint stubble shadow, tired eyes, adult hands.

STYLE — high-end stylized 3D character with hand-painted 2D marks on top:
About 70% realism, 30% stylization. Realistic adult anatomy and adult proportions. Eyes only moderately enlarged.
Skin rendered physically: subsurface scattering, visible pores, fine skin texture, slight oiliness on the nose and forehead, a slightly redder nose tip and ears, soft redness around the eyelids.
Hair rendered as broad glossy clumps and masses with a few loose strands, jet black, slightly greasy.
Fabric with real weave, seams, wrinkles, stains and wear.
On top of this realistic surface, visible hand-made paint marks in ONE consistent style of clean confident brush strokes:
— Eyebrows painted as thick dark brush strokes with dry-brush edges.
— Stubble painted as a flat blue-grey watercolour wash on the jaw and upper lip, NOT individual hairs.
— Tired bluish shadows under the eyes painted with visible soft brushwork.
NO black ink lines, NO scratches, NO random strokes anywhere on the face, neck, hair or clothing.

FACE:
— Dark brown eyes with small highlights, heavy lids, outer corners turned down.
— Slightly wide nose with a soft rounded tip.
— Wide mouth, medium-full lips, natural colour.
— A small pale…
````

**Prompt gambar (location)** · seedream_5_5
````text
Character design maquette sheet, 3 panels side by side.
Subject: Joon — an adult Korean man who looks 25–26, a waiter in a cheap Asian diner. A likeable underdog. A grown man, NOT a teenager, NOT a boy.

MATERIAL — the ONLY material in the image:
Everything is sculpted from uniform matte mid-grey modelling clay: skin, hair, glasses, clothes, shoes, every object. One single grey colour everywhere.
NO colour at all. NO skin tone. NO fabric texture. NO painted details. The eyes are sculpted blank clay eyeballs with carved lids.
Visible sculpting: soft tool marks, slightly rough clay surface, crisp planes where forms turn. A professional character maquette made by an animation studio's sculptor.

PROPORTIONS — a caricature built on a realistic adult body:
Realistic adult body, about 7.5 heads tall, lean, narrow sloping shoulders, long arms, large hands with big knuckles.
The HEAD carries the caricature — push these features clearly, like a caricaturist would:
— a LONG thin neck with a prominent Adam's apple;
— a LARGE fleshy nose with a round bulbous tip, clearly too big for the face;
— BIG ears that stick out from the head, visible through the hair;
— a long face with a firm adult jaw and a slightly weak, narrow chin;
— a wide mouth.
NOT chibi, NOT childlike, NOT a toy, NOT cute.

FACE:
— Eyes with the OUTER corners turned downward — a kind, tired look — and soft bags under them.
— Thick, heavy, straight eyebrows sculpted as raised ridges, slightly lifted in the middle in a worried, apologetic way.
— Wide mouth with medium-full lips in a slight closed-mouth friendly smile.
— A small notch of an old scar in the upper lip on HIS LEFT side.
— Clean jawline, no beard.

GLASSES — his signature object:
Large cheap rectangular glasses with thick frames, slightly too big for his face and sitting a little crooked on the big nose. The frame at HIS LEFT temple is wrapped with a lump of tape. Empty frames, no lenses in the clay. The eyes are clearly visible through them.

HAIR — sculpted as broad clay clumps and masses, NOT individual strands:
— Overgrown shaggy haircut, uneven lengths, long overdue for a trim.
— Heavy fringe falling over the forehead down to the top of the gl…
````

### Hands Are Funny Little Things (Talent Contest, Nomination: Wild Card · $30,000)

- Proyek: https://higgsfield.ai/@lindohabie/projects/hands-are-funny-little-things · pembuat @lindohabie (Filmmaker)
- Cerita: When a wayang knight refuses his scripted death, a Javanese shadow puppet performance descends into chaos as he tries to rewrite the story.
- Catatan juri: A bold, unusual idea: shadow-theater characters rebel against their script. AI made it practical to test and explore this kind of unconventional storytelling, which would otherwise take far more time and effort to try.
- Durasi film 7:00 · 2296 generasi · 42731 kredit · 565 klip video · 1444 gambar
- Model: Seedream 5.5 776, Seedance 2.5 565, GPT Image 2.6 425, ElevenLabs Music v2.5 160, Soul Cinematic 140, Seed Audio 1.0 120, Higgsfield Soul V2 82, Sound Effects 8
- Kombinasi lampiran terbanyak: still_ref+start_frame 36%, still_ref 22%, text_only 18%, start_frame 15%, still_ref+start_frame+end_frame 3% · gambar referensi per klip (tengah) 2 · Elements per klip (rata-rata) 0.0
- Folder: 00 Documents (2), Script (1), Storyboard (1), 01 Characters (219), Asisten Dalang (8), Dalang (32), Istri Dalang (8), Pengrawit (31), Penonton (30), Prajurit (9), Punggawa (4), Putri (4), Raja (12), Raksasa (10), Sinden (10), Wira (61), Wira - Bayangan Kelir (12), Wira - Detail Gapit dan Tuding (16), Wira - Kulit Berwarna (26), 02 Locations (259), Dunia Wira - Kit lokasi (look baru) (44), Pendopo - Kit lokasi (look baru) (67), 03 Prop (136), Gamelan (12)
- Judul bagian yang berulang di prompt: `ACTIVE REFERENCES`, `CAMERA`, `AUDIO`, `POSITIVE LOCKS`, `PHYSICS`, `ACTION`, `FORMAT MODE`, `LIGHTING`, `SCENE CONTEXT`, `STYLE`

**Prompt video** · seedance_2_5 · 30 dtk · still_ref+start_frame · lampiran: start_image, image, image, image, image, image, image, image, image, image, image
````text
AUDIO (read first, strict)
The soundtrack is silence except foley and sound effects. Absolutely no music of any kind: no score, no pad, no drone, no melody, no instruments, no gamelan being played, no singing, no voices. Sounds in order: near silence with only the faint hiss of incense; a dry creak of splitting horn fibres; the hiss of the particle burst and a shimmer of sparks; a soft whistling hum that stays with the guiding spark the whole time; creaking wood as pillars grow into trees, trickling water, glass and metal tinkling as lamps unfold, cloth peeling, soft whooshes as puppets are drawn into the sky; the creak of the lamp chain turning; a roar of fire from the garuda's beak; the deep breathing roar of the fire sun; the crackle of creeping growth, wind, rustling leaves, many wingbeats, birdsong; fluttering banners and the creak of the gate opening; a tiny chime as the spark splits and lands; then Wira's heavy ragged breathing.

SCENE CONTEXT
One unbroken 30-second FOLLOW shot. On the dalang side of a Javanese wayang pendopo at night, the dalang's wayang control rod has just snapped in his right hand. From the break a burst of golden magic particles flies out, and ONE bright guiding spark leads the whole journey: the camera rides tight behind this spark every second, like a camera chasing a firefly, never letting it go. Every object a particle touches transforms from that point outward into a living carved-leather wayang world. The people, the gamelan, the gong and the wayang chest never transform. The camera never moves backward inside the pendopo.

ACTIVE REFERENCES
Start frame = exact first frame: extreme close-up from behind the dalang's right shoulder of his right hand (back of the hand, thumb on the left, one red akik ring on the ring finger) gripping the lower half of a snapped horn rod, a hairline crack glowing faintly gold; the garuda blencong in the upper left; the warm kelir behind.
Image 2 = the blencong: a brass garuda statue with open wings perched above a hanging open brass oil bowl with a spout, a small flame from a wick in the spout, hung on a chain. This exact design whenever the blencong is seen.
Image 3 = VISUAL REFERENCE ONLY for the pendopo's design and layout on the dalang side (kelir, banana-trunk rail with the kayon and rows of simpingan puppets on both sides, garuda blencong above the dalang's place, wayang chest on his left, dark pillars, petromax lamps). Do NOT copy its camera angle or composition.
Image 4 = the dalang. Image 5 = his assistant. Image 6 = the sinden. Image 7 = the costume of the gamelan musicians.
Image 8 = Wira: a flat carved painted leather wayang puppet, black face always in PROFILE, gold body - a thin flat leather sheet that breathes like a living man, never a 3D figure, never a frontal face.
Image 9 = the ogre puppet (red face, white body). Image 10 = the soldier puppets.
Image 11 = VISUAL REFERENCE ONLY for the wayang world: its design, materials and colours, and its gate - a single tall paduraksa gate tower of carved red brick with a tiered stepped roof, an arched doorway and carved wooden double doors; red brick walls, meru towers, joglo roofs, carved trees, red-purple dusk sky, carv…
````

**Prompt video** · seedance_2_5 · 15 dtk · still_ref+start_frame · lampiran: start_image, image, image
````text
One continuous 15-second shot, no cuts, from the shoulder of someone in the audience of a village shadow-play at night. The start frame is the exact framing for the whole shot: the glowing amber cloth screen between two dark wooden pillars, carved panels at the sides, a row of audience heads in the foreground. The camera barely moves and never zooms.

Reference image 1 is the carved leather ogre figure; reference image 2 shows how its shadow looks on the cloth. The shadow is deep brown and semi-translucent, with many tiny pinpoints of amber light through the carved holes across the necklace, chest, belly, skirt and curly hair, and a crisp profile face: bulging eye, big nose, open mouth with fangs, crown. The cloth stays rich deep amber.

SIZE: when it is at the cloth, the ogre's shadow is about half the height of the screen, standing near the centre with plenty of empty glowing amber cloth all around it.

The figure is one flat carved leather plate. Its whole lower half, the layered skirt, the legs and the feet, is a single solid plate fused to the body, as stiff as a board, and keeps exactly the same shape and height in every frame. The head and body are part of the same stiff plate, always the same profile. Only the two jointed arms move, each on its own thin stick. The figure's hands always stay below its shoulders, so each arm stick always slants downward as one unbroken straight line from the hand to the bottom edge of the screen; the central stick runs straight down through the body to the bottom edge.

Mood: an ancient, heavy presence; low gamelan, a big gong, a slow drum, a low rough chanting voice.
The screen starts empty. Briefly, near the flame, a soft blurred dark shape appears and quickly settles toward the cloth, sharpening into the crisp ogre shadow at its half-screen size.
Then a calm, natural, ordinary performance, the way a puppeteer normally presents a character, unhurried, with small moves and plenty of stillness: the stiff figure is slid in a little from the side and stops near the centre; it gives small jolts in time with the metal clapper, as if speaking or growling; one arm points forward at chest height, then returns to the hip; the other arm makes a slow small sweep in front of the belly; the figure is slid a little forward, then a little back; once it is shaken briefly; then it stands still, breathing slightly with the flame.

Only this one figure appears. Size changes are smooth. The flame sways and the cloth stirs. The flame, musicians and performer are never seen.

The audience behaves naturally and out of sync, like real people watching a show: someone shifts on the mat, a man scratches his head, two people whisper, one leans forward, a child leans on her mother, an old man stays calm; now and then one person reacts. Never all moving together, never frozen.

Real documentary footage on 35mm film, coarse grain, warm halation, deep blacks, amber firelight against near-black. Sound: low gamelan, rough chanting, metal claps with the small jolts, lamp hiss, soft whispers.
````

**Prompt video** · seedance_2_5 · 30 dtk · still_ref · lampiran: image, image, image, image, image, image, image, image
````text
SCENE CONTEXT
One unbroken 30-second shot; the camera never stops moving and never cuts. On the dalang side of a Javanese wayang pendopo at night, a broken piece of a wayang control rod falls to the floor. A wide burst of tiny golden magic particles flies out of its crack. Every OBJECT a particle touches transforms on the spot, the change creeping outward from the touch point like roots: thin glowing carved lines spread across the surface and the shape changes as they spread. The people never transform. Then the camera enters a living world where everything is carved, painted leather. The pendopo part is fast; the wayang world part is long and unhurried.

ACTIVE REFERENCES
Image 1 = the broken horn control rod piece: its exact shape, colour and splintered end only.
Image 2 = the dalang. Image 3 = his assistant. Image 4 = the sinden. Image 5 = the gamelan musicians.
Image 6 = Wira: black profile face, gold body - a thin flat leather sheet that breathes like a living man.
Image 7 = the ogre puppet (red face, white body). Image 8 = the soldier puppets.
Reference poses, backgrounds and lighting are not inherited.

LOCATION (described in words, original camera angles below)
Pendopo: dark worn teak floorboards, dark carved wooden pillars, petromax lamps hanging from the front pillars, a cream cotton kelir screen stretched in a wooden frame, below it a long banana-trunk rail with flat leather puppets planted at both ends, the blencong - a brass oil lamp shaped like a garuda bird with a small live flame - hanging on a chain above the dalang's head, a wooden wayang chest, bronze gamelan.
Layout, camera always on the dalang side so EVERY person is seen from BEHIND: the dalang sits cross-legged in the centre behind the banana-trunk rail facing the kelir; the wayang chest on his LEFT; the assistant slightly to his right and behind him; behind them the gamelan rows with musicians; the sinden kneels front-right of the gamelan, facing the kelir. All people sit frozen still the whole time and never change.
Wayang world: everything is carved, painted, perforated leather - a kingdom of red brick walls, tiered meru towers, joglo roofs and a damaged red carved gate; carved trees, hills, a carved river; red-purple dusk sky, carved clouds, carved smoke; carved birds.

ACTION TIMELINE
0-2s - Floor level, camera tilted 15 degrees (dutch), waiting on the dark teak floor. The broken rod piece drops in from the top of frame, bounces twice on the boards with a hard knock, spins a little and comes to rest. END STATE: the rod piece lies still on the floor.
2-3s - The camera pushes into an extreme close-up of its splintered crack; the fibres tremble and begin to glow gold. END STATE: the crack fills the frame.
3-5s - The crack erupts in a WIDE fan of dozens of golden particles shooting in every direction toward different objects. The camera whips around to lock onto one main particle, bigger and brighter. END STATE: chasing the main particle forward.
5-8s - Fast low tracking forward between the frozen backs of the gamelan musicians. Particles land and the change creeps from each touch point like roots, quickly: pillars grow carved bark and spiral up into carved trees; floo…
````

**Prompt gambar (character sheet)** · seedream_5_5
````text
Character turnaround model sheet photograph, four consistent full-body views of the same original elderly Javanese dalang standing in a row, evenly spaced, left to right: front view, 3/4 view, side profile facing left, and back view. Identical original character in all four views, single character only, no other people, real photograph not illustration.

The man and his costume are exactly the man in image 1, with his face exactly the real man in image 2: lean wrinkled face, thin grey moustache, dark sun-browned skin. Standing upright, arms relaxed at his sides, whole body head to toe visible in every view, feet in simple dark leather sandals.

Correction to image 1: the headcloth is a proper Surakarta-style blangkon, a firm, pre-shaped, structured batik cap that fits close to the head like a helmet, with a smooth flat back and NO bun or knot at the back, two short stiff pointed flaps at the lower back; not a tied cloth, no loose ends. Blangkon and long jarik wrap skirt of the sogan parang batik in image 3. Black high-collared beskap jacket of the black cotton drill in image 4, cut asymmetrically, front curving open to the right. In the back view a keris lies horizontally across the back of the waist, its polished timoho wood sheath from image 5 sticking out on his left and the dark carved hilt on his right; in the side and 3/4 views the keris is visible behind the waist. A silver ring with a red-brown agate on his right ring finger.

Plain warm grey seamless studio backdrop, soft even diffused light, consistent lighting across all four views, real fabric texture and wear, natural unsaturated colours, slight film grain. No text, no labels, no arrows, no frame borders, no props, no extra people, no plastic skin.
````

**Prompt gambar (location)** · seedream_5_5
````text
Character turnaround sheet photograph of one real Javanese woman around 60 years old, the same person in four views side by side on one sheet: front, three-quarter front, side profile, back. Her face, skin, silver-grey hair and simple low bun at the nape are exactly the real woman from image 1: the same face, real skin, pores, fine wrinkles. She is wearing late-night home clothes: a loose knee-to-ankle length cotton daster house dress in faded brown and indigo Javanese batik pattern (kawung or parang motif), washed many times, colours softened, slightly crumpled; a thin worn beige selendang shawl draped over both shoulders; bare feet in simple rubber sandals. Hands empty and relaxed at her sides, calm warm patient expression, natural upright posture of a woman her age. Full body visible head to toe in every view, all four views at the same scale. Real photograph: plain dark charcoal grey seamless backdrop, even soft frontal light with a gentle shadow, real fabric texture, natural unsaturated colours. No text, no labels.
````

### Cardboard Kingdom (Talent Contest, Nomination: Art Direction · $30,000)

- Proyek: https://higgsfield.ai/@swannyoann/projects/cardboard-kingdom · pembuat @swannyoann (Film Director)
- Cerita: One summer, three kids form a tribe, tell legends of a cardboard monster and rule a wasteland kingdom. But some realities can’t be outrun.
- Catatan juri: Childhood imagination made visible: a carefully designed cardboard world where children escape reality, with a deliberate look held across characters, environments and every frame.
- Durasi film 6:42 · 1988 generasi · 134836 kredit · 410 klip video · 1508 gambar
- Model: Seedream 5.0 Pro 1175, Seedance 2.5 443, Seedream 5.5 270, Higgsfield Soul V2 30, Seedream 4.5 30, Nano Banana Pro 30, Soul Cinematic 6, GPT Image 2.6 4
- Kombinasi lampiran terbanyak: elements+still_ref 63%, still_ref 30%, elements 7% · gambar referensi per klip (tengah) 2 · Elements per klip (rata-rata) 6.0
- Elements (80): `tom` (character, 200×), `kaya` (character, 193×), `tom_mask` (prop, 192×), `ryan` (character, 178×), `kaya_mask` (character, 168×), `ryan_mask` (prop, 162×), `kaya_cloths_tipi` (character, 106×), `prop_tipi_v1` (prop, 104×), `tom_cloths_tipi` (character, 101×), `ryan_cloths_tipi` (character, 99×), `zark` (character, 88×), `bateau_carton` (prop, 55×), `kaya_cloths_pirate` (character, 42×), `drapeau_tribu` (prop, 38×)
- Folder: 01_CHARACTER (45), KAYA (5), RYAN (7), TOM (12), ZARK (19), 02_LOCATION (44), IMAGINARY WORLDS (13), THE KINGDOM (17), TOM'S BEDROOM (1), TOWN AND HOUSE (3), TRIBE'S TEEPEE (10), 03_PROPS (80), DRAW (27), DRAW SOURCES GENERATIONS (20), 04_SEQUENCES elements+generations (485), 01_TEEPEE FIRECAMP (69), 02_KINGDOM (46), 03_DAD_BACKHOME (25), 04_RENDEZ-VOUS (118), 05_DEER (55), 06_BEDROOM (4), 07_PIRATES (116), 08_FIRE (32), 09_END (20)

**Prompt video** · seedance_2_5 · 12 dtk · elements+still_ref+multi_shot · Elements: ryan_cloths_pirate, kaya, kaya_mask, kaya_cloths_pirate, prop_tipi_v1, tom_mask, tom_cloths_pirate, ryan, tom, ryan_mask · lampiran: image, image, image, image, image, image
````text
FORMAT: 12s / 5 SHOTS / Inside the cardboard tipi, Tom briefs his two friends: no more school, they will build a raft and leave on an adventure together.

SUBJECT: @tom. A boy of about ten, short messy brown hair with a straight fringe, blue eyes, freckles. The leader of the tribe, excited and serious. His cardboard devil mask @tom_mask covers his whole head and face. The mouth of the mask is only sculpted and painted in relief, with cardboard fangs: it is a solid closed cardboard surface. There is NO hole and NO opening at the mouth of the mask, and Tom's real mouth is completely hidden behind it, never visible. Only his eyes show through the two eye holes.

SECONDARY SUBJECT: @kaya. A girl of about ten, long straight copper-red hair, pale freckled skin, green-grey eyes. Here she is sad and withdrawn. Her cardboard deer mask @kaya_mask covers her face from forehead to above the upper lip, her mouth and chin stay visible.

THIRD SUBJECT: @ryan. A boy of about seven, short curly light-brown hair with blond tips, warm brown skin, grey-green eyes. Eager and loyal. His cardboard horned mask @ryan_mask covers his whole head, his eyes show through two round eye holes.

WARDROBE @tom: exactly as in @tom_cloths_pirate: royal-blue short-sleeve sweatshirt with mustard-yellow raglan shoulders and a white script print on the chest, black washed cargo shorts, white socks with red and blue stripes, worn grey sneakers. Mask @tom_mask on his head. Identical in every shot.
WARDROBE @kaya: exactly as in @kaya_cloths_pirate: oversized orange t-shirt with a large white and yellow daisy print, blue satin running shorts with multicolored side stripes, pastel cream, pink, yellow and teal sneakers. Mask @kaya_mask on her head. Identical in every shot.
WARDROBE @ryan: exactly as in @ryan_cloths_pirate: oversized cream sweatshirt with green and lilac color-block shapes, teal corduroy dungarees with a brown chest pocket and mint straps, white velcro sneakers with black details. Mask @ryan_mask on his head. Identical in every shot.

HERO PROPS: the child-sized cardboard tipi @prop_tipi_v1, always the same one, only one. The three masks @tom_mask, @kaya_mask, @ryan_mask, worn by the children for the whole sequence. A single classic plain white sheet of paper, held by Tom in shot 5 only, on which is the child's marker and paint drawing from <<<image_6>>>, reproduced faithfully: a pirate ship with an orange-red hull with round porthole circles, two yellow sails, a green mast, a black pirate flag with a white skull and crossbones, thick blue wavy sea, small fish and a sea creature at the bottom, a scribbled yellow sun at the top left and blue outlined clouds at the top. The drawing fills the white sheet, which is held in landscape orientation. The sheet is white paper, not cardboard. The mask of Tom is a closed solid cardboard surface at the mouth, no hole, no opening.

ENVIRONMENT: (A) Exterior, from <<<image_1>>>: the cardboard tipi under a big old oak tree with a rope swing hanging beside it, a calm misty lake in the soft background, dark damp earth and grass, an overcast cool morning, the day after. (B) Interior of the tipi: a small child-sized space, the conical walls …
````

**Prompt video** · seedance_2_5 · 30 dtk · still_ref+multi_shot · lampiran: image, image, image, image, image, image, image, image
````text
FORMAT: 30s / 8 SHOTS / The camera glides into a cardboard tipi at dusk, then discovers, one after another in close-up, seven hand-drawn crayon drawings painted directly on the cardboard panels of its inner walls, lit only by the flickering light of a wood fire burning outside the tipi, off-screen.

SUBJECT: The inner walls of the tipi from <<<image_1>>> and the seven hand-drawn drawings on them, shown exactly as in <<<image_2>>>, <<<image_3>>>, <<<image_4>>>, <<<image_5>>>, <<<image_6>>>, <<<image_7>>> and <<<image_8>>>. Each drawing is a childlike crayon and felt-tip drawing drawn directly on one of the cardboard panels that make up the wall of the tipi itself, flat and completely static. The drawings are part of the wall, not separate sheets.

SECONDARY SUBJECT: The firelight. A warm orange flickering light coming from a wood fire that burns outside the tipi, off-screen, low on the ground beside the entrance. The fire itself is never in front of the camera and never in the frame: the camera only ever sees its light. The light pulses with the strength of the flames: sometimes stronger, sometimes weaker. It flickers on the outside of the tipi, through the entrance, and on the inner walls. Only the light and the shadows move, never the drawings.

WARDROBE: None. No characters in this sequence.

HERO PROPS: The tipi <<<image_1>>>, made of patchwork pastel cardboard panels (pink, yellow with white dots, teal, orange with drops, black and white checkers), held with translucent tape, with torn corrugated edges and a dark open entrance. Its walls slope inward toward the top. Inside, the cardboard panels that form the walls, assembled like a patchwork with torn corrugated edges and clear tape, with the edges of neighboring panels and drawings partly visible around each drawing. The floor inside is bare earth: nothing is drawn or placed on it.
The seven drawings, in this order, each drawn directly on a panel of the tipi wall:
- <<<image_2>>>: four stick figures with big crayon masks dancing around a big crayon-drawn bonfire (a flat drawing in crayon, not a real fire) and a dark green tree, with a black bird with a yellow beak and spread wings at the top edge. This drawing is visible on the sloping inner wall at the back of the tipi, from the outside, through the entrance, in SHOT 1.
- <<<image_3>>>: a huge orange hairy fanged creature facing a huge dark navy horned creature with an open red mouth and white teeth, a tiny masked stick figure holding a red-tipped spear between them.
- <<<image_4>>>: two green frog-like monsters with big eyes (one spiral, one with a cross) and orange zigzag mouths, standing in a blue pond, with a bare black dead tree on the right and clouds above.
- <<<image_5>>>: a house with a red roof and a scribbled smoke cloud, a garden gnome with a red hat and a pink nose, and a shaggy black long-beaked bird creature with three eyes.
- <<<image_6>>>: a red school building with a clock and a flag, yellow hand-drawn letters across it and a sad child behind the bars of the door, with a deer in purple flowers below.
- <<<image_7>>>: a smiling blue monster with four yellow eyes, raised arms, yellow lightning bolts and a curly tail, wit…
````

**Prompt video** · seedance_2_5 · 6 dtk · elements+multi_shot · Elements: kaya_cloths_tipi, tom_cloths_tipi, grenaderouge, dessert_loc3, kaya, loup, flingue, zark, tom_mask, ryan, ryan_cloths_tipi, tom, ryan_mask
````text
FORMAT: 8s / 3 SHOTS / Three children on a cardboard wolf chase the cardboard monster Zark, Tom pulls the pin of a cardboard grenade, the wolf stops in front of Zark

SUBJECT: @ryan. Ryan, about 7 years old, small and light, curly dark hair with sun-bleached blond tips (always hidden under his mask), brown skin, grey-green eyes. Loud, excitable, the youngest of the tribe.

SECONDARY SUBJECT: @tom. Tom, about 10 years old, lean, short messy brown hair with a heavy fringe, blue eyes, freckles. Eager, impulsive, the one who throws things.

THIRD SUBJECT: @kaya. Kaya, about 9 years old, long straight copper-red hair, green-grey eyes, freckles, pale skin. Bold, the leader, always in front.

CREATURES: @loup is the cardboard wolf. @zark is Zark, the giant cardboard monster. Both are clearly made of layered corrugated cardboard, with torn edges and visible flutes, but move like living animals.

WARDROBE @ryan: @ryan_mask is a full-head cardboard mask, yellow with white cloud shapes, purple cut-paper crest, two curved horns banded blue, yellow and orange, round yellow ears, white speckled face with two round blue-rimmed eye holes, sculpted open mouth with teeth and a red tongue. The mask covers his hair, forehead, ears and chin completely: only his eyes are visible. @ryan_cloths_tipi is his clothing: green sweatshirt with blue polo collar, red and yellow button placket, yellow left sleeve panel and red right sleeve panel, baggy washed black jeans with elastic ankle cuffs and a white drawstring, chunky white velcro sneakers, scuffed. Second-hand clothes, lightly worn, softened and slightly faded fabric.

WARDROBE @tom: @tom_mask is a cardboard head mask with four pink dotted horns, a dark teal triangle over forehead and nose with a painted flame, teal spiral ornaments, white upper face with teal dashes, orange ears, light-blue lower face, large yellow fangs around a sculpted purple-lipped mouth. The mouth of the mask is completely sealed: no opening, Tom's mouth and chin are never visible. Only his blue eyes show through two oval eye holes. Blue cord ties at the sides. @tom_cloths_tipi is his clothing: faded yellow T-shirt with a hand-printed red sun, navy satin shorts with white piping and side pockets, white crew socks, worn beige-grey chunky sneakers with cream laces. Second-hand, lightly worn.

WARDROBE @kaya: @kaya_mask-1 is a half mask of a deer in painted cardboard (orange, cream, pink and teal), two paper-wrapped cardboard antlers, pointed orange and pink ears, red round cheek discs, pink cord ties. Her eyes, mouth and chin are visible below the muzzle, her long red hair falls over her shoulders. @kaya_cloths_tipi is her clothing: lilac satin bomber with cream shoulder panels and striped ribbed cuffs and hem, worn open over a cream T-shirt, wide pleated blue jeans with rolled cuffs, dark speckled socks, chunky pastel sneakers (cream, pink, yellow, teal). Second-hand, lightly worn. No brand, logo or text on any clothing or shoe.

HERO PROPS: @flingue is the cardboard revolver, loaded with crumpled colored paper balls. Kaya holds it in her right hand, it is not fired in these shots. @grenaderouge is the cardboard grenade, and it must look exactl…
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
2 photographs of the same SUBJECT. Arranged side by side on a plain, uniform neutral medium-gray studio background, a film character sheet: the same real person in both, consistent from one panel to the other.

FULL-BODY FRONT PHOTO (left panel): the silhouette of @img1 stands upright in a full-length front view, from the feet to the base of the neck: the frame cuts off cleanly and flat at the base of the neck, with no head at all, a straight horizontal crop, arms relaxed along the body.

FULL-BODY BACK PHOTO (right panel): the same full-length standing pose, seen from behind, from the feet to the head, arms relaxed along the body.

HAIRSTYLE SEEN FROM BEHIND: the haircut of @img1 seen from the back, long, falling straight to the middle of the back below the shoulder blades, with a smooth, fine, silky straight texture and a color of warm copper-ginger red with lighter golden-orange strands where the light hits. The nape is fully covered by the fall of the hair, with a natural, slightly uneven blunt-cut finish and softly thinned, wispy ends. The volume on top of the skull is flat and smooth, lying close to the scalp, and the sides are tucked behind the ears and fall straight down along the back of the head and over the shoulders. Visible details: a clean center part running from the crown, fine flyaway strands catching the light around the head and shoulders, a few loose strands falling across the back, no cowlicks.

WARDROBE:
- Top garment: a short-sleeved cropped t-shirt in soft cotton jersey, plain pastel sky-blue, boxy oversized cut sized for an 8-year-old child, wide ribbed crew neck, dropped shoulders, short wide sleeves ending above the elbow, a straight hem ending at the waist, completely plain fabric with no print, no logo and no text on the front or the back, with a slightly washed, soft, lived-in look.
- Bottom garment: elasticated-waist shorts in soft cotton terry jersey, in a two-tone color-block design split vertically down the center, one half cream white and the other half pale butter-yellow (cream white on the left of the frame and pale yellow on the right in the front view), loose straight cut sized for an 8-year-old child, wide flat elastic wai…
````

**Prompt gambar (location)** · seedream_v5_pro
````text
Ultra-realistic cinematic portrait photograph of the child shown in <<<image_1>>> wearing a hand-made full-head tribal-inspired cardboard mask with two thick curved horns, folk-art paper-craft style. The mask is child-sized, about 43 cm tall including the horns, about 26 cm wide, about 39 cm wide with the side discs and about 44 cm across the horn tips, front view.

CHILD & FIT: the child from <<<image_1>>>, with exactly the same body, build, skin tone, proportions and clothing as in <<<image_1>>>, wears the mask over the entire head. The head is completely covered: no face, hair or ears are visible, only the child's real eyes, seen through the two eye holes. The head of the child is about 14 cm wide, 17 cm deep and 19 cm tall; the inner cavity of the mask is about 18 cm wide, 20 cm deep and 25 cm tall, so the shell stands about 2 to 4 cm off the head on each side and above it, held by an inner cardboard ring band and folded struts. The lower rim of the mask rests on the child's shoulders and collarbones, hiding the neck and chin. The child's eyes are centered in the two eye holes, about 14.5 cm above the rim, about 5 cm holes with a 7.5 cm distance between them; the eyes are open and look straight into the camera, the eyeballs and a little skin around them visible against the dark raw-cardboard interior of the mask. The mouth of the mask is a blind recessed opening; the child's mouth is hidden behind it. The child stands upright and relaxed, shoulders level, arms hanging naturally at the sides, hands out of the frame, facing the camera, head straight, no tilt. The mask sits straight, its weight visibly carried by the shoulders, the wide side discs and the horns sticking out beyond the width of the head, the cardboard slightly too big for the child, as a hand-made mask is.

OBJECT DESCRIPTION: a full-head mask covering an entire child's head, open at the bottom, built like a chunky, slightly oversized hand-cut cardboard helmet: an angular, faceted, low-poly head block of flat planes meeting at crisp folded edges, a boxy jaw guard, a layered cap and two thick curved horns. PROPORTIONS: head block about 29 cm tall from the lower rim to the top of the cap, horns ri…
````

### You're Here - I'm Not (Talent Contest, Nomination: Art Direction · $30,000)

- Proyek: https://higgsfield.ai/@davidacfilm/projects/you-re-here-i-m-not · pembuat @davidacfilm (Writer-Director)
- Cerita: A scientist, absorbed in the greatest project of his life, neglects the one thing an AI can never replace: the love of a real person. 
- Catatan juri: Painterly, vibrant imagery turns the whole film into a visual poem about people so absorbed in what they do that they lose sight of what matters most.
- Durasi film 6:56 · 1947 generasi · 21543 kredit · 614 klip video · 1333 gambar
- Model: Seedream 5.5 1126, Seedance 2.5 614, Seedream 5.0 Pro 190, GPT Image 2.6 14, Nano Banana 2.1 3
- Kombinasi lampiran terbanyak: elements+still_ref 23%, still_ref+video_ref 21%, elements+still_ref+video_ref 15%, elements+video_ref 15%, elements 13% · gambar referensi per klip (tengah) 3 · Elements per klip (rata-rata) 4.5
- Elements (99): `char_yhin_da-v1` (character, 179×), `polaroid` (prop, 128×), `cuaderno_javier` (prop, 105×), `taza_cafe` (prop, 103×), `movie_art_style` (other, 97×), `vivian` (character, 95×), `javier_jov` (character, 91×), `lapiz` (prop, 81×), `char_javier_mayor_v2_v1` (character, 80×), `robota_cardigan` (character, 67×), `prop_manta_amarilla` (prop, 61×), `javier_joven` (character, 59×), `prop_shot_salto_angel` (prop, 55×), `prop_shot_merida` (prop, 55×)
- Folder: Characters (69), Coffe - Extras (8), Creatures (3), Main Characters (16), Roraima - Extras (2), Tovar - Extras (5), Cover (4), Locations (184), Previz (52), Props (73), Referece Style (13), Shots (3), SCENES (626), Fix Shots (53), INTRO (18), POST-CREDITS (20), SCENE 1 (69), SCENE 2 (30), SCENE 3 (15), SCENE 4 (24), SCENE 5 (52), SCENE 6 (15), SCENE 7 (59), SCENE 8 (11)
- Judul bagian yang berulang di prompt: `ACTIVE REFERENCES`, `RULES`
- Contoh edit gambar pendek: "Apply dabs of suntan lotion to the shoulders, cheeks, and forehead." · "Apply dabs of suntan lotion to the shoulders, cheeks, and forehead." · "Give me the back of the camera." · "edita la personaje y hazle los zapatos color beige más claro"

**Prompt video** · seedance_2_5 · 6 dtk · elements+still_ref · Elements: cafe_v4, cafe_paandero, repisa_final · lampiran: image
````text
【风格总纲·油画笔触V3·真实与笔触的混合】电影级真实的三维体积、真实的光影物理与景深——所有表面的质感由可见的手绘油画笔触构成：墙面、木地板、布料、纸张、金属、皮肤、头发上都有方向性的厚涂笔触brushstrokes、颜料肌理与画布纹理，笔触顺着形体结构走向；光影过渡处笔触明显如厚涂油画impasto；边缘保持绘画性的柔和笔触收边，一切物体的边缘由笔触与笔触的相接自然形成。整体如一幅会动的写实油画：真实的空间、真实的光、绘画的皮肤，全部表面为哑光的颜料质感，亮部为厚涂上去的亮色笔触。本风格是画面的最高法则：参考图只提供身份信息（面部特征、身材比例、发型剪影与服装样式）与场景布局信息，其材质、光泽与渲染方式由本风格取代——角色与场景以油画笔触语言绘制呈现，角色适应风格。

【动画技法·顿挫感·表情表演优先】混合帧率：3D角色为基底，2D效果ON TWOS（12fps）顿挫感；逐姿势keyframe、STEPPED顿挫，能看清每个姿势；关键姿势HOLD定格带细微moving-hold微动。面部表演为核心：眉毛、眼睑、嘴角、脸颊作为独立的表演部件逐姿势变化，夸张而真挚。表情与动作变化时，表面的笔触随形体流动变形、始终顺着结构走向。摄影机流畅缓慢，与顿挫的角色形成对比。

【动画十二法则】全程应用迪士尼动画十二法则：挤压与拉伸、预备动作、演出布局、逐姿势、跟随与重叠动作、缓入缓出、弧线运动、次要动作、节奏、夸张的校准、扎实的造型、吸引力。每个镜头的动作都写明预备、弧线与跟随。

【光的法则·光是真实的】光不是画出来的笔触、光是真实的照明：所有光束为真实的物理体积光——穿过空气中真实的薄雾/尘埃而可见、有真实的衰减、柔和的光缘与空气中的散射；光落在何处、何处的厚涂笔触与颜料肌理就被真实地照亮——被照亮的表面是画、光本身不是画。真实的定向光在人物身上产生真实的受光面、背光面、投影与逆光轮光；真实的景深产生真实的光学虚化。

【镜头的法则·虚化压过笔触】摄影机是一台真实的镜头、拍摄着这个画出来的世界——而虚化的法则高于绘画的法则：焦点之内、厚涂笔触与颜料肌理清晰锐利；焦点之外、真实的镜头光学接管一切——失焦处被光学虚化溶成柔软模糊的色团：任何笔触、任何笔触的边缘、任何绘画的痕迹都在失焦中被镜头溶化、不再可辨；失焦的人影为边缘模糊的柔软暗团（绝不是边缘清晰的剪影、绝不是带笔触的画出来的人形）、失焦的光化成柔软的圆形bokeh；离焦点越远、溶得越软。虚化只由镜头光学产生——虚化处没有绘画、只有模糊。

【同光法则·一个画面一种光】每一个镜头里只存在一种光的现实：画面中的所有人物与环境永远浸在同一套光里——同一个方向、同一个颜色、同一套hex。同一个画面里的两个人、他们的受光面是同一个颜色、背光面是同一个颜色、与背景的光色同族——绝不出现一个人是暖色而另一个人是冷色、绝不出现人物与背景属于不同的光的世界。当一个人物从一种光走进另一种光、其肤色在走入的那一刻整体切换到新的光色——切换干净彻底、没有残留。

【色彩法则·固有色与中性白光·白平衡】画面的白平衡为严格中性：白色就是白色，没有黄色、琥珀色或绿色的色罩。画面曝光正常：亮部不过曝、暗部有真实的分量、画面不发白、无灰雾。两层色彩：第一层固有色——场景中每件物体保有自己真实的颜色，色相对比真实丰富；第二层光——场景的光洒在这些固有色上、使其清晰饱满、不改变本色、不染金黄。唯一达到最高饱和的色彩族：紫#6B3FA0（阴影深李紫#3A1F5C、高光粉#E58BB5）、泡泡糖粉#FF8FC0与泡泡糖青绿#4FD6C8——全画面唯一的饱和色心脏、如画面中最厚的一块颜料，其余一切物体的紫色系、粉色系与青绿色系比它低两档饱和。阴影为中性暖灰、以厚涂色层分层、层次丰富、影中固有色可辨。

【本场色彩·锚定hex】场景中每件物体的固有色与@cafe_v4完全一致。本场为清晨，按氛围派生光色：从咖啡馆的大窗斜照进来的低角度晨光为暖光#F2D2A0、受光边缘#C98E4A；阴影里的白色仍是中性的白，固有色在晨光下清晰可辨，画面不整体染黄。全场最鲜艳的是窗外那棵五月兰花树和窗台上的紫红色兰花。窗外的五月兰花树是一棵洋紫荆：枝头开满大朵粉紫色的花，每一朵都像一朵兰花，五片宽大的花瓣，其中一片带深紫色的纹路，没有一朵黄色的花。

【画面语言】全片是三维动画：道具、人物和咖啡馆都是有真实体积的三维形体，在真实的三维空间里被真实的光照亮；画面移动时，前景、中景、背景有清楚的视差。电影感构图，画面分前景、中景、背景三层。中长焦的透视，浅景深：主体清晰，背景虚化成圆形的柔和光斑。高光处有柔和的泛光。画面运动平稳，缓起缓停。画幅21:9，时长5秒，两个镜头硬切。

【参考】@cafe_v4 是咖啡馆的场景参考，空间、陈设、窗户、吧台、后墙、吊灯和光线都以它为准。@repisa_final 是后墙上那块搁板的道具参考：搁板和搁板上的所有物件——它们的数量、形状、大小、颜色、材质和排列——都完全以它为准，不增不减、不改变。@cafe_paandero 是咖啡馆的面包师，他的脸、发型、身材和制服都以它为准：黑色宽松针织毛衣、芥末黄围裙、喇叭裤。他手里那块小黑板没有参考图，按下面的文字描述。

【场景】加拉加斯一家二楼的小咖啡馆 @cafe_v4，清晨刚开门，店里只有面包师@cafe_paandero一个人。咖啡馆左侧是一排装着墨绿色铸铁窗栅、挂着粉色亚麻窗帘的大窗，窗台上摆着兰花和天竺葵，窗外是开满粉紫色花的五月兰花树。右侧是灰青绿色瓷砖、蜂蜜色木台面的长吧台，吧台上方垂着两盏暖光的吊灯。咖啡馆后墙正中是通往厨房的木门框；门框右边的墙上钉着@repisa_final，和参考图完全一样。
那块小黑板：一块可以拿在手里的小黑板，大约一本大画册的大小，板面是深墨绿近黑的哑光颜色、带着擦过的淡淡白色粉笔雾痕，四周是蜂蜜色的旧木框，木框的角有磨损。板面上只写着一句白色粉笔手写的英文，分两行：
"Created By David Carvajal"
"& Daniel Carvajal"
——字母、大小写和"&"都完全按照这里写的，拼写正确，清晰可读。

【分镜】
镜头一（0–2秒）近景，微仰，缓慢向右横摇：沿着@repisa_final从搁板的左端摇到右端，搁板上的物件一件一件从画面里经过，和参考图完全一样；前景右侧吧台上方的吊灯虚成一团暖色光斑。背景是后墙的奶油白墙面。景深：焦点随横摇依次落在经过的物件上。点缀：晨光从左边斜照过来，在每件物件的左侧勾出暖色的亮边，物件在墙上投下向右的斜影；金属表面上有一点亮光一闪；光里飘着稀疏的发亮浮尘，一粒较大的浮尘从物件前慢慢飘过。物理：所有物件静止在搁板上，投下稳定的影子；浮尘缓慢下沉。

镜头二（2–5秒）过肩近景，越过@cafe_paandero的右肩，缓慢推近。他站在吧台里面，背对着我们、面朝吧台；左手扶着小黑板的左上角，把小黑板竖着靠在蜂蜜色的木台面上、微微向后仰，板面正对着我们；右手捏着一截白色粉笔在板面上写字。画面左边三分之一是他的右肩、黑色针织毛衣的粗针纹路、耳朵和后脑的一侧，失焦；画面右边三分之二是小黑板，清晰。这句话大部分已经写好了：第一行"Created By David Carvajal"和第二行的"& Daniel Carva"已经在板上；镜头开始时，粉笔尖正停在"Carva"的后面。
2.0–2.4秒：预备——他的右手腕微微后收，粉笔尖离开板面一点点；
2.4–3.8秒：他一笔一笔写完最后三个字母"j"、"a"、"l"：写"j"时手腕向下拉出一道弧线，弯钩收得干脆；"a"…
````

**Prompt video** · seedance_2_5 · 21 dtk · still_ref+video_ref · lampiran: video, video, image
````text
# LO BANAL — R7 → transition → R88: the orchid carries us from the cable car to the river (21s, one continuous generation)

ACTIVE REFERENCES
<<<video_1>>> = clip R7, inside the cable car (12s, 288 frames): Vivian and Javier sit side by side at the big window with the snowy summit station behind them; she tries again and again to get his attention, touches his shoulder and takes selfies with the instant camera, while he keeps writing in his notebook; at the end she turns her back to us and looks out of the window, and on the right Javier keeps writing with his head down.
<<<video_2>>> = clip R88, the river (6.042s, 145 frames): one big pink orchid floats in the air in the center of the frame, turning slowly on its vertical axis, sharp and glowing at its edges, in front of a soft golden bokeh of sun rays, mist and dark water; it comes down and lands on the water with soft circular ripples and its reflection; the focus opens onto the boat with the guide, Vivian and Javier; small blossoms drift through the sun rays, and a pink river dolphin leaps out of the water on the right and dives back in.
<<<image_1>>> = THE ORCHID: its exact shape, five pink petals, the magenta lip and the warm center. Its grey background is not part of the scene. It is the MAIN flower of the transition.

THIS GENERATION CONTAINS THE WHOLE OF R7, THE TRANSITION AND THE WHOLE OF R88:
· 0–12s = <<<video_1>>> reproduced COMPLETE and EXACTLY, frame by frame.
· 12–14.958s = THE TRANSITION (the only new part), subtle and natural, like a touch of beauty in the shot: a few small pink blossoms begin to drift into the frame from the upper left, light and scattered, and among them comes the main orchid, floating down softly like a falling leaf. The small blossoms keep drifting past and leave the frame; the main orchid slows, settles in the center and comes closer, while everything behind it melts out of focus into the golden light of the river.
· 14.958–21s = <<<video_2>>> reproduced COMPLETE and EXACTLY, frame by frame, all 6.042 seconds, including the orchid landing, the boat and the dolphin's leap.
One continuous shot, no cuts. The main orchid is the bridge: the eye finds it gently among the other blossoms and follows it, and the world behind it changes.

【风格总纲·油画笔触V3·真实与笔触的混合】电影级真实的三维体积、真实的光影物理与景深——所有表面的质感由可见的手绘油画笔触构成：墙面、木地板、布料、纸张、金属、陶瓷、皮肤、头发上都有方向性的厚涂笔触brushstrokes、颜料肌理与画布纹理，笔触顺着形体结构走向；光影过渡处笔触明显如厚涂油画impasto；边缘保持绘画性的柔和笔触收边，一切物体的边缘由笔触与笔触的相接自然形成。整体如一幅会动的写实油画：真实的空间、真实的光、绘画的皮肤，全部表面为哑光的颜料质感，亮部为厚涂上去的亮色笔触。本风格是画面的最高法则：参考图只提供身份信息（面部特征、身材比例、发型剪影与服装样式）与场景布局信息，其材质、光泽与渲染方式由本风格取代——角色与场景以油画笔触语言绘制呈现，角色适应风格。

【光的法则·光是真实的】光不是画出来的笔触、光是真实的照明：所有光束为真实的物理体积光——穿过空气中真实的薄雾/尘埃而可见、有真实的衰减、柔和的光缘与空气中的散射；光落在何处、何处的厚涂笔触与颜料肌理就被真实地照亮——被照亮的表面是画、光本身不是画。真实的定向光在人物身上产生真实的受光面、背光面、投影与逆光轮光；真实的景深产生真实的光学虚化。

【色彩法则·固有色与中性白光·白平衡】画面的白平衡为严格中性：白色就是白色，没有黄色、琥珀色或绿色的色罩。画面曝光正常：亮部不过曝、暗部有真实的分量、画面不发白、无灰雾。两层色彩：第一层固有色——场景中每件物体保有自己真实的颜色，色相对比真实丰富；第二层光——场景的光洒在这些固有色上、使其清晰饱满、不改变本色、不染金黄。唯一达到最高饱和的色彩族：紫#6B3FA0（阴影深李紫#3A1F5C、高光粉#E58BB5）、泡泡糖粉#FF8FC0与泡泡糖青绿#4FD6C8——全画面唯一的饱和色心脏、如画面中最厚的一块颜料，其余一切物体的紫色系、粉色系与青绿色系比它低两档饱和。阴影为中性暖灰、以厚涂色层分层、层次丰富、影中固有色可辨。

【画面语言】一次连续生成，没有剪辑，画幅与<<<video_1>>>和<<<video_2>>>相同的宽银幕。总时长21秒：0–12秒完整重现<<<video_1>>>，12–1…
````

**Prompt video** · seedance_2_5 · 22 dtk · elements+still_ref+video_ref · Elements: prop_caja_recuerdos, char_beep_v14n_no_accesories_hands, char_javier_mayor_v2_v1, prop_shot_salto_angel, polaroid_atras, prop_shot_los_roques, prop_shot_merida, prop_shot_caracas, prop_shot_tovar, prop_woman_robot_parts_accesories, char_yhin_da-v1, loc_home_woman_robot_scene, prop_manta_amarilla, polaroid, char_beep_v14n, loc_make_robot, cardigan · lampiran: image, image, image, image, image, image, image, video
````text
Using the style and cinematic style and art of  and create the new scene.

【风格总纲·油画笔触V3·真实与笔触的混合】电影级真实的三维体积、真实的光影物理与景深——所有表面的质感由可见的手绘油画笔触构成：墙面、木地板、布料、纸张、金属、皮肤、头发上都有方向性的厚涂笔触brushstrokes、颜料肌理与画布纹理，笔触顺着形体结构走向；光影过渡处笔触明显如厚涂油画impasto；边缘保持绘画性的柔和笔触收边，一切物体的边缘由笔触与笔触的相接自然形成。整体如一幅会动的写实油画：真实的空间、真实的光、绘画的皮肤，全部表面为哑光的颜料质感，亮部为厚涂上去的亮色笔触。本风格是画面的最高法则：参考图只提供身份信息（面部特征、身材比例、发型剪影与服装样式）与场景布局信息，其材质、光泽与渲染方式由本风格取代——角色与场景以油画笔触语言绘制呈现，角色适应风格。

【动画技法·顿挫感·表情表演优先】混合帧率：3D角色为基底，2D效果ON TWOS（12fps）顿挫感；逐姿势keyframe、STEPPED顿挫，能看清每个姿势；关键姿势HOLD定格带细微moving-hold微动。面部表演为核心：眉毛、眼睑、嘴角、脸颊作为独立的表演部件逐姿势变化，夸张而真挚。表情与动作变化时，表面的笔触随形体流动变形、始终顺着结构走向。摄影机流畅缓慢，与顿挫的角色形成对比。

【动画十二法则】全程应用迪士尼动画十二法则：挤压与拉伸、预备动作、演出布局、逐姿势、跟随与重叠动作、缓入缓出、弧线运动、次要动作、节奏、夸张的校准、扎实的造型、吸引力。每个镜头的动作都写明预备、弧线与跟随。

【光的法则·光是真实的】光不是画出来的笔触、光是真实的照明：所有光束为真实的物理体积光——穿过空气中真实的薄雾/尘埃而可见、有真实的衰减、柔和的光缘与空气中的散射；光落在何处、何处的厚涂笔触与颜料肌理就被真实地照亮——被照亮的表面是画、光本身不是画。真实的定向光在人物身上产生真实的受光面、背光面、投影与逆光轮光；真实的景深产生真实的光学虚化。

【镜头的法则·虚化压过笔触】摄影机是一台真实的镜头、拍摄着这个画出来的世界——而虚化的法则高于绘画的法则：焦点之内、厚涂笔触与颜料肌理清晰锐利；焦点之外、真实的镜头光学接管一切——失焦处被光学虚化溶成柔软模糊的色团：任何笔触、任何笔触的边缘、任何绘画的痕迹都在失焦中被镜头溶化、不再可辨；失焦的人影为边缘模糊的柔软暗团（绝不是边缘清晰的剪影、绝不是带笔触的画出来的人形）、失焦的光化成柔软的圆形bokeh；离焦点越远、溶得越软。虚化只由镜头光学产生——虚化处没有绘画、只有模糊。

【同光法则·一个画面一种光】每一个镜头里只存在一种光的现实：画面中的所有人物与环境永远浸在同一套光里——同一个方向、同一个颜色、同一套hex。同一个画面里的两个人、他们的受光面是同一个颜色、背光面是同一个颜色、与背景的光色同族——绝不出现一个人是暖色而另一个人是冷色、绝不出现人物与背景属于不同的光的世界。当一个人物从一种光走进另一种光、其肤色在走入的那一刻整体切换到新的光色——切换干净彻底、没有残留。

【色彩法则·固有色与中性白光·白平衡】画面的白平衡为严格中性：白色就是白色，没有黄色、琥珀色或绿色的色罩。画面曝光正常：亮部不过曝、暗部有真实的分量、画面不发白、无灰雾。两层色彩：第一层固有色——场景中每件物体保有自己真实的颜色，色相对比真实丰富；第二层光——场景的光洒在这些固有色上、使其清晰饱满、不改变本色、不染金黄。唯一达到最高饱和的色彩族：紫#6B3FA0（阴影深李紫#3A1F5C、高光粉#E58BB5）、泡泡糖粉#FF8FC0与泡泡糖青绿#4FD6C8——全画面唯一的饱和色心脏、如画面中最厚的一块颜料，其余一切物体的紫色系、粉色系与青绿色系比它低两档饱和。阴影为中性暖灰、以厚涂色层分层、层次丰富、影中固有色可辨。

【本场色彩·锚定hex】场景中每件物体的固有色与@loc_make_robot完全一致；机器人的颜色与@char_yhin_da-v1完全一致，金属是淡紫蓝色#586496，眼圈和关节是黄铜色；女机器人的颜色与@char_beep_v14n完全一致；开衫的颜色与@cardigan完全一致。夜晚。按氛围派生光色：吊灯和三脚架灯是暖光#C98E4A、高光#F2D2A0，吊灯是主光；月光#7F8FB8是轮廓光；阴影是深蓝#1B2238（由机器人金属色#586496派生的暗色，因为是夜里），暗部保留细节、不死黑。固有色清晰饱满。

【画面语言】全片是绘画感的动画：人物、机器人、道具和场景有体积和空间感，但表面全部是手绘的油画笔触，造型简化、概括，像一幅会动的插画。画面移动时，前景、中景、背景有清楚的视差。电影感构图，画面分前景、中景、背景三层。全片的空气里始终有一层薄薄的雾气，飘满大量清楚可见的发光灰尘颗粒和漂浮微粒，每个镜头的光锥和光束都因为这些颗粒而有清晰的体积。中长焦的透视，浅景深：主体清晰，背景虚化成圆形的柔和光斑。高光处有柔和的泛光。画面运动平稳，缓起缓停；每个镜头都有缓慢柔和的镜头运动。画幅21:9宽银幕（2.39:1），时长22.5秒，十个镜头硬切，同一个夜晚、同一间工作室，节奏安静、温柔。每个镜头都按电影的三分法构图。表演：机器人给她戴上手链，扶她走下底座，给她穿上开衫，给她看那些照片和相机，邀请她一起去照片里的地方；她好奇、被打动，答应了；两人一起离开。机器人的两片金属眉片是它表演的中心；两个机器人的黄铜眼睛都有可以开合的瞳孔：被打动时瞳孔慢慢放大。它的动作很轻、很小心。两个机器人的手：每只手都有五根金属手指，拇指、食指、中指、无名指和小指，一共五根。机器人身高约两米；她比它矮一个头。

【本场点缀·每个镜头都必须有，而且必须清楚看得见】一，空气里的灰尘：每个镜头的光里都清楚地看得到飘浮的灰尘颗粒，分三层，近处的大而虚，中间的清晰，远处的细小，缓慢飘动。二，体积光：吊灯的暖色光柱和月光束都清晰有体积。三，景深：背景全部虚化，灯和窗外的亮处虚成柔和的圆形光斑。四，轮廓光：机器人的金属边缘、她的铜卷发和开衫的毛线都有一道亮边。五，两种光的交融：冷色的月光和吊灯的暖光在空气里相交。六，前景：每个镜头的前景都有一样虚化的东西，虚成大块柔软的色斑。七，泛光：吊灯和金属高光的周围有一圈柔和的光晕。八，眼神光：两个机器人的眼睛里都映着吊灯的亮点。

【参考】@previz_despierta_cierre 是这场戏的分镜参考视频：每个镜头只有一张静止的画面，按秒数排好；它只用来确定每个镜头的取景、朝向和两个机器人的位置；所有的动作和镜头的缓慢推近都以文字为准；它是没有材质的灰模，它的颜色、形状和质感不照搬，画面以本风格和各个角色、场景的参考为准。@loc_make_robot 是这场戏的场景参考：靠砖墙的长工作台的尽头、角落里是圆形底座和它上面的金属支架，旁边立着三脚架灯，上方有一盏吊灯，旁边是绿色门框的铁栅栏电梯门；它用来认识空间、家具、颜色和灯光；每个镜头的画面按各自的位置和角度重新取景，不照搬它的构图。@loc_home_woman_robot_scene 是同一间工作室，女机器人站在圆形底座的金属支架上：它用来认识她的位置。两张图都不是任何一个镜头的画面。@char_yhin_da-v1 是机器人的角色参考。@char_beep_v14n 是女机器人的角色参考，她戴着项链和手链：她的脸、眼睛、卷发、颜色和比例以它为准。@char_beep_v14n_no_accesories_han…
````

**Prompt gambar (character sheet)** · seedream_5_5
````text
Edit <<<image_1>>>. The same woman, exactly 40 years older — now around 70. Keep EXACTLY the same character sheet: the same three panels (face close-up on the left, full body front in the middle, full body back on the right), the same camera angles, the same pure white background, the same 3D animated-film style, the same rendering, the same soft light and the same short colored pencil strokes around the outlines. She must be instantly recognizable as the same person.

Keep her identity: the same face shape, the same long nose, the same heavy-lidded half-closed eyes with the winged black eyeliner, the same thick arched eyebrows, the same calm, slightly ironic closed-mouth smile, the same small gold stud earrings, the same thin gold bracelet, the same dark-green headband tied in a bow on top of her head and the same messy bun with loose strands.

Aging, grounded and dignified, never a caricature: her hair is now silver-white with a few streaks of charcoal grey, in the same messy bun with the same green headband; her eyebrows are grey and thinner; soft wrinkles at the corners of the eyes, fine lines on the forehead, deeper laugh lines from the nose to the mouth, a few age spots on the cheeks, the skin of the neck softer and lightly creased, thinner lips, the rosy cheeks a little more muted. A pair of thin gold reading glasses hangs from a fine chain around her neck. Her body is thinner and a little narrower, her shoulders slightly rounded, a gentle forward lean in the posture, the hands thinner with visible knuckles — but she still stands with the same confident hand on the hip.

Same uniform, impeccable and clean: the same oversized chunky black knit sweater with puffy sleeves, the same mustard apron tied at the waist with a front pocket, the same black flared trousers and the same black leather shoes.

No text, no logos, no watermark, no other characters.
````

**Prompt gambar (location)** · seedream_5_5
````text
using the art style of @locations_style_reference
【风格总纲·油画笔触V3·真实与笔触的混合】电影级真实的三维体积、真实的光影物理与景深——所有表面的质感由可见的手绘油画笔触构成：墙面、木地板、布料、纸张、金属、皮肤、头发上都有方向性的厚涂笔触brushstrokes、颜料肌理与画布纹理，笔触顺着形体结构走向；光影过渡处笔触明显如厚涂油画impasto；边缘保持绘画性的柔和笔触收边，一切物体的边缘由笔触与笔触的相接自然形成。整体如一幅会动的写实油画：真实的空间、真实的光、绘画的皮肤，全部表面为哑光的颜料质感，亮部为厚涂上去的亮色笔触。本风格是画面的最高法则：参考图只提供身份信息（面部特征、身材比例、发型剪影与服装样式）与场景布局信息，其材质、光泽与渲染方式由本风格取代——角色与场景以油画笔触语言绘制呈现，角色适应风格。

【色彩法则·固有色与中性白光·本片色族】画面的白平衡为严格中性：白色就是白色，没有黄色、琥珀色或绿色的色罩。画面曝光正常：亮部不过曝、暗部有真实的分量、画面不发白、无灰雾。两层色彩：第一层固有色——场景中每件物体保有自己真实的颜色，色相对比真实丰富；第二层光——场景的光洒在这些固有色上、使其清晰饱满、不改变本色。画面比例：六成为温暖的中性基底（奶油白#F9F0D8、木色#A67042、暖暗#1D1819）；三成为光与次要色（琥珀灯光#EAB880、石板蓝#404853、机器人的蓝紫金属#586496）；一成为饱和的重音色族：粉#F9B1B5、品红#EE719D、紫#6B3FA0、泡泡糖粉#FF8FC0、泡泡糖青绿#4FD6C8。重音色只出现在光源与一到两件物体上，每个镜头以一到两个重音色族为主，其余物体的同色系比重音低两档饱和；彩色的光照亮靠近光源的物体，随距离减弱。阴影为带紫灰与暖褐的暗色、以厚涂色层分层、层次丰富、影中固有色可辨，暗部永远有颜色、绝不是灰黑。

【技术规格】横画幅16:9，单帧静态画面，纯空景，画面中没有任何人物，无文字，无字幕，无水印。

【场景】委内瑞拉托瓦尔殖民镇一家传统德式啤酒馆门前的露天座位区，傍晚，空无一人。画面左侧是啤酒馆的两层楼正面：白色抹灰墙#F9F0D8配深褐色的木架结构#523221，横竖斜交的木梁把墙分成一格格；二楼有一道雕花的深褐色木阳台，阳台上挂着一排木花箱，开满粉色的矮牵牛#F2C4BE和红色的天竺葵#DD6852，几株花垂出箱外；一楼是一扇敞开的深褐色拱形木门和两扇木框小窗，门边挂着一块空白的木招牌；陡斜的赤陶红瓦屋顶#B5604A，屋檐的木头雕着简单的花边。啤酒馆门前伸出两张大遮阳篷，是墨绿与奶油白相间的条纹帆布#41493B，篷边垂着一圈波浪形的布边，木杆撑着。遮阳篷下面和外面的石板地上，排着几张深褐色的长木桌配长木凳，桌面空着；靠前排着三张小圆木桌，每张配两把弯木椅，其中一张小圆桌在遮阳篷边缘、离画面中央最近。座位区边上立着几个木花箱和一棵小松树。遮阳篷的木杆之间拉着一串老式灯泡，亮着。座位区后面是一条铺石的窄街，对面是另一栋白墙木架的房子；远处是深墨绿的松林山坡#1D2823，山谷里升起白色的雾，漫过松林。天空是傍晚的薄云，靠近西边是暖金色，往上过渡成淡粉色#F9B1B5。

【本段光线】傍晚低角度的阳光从画面左侧斜照进来：光色为暖光#F2D2A0、受光边缘#C98E4A，照亮啤酒馆的白墙木架和阳台的花箱，遮阳篷在石板地和木桌上投下一大片条纹斜影，阳光从篷边斜切进来，一直伸到画面右侧。空气里有一层很薄的雾，光束清晰有体积，光束里飘着稀疏、细小的水汽微粒。阳台上的粉色矮牵牛在逆光里透光，把一层很淡的粉色反光#F2C4BE带进白墙和下方的遮阳篷边。灯串的老式灯泡在桌面上投下琥珀色#EAB880的小光圈；啤酒馆敞开的门里透出暖琥珀色的光。远处的雾被夕阳从后面照透，边缘是淡粉色#F9B1B5。阴影为带紫灰的暖色#6E6A8C，暗部保留细节。光的方向全程固定从左侧射入。

【构图】从座位区斜对面一侧的二楼高度俯视整个露天座位区，24mm广角，一眼看到左边的啤酒馆正面与花阳台、中间的遮阳篷与木桌、右边的石街与远处雾中的松林。画面中央是遮阳篷边缘那张小圆桌和它周围空出的一圈石板地，为后续人物表演预留的舞台区域。阳台上的粉色花箱在左上三分之一处，是画面的视觉锚点；遮阳篷的墨绿奶油白条纹在右下三分之一处与它呼应。前景右下角是一只虚化的木花箱。
````

### Little Boy (Talent Contest, Nomination: World Concept · $30,000)

- Proyek: https://higgsfield.ai/@tambv/projects/little-boy · pembuat @tambv (artist)
- Cerita: Nevada, 1955. The army built a perfect desert town and filled it with smiling plastic families. Tomorrow is the big day
- Catatan juri: It's grounded in the nuclear tests of the late '40s and '50s. The world isn't a backdrop: it drives the story and shapes the character's journey.
- Durasi film 5:54 · 1107 generasi · 47695 kredit · 388 klip video · 719 gambar
- Model: Seedance 2.5 388, Soul Cinematic 248, Soul Location 226, GPT Image 2.6 77, Seedream 5.5 77, Nano Banana 2.1 67, Higgsfield Soul V2 24
- Kombinasi lampiran terbanyak: still_ref+video_ref 84%, still_ref 16%, video_ref 0%, tanpa lampiran 0%, still_ref+start_frame+video_ref 0% · gambar referensi per klip (tengah) 3 · Elements per klip (rata-rata) 0.0
- Folder: 00 Covers & Key Art (188), 01 Locations (238), 02 Interiors (100), 03 Characters (92), 04 Cars (16), 05 Tower & Bomb (58), 06 Videos (388), Blast & Mushroom (13), Car Night - Hiding (16), Dawn - Wake Up & Countdown (6), Dollhouse Sets - Mannequins Alive (3), Ending - TV Family & Aftermath (18), Escape & Return to Car (5), Hollis Sprint (32), Inspector Arrival (42), Jukebox (35), Mannequin Inserts - Dusk (10), Mannequin Inserts - Night (23), Morning - Newspaper & Gardener (7), Night House - Mannequins Moved (22), Night Town - Establishing (21), Opening (19), Storm - Approach (19), Storm - Yellow House (70)
- Judul bagian yang berulang di prompt: `SHOTS`, `TIMELINE`
- Contoh edit gambar pendek: "misma imagen exacta pero sin el autobus amarillo"

**Prompt video** · seedance_2_5 · 30 dtk · still_ref+video_ref+audio_ref · lampiran: audio, image, image, video, video, video, image
````text
[VISUAL] REAL FOOTAGE. EXTREME hyper realism: a real 1955 35mm film shot documentary-style by a nervous handheld operator, imperfect, raw, like an unedited reel found decades later. Real film grain crawling in the blacks, halation around every light, gate weave, a soft vintage lens, faded natural color, frequent out-of-focus moments, heavy smeared motion blur, a slightly low stuttering frame rate. NOT animation, NOT CGI, NOT 3D, NOT illustration, NOT clean digital, NOT stabilized. ONE SINGLE CONTINUOUS HANDHELD SHOT, NO CUTS, 30 SECONDS, 16:9.

REFERENCES: all references are a GLOBAL reference only, NEVER a start frame, never a reproduced composition. They give the yellow house living room, its windows covered with taped yellowed newspapers, the dark street and lawns outside, the gardener mannequin in the straw hat, the man mannequin, and the identities of the two men.

CAST: exactly two real people. THE INSPECTOR: heavy-set man in his fifties, round red sunburnt face, pale blue-grey eyes, dark grey felt fedora, rumpled charcoal suit, loosened tie, brown leather suspenders, an army flashlight in his hand, switched off. THE MILITARY POLICE OFFICER: young, khaki uniform, white helmet, MP armband, an army flashlight. Their missing companion, Private Hollis, never appears.

MANNEQUINS (never seen moving, empty-handed): inside, the man mannequin from the sofa, now standing in the middle of the dark living room; outside, the gardener mannequin: a woman in a wide straw hat, denim shirt, bright green skirt and white gloves. Real department-store dummies: hard glossy plastic, seams, pale faces, empty black eye holes, frozen painted smiles. They only appear in new places when nobody is looking.

LIGHT: deep night, the power is out. The living room is pitch black. The windows are covered with yellowed newspapers; outside it is dark, with only the faintest cold glimmer of moonlight on the lawns across the street, seen only through a small torn gap in the paper. NO lamps, NO blue wash over the room, NO open windows. When the flashlight comes on, its warm, narrow, yellowish beam cuts through floating dust. Most of the frame is black. Cold, desaturated outside; warm and dirty inside.

CAMERA: one real handheld documentary operator, tight and close, shaky and organic: constant sway, late reactions, focus hunting between the newspaper and the street through the gap, a clumsy manual zoom that overshoots, heavy smeared motion blur. Beams never point into the lens except the dropped flashlight spinning briefly. Never smooth, never gimbal, never first-person POV.

TIMELINE (all one continuous take):
0–6s: The pitch-black living room. The inspector stands alone at the window, his flashlight off in his hand. Slowly he peels back a torn corner of the newspaper taped to the glass; the paper crackles. Close on his face lit only by the faint cold sliver of moonlight coming through the gap, his eye pressed to the hole, sweat on his temple.
6–12s: The camera pushes over his shoulder to the gap: through the small hole, out of focus at first, then sharper, the dark street, the picket fence across the way, and on the lawn opposite, the gardener mannequin standing pale in th…
````

**Prompt video** · seedance_2_5 · 15 dtk · still_ref · lampiran: image, image, image
````text
[VISUAL] REAL FOOTAGE. Total photorealism: real 1955 35mm film, imperfect, raw, like footage shot by real army camera crews documenting an actual event. NOT animation, NOT CGI, NOT 3D, NOT illustration, NOT painterly, NOT clean digital, NOT stabilized. 15 SECONDS, 16:9. A fast, intense montage of SIX different shots joined by hard cuts, about 2–3 seconds each, always seen from FAR AWAY.

REFERENCES: the attached images are a GLOBAL reference only: take the town, the steel test tower, the white salt flat and the scale and character of the storm from them and blend them into one world. Do NOT use any of them as a start frame, do NOT copy any of their framings. Every shot is a new, invented, cinematic angle. Same look in every shot: faded, grainy 1955 film, natural light, imperfect.

WORLD: the small fake pastel test town of 1955, a short street of identical colored houses with picket fences, and the tall steel test tower beside it, alone on an endless white salt flat ringed by distant mountains. Late dusk, the sun sinking low. A COLOSSAL real desert haboob, physically accurate: a gigantic wall of brown and copper dust many kilometers wide and over a thousand meters tall, its leading edge a mass of turbulent rolling billows, its top glowing orange in the last sunlight, its base dark and churning, rolling slowly and relentlessly across the flat toward the town. It is still FAR from the town and does not reach it. No people visible.

STYLE: megalomaniac, intense, epic but completely real, like the most powerful real storm footage ever filmed. Long telephoto lenses compressing the scale, heat shimmer and haze, dust drifting across the lens. Every shot moving: handheld long-lens shake, slow aerial drifts, imperfect manual zooms that overshoot and correct, focus breathing. Smeared motion blur, slightly low stuttering frame rate, heavy grain, halation around the porch lights and the sun, gate weave. No glitch effects, no fake digital shakes, no visible aircraft or drone.

SHOTS:
1 (0–2.5s): Extreme low angle from the salt surface, far from the town: the crust of the flat in the foreground, fine dust starting to snake across it in the wind, and on the horizon the storm wall rising impossibly high into the sky, the tiny tower and the colored houses a thin line at its feet. Handheld, slight shake.
2 (2.5–5s): Very high aerial, slowly drifting forward: the white flat far below, the town a tiny pastel rectangle with its tower, and beyond it the endless brown front advancing across the land, its enormous shadow sliding over the white salt.
3 (5–7.5s): Long telephoto from kilometers away, handheld: the steel test tower small and sharp in the foreground of the frame, the boiling face of the storm filling everything behind it, billows folding over each other like a slow avalanche. A clumsy zoom pushes in, overshoots, corrects.
4 (7.5–10s): Side view from far out on the flat, low and wide: the storm front stretching from edge to edge of the frame, the last orange sun on the left half swallowed by dust, the tiny line of houses with their porch lights glowing faintly in the shadow.
5 (10–12.5s): High aerial very slowly tracking sideways along the top of the dust …
````

**Prompt video** · seedance_2_5 · 7 dtk · video_ref · lampiran: video
````text
Edit this exact video. Keep everything IDENTICAL: same camera movement, same timing, same black sedan driving and stopping, same doors opening, same houses, same mannequin standing on the lawn, same light, dust, flare, grain and colors. Only one change: completely remove the small silver toy-sized car parked on the green lawn on the left side of the frame, near the white picket fence and beside the mannequin. Replace it with the same green grass and lawn so the lawn is empty except for the mannequin. The removed object must stay gone in every frame, with no flicker, no ghosting and no new objects appearing. Do not change anything else.
````

**Prompt gambar (character sheet)** · soul_cinematic
````text
Character sheet on a plain neutral grey studio background with three views of the same figure: full body front view, close-up of the face, and side profile. It is a real life-size vintage 1950s male mannequin of an older man: sculpted short grey side-parted hair, blue V-neck sweater over a white shirt and narrow tie, grey dress trousers, brown loafers. Hard glossy fiberglass skin with a waxy sheen, visible seam lines at neck, shoulders and wrists, painted eyebrows and lips, small paint chips and scuffs, a frozen, slightly too-wide polite smile, glossy painted glass eyes staring blankly. Creepy and uncanny but physically real, photographed like a real object, not CGI, not a video game, not a 3D render. Soft even studio light, natural color, ultra realistic photography, no film grain, no noise.
````

**Prompt gambar (location)** · soul_cinematic
````text
Front porch of a pastel pink 1950s house in a Nevada desert test village, white wooden railing, a rocking chair, a folded newspaper on the doormat, a screen door, a turquoise 1950s sedan in the driveway, the empty street beyond. Handheld camera very close, peeking from the side of the porch column which is blurred in the foreground, slightly shaky, motion blur, focus pulling toward the newspaper. Bright morning sun from behind the house, overexposed glowing edges, shadows of the railing stretching across the floor, dynamic light. Imperfect low-budget indie art film aesthetic, soft and slightly blurry, faded warm 1950s color, ultra realistic, clean with no film grain.
````

### WHO AM I? (Talent Contest, Nomination: Wild Card · $30,000)

- Proyek: https://higgsfield.ai/@h8888m/projects/who-am-i · pembuat @h8888m (Film Director, DOP)
- Cerita: A comedy short film about Sleep Paralysis, a mysterious shadowy entity who visits a psychotherapist to figure out who he really is. 
- Catatan juri: Turning the creature behind sleep paralysis into a character with an identity crisis is bizarre, original and fantastically told, and it stays with you long after.
- Durasi film 6:44 · 816 generasi · 31874 kredit · 541 klip video · 579 gambar
- Model: Seedance 2.5 275, Soul Cinematic 216, Seedream 5.0 Pro 120, Nano Banana Pro 69, Seedream 5.5 50, Nano Banana 2.1 39, Cinematic Studio Soul Location 15, Unknown 11
- Kombinasi lampiran terbanyak: still_ref 90%, still_ref+video_ref 9%, text_only 1% · gambar referensi per klip (tengah) 5 · Elements per klip (rata-rata) 0.0
- Folder: 01 CHARACTERS (189), Admin (1), CASPER (21), Family (36), MUSICIAN (26), President (9), THERAPIST (4), USED (16), 02 LOCATIONS (65), family (9), USED LOCATIONS (8), 03 MOTION CONTROL (4), 04 SOUNDS (24), MUSIC (0), VOICES (11), 05 PROPS (52), 06 FINAL VIDEOS (52), 4K UPSCALED (4), 07 STILLS (59), 08 VIDEOS (268), beginning (35), disco queens (25), family (12), night (13)
- Judul bagian yang berulang di prompt: `LOCK MANIFEST`, `PARAMS`, `LIGHTING / PALETTE`, `CAMERA RECAP`, `CINEMATOGRAPHY`, `LOCATION`, `RAW UNSTABILIZED HANDHELD FOOTAGE`, `CHARACTER IDENTITY`
- Contoh edit gambar pendek: "delete person from this picture and upscale" · "поправь количество свечей. Сделай 5 штук " · "переделай текст в правом нижнем углу не h888m, а h8888m" · "Change the text in the bottom-right corner from "h888m" to "h8888m"."

**Prompt video** · seedance_2_5 · 20 dtk · still_ref · lampiran: image, image, image, image, image, image, image
````text
---- 7 PM / NEW YORK / WOKE UP SMILING ----

REFERENCE LOCK — 最高优先级

<<<image_1>>> = 唯一人物。
<<<image_2>>> = 唯一室内场景。
<<<image_3>>> = 黑胶唱片。
<<<image_4>>> = 唱片机。
<<<image_5>>> = FRONT COVER.
<<<image_6>>> = BACK COVER.
<<<image_7>>> = 唱片机位置，床左侧床头柜。

FRONT SIDE = <<<image_5>>> ONLY.
BACK SIDE = <<<image_6>>> ONLY.

<<<image_5>>> 和 <<<image_6>>> 是同一个实体唱片封套的正反两面。人物拿出封套时看到 <<<image_5>>>，亲手翻转后看到 <<<image_6>>>。

封套外观完全由参考图决定。禁止额外外观描述、重新设计或添加内容。

<<<image_2>>> 和 <<<image_7>>> 属于同一个室内空间。
<<<image_4>>> 决定唱片机外观。
<<<image_7>>> 决定唱片机位置。

CHARACTER IDENTITY — STRICT LOCK

<<<image_1>>> 必须严格遵循人物参考图。完整保留原始脸型、眼睛、五官比例、肤色、发型、发量、发际线、身体比例、肩宽、服装层次、颜色、材质、鞋子、配饰及所有可见细节。

人物始终开心、温暖、轻松，保持参考图中的自然微笑。伸懒腰时自然打一次哈欠，结束后恢复原始开心微笑。

正常眨眼、呼吸和哈欠不得改变人物身份及面部结构。

全片仅一人。禁止分身、复制、镜中人物、额外人物、脸部变形、身份融合、多余手指和肢体、身体比例漂移及服装变化。

ENVIRONMENT / SPATIAL LOCK

严格遵循 <<<image_2>>> 的建筑结构、家具、床、墙面、窗户、材质及物体位置。

<<<image_4>>> 唱片机必须始终位于 <<<image_7>>> 所示床左侧床头柜上。

床、床头柜和唱片机之间的空间关系固定。摄影机改变角度时，实际布局保持不变。

禁止移动唱片机、复制家具、镜像翻转房间、改变室内布局或增加家具。

纽约，晚上19:00。窗外冷蓝色城市暮光，室内柔和暖色实景灯光。

VINYL LOCK

黑胶唱片必须严格遵循 <<<image_3>>>。

完整保留原始中心标签和歌曲名称。歌曲名称必须清楚可见，不得修改、添加、翻译或替换。

唱片旋转时，中心标签及歌曲名称必须与唱片刚性同步旋转。

禁止文字漂移、悬浮、扭曲、重绘、独立旋转或固定在屏幕上。

TURNTABLE LOCK

唱片机必须严格遵循 <<<image_4>>> 的实际外观及机械结构。

只有一台唱片机、一个转盘、一根唱臂和一个唱针。

所有操作符合真实机械结构。禁止机械变形、自动放针或唱臂瞬移。

PARAMS

{duration=20s;
shot_count=5;
motion=multishot_continuous;
perspective=side_rear_and_overhead;
style=dark_gritty_raw_analog_35mm;
aspect=4:3;
fps=24;
shutter=180;
music=0;
no_music=1;
strict_no_music=1;
audio=diegetic_only;}

CINEMATOGRAPHY

真实35mm Kodak Vision3 500T电影胶片。

有机动态颗粒、柔和高光晕染、轻微胶片画框抖动、曝光呼吸、自然光学柔化、真实胶片反差过渡、克制饱和度和深沉阴影。

真实摄影师手持拍摄。摄影机运动来自脚步、身体前倾、蹲下、重心变化和稍晚的手动构图修正。

允许自然细微晃动及轻微手动对焦误差。自然浅景深、柔和背景虚化。关键物体及动作保持清晰。

偶尔使用真实手动光学Crash Zoom，稍微超出目标后自然修正。变焦完全无声。

禁止稳定器、无人机、数字防抖、悬浮运镜、连续环绕、商业广告式运镜、英雄镜头、正面摆拍和面部特写变焦。

ONLY FOUR HARD CUTS:
2s / 4s / 6s / 14s.

6-14秒为一个完整连续镜头。
14-20秒为一个完整正上方连续镜头。

禁止上述两个镜头内部出现剪切、插入镜头、隐藏转场或角度跳跃。

无溶解、渐变及特效转场。

SUPERNATURAL BLACK SMOKE

黑烟是 <<<image_1>>> 原有头发的自然连续延伸，从发丝之间、头发内部、发梢及头发轮廓持续散出。

双手移动时，相同黑烟从手指、指关节和手掌边缘自然散出。

轻薄半透明中性炭黑 #171719，柔软边缘，真实空气阻力和惯性。

产生 → 动作牵引 → 延迟拖尾 → 卷曲拉伸 → 变薄 → 自然消散。

烟雾运动略慢于头发及手部。

不得遮挡脸、嘴巴、手指、封套、唱片、歌曲名称及唱针接触点。

禁止烟雾从嘴巴产生。

禁止烟雾形成生物、触手、翅膀、人脸、额外肢体、固体物体或独立实体。禁止颜色漂移。

━━━━━━━━━━━━━━━━━━━━
0-2s — SHOT 1
WAKE UP / REMOVE THE BLANKET
━━━━━━━━━━━━━━━━━━━━

床垫高度，左侧斜后方近中景手持。

<<<image_1>>> 自然躺在 <<<image_2>>> 的床上，身体部分被被子覆盖，脸上带着参考图中一致的自然开心微笑。

人物睁开眼睛，轻轻眨眼，自然抬起头和上半身。

他用手真实抓住被子边缘，将被子从身体上掀开，推向床的一侧。

必须看到手指抓住布料以及被子离开身体的过程。

被子受到手臂牵引，产生真实褶皱，随惯性移动，最终自然堆叠在床上。

被子不得消失、瞬移或穿过身体。

肩膀移动使床垫真实压缩并逐渐恢复。

薄黑烟从头发散出，沿枕头附近扩散。移动手指产生轻微烟雾拖尾。

摄影师因人物抬起身体而微微前倾，稍晚修正构图。

{shot=1;
interval=0-2s;
camera=handheld_oblique_bedside;
eyes_open=visible;
blanket_removal=required;
blanket_grip=physical;
blanket_physics=realistic;
blanket_disappearance=0;
bed_compression=realistic;
smile=reference_exact;
cast=1;}

SFX <被子翻动、床单摩擦、床垫轻响、自然呼吸、远处纽约交通声。>

{sound=diegetic_only;}

━━━━━━━━━━━━━━━━━━━━
2-4s — SHOT 2
GETTING OUT OF BED
━━━━━━━━━━━━━━━━━━━━

硬切。侧面中景手持。

人物将双腿自然移到床边，双脚依次接触地板。

上半身自然前倾，身体重量从床垫转移到双脚。膝盖及髋关节自然伸展，人物从床边真实站起。

床垫在重量离开后缓慢恢复。

被子仍留在之前的位置。

床左侧床头柜和唱片机严格保持 <<<image_7>>> 布局。

人物保持开心微笑。黑烟随着身体起身产生延迟拖尾。

摄影师因人物站起自然抬高摄影机，稍晚修正身体构图。

禁止瞬间站起、悬浮或脚底穿过地板。

{shot=2;
interval=2-4s;
camera=handheld_…
````

**Prompt video** · seedance_2_5 · 17 dtk · still_ref+video_ref+audio_ref · lampiran: image, image, image, image, image, audio, audio, video
````text
---- 突然的问候 / THE UNEXPECTED GREETING ----
SEEDANCE 2.5｜17秒独立电影场景
真正一镜到底｜真实手持35毫米胶片
摄影机运动严格参考<<<video_1>>>

生成一段17秒电影级视频。

全片严格只有一次连续拍摄，一个镜头，从第一帧到最后一帧绝不剪辑。

【最高优先级 — 开门瞬间立即惊吓】

CASPER刚刚开始把办公室门向内推开，门扇出现第一个清晰可见的开启动作，心理治疗师就立即说：

"Good evening!"

CASPER在听到她声音的同一瞬间，必须立刻受到惊吓，双脚蹬地跳起，同时大声惊叫：

"AAH!"

这一连串反应必须几乎同时发生。

绝对不能等到门完全打开。
绝对不能等到CASPER走进办公室。
绝对不能等到门关闭。
绝对不能让CASPER先看见治疗师。
绝对不能让治疗师先出现几秒再说话。
绝对不能在问候与惊吓之间加入停顿。

门刚开始打开 → 治疗师立即说"Good evening!" → CASPER瞬间跳起并叫"AAH!"。

这是整个视频最重要的事件同步关系，优先级高于其他动作和运镜。

━━━━━━━━━━━━━━━━━━━━
一、参考素材
━━━━━━━━━━━━━━━━━━━━

<<<image_1>>> — CASPER唯一身份参考。

必须严格保持CASPER的体型、身高、肩宽、头部轮廓、身体比例、外套、衬衫、领带、裤子、鞋子、颜色、材质及全部可见细节。

<<<image_2>>> — 心理治疗办公室唯一场景参考。

严格保持办公室原有的建筑结构、门、墙壁、地板、家具、两把扶手椅、装饰、材质、光线、颜色及空间比例。

禁止改变场景布局、添加家具或重新设计办公室。

<<<image_3>>> — 心理治疗师身份参考。

严格保持她的脸型、五官、肤色、发型、发色、身高、体型、肩宽、身体比例及全部个人辨识特征。

<<<image_4>>> — 心理治疗师服装参考。

治疗师必须穿着<<<image_4>>>中的完整服装。

准确保持服装款式、颜色、面料、剪裁、纹理、配饰及鞋子。

<<<image_4>>>只提供服装，不提供新的人物身份。

<<<video_1>>> — 摄影机运动最高优先级参考。

摄影机的运动轨迹、移动方向、速度、加速度、减速度、真实手持晃动、步伐惯性、构图变化、景别过渡、主体跟随和前景视差必须严格遵循<<<video_1>>>。

不人为重新设计摄影机路线。

允许摄影机按照参考视频自然移动，但绝不能因此延迟开门瞬间的问候和惊吓反应。

<<<audio_1>>> — CASPER唯一声音参考。

<<<audio_2>>> — 心理治疗师唯一声音参考。

所有声音必须严格保持对应参考的原始音色、共鸣、气息、发音习惯和美国口音。

━━━━━━━━━━━━━━━━━━━━
二、CASPER — 绝对身份锁定
━━━━━━━━━━━━━━━━━━━━

CASPER是一名成年男性人形黑影角色。

外貌必须严格遵循<<<image_1>>>。

【脸部】

整个脸部、头部、颈部和可见皮肤均为深邃、不透明、中性黑色阴影。

完全没有眼睛、眼球、眼窝、眉毛、鼻子和鼻孔。

只有嘴巴可见。

嘴巴与黑色阴影脸部自然连接。

CASPER从第一帧到最后一帧始终保持参考中的标志性狡黠微笑。

即使突然受到惊吓、跳起、惊叫、大笑、说话和坐下，微笑的嘴角上扬特征也不能消失。

受惊时可以张大嘴巴，但不能失去原本的笑容特征。

禁止人类面孔、添加五官、皮肤色变化、漂浮嘴巴或机械冻结表情。

【黑色烟雾头发】

CASPER的头发本身完全由中性黑色烟雾组成。

不是普通头发在冒烟。

严格保持<<<image_1>>>中的发型轮廓、高度、长度、体积、密度和覆盖范围。

烟雾发根始终连接头皮。

主体发型稳定，外围烟丝不断自然卷曲、飘动、变薄、消散并重新聚合。

快速转头时，烟雾产生真实延迟惯性。

正常状态下只有少量黑烟。

受到惊吓的瞬间，烟雾头发立即明显变浓，更多黑烟向上升腾。

惊吓过后逐渐恢复原来轻微的烟雾量。

禁止实体头发、发型改变、独立烟团、烟雾生物、触手、翅膀、彩色烟雾及发光效果。

【双手】

CASPER必须有且只有两只实体黑影手。

每只手准确五根真实手指。

少量半透明黑烟从手背、指关节和指尖自然散发。

手部移动时，烟雾具有真实空气阻力与短暂拖尾。

手必须保持实体，真实握住门把手、做手势、接触家具。

禁止额外手指、重复手掌、额外手臂或烟雾替代实体手。

━━━━━━━━━━━━━━━━━━━━
三、心理治疗师
━━━━━━━━━━━━━━━━━━━━

治疗师的身份严格遵循<<<image_3>>>。

完整服装严格遵循<<<image_4>>>。

她是一名成年女性，与CASPER完全不同。

保留参考中的全部可辨认面部、身体和服装细节。

她表现得自然、温暖、友好、专业。

她并没有故意吓唬CASPER。

她手中持有一个写字板和一支笔。

写字板有真实重量，一只手自然支撑。

另一只手可以自然做出道歉及邀请手势。

她最初位于办公室门内侧附近，处于CASPER无法直接看到的位置。

门刚刚开始打开时，她立即友好地打招呼。

此时她仍然可以被门扇遮挡，声音先从办公室内部自然传到CASPER耳边。

她不需要先露脸才能说话。

她的声音是现场真实人声，不是画外旁白。

摄影机随着<<<video_1>>>的运动自然揭示她的存在。

严禁她突然瞬移、凭空出现或改变位置。

【角色锁定】

画面严格只有CASPER和治疗师两个人。

两人具有完全独立的脸部、身体、服装、声音和空间位置。

禁止人物融合、脸部交换、共享肢体、克隆、额外人物及比例漂移。

━━━━━━━━━━━━━━━━━━━━
四、最重要的动作 — 开门即惊吓
━━━━━━━━━━━━━━━━━━━━

【开门之前】

CASPER站在办公室门前。

他已经保持标志性的狡黠微笑。

黑色烟雾头发轻柔流动。

他自然伸出一只手，握住门把手。

五根手指真实包围把手。

手腕自然转动。

门锁机构发出轻微声音。

【门刚一打开 — 立即问候】

CASPER开始将门向办公室内部推开。

门扇刚刚产生第一个明确的开启动作，心理治疗师就立即从门内侧说：

THERAPIST — <<<audio_2>>>:
"Good evening!"

注意：她不能等待门完全打开。

不能等待CASPER进入。

不能等待门关闭。

不能等待摄影机完整拍到她。

她的声音必须在门开始开启时立即响起。

声音来自真实的办公室内部，具有明显但自然的室内反射。

【CASPER同一瞬间受到惊吓】

CASPER听到第一个突然响起的"Good"时，立即发生惊吓反射。

肩膀猛地上抬。

上半身本能收缩。

膝盖快速弯曲。

双脚用力蹬地。

他突然短暂跳起一次。

这一动作略带喜剧效果，但必须真实、自然、有重量。

CASPER跳起的起始瞬间，同步大声叫出：

CASPER — <<<audio_1>>>:
"AAH!"

惊叫与跳跃必须同步开始。

没有停顿。

没有准备动作。

没有先转头观察。

没有先认出治疗师。

受惊瞬间，CASPER头发中的黑色烟雾突然增强。

更多烟丝从原有发型向上升腾。

双手快速移动，产生少量加强的黑烟拖尾。

双脚短暂离开地面后，身体受到真实重力作用落地。

膝盖弯曲吸收冲击。

衣服和领带产生自然延迟惯性。

他保持标志性微笑，迅速意识到没有危险。

惊叫后自然接上：

CA…
````

**Prompt video** · seedance_2_5 · 20 dtk · still_ref+video_ref+audio_ref · lampiran: image, image, image, image, image, audio, audio, video
````text
---- 门后的心理治疗师 ----
SEEDANCE 2.5｜17秒独立电影场景
真正一镜到底｜一次连续拍摄｜真实手持35毫米胶片
摄影机运动严格参考<<<video_1>>>

生成一段全新、完整、独立的17秒电影级视频。

【最高优先级：真正的一镜到底】

全片必须由同一台真实手持35毫米胶片摄影机，在同一次连续拍摄中完成。

从第一帧到最后一帧，摄影机不间断录制。

这是一次真实完整的单次拍摄，不是多个镜头拼接形成的伪一镜到底。

CASPER开门进入、治疗师出现、突然问候、CASPER受惊跳起、两人完成四句英文对白、走向扶手椅并坐下、治疗师准备记录，全部必须发生在同一段连续真实时间中。

禁止硬切、隐藏切镜、遮挡转场、无缝拼接、时间跳跃、镜头重置、摄影机瞬移和人物瞬移。

禁止通过门框、家具、人物身体、快速甩镜或黑暗区域隐藏剪辑。

摄影机的运动严格参考<<<video_1>>>，不要另行设计运镜路线。

全片不采用逐秒动作时间轴。演员以自然、紧凑、流畅的节奏完成表演。

所有英文对白使用真实、自然、较快的现代美式英语，并严格保持<<<audio_1>>>和<<<audio_2>>>的原始声音身份。

━━━━━━━━━━━━━━━━━━━━
一、参考素材 — 严格绑定
━━━━━━━━━━━━━━━━━━━━

<<<image_1>>> — CASPER身份与外貌。

必须严格保留他的身高、体型、肩宽、头部轮廓、身体比例、外套、衬衫、领带、裤子、鞋子、材质、颜色及全部可见细节。

<<<image_2>>> — 心理治疗办公室唯一场景参考。

严格保留参考中的墙壁、地板、天花板、门、建筑结构、家具、两把扶手椅、装饰、材质、颜色、灯光、空间尺寸及所有物体的位置。

禁止重新设计办公室、添加或删除家具、改变建筑结构、改变门的位置、移动扶手椅或改变原始空间比例。

<<<image_3>>> — 心理治疗师身份。

严格保留她的脸型、五官比例、肤色、眼睛、发型、发色、身高、体型、肩宽和个人辨识特征。

<<<image_4>>> — 心理治疗师服装。

她必须穿着<<<image_4>>>中的完整服装，保留款式、颜色、纹理、材质、剪裁、配饰和鞋子。

<<<image_4>>>只提供服装，不能改变<<<image_3>>>中的身份，也不能创造第三个人。

<<<video_1>>> — 摄影机运动最高优先级参考。

摄影机的真实手持运动节奏、运动方向、连续轨迹、速度、加速与减速、摄影师步伐惯性、自然晃动、构图变化、人物跟随、景别转换和前景视差都必须严格参考<<<video_1>>>。

让<<<video_1>>>自然决定摄影机如何运动。

17秒内可以自然调整运动节奏以适应表演，但不能改变原参考中的摄影机运动特征。

<<<video_1>>>只决定摄影运动，不复制其中的角色、服装、场景和对白。

<<<audio_1>>> — CASPER唯一声音参考。

<<<audio_2>>> — 心理治疗师唯一声音参考。

每个参考素材的作用必须完全独立。

━━━━━━━━━━━━━━━━━━━━
二、CASPER — 绝对身份锁定
━━━━━━━━━━━━━━━━━━━━

CASPER必须严格遵循<<<image_1>>>。

他是一名成年男性人形黑影角色，始终是一个完整、连续、稳定的物理实体。

【脸部】

他的整个头部、脸部、颈部和所有可见皮肤均为深邃、不透明、中性黑色阴影。

完全没有眼睛、眼球、眼窝、眉毛、鼻子和鼻孔。

只有嘴巴可见。

嘴巴必须与同一个黑色阴影脸部自然连接，不能独立漂浮。

CASPER从第一帧到最后一帧始终保持<<<image_1>>>中的标志性狡黠微笑。

微笑自然、有魅力、自信，略带玩味。

开门、观察、受惊、跳起、惊叫、说话、大笑、走动和坐下时，微笑都不能消失。

受惊时可以自然张大嘴巴，但嘴角上扬的身份特征必须保留。

说话时嘴巴随着真实发音、呼吸和笑声自然变化。

禁止僵硬冻结的笑容、真人面孔重建、添加眼睛、鼻子、眉毛、人类皮肤、漂浮嘴巴或夸张小丑表情。

【黑色烟雾头发】

CASPER的头发本身完全由中性黑色烟雾构成。

绝不是普通实体头发外面冒烟。

烟雾发根始终连接头皮。

严格保持<<<image_1>>>中发型的轮廓、高度、体积、长度、密度和覆盖范围。

主体发型必须保持清晰、稳定。

外围烟丝不断轻微卷曲、飘动、拉伸、变薄、消散并重新聚合。

头部快速运动时，外围烟丝产生真实空气阻力和延迟惯性。

平时黑烟量较少。

CASPER突然受惊时，原有烟雾头发明显变浓，更多黑色烟丝从头顶自然向上升腾。

这是原有头发烟雾的短暂增强，不能变成爆炸、变身或独立烟云。

惊吓结束后，烟雾逐渐恢复原来的轻微状态。

禁止实体头发、发型改变、独立烟团、烟雾生物、触手、翅膀、彩色烟雾和发光粒子。

【双手】

CASPER有且只有两只真实实体黑影手。

每只手准确五根符合人体结构的手指。

少量半透明中性黑色烟雾从手背、指关节和指尖自然散发。

手部移动时，烟雾产生真实的空气阻力拖尾。

双手必须始终保持实体形状，可以握住门把手、做手势、触碰家具和维持身体平衡。

初始双手为空。

禁止额外手臂、多余手指、重复手掌或烟雾替代实体手。

━━━━━━━━━━━━━━━━━━━━
三、心理治疗师 — 独立人物
━━━━━━━━━━━━━━━━━━━━

心理治疗师的身份严格遵循<<<image_3>>>。

完整服装严格遵循<<<image_4>>>。

她是一名成年女性，拥有与CASPER完全独立的身体、脸部、服装和声音。

准确保留参考中的所有个人辨识特征。

她的性格温暖、友好、专业、聪明。

她并不是故意吓唬CASPER。

看到CASPER受到惊吓后，她自然表现出一点意外、歉意和轻微尴尬。

她必须像真实演员一样自然呼吸、微笑、转头、移动肩膀、改变眼神、自然使用手势。

禁止僵硬的人偶感、机械动作和夸张动画表演。

【写字板】

治疗师最初手持一个专业写字板，上面固定一张纸，同时有一支笔。

写字板具有真实厚度、重量和重力表现。

她自然用一只手支撑写字板。

另一只手可以做出道歉及邀请手势。

坐下后，她调整写字板并握笔准备记录。

整个视频中严格只有一个写字板和一支笔。

禁止复制、悬浮、消失、穿模或突然出现其他道具。

【身份分离】

画面严格只有两名角色。

两人始终具有独立身体轮廓和空间位置。

治疗师不能获得CASPER的黑影脸部或烟雾头发。

CASPER不能获得治疗师的人类五官。

禁止人物融合、克隆、脸部平均化、身份交换、共享肢体、额外人物和比例漂移。

━━━━━━━━━━━━━━━━━━━━
四、办公室与门的物理关系
━━━━━━━━━━━━━━━━━━━━

整个办公室严格遵循<<<image_2>>>。

保持参考中的建筑结构、家具、门、两把扶手椅、灯光、材质、颜色及原始空间关系。

入口门必须朝办公室内部打开。

CASPER从走廊进入办公室。

心理治疗师从视频开始就已经站在办公室里面、打开的门扇后面。

门扇真实遮挡CASPER看到她的视线。

她与门、墙壁之间具有合理的物理空间。

CASPER打开门、探头观察、走进办公室时，完全没有发现她。

治疗师不能提前暴露在CASPER的视线中。

任何镜子、玻璃或反射都不能提前显示她。

她不是突然生成，也没有瞬移。

CASPER进入后，门在真实铰链和闭门器作用下自然关闭。

门扇关闭后不再遮挡治疗师。

她第一次清晰出现在摄影机画面中的同一瞬间，必…
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
Create a character reference sheet of the character from the supplied reference image. One wide horizontal canvas with four clearly separated views.

FAR LEFT: a large, straight-on portrait, showing the entire head and shoulders, facing directly toward the camera.

RIGHT SIDE: three full-body views arranged side by side, in this exact order:
1. FRONT VIEW — standing straight, facing directly toward the camera.
2. THREE-QUARTER VIEW — the entire body, including the head and feet, turned approximately 45 degrees.
3. BACK VIEW — standing straight, facing directly away from the camera, showing the back of the head and outfit.

All three full-body figures must be the same scale, with heads aligned and feet resting on the same baseline. Show each figure completely from the top of the head to the soles of the shoes, with clear space above and below. Neutral relaxed stance, arms slightly away from the torso so the outfit remains visible.

Preserve the exact character identity, facial features, hairstyle, body proportions, clothing, footwear, accessories, colours, materials and visual style from the reference. The same identical character in every view, with consistent costume construction and details from every angle.

Plain neutral grey studio background, soft even lighting, sharp readable details. Straight camera, no camera tilt, no perspective distortion. Balanced spacing, no overlapping figures.

AVOID: cropped heads, cropped feet, different outfits between views, inconsistent proportions, extra views, extra characters, text, labels, logos, watermarks.
````

**Prompt gambar (location)** · soul_cinematic
````text
A cinematic retro institutional waiting room, 1970s mid-century modern interior, dark walnut wood-paneled walls, vintage wooden chairs arranged in a straight row, minimalist set design, warm amber and tobacco-brown tones, muted earthy color palette, symmetrical frontal tableau composition, static eye-level camera, understated deadpan atmosphere, soft diffused cinematic lighting, subtle film grain, sophisticated arthouse cinematography.
````

### Hold Your Horses (Talent Contest, Nomination: Character Performance · $30,000)

- Proyek: https://higgsfield.ai/@myrzakhan/projects/hold-your-horses · pembuat @myrzakhan (Myrzakhan Zhumakhan)
- Cerita: He was small, she was beautiful, and his champion brother took her right in front of his eyes. A documentary about two little ponies
- Catatan juri: Comic timing and believable interplay between two jealous ponies, delivered interview-style, carry the film.
- Durasi film 4:30 · 785 generasi · 11939 kredit · 172 klip video · 613 gambar
- Model: Seedream 5.5 277, Soul Cinematic 213, Seedance 2.5 171, Seedream 5.0 Pro 108, Higgsfield Soul V2 8, GPT Image 2.6 5, Cinematic Studio Image 2, MAGI-2 1
- Kombinasi lampiran terbanyak: elements 91%, elements+still_ref 8%, elements+video_ref 1%, still_ref 1% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 4.8
- Elements (44): `smart-pony` (character, 139×), `dummy-pony` (character, 125×), `thunder-horse` (character, 89×), `podcaststudio` (environment, 87×), `belle-mare` (character, 81×), `podcastpose` (character, 59×), `river` (environment, 45×), `thunder-sinyak` (character, 38×), `fenseotherside` (environment, 25×), `operator03` (character, 22×), `podcaststudio-back` (environment, 19×), `operator` (character, 17×), `dinner` (prop, 15×), `midlefield` (environment, 14×)
- Folder: 01_Characters (61), Belle_mare (11), Dummy_pony (10), Smart_pony (30), Thunder_horse (10), 02_Locations (150), Barn_interview_studio (30), Belle_paddock (30), Fence_morning (30), Fence_night (30), Stable_workshop (30), All audio (105), Watermarks (4)
- Judul bagian yang berulang di prompt: `AUDIO`, `POSITIVE LOCKS`, `ACTIVE REFERENCES`, `ACTION`, `LIGHTING`, `STYLE`, `FORMAT MODE`, `SCENE CONTEXT`, `PERFORMANCE`, `PHYSICS`
- Contoh edit gambar pendek: "сделай брови гуще на коне справа точно такими же как на коне слева" · "сделай брови гуще на коне справа точно такими же как на коне слева" · "сделай брови гуще на коне справа точно такими же как на коне слева" · "сделай брови гуще на коне справа точно такими же как на коне слева"

**Prompt video** · seedance_2_5 · 6 dtk · elements+multi_shot · Elements: backside, tupoi-blonde, dummy-pony, makeupprops, smart-pony
````text
SCENE CONTEXT
Outdoors at the @backside stable at sunset, the same day after the prank. @dummy-pony burns the evidence in an old metal bucket with a small, steady fire. Next to the bucket on the grass lies a small pile of things: the salon bag, the straw wig and the makeup brushes. He throws them into the fire one by one. @smart-pony stands guard in front of the corner of the stable wall, scared and restless, constantly turning his head and shifting on his hooves. Three shots, 7 seconds, documentary handheld.

ACTIVE REFERENCES
@smart-pony: 100% matches the reference, with his own black wig exactly as in the reference. Silent.
@dummy-pony: 100% matches the reference. Silent.
@tupoi-blonde: take ONLY the straw wig and the pink bow from this image, as props in the pile. Take nothing else from it.
@makeupprops: the makeup brushes and the mascara. 100% matches the reference.
@backside: the location and its light. 100% matches the reference: the weathered wooden stable with white trim, the wooden fence, the grass field, the low sun with mist and haze.

PROPS WITHOUT REFERENCE
An old dented metal bucket standing on the grass with a small, steady fire inside, flames rising only a little above its rim. Next to it on the grass lies the pile of evidence: a crumpled brown paper shopping bag, the straw wig with the pink bow, and the makeup brushes and the mascara.

ANATOMY
Both are real ponies with exactly four real legs and natural equine proportions. @dummy-pony picks up and throws every object with his mouth, biting it with his lips and front teeth.

EYES
Natural, dark, almond-shaped equine eyes. Emotion shows through the eyelids, ears, nostrils, lips and head carriage.

FORMAT MODE
Timed multishot, 3 shots, exactly 2 HARD CUTS, at 2.5s and 4.5s. Cuts happen only at these points; the camera does not cut on its own. Each shot is one continuous moving take.

OPTICS
Shot 1: close shot at 29°, f/1.4. The focus is alive: it racks from the bag on the grass to @dummy-pony's biting mouth, follows the flying bag, briefly misses, then finds the flames and finally his eyes.
Shot 2: wide shot at 63°, f/4. @dummy-pony, the bucket and the pile are sharp in the midground; @smart-pony and the stable wall in the background are slightly soft but clearly readable, with @smart-pony's whole body in frame.
Shot 3: close shot at 29°, f/1.4. It starts on the back of @smart-pony's head and ears, and the focus pulls past his head to the road and the field beyond the corner.
Fixed focal length in every shot, no zoom, no drift mid-segment.

CAMERA
Nervous documentary handheld in every shot. The camera is always moving, never standing still. The operator never quite keeps up: the subject moves first, the frame follows a beat late, overshoots slightly and catches it again. Hard irregular jolts, constant sway, small sudden rolls of the horizon. Focus searches, briefly misses, then finds its target. Never smooth, never stabilized, never a tripod, never a still frame.
Shot 1: the camera starts low on the grass, close to the paper bag. When @dummy-pony bites the bag, the camera rises with it and chases the bag through the air into the bucket a beat late, overshoots, then swings back u…
````

**Prompt video** · seedance_2_5 · 4 dtk · elements+still_ref+multi_shot · Elements: belle-mare, thunder-horse, dinner · lampiran: image
````text
SCENE CONTEXT
The end of the candlelit date in the old barn at dusk. The tall bay stallion presses against the white mare and gently pushes her over, and they slowly sink down together onto the straw to the right; their shadow embraces on the barn wall; in the dark corner, the little chestnut pony in the black wig looks into the camera, smiling through his tears.

ACTIVE REFERENCES
@thunder-horse: tall, muscular bay stallion with a black mane, tail and lower legs. 100% matches the reference. Only in shot 1, and as a shadow in shot 2.
@belle-mare: elegant white mare with a long flowing white mane. 100% matches the reference. Only in shot 1, and as a shadow in shot 2.
@dinner: from this image take only the barn at dusk: the old plank walls, the beams, the straw and the warm candlelight. Shots 1 and 2.
<<<image_1>>>: the exact last frame of the video: the small chestnut pony with the glossy jet-black pageboy bob wig and the white star on his forehead, in close-up, looking straight into the lens, smiling a trembling smile with wet eyes and a tear running down his cheek, in a half-dark corner of the barn, lit by warm candlelight from the right. Shot 3 ends exactly on this image.

ANATOMY
Every horse and pony has exactly four real equine legs ending in hooves.

FORMAT MODE
Timed multishot, 3 shots, hard cuts only at the specified points; the camera does not cut on its own. Shot 1 is in mild slow motion 1.5x; shots 2 and 3 are in real time.

CAMERA RULES
All shots: a raw handheld camera with no stabilisation: a constant visible shake with jittery micro-movements of 2–3% of the frame, a slight horizon wobble, small drifts, late re-framing, focus breathing. Fixed focal lengths, with no zoom in and no zoom out.

FRAME
A clean, full rectangular image to every edge and corner, with no lens vignette ring.

COMPOSITION
Shots 1 and 2 follow the rule of thirds: the subjects sit on the third lines, with open space on the other side; no centred framing. Shot 3 is framed exactly as <<<image_1>>>.

ACTION
0.0s to 1.5s — SHOT 1, @dinner, mild slow motion. ULTRA LOW ANGLE close-up: the camera lies on the straw, tilted up 50°, looking up at the two horses' heads against the dark barn beams, 29° FOV, f/1.4 look. @thunder-horse's head is on the LEFT third line, @belle-mare's head just right of the centre, with open dark space and floating candlelit dust on the right third. With a soft, confident, closed-mouth smile, @thunder-horse presses his muzzle and cheek into the side of @belle-mare's neck under her flowing white mane and leans his weight against her, gently pushing her to the right; she closes her eyes, charmed, and gives way. Slowly and smoothly, together, they tip over to the right and sink down onto the straw on the right side: their heads and necks arc down and slide out of the bottom-right corner of the frame, leaving only the dark beams and the floating dust lit by candlelight on the left.
1.5s HARD CUT
1.5s to 2.5s — SHOT 2, @dinner. Handheld medium shot of a bare plank wall of the barn, warmly lit by candlelight from below. On the RIGHT third of the wall falls the large, sharp, black shadow silhouette of the two horses lying together on the straw, their…
````

**Prompt video** · seedance_2_5 · 20 dtk · elements+video_ref · Elements: operator, operator03, dummy-pony, thunder-sinyak, smart-pony · lampiran: video
````text
SEQUEL MODE
This video is a direct continuation of <<<video_1>>>. It starts at the exact moment <<<video_1>>> ends, right after @smart-pony finishes his line about "the hype", and continues the same scene in real time, with no time jump. Everything stays the same as at the end of <<<video_1>>>: the barn studio, the sofa, the light, the time of day, and every character's position, pose, expression and appearance. ONLY the camera angle changes: the scene is now filmed from the opposite side of @smart-pony, the reverse side of the sofa end, at a new angle not used in <<<video_1>>>.

WHAT TO TAKE FROM <<<video_1>>>
Take the location, the sofa, the crochet blanket, the hay, the lamp, the window light, the colour and the light, and the exact positions and poses of the characters at its last moment. Take the characters' appearance and continuity. Do NOT take its camera angle or framing; the angle is described below.

ACTIVE REFERENCES
<<<video_1>>>: the previous shot of this scene, which ends on @smart-pony's line "...for the hype!".
@thunder-sinyak: 100% matches the reference, with the black eye and the slightly swollen cheek exactly as in the reference. His whole face is MATTE: short, dry horse coat hair that absorbs the light. The bruise and the swollen cheek have no gloss, no wet sheen and no specular highlights. Voice: deep, heavy, slow, cold with anger, the same voice as in <<<video_1>>>.
@smart-pony: 100% matches the reference. He SITS UPRIGHT on his rump at the LEFT END of the sofa, exactly where he sits at the end of <<<video_1>>>: hindquarters on the seat, front legs straight down, body straight, head lowered. Voice: high, scared, pleading, the same voice as in <<<video_1>>>.
@dummy-pony: 100% matches the reference. He STANDS on all four hooves on the wooden FLOOR in front of the sofa, NOT on the sofa, with his lowered head turned toward @thunder-sinyak. Silent.
@operator03: 100% matches the reference, holding his compact camera in his hands with no tripod, no gimbal and no stabilizer. A background figure, never the focus, gone by 3s. Silent.
@operator: 100% matches the reference. He appears only at 8–11s, when he turns the view toward his own face. Silent.

NEW CAMERA ANGLE
The view is low, at the height of a seated pony's head, on the RIGHT side of @smart-pony, looking across at him and @thunder-sinyak so that both are in PROFILE, face to face, muzzle to muzzle, 20 cm apart.
LEFT THIRD: @thunder-sinyak in profile, facing RIGHT, his head pushed in toward @smart-pony.
LEFT-CENTRE: @smart-pony in profile, facing LEFT, sitting upright on his rump at the left end of the sofa, head lowered. The rest of the sofa stretches away to the right of him, empty.
RIGHT THIRD: @dummy-pony in the foreground on the floor, lower in the frame, his lowered head pointing left toward @thunder-sinyak.
BACKGROUND: behind @thunder-sinyak and @smart-pony, @operator03 stands softly out of focus, filming them with his camera in his hands.
It is never a straight-on front view of the sofa, and @smart-pony is never in the middle of the sofa.

FORMAT MODE
ONE SINGLE CONTINUOUS TAKE of 20 seconds with ZERO cuts from the first frame to the last. Every change of view happen…
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
Photorealistic character turnaround reference sheet of the exact same woman as in the reference image: a slim, wiry horse farm owner of about 60, glossy jet-black pageboy bob haircut with a blunt straight fringe, sharp cheekbones, small round reading glasses on a thin chain, prim and particular expression, quilted olive gilet over a crisp cream turtleneck, tan riding breeches, a brown leather belt, tall dark riding boots with light mud on the toes. Identical face, hair, glasses and clothes in every view.

Layout: five figures side by side in one row on a single sheet, all at the same scale, feet on the same line: full-body front view, full-body three-quarter view, full-body left side profile, full-body back view, and on the far right a large head-and-shoulders close-up portrait with a slight satisfied smile. Neutral relaxed standing pose, arms down.

Plain seamless light-grey studio background, completely empty, no environment, no floor objects, no props, no text, no labels. Soft even studio lighting, soft shadows under the feet, true colours. Natural skin texture with pores and fine wrinkles, real fabric detail, sharp focus on every figure.
````

**Prompt gambar (location)** · soul_cinematic
````text
A photorealistic live-action film still of a real small black Shetland pony, the envious mastermind of the story. Lean, bony, tightly wound body, thin legs, ears flat-forward and alert, head slightly lowered, eyes looking up under the brow with a scheming stare. Glossy black coat with a small white star, short roached mane.

Full body, the whole pony visible from hooves to ear tips, three-quarter front view, mid-grey seamless studio backdrop, soft contact shadow. Large soft key light from front left, faint rim light from behind. 85mm lens, f/5.6, the whole animal sharp.

Real animal anatomy and real fur: individual hairs, dust in the coat, wet catchlights in the eyes. No tack, no halter, no people, no text.
````

### Hit by history (Talent Contest, Nomination: Wild Card · $30,000)

- Proyek: https://higgsfield.ai/@sergeysoboleff/projects/hit-by-history · pembuat @sergeysoboleff
- Cerita: A stuntman tests a vest that simulates historical combat. It doesn't simulate. Black comedy action. That's not fake blood.
- Catatan juri: A wild ride:  It uses AI boldly to pack a range of scenarios, stunts and worlds into a few minutes that would take far more time and effort to make any other way.
- Durasi film 7:00 · 658 generasi · 27682 kredit · 503 klip video · 155 gambar
- Model: Seedance 2.5 503, Seedream 5.5 80, GPT Image 2.6 62, Soul Cinematic 13
- Kombinasi lampiran terbanyak: still_ref+video_ref 50%, still_ref 44%, text_only 4%, video_ref 3% · gambar referensi per klip (tengah) 4 · Elements per klip (rata-rata) 0.0
- Folder: IMAGES (167), MUSIC (13), VIDEOS (244), Watermarks (4)
- Contoh edit gambar pendek: "не меняя качества пленки свет и цвет. поменяй цвет штанов и ботинки " · "не меняя качества пленки свет и цвет. поменяй костюм ремни оставь "

**Prompt video** · seedance_2_5 · 21 dtk · still_ref+video_ref · lampiran: video, image, image
````text
编辑@视频1。@视频1是一个从头到尾连续不断的长镜头，没有任何剪切。编辑后的视频也必须是同一个连续的长镜头，没有任何剪切。这是一次只做两处小修改的编辑：@视频1的一切保持不变，逐帧一致，只在开头大约6.8秒内改两样东西。

参考素材的分工：
- @视频1：全部内容的来源。所有动作、时间、摄影机运动、摄影棚、爆炸、火、烟、颜色、声音，都来自它。
- @图片1：只负责吊在空中的那个人的外形。图里是同一个人的三个角度（全身正面、半身正面、背面），不是三个人。他的脸、头发、服装、穿在外面的背心，全部取自@图片1。背心的背面取自图中右边的背面角度。不取图中的灰色背景和影棚。
- @图片2：只负责一件事：新加入的摄影师和他的电影摄影机站在哪里、长什么样。它是画面摇到导演和监视器那一刻（约3.2秒）的样子。摄影师和摄影机的位置、大小、朝向、外形，全部取自@图片2。不要从@图片2里取别的东西，不要把视频定格成这张图。

绝对不能改变的东西：
- 整条视频是一个镜头，摄影机的全部运动照原样：从天花板向下摇到吊着的人，再向下摇到导演和监视器，然后跟着着火的人向右摇，之后的一切运动都与@视频1完全相同。
- 导演：坐在监视器前导演椅上的那个卷发、穿马甲的胖男人，必须完整保留，同一个人，同一张椅子，同一个位置，同样的动作和时间（看监视器、爆炸时抱头后仰）。不能删除他，不能替换他，不能把他变成别人。
- 其他所有人物的外形、动作、位置和时间：远处桌子旁的三个人、着火的人、从前景跑进画面的拿灭火器的人，全部照原样。
- 摄影棚、蓝幕和红色跟踪点、灯光、桁架、木头景片、两台监视器和它们的架子、爆炸、火、烟、颜色，全部照原样。
- 原视频的声音完全保留，不改动、不替换。
- 大约6.8秒之后直到结尾：画面与@视频1完全相同，不做任何修改。

修改一（约0.8秒到3.3秒，吊在空中的人）——这一处必须做，不能漏掉：
- 把吊在空中的那个人换成@图片1里的人：脸、头发、服装、背心，全部取自@图片1。只有一个人吊在空中。
- 他的动作完全照@视频1里原来那个人的：同样的姿势、同样的摆动、同样的手脚动作、同样的位置和大小、同样的时间。只换人的外形，不换动作。
- 原来那个人身上的带子全部消失，他身上只有@图片1里的那件背心，穿在服装外面，在画面里清楚可见。
- 两根细钢丝保留，位置、角度、长度不变。它们从上方笔直地垂下来，连到他背后的背心上，直接消失在背心的背面，好像直接连在他的身体上。
- 钢丝和背心相接的地方完全看不见：它在背的那一面，被他的身体和背心挡住。画面里没有锁扣，没有挂钩，没有金属环，没有吊点，没有任何连接件，钢丝上也没有任何小零件。只看得到两根干净的细线伸到他背后就不见了。
- 身体正面和侧面没有钢丝。
- 约3.3秒之后，画面上方还能看到他垂下来的脚和靴子，靴子取自@图片1。

修改二（约3.2秒到5.5秒，摄影机摇到导演和监视器的时候）：
这时画面里要同时有两个不同的人：原来的导演，和一个新加入的摄影师。画面的构图和@图片2一样。

画面从左到右的顺序是：木头景片 → 坐在椅子上的导演 → 两台监视器 → 电影摄影机和摄影师。

- 摄影师和他的电影摄影机：位置、大小、朝向、外形全部取自@图片2。他们在画面的最右边，在两台监视器的右侧，在前景，比监视器离我们更近，摄影师的身体被画面右边缘切掉一部分。摄影师侧面对着我们，面朝画面左边，摄影机的镜头也指向画面左边。
- 他们不挡导演，不挡监视器的屏幕。
- 画面摇到这里的第一帧，这台摄影机和摄影师就已经在那里了，不是后来出现的。
- 约3.2秒到4.2秒：摄影师眼睛贴在取景器上，一只手握着云台手柄，安静地拍摄。
- 约4.2秒，木头景片后面爆炸：摄影师猛地一缩，头离开取景器。导演照原样做他自己的动作。
- 约4.7秒到5.3秒，着火的人冲出来：摄影师松开手柄，转身向右跑，从画面右边缘跑出画面。导演留在椅子上，照原样抱头后仰。
- 那台摄影机留在三脚架上不动。画面继续向右摇的时候，它作为虚焦的前景物体从画面里横着滑过，在大约6.8秒之前从画面左边缘离开。
- 在这之后，摄影师和这台摄影机不再出现在画面里。

真实感：换上的人、加入的摄影机和摄影师像原本就在这个长镜头里实拍的，光线、景深、焦点虚实、颜色与原画面一致。吊着的人被上方的棚灯照亮，爆炸的暖光在4.2秒后照到摄影师身上。

不要：任何剪切或转场、把画面定格成@图片2、空中出现两个人、删除或替换导演、改变任何原有人物的动作、改变摄影机运动、改变原声、加入除摄影师以外的新的人、钢丝上的锁扣和挂钩、在6.8秒之后做任何修改、文字、字幕、慢动作。
````

**Prompt video** · seedance_2_5 · 15 dtk · still_ref+audio_ref · lampiran: audio, image, image, image
````text
生成一段15秒的视频。这是一部历史动作片在拍摄现场拍下来的原始素材，没有经过后期，只有现场话筒录下来的声音。全片是肩扛手持的纪实拍法，镜头轻轻地晃，像战地摄影师在人群里拍。

参考素材的分工：
@图片1：负责开始时两个人的姿势和位置，还有没有头的骑士身体的样子。开始的时候和@图片1一样：特技演员站着，在左边，面朝右。在他面前，右边，是骑士没有头的身体，跪在泥里，上身还直立着，两条手臂举着，两只戴着钢甲的手仍然掐在特技演员的脖子上。这具身体的盔甲、护肩、罩袍、腰带和剑全部按@图片1来。@图片1只负责姿势和这具身体的样子，视频的第一个镜头不用@图片1的侧面全景机位，用时间线里写的机位。
@图片2：负责整片的地点、光线、颜色和胶片质感，还有特技演员皮肤的颜色。阴天，冷灰色的天空，泥地，深红色的血水洼，地上的尸体，远处的混战。整片的颜色、对比度、颗粒都和@图片2一样，冷色调，从头到尾不变。特技演员脸上、脖子上、背心上的血点和泥，也完全按@图片2来，全片保持不变。
@图片3：只负责“特技演员”的长相、发型、衣服和黑色实验背心，全部按@图片3来，背心和@图片3里的一模一样。图里的三个身影是同一个人，画面里他只有一个。@图片3里的摄影棚背景不要。@图片3里他是干净的，但是在视频里他身上的血和泥按@图片2来。
@音频1：只负责特技演员的嗓音。他的三句台词都用@音频1的嗓音说。只取嗓音的音色，不取@音频1里说的内容。别的人不用这个嗓音。

没有头的身体，这一条必须严格遵守：
这具身体从头到尾没有头：肩膀上面只有脖子的断口，断口是深红色的，湿的，往下流着血，血染红了罩袍的领口和胸口。没有头，没有头盔，没有脸。头不会再长出来，也不在画面里出现。断口只是深红色的血，不出现内脏。这具身体自己不会动：它只会因为被碰到或者因为重量而歪倒。

特技演员的状态：
他不害怕。他仍然以为这是一个拍摄现场，刚才是一次做得极好的特效。他先是被掐得咳嗽、发懵，然后是惊讶，然后是内行人真心的佩服和兴奋。他情绪高，有劲，眼睛发亮，嘴角带着一点笑，但表演自然克制，像真实的人，不夸张，不做鬼脸，不大喊大叫。

战场上的两方，这一条必须严格遵守：
四周从头到尾都在打仗，一秒钟都没有停。战场上只有两方。一方是利沃尼亚骑士：锁子甲，头盔，白色的罩袍，和@图片1、@图片2背景里的骑士一样。另一方是农民：粗布的褐色和灰色的衣服，没有盔甲，手里是斧头、草叉、镰刀、长矛和木棍。
每一处交手，一边一定是骑士，另一边一定是农民：一个骑士对一个农民，一个骑士对两三个农民，几个农民围着一个骑士。骑士只砍农民，农民只打骑士。骑士和骑士永远是一边的，互相不动手；农民和农民永远是一边的，互相不动手。
他们散开在整片战场上，一对一、二对一地厮杀，没有队列，没有盾墙。近处和远处都有人在打，有人倒下，有人从泥里爬起来接着打。背景里的人是虚化的，没有人停下来，没有人理特技演员，没有人看镜头。

重要规则：
1. 特技演员只有一个，不复制，不变形，脸和服装全程一致。
2. 轴线：特技演员始终在画面左半边、面朝右；没有头的身体始终在画面右半边。所有镜头都在两人连线的同一侧拍摄，不越轴。
3. 特技演员从头到尾不看镜头。
4. 血是深红色，不出现内脏。

时间线：
0–2.5秒：越过无头身体右肩的近景，身体的肩膀、护肩和脖子的断口在画面右前景，虚化。特技演员在画面左侧，面朝镜头方向偏右，脸清楚。他咳嗽着，抓住掐在自己脖子上的两只钢甲手，用力把它们掰开，从脖子上拿下来，甩开。他大口喘气，揉了一下喉咙。他的身后，虚化的骑士和农民在厮杀。
2.5–4.5秒：同一个机位。他抬起头朝四周看，一只手举起来挥了两下，用@音频1的嗓音，哑着嗓子用英语喊：“Cut! Cut!”没有人回应。他的目光落回到面前脖子的断口上，眉毛扬起来。
4.5–7秒：切到他的正面近景特写。他盯着画面右边的断口，歪了一下头，短促地笑着呼出一口气，摇了摇头，用@音频1的嗓音，佩服地用英语说：“Now that's special effects.”
7–9.5秒：切到侧面的近景，特技演员在左，跪着的无头身体在右，断口大约在他胸口的高度。他微微弯腰凑近，伸出食指，在断口的边缘抹了一下，把沾着深红色血的手指举到眼前，翻过来看了看。远处，一个骑士一剑砍倒了一个拿草叉的农民。
9.5–12秒：切到他脸部的特写。他把手指放到舌尖上尝了一下，咂了咂嘴，停了半秒，眼睛一亮，点了点头，用@音频1的嗓音，带着笑意用英语说：“Damn. That's good fake blood.”
12–15秒：切到他背后的低机位镜头，手持跟拍，他的后背在画面中央偏左，无头身体在他右边。他像对同事说“干得好”一样，在无头身体的护肩上拍了一下，迈步往前走。被他这一拍，身体慢慢向前栽倒，重重摔进泥水里。他没有回头，脚步轻快，一边走一边左右张望，像在找剧组的人，走进前方虚化的混战里，那里骑士和农民还在一对一地打。画面在这里结束。

声音：只有现场话筒录下来的声音，像纪录片的现场录音，干净、真实：咳嗽和喘息、钢甲手套松开的金属声、他的脚步踩在泥里的声音、手拍在钢护肩上的一声、身体摔进泥水的闷响，四周远近的喊杀声、惨叫和钢铁相撞声，风声，一直没有停。对白只有特技演员的三句英语台词，都是@音频1的嗓音，别的人只喊叫，不说话。

不要：字幕，水印，慢动作，闪光，特效光，内脏，第二个特技演员，没有头的身体重新长出头，没有头的身体自己站起来或者自己动，特技演员看镜头。
````

**Prompt video** · seedance_2_5 · 20 dtk · text_only
````text
《片场事故》，20秒，16:9，纪实风格的电影幕后影像，一个完整的长镜头，全程不切镜。

参考素材：
@图片1作为摄影棚场景、灯光和色调参考；
@图片2是“男主演”：穿深棕色皮甲，身上绑着黑色威亚带；
@图片3是“导演”：五十多岁，胖，灰白卷发和胡子，围暗红色围巾，穿多口袋马甲；
@图片4是“着火的特技演员”：穿粗羊毛中世纪农夫戏服。在火被浇灭之前，他全身从头到脚被大火完全包住，像电影里的全身火烧特技，看不到脸，只能看到火焰里一个人形的轮廓；
@图片5是“副导演”：年轻，黑卷发，圆眼镜，蓝色牛仔衬衫，脖子上挂着耳麦；
@图片6是“大胡子场工”：光头，红色大胡子；
@图片7是“年轻场工”：反扣帽子，小胡子；
@图片8是“女技术员”：圆眼镜，盘发；
@图片9是“护垫特技演员”：壮硕，抱着黑色圆形护垫。
每个人的脸、发型和服装全程保持各自参考图的样子，互不混淆。
重要规则：
以上八个人每人在整个片场只有一个，全片只出现在文字写到的位置，绝不复制，不会同时出现在两个地方，也不会有长相或穿着相同的第二个人。背景里其他的工作人员都是另外的陌生人，脸和衣服与这八个人明显不同。
任何人和物体都不变形、不融合、不凭空出现或消失：每个人从第一次入镜起就是他自己，不会从别人变过来，也不会变成别人；道具的形状、数量和位置前后一致，画面稳定，没有闪烁和抖动的错误。

全局设定：
@图片1的大型摄影棚，工作灯全开，明亮。画面左侧立着一面胶合板景片的背面，景片前是导演椅和监视器，监视器上是城堡布景的实时拍摄画面。棚中央是一大片空的灰色地面。右后方有一张道具桌，桌上并排放着正好两个一模一样的白色塑料水桶，带金属提手，每个都装满暗红色假血浆；它们全程就是普通的水桶，不变成别的东西。
摄影机像一架小型穿越机，低空快速飞行，带轻微的手持晃动，始终向前推进，方向变化流畅。没有人看镜头。这是一场真实的事故：从爆炸那一刻起整个片场陷入恐慌，没有一个人站着不动，背景里的陌生工作人员四散奔跑、互相喊叫、有人躲到器材箱后面、有人跑去找灭火器、有人往门口逃。动作真实自然，有重量和惯性。

0–3秒：镜头从棚顶的黑色灯光桁架上方开始，向下俯冲，从桁架的空格中间穿过，贴着被威亚横吊在半空的男主演飞过。他被忘在上面，无奈地朝下面挥手喊："Guys? Hello? Can somebody get me down?"
3–7秒：镜头继续下降到一人高，飞向导演椅。椅子上从一开始坐着的就是导演本人，灰白卷发、暗红色围巾，背对镜头看着监视器。左侧景片后面突然炸开一团火光和白烟，木屑飞过景片顶端，监视器画面同时闪白，镜头猛地甩向爆炸并剧烈震动。导演从椅子上弹起来，双手抱头大喊："What the hell was that?! Who set that off?!" 着火的特技演员全身裹着熊熊大火从景片后面冲出来，高举着两条燃烧的手臂乱挥，一边跑一边发出撕心裂肺的惨叫，没有词，只有叫声，身后拖着黑烟。周围的工作人员吓得四散跑开。
7–11秒：他在棚中央原地打转，跌跌撞撞，然后猛地扑倒在地，用尽全力在地上快速翻滚，从左滚到右再滚回来，一圈接一圈，双手拼命拍打自己的胸口和头，两腿乱蹬，火星和黑烟被甩得到处都是，惨叫声一直不停。副导演抓着红色灭火器从镜头正前方狂奔而过，镜头跟着他向前飞。他冲到翻滚的人旁边，对着他喷出白色干粉，喷了两秒就没了，火一点没小。他使劲摇灭火器，把喷嘴凑到眼前看，朝周围大喊："It's empty! It's empty!" 然后把它扔在地上。导演在后面挥着剧本来回乱跑。
11–14秒：大胡子场工和年轻场工各扛着半截断开的二十世纪初四烟囱邮轮道具模型，加快脚步小跑着躲开火，从画面右边进来，横穿整个画面，从左边完全跑出画面，之后不再出现；黑色船身，白色甲板，断口露出胶合板和白色泡沫。两人经过时镜头从两截船体中间的断口飞过去，降到贴近地面的低机位，停在着火的人旁边。他还在不停地猛烈翻滚，后背在地上使劲蹭，翻过来又蹭胸口，嘶哑地嚎叫。副导演脱下自己的牛仔衬衫拼命抽打火焰，被热浪逼得不断后退，火还是灭不掉。
14–18秒：副导演绝望地四处张望，看到右后方的道具桌，转身冲过去。镜头留在低机位，着火的特技演员仍在地上疯狂打滚、拍打、蹬腿，一刻不停，叫声越来越尖。道具桌旁，女技术员抱紧平板电脑惊叫着往后退、转身跑开，护垫特技演员扔下护垫朝门口跑去喊人，两人都跑出画面。副导演从两个桶里抓起一个，桌上还剩一个原样不动，他提着桶摇摇晃晃地跑回来。
18–20秒：副导演把这一桶假血浆从上往下泼在他身上，大火瞬间被浇灭，冒出一团白汽，惨叫声戛然而止。他瘫在地上喘气，这时才第一次看到他的脸，从头到脚一身暗红；溅起的血浆飞向镜头，糊满整个镜头，画面完全变成暗红色。

真实的全身火烧特技火焰、黑烟、白色干粉和浓稠的血浆质感。
声音：爆炸声、片场的尖叫和乱喊、奔跑的脚步声、火焰的呼呼声、着火的人持续不断的无词惨叫、灭火器喷射声、血浆泼溅声；有清楚台词的只有男主演、导演和副导演，用英语；不加配乐。
不出现字幕、水印，监视器上不出现潜艇。《片场事故》，20秒，16:9，纪实风格的电影幕后影像，一个完整的长镜头，全程不切镜。

参考素材：
@图片1作为摄影棚场景、灯光和色调参考；
@图片2是“男主演”：穿深棕色皮甲，身上绑着黑色威亚带；
@图片3是“导演”：五十多岁，胖，灰白卷发和胡子，围暗红色围巾，穿多口袋马甲；
@图片4是“着火的特技演员”：穿粗羊毛中世纪农夫戏服。在火被浇灭之前，他全身从头到脚被大火完全包住，像电影里的全身火烧特技，看不到脸，只能看到火焰里一个人形的轮廓；
@图片5是“副导演”：年轻，黑卷发，圆眼镜，蓝色牛仔衬衫，脖子上挂着耳麦；
@图片6是“大胡子场工”：光头，红色大胡子；
@图片7是“年轻场工”：反扣帽子，小胡子；
@图片8是“女技术员”：圆眼镜，盘发；
@图片9是“护垫特技演员”：壮硕，抱着黑色圆形护垫。
每个人的脸、发型和服装全程保持各自参考图的样子，互不混淆。
重要规则：
以上八个人每人在整个片场只有一个，全片只出现在文字写到的位置，绝不复制，不会同时出现在两个地方，也不会有长相或穿着相同的第二个人。背景里其他的工作人员都是另外的陌生人，脸和衣服与这八个人明显不同。
任何人和物体都不变形、不融合、不凭空出现或消失：每个人从第一次入镜起就是他自己，不会从别人变过来，也不会变成别人；道具的形状、数量和位置前后一致，画面稳定，没有闪烁和抖动的错误。

全局设定：
@图片1的大型摄影棚，工作灯全开，明亮。画面左侧立着一面胶合板景片的背面，景片前是导演椅和监视器，监视器上是城堡布景的实时拍摄画面。棚中央是一大片空的灰色地面。右后方有一张道具桌，桌上并排放着正好两个一模一样的白色塑料水桶，带金属提手，每个都装满暗红色假血浆；它们全程就是普通的水桶，不变成别的东西。
摄影机像一架小型穿越机，低空快速飞行，带轻微的手持晃动，始终向前推进，方向变化流畅。没有人看镜头。这是一场真实的事故：从爆炸那一刻起整个片场陷入恐慌，没有一个人站着不动，背景里的陌生工作人员四散奔跑、互相喊叫、有人躲到器材箱后面、有人跑去找灭火器、有人往门口逃。动作真实自然，有重量和惯性。

0–3秒：镜头从棚顶的黑色灯光桁架上方开始，向下俯冲，从桁架的空格中间穿过，贴着被威亚横吊在半空的男主演飞过。他被忘在上面，无奈地朝下面挥手喊："Guys? Hello? Can somebody get me down?"
3–7秒：镜头继续下降到一人高，飞向导演椅。椅子上从一开始坐着的就是导演本人，灰白卷发、暗红色围巾，背对镜头看着监视器。左侧景片后面突然炸开一团火光和白烟，木屑飞过景片顶端，…
````

**Prompt gambar (location)** · soul_cinematic
````text
Interior of a huge working film soundstage, wide establishing shot at eye level, 16:9. Polished grey concrete floor with tape marks and coiled black cables. High above, a black steel lighting truss grid with rows of hanging film lamps, some switched on. On the left, the unpainted plywood back of a tall set wall held up by wooden braces and sandbags. In the middle distance, a black folding director's chair facing a small monitor on a stand. On the right, a metal rack of shelves with realistic prosthetic heads, and further back a folding prop table with three buckets of dark red stage blood and a white plastic canister. Scattered light stands, flags, apple boxes, blue crash mats stacked against the far wall, a big open loading door letting in a shaft of daylight. Thin haze in the air catching the beams, mixed warm tungsten and cool daylight, deep shadows under the truss. Nobody in the frame. Looks like a real behind-the-scenes photograph of a busy set between takes, slightly messy, lived-in. Cinematic film still, 35mm, natural grain, muted realistic colors. No people, no text, no logos, no signage.
````

**Prompt gambar (prop)** · soul_cinematic
````text
Bright, modern, professional Hollywood film soundstage in the middle of a big-budget shoot, wide shot at eye level, 16:9. All the work lights are on, the whole stage is evenly and brightly lit. In the center, a large finished film set of a medieval stone castle courtyard, built from painted plaster and timber, with a huge green screen wall behind it. Around the set: a cinema camera on a dolly with rails, a camera crane, large softbox lights and silk diffusion frames on stands, a video village with several monitors and black folding director's chairs, equipment carts, road cases, neatly taped cables on a clean smooth grey floor. Overhead, a black steel lighting truss grid full of film lamps, all glowing. On one side, the plain plywood back of another set wall with wooden braces. On the other side, a folding craft table and a rack of costumes. Clean, expensive, busy, well organised, crew just stepped out for a moment. No people in the frame. Realistic behind-the-scenes photograph of a major studio production, sharp, bright, natural colors, high detail. No text, no logos.
````

### DESERTA (Talent Contest, Nomination: World Concept · $30,000)

- Proyek: https://higgsfield.ai/@andreatrias/projects/deserta · pembuat @andreatrias (Film Director & Artist)
- Cerita: Stripped of everything that once defined them, a brotherhood of soldiers waits for a war in the middle of a white desert.
- Catatan juri: Every single frame belongs to the world the author sets up in the opening shot. It's strange, distinct and completely consistent.
- Durasi film 3:20 · 577 generasi · 7530 kredit · 76 klip video · 501 gambar
- Model: Cinematic Studio Soul Location 455, Seedance 2.5 74, Seedream 5.0 Pro 46, Kling 4.0 1, MAGI-2 1
- Kombinasi lampiran terbanyak: still_ref 96%, still_ref+video_ref 4% · gambar referensi per klip (tengah) 3 · Elements per klip (rata-rata) 0.0
- Folder: 01 · CAST (22), 02 · SETS (458), 03 · STILLS (22), 04 · SHOTS (78), 05 · SCORE (3), 06 · SOUND (15), Watermarks (4)
- Judul bagian yang berulang di prompt: `IMPORTANT`, `CHARACTERS`, `LIGHT`, `PROMPT`
- Contoh edit gambar pendek: "ESTA IMAGEN PERO SIN EL PERFIL " · "la tipografia mas pequeña"

**Prompt video** · seedance_2_5 · 15 dtk · still_ref · lampiran: image, image
````text
Hyperrealistic 12-second film sequence. In the narrow lookout room at the top of a concrete tower, a young soldier keeps watch over the empty white desert. He looks through the old brass telescope and finds, on one small part of the horizon, a low band of white sand advancing like an army. He believes the enemy has finally come. Restrained and naturalistic, in the visual language of Claire Denis' Beau Travail (cinematography by Agnès Godard). The performance is minimal and real, never theatrical. Shot on 35mm film with an ARRI 416 handheld and vintage spherical lenses, Kodak Vision3 250D, heavy organic grain, soft halation, natural lens breathing and real optical imperfections. 1.85:1.
IMPORTANT:
The telescope is exactly the one from Image 1, in every shot: a long, slender antique brass telescope, thin like a rod, mounted horizontally on its small brass stand on the ledge, pointing out through the slit. It stays on its stand the whole time; it is never picked up or held in both hands, and it never becomes short, wide or bulky. At its back end, closest to the room, there is a small, narrow eyepiece, about the size of a coin. At its front end, pointing toward the desert, is the slightly wider objective lens.
How he looks through it: he leans down to the stand and brings his right eye close to the small eyepiece at the back end, steadying the thin brass tube lightly with one hand. The eyepiece is small next to his face: it covers only his eye, not half his face. His left eye is closed.
The view is a single circle: a monocular telescope view, one round circle surrounded by black. Never two joined circles and never a binocular-shaped view.
Fluid, natural movement: real, smooth, economical gestures; no stiff or robotic movements.
No flares inside the telescope view: the view through the telescope is clean, with no rainbow rings or light bursts.
The storm is small: the horizon is calm and empty except for one small section where a low band of white sand rises and moves.
Restrained performance: "enemy" is said with tense urgency, not a theatrical scream.
Absolute hyperrealism: real skin with pores, stubble, sweat and dust; real brass, wood and concrete. Nothing plastic or digital.
LOCATION AND LIGHT (Image 1): exactly the lookout room from Image 1: dark board-formed concrete walls, a long horizontal slit window onto the white desert and blue sky, the slender brass telescope on its stand with the binoculars on the right of the ledge, the metal cup and notebook on the left, the wooden stool in the center and the stairs behind. The only light is the blinding band of daylight through the slit. Sunlight reflected off the white sand enters the room and plays across the scene: it makes the brass glow and throw small glints, catches the floating dust, and creates soft, natural flares and halation when the camera faces the window, leaving the rest of the room in deep, warm brown shadow.
THE SOLDIER (Image 2): a young East Asian man, compact and very muscular, with light warm-toned skin, a dense black buzz cut and narrow, sharp dark eyes, in a worn off-white ribbed tank top and faded black cotton sweat shorts, barefoot. Real skin with sweat and dust.


0:00–0:…
````

**Prompt video** · seedance_2_5 · 12 dtk · still_ref+video_ref · lampiran: image, image, image, video
````text
Entendido: el plano de la sombra tiene que ser exactamente como esta captura. Él de frente a cámara, en plano medio, con la cabeza agachada mirando la camiseta que lava, y la sombra de arena negra saliendo justo detrás de él, centrada y elevándose por encima de su cabeza, con la duna blanca y el cielo azul al fondo. Aquí tienes el prompt entero. Sube las imágenes en este orden: 1 el lago, 2 el musculado sin camiseta, 3 el protagonista y 4 esta captura como referencia de encuadre. El vídeo súbelo como referencia de ambiente.

PROMPT
Hyperrealistic 12-second film sequence. A quiet, uncanny moment inside a naturalistic auteur film: at the edge of a lake in the middle of a white desert, the protagonist is washing his clothes when he looks up and sees a shadow of black sand rising behind the man in front of him, something only he can see. Use the reference video for the environment, light, colors and atmosphere of the location. The visual language is that of Claire Denis' Beau Travail (cinematography by Agnès Godard), and the supernatural element is treated with the restraint of Apichatpong Weerasethakul and Jonathan Glazer: real, physical and silent, never a special effect. Shot on 35mm film with an ARRI 416 handheld and vintage spherical lenses, Kodak Vision3 250D film stock, visible organic grain, soft halation, natural lens breathing and real optical imperfections such as flares and focus misses. 1.85:1 aspect ratio. No zoom at any moment.
IMPORTANT:
The protagonist is shirtless. The strong man is shirtless. Both wear only knee-length faded black cotton sweat shorts, barefoot, with shaved heads. Neither of them wears a tank top on his body at any moment, even if the reference images show them with one. The only tank tops visible are the ones in their hands, being washed in the water.
Both men kneel on the wet sand at the shoreline, leaning forward, with the shallow water only reaching their knees. They are never sitting inside the water.
The protagonist never cries: no tears, no watery eyes.
Absolute hyperrealism in every texture: real imperfect skin with pores, body hair, sweat, water droplets and sand stuck to it; real transparent water with natural ripples and splashes; real wet ribbed cotton. Nothing plastic, waxy, smooth or digital.
LOCATION (Image 1 and reference video): the lake from Image 1, nestled between enormous, smooth white sand dunes under a deep cobalt-blue sky, with the same atmosphere as the reference video. The water is dark in the center but real and transparent at the shallow edges, with the sandy bottom visible near the shore and natural ripples spreading from every movement. A strong wind blows veils of white sand off the dune crests, streaming across the sky like smoke. Hard high sun creates strong light: golden rim light on bare shoulders and shaved heads, sparkling water droplets, soft flares and bokeh.
CHARACTERS:
The protagonist (Image 3): shirtless, bare-chested, with fair olive skin, dense freckles across the nose, cheeks, shoulders and chest, thick dark eyebrows, deep brown eyes, full lips, a strong jaw, a dark buzz cut and a strong, lean body. Black shorts only.
The strong man (Image 2): shirtless, bare-chested,…
````

**Prompt video** · seedance_2_5 · 23 dtk · still_ref+video_ref · lampiran: video, image, image, image, image, image, image, image
````text
Hyperrealistic 23-second film sequence. A raw, physical, almost mythological scene inside a naturalistic auteur film: a silent reinterpretation of the myth of Sisyphus, four men pushing an impossible stone up a ramp in the middle of the desert, while an old man watches them from a distance. The visual language is that of Claire Denis' Beau Travail (cinematography by Agnès Godard): bodies as landscape, labor as ritual, sweat, skin and sun. The camera energy comes from documentary handheld filmmaking, intimate and organic, glued to the bodies, and the light and texture from Greig Fraser's desert photography in Dune. The ending has the monumental, apocalyptic weight of an impact seen from the sky. Shot on 35mm film with an ARRI 416 handheld and vintage spherical lenses, Kodak Vision3 250D film stock, visible organic grain, soft halation on every bright edge, natural lens breathing, slight chromatic fringing and real optical imperfections such as flares, veiling glare and focus misses. 1.85:1 aspect ratio. No zoom at any moment: every change of framing comes from the operator's body.

LOCATION (Image 1)
The exact place from Image 1: an infinite, flat plain of pure gypsum-white sand under a deep cobalt-blue sky, which fades near the horizon into a milky white haze of airborne sand. In the middle stands a monumental, solitary ramp of pale board-formed concrete and limestone panels, with visible joints, formwork lines, small air holes, chipped edges and weathered stains. It rises steeply at a sharp diagonal on a dark, angular concrete support and ends abruptly in mid-air, at a clean, sharp edge that leads nowhere, cut against the sky. Down the center of the ramp runs a long, polished groove between two low parapets. At its foot, half-sunk in the sand, rests the great stone sphere: carved from pale grey limestone, as tall as a man, rough and pitted, with chisel marks, dark stains, small chips and areas worn smooth by endless repetition. It is unimaginably heavy, and every movement of it costs everything.
A strong, constant wind blows across the plain from left to right: thick veils of white sand drift across the ground like low smoke, rise in soft clouds around the base of the ramp, stream along the parapets and swirl around the men's legs. Fine grains are always in the air, glittering in the sun and crossing the lens.
LIGHT
Hard, high desert sun, slightly behind the men and to the right, so most close shots are backlit. Strong contre-jour wraps every body in a glowing white-gold rim light: the curve of shaved skulls, the tops of the ears, the sweat on the shoulders, the veins on the forearms, the fine body hair and the frayed edges of the tank tops. The white sand and the pale concrete act as giant reflectors, filling faces from below with soft, even light, so every pore, drop of sweat and grain of sand on the skin is readable. When the camera crosses the sun, the image blooms: warm flares burst into the lens, the frame washes into milky white for a moment, and hexagonal and round bokeh orbs float where the light catches the flying sand. Shafts of sunlight cut visibly through the dust between the bodies.
CHARACTERS
The four men wear the same outfit:…
````

**Prompt gambar (character sheet)** · seedream_v5_pro
````text
Professional, ultra-realistic photographic character sheet of the same young man from the reference image, around 25 years old, keeping his exact face, features and identity: medium-length wavy surfer hair, dark brown at the roots with sun-lightened chestnut and golden-honey ends; thick, straight, dark eyebrows; deep brown, almond-shaped eyes; strong angular jawline; prominent cheekbones; straight nose; full, defined lips; slightly protruding ears; fair skin with a light olive undertone and dense natural freckles across the nose, cheeks, under the eyes and lightly on the forehead. Real skin texture with visible pores and a faint stubble shadow. No makeup, no retouching.
Outfit, consistent and identical in every view:
Shirt: a loose, flowing black shirt made of a soft, lightweight, slightly matte fabric like washed silk, linen or crepe, with sleeves ending at the elbows or rolled up to the elbows. It has a relaxed, oversized fit, a collarless or band-collar neckline slightly open at the chest, and it falls loose over the hips, untucked. The fabric moves and drapes naturally, with soft folds and creases.
Trousers: long, wide, fluid black silk trousers with a subtle soft sheen, high-waisted and loose. They fall all the way to the ankles and slightly pool over the feet, with elegant vertical folds that catch the light.
Feet: completely barefoot, with natural, slightly dusty feet.
Headscarf: a long, desert-style scarf in a muted, dusty olive green, sage or faded khaki-green, made of a light, worn cotton or linen gauze with a slightly frayed texture. It is wrapped loosely and partially around his head, half covering the hair like a desert keffiyeh or tagelmust, with some wavy strands of hair escaping at the sides and forehead. The loose ends fall over one shoulder and down the chest.
Rings: two thick, chunky, solid gold rings, heavy and slightly worn with a warm, polished but not shiny finish, one plain wide band and one signet-style ring. They are worn on his fingers (for example, the index and ring finger of his right hand) and are clearly visible in every view where the hands appear.
No other accessories, no logos, no patterns: the look is minimalist, monochrome bl…
````

**Prompt gambar (location)** · seedream_v5_pro
````text
Edit this image. Keep EVERYTHING exactly the same: the two characters seen from behind at the end of the sandy path, their shadows, the tall grass, the sea of blurred city lights, the hills, the colours, the composition and the hand-drawn style.

Change ONLY the title "REQUIEM" (spelled exactly R-E-Q-U-I-E-M):
1. SMALLER: reduce it to about 60% of its current size, so it takes up only about one third of the width of the image. Keep it centred horizontally, higher in the sky, well above the characters' heads, with more empty sky around it.
2. MORE RETRO: make the neon look old and worn, like a 1970s–1980s sign filmed on old film: thinner, softer tubes; a slightly faded, less saturated red-orange; a warm, slightly yellowed cream core; tiny imperfections (one letter a little dimmer, a small dark gap in a tube); not bright, clean or modern.
3. MORE INTEGRATED: the letters are slightly soft and a little out of focus, like the rest of the image; the glow is softer and spreads gently into the hazy sky as a warm red halation; the edges of the letters blend into the mist; the light of the neon slightly tints the haze around it.
4. MORE GRAIN: the same heavy, visible film grain, dust and slight colour noise over the letters as over the whole image, with a subtle vintage colour fade, so the title looks filmed in the same shot, never pasted on.

No other text, no logos, no frame. Nothing else changes.
````

### Seventh (Talent Contest, Nomination: World Concept · $30,000)

- Proyek: https://higgsfield.ai/@luchy1/projects/talent-contest-dream · pembuat @luchy1 (FILM CREATOR)
- Cerita: Twenty years ago, a wolf took his family. Now the last survivor is coming for him. SEVENTH- inspired by The Wolf and the Seven Little Goat


- Catatan juri: It retells a classic story with animal characters. The palette, grading, lighting and environments all hold together into one bold, beautiful world that kept us hooked.
- Durasi film 6:28 · 506 generasi · 915 kredit · 178 klip video · 328 gambar
- Model: Soul Cinematic 184, Seedance 2.5 177, GPT Image 2.0 49, Seedream 5.5 37, GPT Image 2.6 35, GPT Image 2.6 Flare 15, Higgsfield Soul V2 4, Nano Banana 2.1 3
- Kombinasi lampiran terbanyak: still_ref 99%, text_only 1% · gambar referensi per klip (tengah) 5 · Elements per klip (rata-rata) 0.0
- Folder: characters (45), location (45), preview (10), scene_6 (49), Watermarks (4)
- Judul bagian yang berulang di prompt: `CHARACTERS`, `COMPOSITION LAW`
- Contoh edit gambar pendek: "remove a person"

**Prompt video** · seedance_2_5 · 20 dtk · still_ref+multi_shot · lampiran: image, image, image, image
````text
【风格】
写实真人电影，类似《猩球崛起：终极之战》的真实动物角色质感。ARRI Alexa 65，变形宽银幕镜头，16:9，自然胶片颗粒。时长20秒。激烈、沉重、真实的近身战斗，手持晃动，快速硬切，中景和近景为主，不拍远景全景。第七越战越强，老狼越来越被动，最后第七打败老狼，但不杀他。

CHARACTERS
第七<<<image_4>>>：成年白色长毛山羊武士，深色粗大弯角，琥珀色眼睛，长方形山羊瞳孔，右眼上方竖直红色伤疤，山羊胡；破旧深灰长袍，交叉皮带，腰包和小水壶，红色破围巾，胸前挂一颗狼牙吊坠，前臂和小腿缠布，蹄子。外形和服装与<<<image_4>>>完全一致。胸前有三道浅浅的爪痕，手上有血。动作快、冷静、精准。在这场战斗中他不再受伤。
老狼<<<image_3>>>：巨大的双腿直立黑狼，像灰熊一样魁梧，身高是第七的1.5倍，第七的头只到他的胸口；黑色蓬乱的长毛，旧伤疤，一只耳朵破损，浅色冷酷的眼睛；左肩破旧灰色毛皮，绳子绑在胸前，破烂皮革短裙，宽皮带，手腕缠布，巨大的利爪。外形与<<<image_3>>>一致。牙齿以<<<image_2>>>为准：左下方的长獠牙缺失。他没有武器，用利爪、力量和撕咬战斗。

【场景】
洞穴<<<image_1>>>：夜晚的巨大洞穴，飘着雪，冷蓝月光，左边篝火，右边骨头山，地面有薄雪和碎石。战斗从洞穴中央开始，慢慢向右边的骨头山推进——第七把老狼一步步逼退到骨头山前。

【武器＝KATANA】
第七的武士刀：黑绳缠柄露出白色菱形鲛皮，圆形旧铁镡，弯曲单刃暗钢刀身，波浪形刃纹，锋利刀尖。不是剑。

【变速】
关键一击时短暂降到约50%慢动作，随后立即恢复正常速度。

【因果规则——伤口与血】
刀砍中哪里，伤口就在哪里：老狼被砍中的位置毛发被切开，出现一道真实的刀伤，鲜血从伤口流出，伤口之后一直保留。伤口都不致命：前臂、大腿。老狼的衣服不被砍破。第七不受新伤。老狼的利爪抓到岩石时擦出火花。

【遮挡式拍法】
刀切入的瞬间用角度和遮挡表现：从老狼背后拍、剪影、前景雪花和火光，紧接着展示已经出现的伤口和血。不展示伤口内部。

COMPOSITION LAW
第七<<<image_4>>>始终在画面左侧，面向右；老狼<<<image_3>>>始终在画面右侧，面向左。不越轴。老狼始终比第七高大得多。

SHOT 1（0.0–2.0秒）老狼<<<image_3>>>冲锋 — 低角度中景
老狼<<<image_3>>>怒吼着从画面右侧的骨头山前四肢着地般猛冲过来，雪和碎骨飞溅，巨大的身体占满画面右侧。画面左侧，第七<<<image_4>>>双手握武士刀，压低重心，静静等待。
硬切
SHOT 2（2.0–4.0秒）近景，侧面
老狼<<<image_3>>>扑到，右爪横扫第七的头部；第七<<<image_4>>>低头从利爪下滑过，利爪擦过他的角上方，扫空。
SHOT 3（4.0–6.0秒）从老狼背后拍 — 中景
第七<<<image_4>>>在老狼<<<image_3>>>身侧转身反斩——慢动作：只看到刀光从老狼的前臂划过，紧接着恢复速度：老狼的前臂上出现一道刀伤，鲜血流下，老狼痛吼着后退一步。
硬切
SHOT 4（6.0–8.5秒）近景，手持
老狼<<<image_3>>>狂怒，双爪连续猛攻：左爪、右爪、再左爪。第七<<<image_4>>>用武士刀一一格挡，刀和利爪碰撞火花四溅，他每挡一下就向前逼近一步，老狼被迫后退。
SHOT 5（8.5–11.0秒）低角度中景
第七<<<image_4>>>格开老狼<<<image_3>>>的一爪，趁空隙一刀斜劈老狼的大腿——刀切入的瞬间被飞起的雪花遮住；老狼的大腿出现一道刀伤，鲜血流出，他单膝跪倒在雪地上，离骨头山只有几步。
硬切
SHOT 6（11.0–13.5秒）近景，侧面
老狼<<<image_3>>>不肯认输，张开大嘴扑咬第七的喉咙，露出缺了左下长獠牙的牙齿；第七<<<image_4>>>侧身闪开，用武士刀的刀柄头狠狠砸在老狼的侧脸上，老狼的头被砸得偏向一边，踉跄着站起来。
SHOT 7（13.5–16.5秒）中景，侧面，慢动作
老狼<<<image_3>>>摇晃着站起，举起双爪做最后的扑击。第七<<<image_4>>>原地快速旋转一圈——慢动作：长袍和红围巾在空中展开，他借着旋转的力量用后腿猛地踢出一记回旋踢，蹄子重重踢在老狼的下巴和胸口上，老狼巨大的身体被踢得向后飞起。恢复正常速度。
硬切
SHOT 8（16.5–19.0秒）中景，低角度
老狼<<<image_3>>>重重摔进身后的骨头山，骨头和头骨四散滚落，雪尘飞扬。他仰面躺在骨堆里，喘着粗气，想撑起身体，手臂一软又倒下。他被彻底打败了，但还活着。
硬切
SHOT 9（19.0–20.0秒）第七<<<image_4>>>的近景
第七<<<image_4>>>站在画面左侧，武士刀垂在身侧，刀上有血，胸口起伏，喘着白气，冷冷地看着画面右侧倒下的老狼。

【物理】
真实毛发和布料运动；老狼巨大身体的重量和冲击力；刀和利爪碰撞的火花；雪、碎石、碎骨在每次冲击中飞溅；伤口真实流血；回旋踢的冲击力真实，老狼被踢飞，砸进骨头山；喘息的白气。

【光线】
很暗，冷蓝月光照亮雪和骨头山；篝火的暖光在第七一侧跳动；刀光和火花在黑暗中闪亮。高对比，电影感。

【音频】
老狼的怒吼和痛吼，沉重的脚步声，利爪破空声，刀斩破风声，刀与利爪的金属碰撞声，刀切入皮毛的闷响，血滴声，刀柄砸在脸上的闷击，回旋踢重重踢中的冲击声，老狼砸进骨头山时骨头滚落和碎裂的声音，第七的喘息，风声和篝火声。无音乐，无对白。

【约束】
总时长20秒。第七<<<image_4>>>与<<<image_4>>>一致，不受新伤；老狼<<<image_3>>>与<<<image_3>>>一致，身高是第七的1.5倍，左下长獠牙缺失（以<<<image_2>>>为准），没有武器。第七在左、老狼在右，不越轴。老狼受伤但不死，衣服不被砍破。第七赢，最后用回旋踢把老狼踢进骨头山。不拍远景全景。无文字，无字幕，无音乐，无对白。
````

**Prompt video** · seedance_2_5 · 14 dtk · still_ref+multi_shot · lampiran: image, image, image, image
````text
【风格】
写实真人电影，类似《猩球崛起：终极之战》的真实动物角色质感。ARRI Alexa 65，变形宽银幕镜头，16:9，自然胶片颗粒。时长14秒。只用近景和特写，不拍全景，第七和老狼从不同框。冷静、沉重、坚定的节奏，有明确的停顿。

CHARACTERS
第七<<<image_4>>>：成年白色长毛山羊武士，深色粗大弯角，琥珀色眼睛，长方形山羊瞳孔（略不规则，圆角），右眼上方竖直红色伤疤，山羊胡；破旧深灰长袍，交叉皮带，腰包和小水壶，红色破围巾，胸前挂一颗狼牙吊坠，前臂和小腿缠布，蹄子。外形和服装与角色卡<<<image_4>>>完全一致。胸前有三道浅浅的爪痕，双手沾着血，脸上有泪痕。腰间的刀鞘是空的。
老狼<<<image_3>>>：巨大的双腿直立黑狼，像灰熊一样魁梧，身高是第七的1.5倍；黑色蓬乱的长毛，脸上和胸前有旧伤疤，一只耳朵破损，浅色冷酷的眼睛；左肩披着一块破旧的灰色毛皮，用绳子绑在胸前，破烂的皮革短裙，宽皮带，手腕缠布，利爪。外形与<<<image_3>>>一致。牙齿以脸部参考<<<image_2>>>为准：只有三颗长獠牙，左下方的长獠牙缺失，那里是空的。头略朝画面左侧转，让缺牙的一侧对着镜头。

【场景】
洞穴<<<image_1>>>：夜晚的巨大洞穴，飘着雪，冷蓝月光。第七靠在洞穴左侧的岩壁旁，篝火在他附近；老狼站在很远的洞穴深处、骨头山前。
第七的镜头背景：只有他身后粗糙、潮湿、带着薄雪的深色岩壁，篝火的暖光在岩石上跳动，不展示洞穴的其他部分。
老狼的镜头背景：他身后模糊的、覆着薄雪的骨头山和洞穴<<<image_1>>>的黑暗。

【武器＝KATANA】
第七的武士刀：黑绳缠柄露出白色菱形鲛皮，圆形旧铁镡，弯曲单刃暗钢刀身，波浪形刃纹。开场时刀尖朝下插在第七身旁的地上。不是剑。

【因果规则】
第七<<<image_4>>>先睁开眼睛，再握住刀柄，借着刀站起来，把刀从地上拔出，站稳之后才说话。只有第七说话，老狼<<<image_3>>>不说话，只有低吼。

COMPOSITION LAW
第七<<<image_4>>>的视线始终朝向画面右侧（远处的老狼），老狼<<<image_3>>>的视线始终朝向画面左侧（远处的第七）。不越轴，不同框，没有全景。

SHOT 1（0.0–2.0秒）第七<<<image_4>>>的面部特写 — 岩壁背景
第七<<<image_4>>>靠着岩壁坐在地上，低着头，闭着眼睛，脸上有泪痕，雪花从他脸前飘落，篝火的暖光照在他半边脸上。停顿。他慢慢睁开眼睛，眼神平静、清醒、坚定。
硬切
SHOT 2（2.0–4.0秒）手和刀柄的特写
第七<<<image_4>>>沾血的手伸向插在地上的武士刀，紧紧握住刀柄，指节用力。
硬切
SHOT 3（4.0–6.5秒）第七<<<image_4>>>的中近景，低角度 — 岩壁背景
第七<<<image_4>>>借着刀站起来，站直身体，把武士刀从地上拔出，刀尖垂向地面。他抬起头，看向画面右侧远处的老狼。身后只有带薄雪的深色岩壁和跳动的火光。胸前的三道爪痕清晰可见。
SHOT 4（6.5–12.0秒）第七<<<image_4>>>的面部近景 — 岩壁背景
第七<<<image_4>>>看向画面右侧，平静、低沉、坚定地说：
"You're right."
（停顿）
"I'm a killer."
（停顿）
"But I didn't come for revenge."
（停顿）
"I came to end your story."
硬切
SHOT 5（12.0–14.0秒）老狼<<<image_3>>>的面部特写 — 骨头山背景
老狼<<<image_3>>>看向画面左侧，原本冷漠的脸慢慢变得愤怒：眼睛眯起，鼻子皱起，嘴唇抬起，露出牙齿——左下方的长獠牙缺失，与<<<image_2>>>一致，喉咙里发出低沉的怒吼。

【物理】
真实毛发运动；第七站起时衣服、围巾真实垂动，刀从泥土中拔出时带起碎土；雪花飘落；老狼呼吸时毛发起伏。

【光线】
很暗，冷蓝月光；第七身上和身后的岩壁有篝火跳动的暖光；老狼在暗处，被冷蓝月光勾出轮廓，眼睛在暗中反光。

【音频】
风声，篝火噼啪声，雪落声。第七睁眼前的寂静；握紧刀柄时皮绳的摩擦声；拔刀时刀身摩擦泥土和石头的声音。
第七<<<image_4>>>的声音：低沉、浑厚、略带沙哑的成年男声，平静、坚定，不喊叫，语速慢，句与句之间有明确的停顿，声音在洞穴中轻轻回荡。
老狼<<<image_3>>>：只有喉咙里极低沉的怒吼，胸腔共鸣，不说话。
无音乐。

【约束】
总时长14秒。只有近景和特写，没有全景，第七和老狼不同框。第七<<<image_4>>>与<<<image_4>>>一致，胸前三道爪痕，手上有血；老狼<<<image_3>>>与<<<image_3>>>一致，左下长獠牙缺失（以<<<image_2>>>为准）。第七背景只有岩壁。只有第七说话，四句台词全部说完。无文字，无字幕，无音乐。
````

**Prompt video** · seedance_2_5 · 15 dtk · text_only
````text
Photoreal character sheet, same style as a live-action movie with realistic animal characters (War for the Planet of the Apes level), shot on ARRI Alexa 65, plain dark grey studio backdrop, soft side key light, natural film grain, very high detail. Three poses in one frame:
- Pose 1: full body from the front, head out of frame.
- Pose 2: full body from the back, head out of frame.
- Pose 3: close-up of the head and shoulders, the only pose with the head visible.

Character: a huge BEAR warlord standing upright on two legs, about twice as tall and wide as a normal person. Real brown bear head and fur: dark brown thick shaggy fur, massive head, small dark eyes, scars on the snout, big yellowed teeth. Enormous heavy build, giant paws with long claws.
Outfit: a raider chief — heavy pieces of rusted iron armour on the shoulders and chest held by thick leather straps, a big fur cloak, a chain belt with trophies (skulls of small animals), soot and burn marks on the fur and armour.
Weapon: a huge two-handed war axe.
Expression in pose 3: brutal, furious roar.

No text, no logos. Photoreal, no cartoon.
````

**Prompt gambar (character sheet)** · seedream_5_5
````text
CHARACTER SHEET — "THE SEVENTH" (main hero), three views in one frame, 16:9

STYLE: painterly stylized 3D animation in the look of the series Arcane (Fortiche): hand-painted textures with visible brush strokes, sharp graphic shapes, strong rim light, rich but muted colors. Dark, mature, grounded tone — not cute, not a kids' cartoon.

ANATOMY REFERENCE: anthropomorphic animal anatomy like in the animated films Zootopia and GOAT (2026, the basketball goat) — the body is built like a real animal, the character simply stands and walks upright like a person. Keep that body logic, but render it in the mature Arcane look described above.

CHARACTER: an adult male GOAT, fully animal in every part of the body:
- HEAD: complete goat head — long goat muzzle, goat nose and mouth, short goat beard, goat ears sticking out sideways, curled ram horns (left horn chipped and broken at the tip). No human facial features.
- EYES: real goat eyes — golden-amber iris with a RECTANGULAR horizontal pupil.
- FUR: the whole body covered in off-white, slightly dirty goat fur, shaggier on the head, neck and chest; an old scar crossing the fur over the right eye.
- LEGS: true goat legs — digitigrade, with the backward-bending hock joint like a real goat, slightly bowed animal shape, thin furry lower legs ending in black cloven HOOVES (no shoes), lower legs wrapped in strips of dirty cloth.
- ARMS AND HANDS: furry goat arms; animal hands with short thick fingers ending in small dark hoof-like tips, able to grip a sword handle.
- BUILD: lean, wiry, tough, about 27 in human terms, upright bipedal posture, slight forward lean, short goat tail.
- EXPRESSION: stoic, quiet, tired, hardened.

CLOTHING (ordinary, worn, NOT Japanese), tailored to the animal body: a faded dark slate-blue travel cloak, hip-length, frayed and torn at the hem, patched, dusted with snow; a simple off-white linen shirt; a scuffed brown leather vest; a wide worn leather belt; dark grey wool trousers cut short above the hock so the goat legs and hooves stay visible. Everything lived-in: dirt, stains, loose threads, mended tears.
The only Japanese-style elements:
1) a long RED wool scarf around the neck, ends hanging down — th…
````

**Prompt gambar (location)** · text2image_soul_v2
````text
Three-panel character reference layout showing distinct views of a rugged anthropomorphic goat wanderer, executed in sharp, painterly, animation-inspired 3D reminiscent of the Arcane (Fortiche) house style. The first and second panels on the left and center show full-body cut-off shots, both cropped just below the neck, omitting the head and focusing on detailed clothing and animal anatomy. The goat’s attire includes a long, charcoal-grey wool coat falling below the knees; the hem is torn into ragged strips, with a distinct split for a short tail and a low, deep hood resting across the shoulders. The dark, rust-brown tunic under the coat is belted with a rope tie and accentuated by two crisscrossing leather straps with small, battered pouches and a water flask. The forearms are left exposed but for rough, fingerless, dirty cloth wraps; lower goat legs, showing backward-bending hock joints and realistic black cloven hooves, are also wrapped in bandages that reach the ankles. A long, bright red wool scarf (the only vivid color in this palette) contrasts the dominant muted charcoal, brown, and dirty white hues—also visually guiding the eye to the broken wolf fang pendant suspended on a thin red cord at the chest. The left hip carries a katana in a plain black lacquered scabbard, featuring a black cord handle and six carved notches. The rightmost portrait panel, cropped at the upper chest and focused on the head, illustrates the mature male goat’s full facial characteristics: off-white, sun-kissed fur is thickest and shaggiest at the head, with sharply cut contour highlights. The stoic amber golden goat eyes have distinctive rectangular horizontal pupils; real goat ears protrude sideways, and the curled ram horns show chips and breaks, notably the left one broken at the tip. A faded scar crosses the fur over the right eye, and the overall build is lean and wiry, with pronounced realist anatomy, resolutely bipedal. The setup uses neutral, light-studio grey as background, with gentle, cool rim light, giving a crisp, contemporary design reference feel. Focus is sharp across all panels and there are no human, childlike, or stylized cartoon elements. The scene exudes a g…
````

### Spare Change (Talent Contest, Nomination: Character Performance · $30,000)

- Proyek: https://higgsfield.ai/@vumster/projects/spare-change · pembuat @vumster
- Cerita: Already late on his anniversary, a grocery clerk takes his chances with a ghastly spirit instead of confronting his angry girlfriend.
- Catatan juri: Expressive animated performances make the storytelling stronger, keeping you immersed from start to finish.
- Durasi film 7:00 · 451 generasi · 2081 kredit · 184 klip video · 267 gambar
- Model: Seedance 2.5 183, Seedream 5.5 115, Higgsfield Soul V2 79, Nano Banana 2.1 59, GPT Image 2.6 6, Seedream 4.5 5, GPT Image 2.6 Flare 3, Kling 4.0 1
- Kombinasi lampiran terbanyak: still_ref 100% · gambar referensi per klip (tengah) 7 · Elements per klip (rata-rata) 0.0
- Folder: _Videos (127), ENV (47), Fox (26), Nate (11), Other Char (4), Props (18), Unused/Archive (232), Watermarks (4)
- Contoh edit gambar pendek: "Remove the flower pot." · "Remove the flower pot." · "make the cards a lot smaller." · "give her arms the same color as her face"

**Prompt video** · seedance_2_5 · 6 dtk · still_ref · lampiran: image
````text
cinematic handdrawn animation, multiple angles and 5 different camerat cuts. 
Use <<<image_1>>>  as start frame, cut away quickly
The creature is a distorted monster with many legs, and huge yellow eyes. Its fur flowing like ink and water, swaying in the wind, leaking and dripping ink. The creature crawls on a wall, then to the ceiling, moving like a centipede or snake, jaw open and closing, prowling on the floor, leaps and claws, rising from bottom of screen to roar in a closeup. the creature stays as a shadow and pure black silouette
3D cell shaded animation, 30fps fluid motion. the entire animation is drawn on white paper, 山水画
````

**Prompt gambar (location)** · text2image_soul_v2
````text
Expressive animation character design. Full-body fox spirit celestial maiden, appearing as a cute teenager with a tall, slender silhouette, narrow, naturally sloping shoulders, and a narrow, gently shaped waist. Soft, expressive face and an amused smile. Vivid red lipstick provides the strongest facial color. Large angular eyes with sharply upswept outer corners, pointed inner corners, oversized round golden irises, and tiny black pupils.

Her black hair forms a voluminous half-up arrangement with a soft centre part. Broad front sections sweep upward and back from her temples into rounded, sculpted folds around a raised crown. The upper hair gathers into a high coiled bun secured with a slender wooden hairpin. The remaining hair falls freely down her back to her hips, mostly straight with a gentle wave toward the ends. Fine wisps soften her temples.

She wears a flowing, floor-length dress. A layered crossover collar frames her neck and forms a long, narrow V over the upper chest. Soft overlapping fabric collar bands lie flat against the chest, with a narrower inner collar visible inside them. Fine tonal embroidery and delicate woven edging follow the layered borders. Thin, supple cloth rests smoothly over her naturally rounded, sloping shoulders and drops directly into loose sleeves. The shoulder seams lie flat. Translucent outer fabric drapes over an opaque inner bodice that follows her narrow waist, creating an elongated central silhouette.

A soft gradient flows from cream white at her shoulders through pale apricot and muted persimmon to washed vermilion at the long sleeve tips. The same gradient continues down the dress to the hem.

Exceptionally long, translucent outer sleeves hang in soft vertical folds, extending far beyond her hands toward the floor. Their loose ends gather into elongated folds beside the skirt. Both hands are completely invisible, enclosed deep inside opaque inner sleeves beneath the translucent outer fabric. The inner fabric fully obscures every finger and the outlines of her hands. Long empty lengths of sleeve continue below the concealed hands, with the openings hanging near the floor. The skirt falls from her narrow waist and open…
````

**Prompt gambar (prop)** · text2image_soul_v2
````text
Expressive animation character design. Full-body college-age male grocery store clerk. Warm beige skin, soft youthful features, clean-shaven face. Short black hair, slightly untidy. Tired eyes with heavy upper lids and faint shadows underneath. Relaxed mouth and a weary, neutral expression.
He wears a blue uniform T-shirt with a small rectangular name badge pinned to his chest. A loose white long-sleeved shirt underneath creates baggy sleeves that bunch softly around his wrists. The blue T-shirt hangs comfortably over loose olive skate trousers. Wide trouser legs gather slightly over white skate shoes with thick rubber soles. Light fabric creases and modest wear suggest everyday work clothes.
He stands straight, shoulders relaxed, arms resting at his sides, hands visible. Both feet planted naturally. Complete figure and shoes in frame.
Painterly 2D illustration. Grounded youthful proportions, expressive shapes, varied linework, textured color planes, and softly blended shading. Cinematic directional lighting, deep colored shadows, gentle reflected light, selective highlights. Plain neutral background.
````

### The Shoulder's Story (Talent Contest, Nomination: Storytelling · $30,000)

- Proyek: https://higgsfield.ai/@transformingapple_pure/projects/@id__ec4d4230-9004-43ee-a315-35704f74376c · pembuat @transformingapple_pure (Film Director | Award-winning AI Filmmaker | Founder of A Pure A)
- Cerita: A poetic cinematic journey through an ordinary man's extraordinary lifetime, told through the quiet presence of his shoulder.
- Catatan juri: A bold point-of-view choice: we never see the hero's face, yet we live a whole life at their shoulder.
- Durasi film 3:11 · 377 generasi · 2116 kredit · 62 klip video · 314 gambar
- Model: Nano Banana Pro 228, Seedream 5.5 85, Seedance 2.5 60, Cinematic Video Editor 2, GPT Image 2.6 1, Topaz Video 1
- Kombinasi lampiran terbanyak: still_ref 81%, start_frame 15%, video_ref+video_edit 3%, video_ref 2% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 0.0
- Folder: Music (1), Watermarks (4)

**Prompt video** · seedance_2_5 · 10 dtk · still_ref · lampiran: image, image
````text
<<<image_1>>> is the first frame and <<<image_2>>> is the last frame. <<<image_1>>> defines the opening composition: the old man in the left foreground in a mustard-yellow T-shirt and red bungee harness with an open steel carabiner on his back, standing above a green river gorge with a waterfall and a bridge. <<<image_2>>> defines the ending composition: the same old man in the left foreground as a scuba diver over a coral reef with a sea turtle and fish. Both frames share the same framing; keep the man the same size and in the same left-foreground position from start to finish. Do not push in, zoom in, crop tighter or reframe.

A seventy-year-old Japanese man does a bungee jump into a river gorge, plunges into the water, and the river seamlessly becomes a tropical coral reef where he floats as a scuba diver. He starts from the <<<image_1>>> pose and ends naturally on the <<<image_2>>> pose. Keep his identity, his grey hair, his back-view position and the camera direction continuous throughout.

The emotion is fearless, playful joy throughout.
0-2 seconds: A gloved hand snaps the steel carabiner shut onto the bungee cord at his back with a firm click. He takes one deep breath, his shoulders lifting.
2-5 seconds: He spreads his arms and leaps off the edge. The camera falls with him; the gorge walls rush upward and the jade-green river races toward them. The bungee cord stays clipped to his back, trailing above him.
5-7 seconds: He plunges into the river in a huge burst of white spray. In one continuous, dreamlike move, the spray turns into a cloud of silver bubbles, the green river water turns into clear turquoise ocean full of sunbeams, the bungee cord dissolves into the bubbles, his yellow T-shirt and harness become a black wetsuit with scuba gear, and a dive mask appears on his face strap.
7-10 seconds: He floats forward over a living coral reef, weightless and relaxed, his shoulders loose. A sea turtle paddles its flippers and glides ahead; a school of small fish swirls and flashes silver; reef fish dart through the coral; soft corals and sea fans sway in the current; tiny particles drift past; sunbeams waver and shimmering caustic light ripples across his shoulders and the seabed. Bubbles stream up from his regulator. End state: exactly the <<<image_2>>> composition, with the underwater world still moving.

Visuals feature bright summer sunlight and glittering waterfall spray that flow into clear turquoise water with shimmering sunbeams and caustic light, low contrast, milky lifted blacks, soft halation on the spray and bubbles, fine film grain, a thrilling, dreamy, nostalgic film look, with a slight step-printed motion smear during the fall.

The camera is handheld, staying directly behind him at his shoulder height at a constant distance: gentle sway on the platform, tumbling and shaking with him through the fall, a rushing plunge into the water, then a soft, weightless drift underwater. It never circles to his side or front, never pans away, pushes in or zooms. Shallow depth of field, focus on his right shoulder and the back of his head throughout.

Audio includes <the roar of the waterfall>, <a sharp metallic click of the carabiner>, …
````

**Prompt video** · seedance_2_5 · 10 dtk · still_ref · lampiran: image
````text
<<<image_1>>> is the first frame. It defines the opening composition, the shot size, the boy's position bent over the hospital bed in the foreground, his navy school blazer and black hair, his head resting on his clasped hands, his mother's hand with red nail polish resting on his shoulder, her other hand on the white blanket, her dark hair on the pillow, the IV drip stand, the bedside table with white flowers, the curtain and the window. Use the people's appearance, clothing, props and the location from it. Keep the exact framing and shot size of <<<image_1>>> from the first frame to the last frame: the boy and his mother's hands stay the same size and in the same positions, and the same amount of the room stays visible. Do not push in, zoom in, crop tighter or reframe.

An eighteen-year-old Japanese boy in his school uniform sits bent over his mother's hospital bed on a pale afternoon, his head buried in his clasped hands, crying. His mother lies in the bed, her face hidden behind him; her hand rests on his shoulder to comfort him.

The emotion is quiet, held-back grief throughout. His shoulders shake in small, uneven jerks as he sobs silently, trying hard not to make a sound; his back heaves and his head presses deeper into his hands. His mother's thin hand with chipped red nail polish pats his shoulder slowly and gently, again and again, then rests there and squeezes softly. Her other hand on the blanket moves slightly toward him.

The room stays quietly alive: the IV drip falls drop by drop in its chamber, the sheer curtain stirs slightly in the air from the window, and the soft daylight shifts gently as clouds pass outside.

Visuals feature soft, flat, cool daylight from the window, a pale palette of white, grey-blue and navy, the mother's red nail polish as the only saturated colour, low contrast, milky lifted blacks, soft halation around the window and the white sheets, fine film grain, a quiet, aching, nostalgic film look.

The camera is handheld with a very calm, organic feel: gentle breathing sway and small, slow drifts, as if the operator is standing quietly behind him. The movement stays within a few centimetres, so the framing and shot size of <<<image_1>>> never change. Positioned directly behind him at his seated shoulder height; it never circles, pans away, pushes in or zooms. Shallow depth of field as in <<<image_1>>>, focus on his shoulder and his mother's red-nailed hand on it; the room stays as soft as in the first frame.

Audio includes <the quiet hum of a hospital room>, <the soft, steady beep of a monitor in the background>, <the IV dripping>, <his muffled, choked sobs held back close to the camera>, <the gentle pat of her hand on his blazer>, <faint footsteps passing in the corridor outside>. His mother says softly in Japanese, her voice weak but warm: {…大丈夫よ} He does not answer. No background music.

Do not show the boy's face, profile or reflection; his face stays buried in his hands. Do not show the mother's face; it stays hidden behind him. Do not add any new objects or people. Keep the exact framing and shot size of <<<image_1>>> throughout. No subtitles or on-screen text.
````

**Prompt video** · seedance_2_5 · 10 dtk · video_ref · lampiran: video
````text
<<<video_1>>> is the reference. Recreate <<<video_1>>> as faithfully as possible, shot for shot: the same composition, shot size, camera position, framing, the same woman and baby, the same actions with the same timing, the same light, colours and mood. Change nothing except image quality: render it sharper, cleaner and more detailed, as a high-resolution cinematic shot. Do not add, remove or reinterpret anything.

A young Japanese mother gently touches her sleeping newborn's cheek in a bright, quiet room in the morning and softly says hello to the baby.

She is in her early thirties, with long dark hair loosely tied back and soft strands falling around her face, wearing a soft pale-pink knitted top. She leans over the baby, who lies on a cream blanket in the foreground, the back of the baby's small head toward the camera in the lower left of the frame. Her slender fingers with deep red nails rest lightly on the baby's cheek.

The emotion is tender love that grows into quiet joy. She looks down at the baby with a soft, loving gaze, her fingertips stroking the baby's cheek very gently. As her smile slowly widens into a warm, happy smile, exactly as in <<<video_1>>>, she leans in a little and whispers to the baby, in Japanese, softly and lovingly: {こんにちは。} Her lips move naturally with the word, and she keeps smiling after it. The baby stays asleep and almost still, only breathing softly.

Behind her, a large window with sheer white curtains glows with soft daylight, green trees softly blurred outside, and a warm beige curtain on the left edge of the frame.

Visuals feature soft, diffused morning window light, a muted palette of pale pink, cream, warm beige and soft green, the red nails as the only saturated accent, low contrast, milky highlights, lifted blacks, gentle halation around the window, fine film grain, a quiet, luminous, nostalgic film look, matching the colour grade of <<<video_1>>>.

The camera is handheld with a very calm, organic feel, exactly as in <<<video_1>>>: gentle breathing sway within a few centimetres; it never pushes in, pans or zooms. Shallow depth of field as in <<<video_1>>>, focus on her face and her hand on the baby's cheek; the baby's head in the foreground and the window behind stay soft.

Audio includes <a quiet room tone>, <the baby's soft sleeping breaths>, <a very soft rustle of the blanket>, and her soft, gentle whisper in Japanese. No background music.

Do not add any other people or hands. Do not change her face, hairstyle, clothing or the room. Only this one line is spoken. No subtitles or on-screen text.
````

**Prompt gambar (location)** · nano_banana_2
````text
Create a new 21:9 cinematic film still of a 50-year-old Japanese father watching his daughter's white church wedding from a near pew. Use <<<image_1>>> only for its framing system: the man as a dominant lower-left foreground mass, a central aisle, pews on both sides, and the couple at the altar in the soft middle distance. Do not recreate the reference image, its people, identities, clothing details, or exact church design.

Photograph the father strictly from behind. His back and right shoulder fill much of the lower-left foreground, with the dark charcoal wool of his formal suit remaining tactile and clearly shaped. His right shoulder seam is the sharpest element in the entire frame, with enough fine fabric definition to remain readable through the diffusion. Show only the rear of his neatly cut, subtly greying dark hair, the back of his neck, and his ear only if naturally concealed from any profile view. His face, cheek, eye, jawline, and facial profile must not be visible at all, directly or through reflections. Keep every guest fully separated from his silhouette.

Place the camera immediately behind the father at seated shoulder height, looking forward along the central aisle in a compressed medium-long environmental composition. Use an 85mm spherical prime on an ARRI Alexa at T2.8, approximately 24 degrees horizontal field of view, with natural proportions and long-lens compression. Distortion is off. The thin plane of focus rests precisely on the father's right shoulder seam; focus falls away progressively into the church while the aisle, seated congregation, and wedding couple retain clear, legible silhouettes.

On frame left, the father occupies the near foreground. Beyond him, tall narrow windows run along the white church wall, admitting abundant natural daylight. Pale wooden pews extend toward the altar, with a small number of seated guests visible as distinct individuals. Across the centre, preserve an unobstructed pale central aisle leading directly to the bride and groom at the altar. The bride wears a luminous white wedding dress and stands beside the groom in a dark formal suit; both remain recognizable as separate human figures despite being s…
````

**Prompt gambar (prop)** · nano_banana_2
````text
Create the opening still of a restrained Japanese short film in an ultra-wide 21:9 frame. Photograph a 50-year-old Japanese father from the rear as he sits completely still in the last row of his daughter's modest hotel-chapel wedding ceremony. His back and right shoulder form a solid charcoal-dark mass across the lower-left foreground. Show only the back of his head, neck, white shirt collar, and right shoulder; his face, profile, cheek, eye, and reflection must not be visible anywhere. His short black hair has natural grey at both temples. His charcoal-navy wool suit jacket is slightly worn, with a faint shine across the shoulder blade and a clearly readable shoulder seam. Suggest his held breath only through the almost imperceptible lift and tension of the shoulder fabric, without theatrical body language.

Place the camera approximately 1.2 metres behind him, just above seated eye level and slightly to his left, maintaining a direct rear view. The edge and seam of his right shoulder must be the sharpest, most detailed element in the entire image, functioning as the dominant visual anchor. The shoulder occupies much of the lower-left foreground but does not block the central sightline toward the ceremony. Use an ARRI Alexa with a refined 35mm spherical prime at T2.8, approximately 54 degrees horizontal field of view. Preserve the mild wide-angle perspective while keeping heads, chairs, architecture, and the man's shoulder naturally proportioned. Clean rectilinear rendering, no optical distortion, no anamorphic stretching, no lens flare, and no horizontal flare streaks. Keep the shoulder plane tack-sharp while the ceremony falls into gentle, shallow-focus separation.

On frame left, the father's dark back and right shoulder dominate the immediate foreground. Beyond him, a tall chapel window rises along the left wall and falls near white from natural daylight, with soft bloom and halation around its edges. Fine dust is visible within the broad window beam. Keep the window architectural and subdued rather than spectacular.

Across the centre, preserve a narrow, readable aisle and several rows of pale wooden ceremony chairs receding into the middle distance. Seat…
````

### Are You Okay, Sweetheart? (Talent Contest, Nomination: Storytelling · $30,000)

- Proyek: https://higgsfield.ai/@issproduction/projects/are-you-okay-sweetheart · pembuat @issproduction
- Cerita: A horror-comedy time-loop short film, made with AI on Higgsfield. One bathroom stall, one sweet granny, and far too many ways to die.
- Catatan juri: One room, one event, lived again and again: the character slowly realizes there's no escape except passing it on, in clear, tightly structured growth that's gripping to watch.
- Durasi film 5:30 · 343 generasi · 580 kredit · 180 klip video · 163 gambar
- Model: Seedance 2.5 177, Soul Cinematic 58, Cinematic Studio Soul Location 55, Higgsfield Soul V2 29, Seedream 5.5 15, Nano Banana 2.1 6, Cinematic Video Editor 3
- Kombinasi lampiran terbanyak: elements+video_ref 91%, elements 4%, elements+still_ref+video_ref 3%, start_frame+video_ref+video_edit 1%, video_ref+video_edit 1% · gambar referensi per klip (tengah) 1 · Elements per klip (rata-rata) 4.4
- Elements (8): `char_talia` (character, 177×), `char_granny` (character, 172×), `bathroom` (environment, 165×), `toilet` (environment, 145×), `char_semi-demon` (character, 57×), `loc_club` (environment, 34×), `victim` (character, 26×), `demon` (character, 19×)
- Folder: approved shots (27), Characters (14), Granny (4), Talia (9), victim (1), end credit scene (4), Locations (6), bathroom (3), club (1), toilet (2), Music (37), dramatic music (11), music (2), sound effects (24), Watermarks (4)
- Judul bagian yang berulang di prompt: `AUDIO`, `POSITIVE CONSTRAINTS`, `PERFORMANCE`, `SCENE CONTEXT`, `FORMAT MODE`, `ACTIVE REFERENCES`, `OPTICS`, `PHYSICS`, `LIGHTING`, `LOCATION MAP`

**Prompt video** · seedance_2_5 · 5 dtk · elements+video_ref+multi_shot · Elements: bathroom, toilet, char_talia, char_granny, loc_club · lampiran: video, video
````text
SCENE CONTEXT
This clip continues the same time loop, straight after she rushes out of the bathroom through the black exit door. Certain and determined, her eyes fixed straight ahead on the exit, she walks briskly through the partying crowd for two seconds, then reaches the black double doors under the glowing green "EXIT" sign, pushes them open with both hands, and blinding midday daylight floods in. The place is exactly the club floor and the exit doors of <<<video_2>>>.
ACTIVE REFERENCES
<<<video_1>>>: the end of the previous part: she rushes out of the bathroom through the black exit door, breathing hard. Use it only for continuity of the girl: her face, her wet hair, her sweat-sheened skin, her smudged mascara, her wardrobe and her breathless, determined state.
<<<video_2>>>: the location reference for the crowd and the exit doors. It shows the club's dance floor packed with a crowd in front of the giant screen, where the colossal android with rainbow fiber-optic hair reaches out a white robotic arm, with green lasers, red and blue neon strips and haze; and, at the edge of the dance floor facing the screen, the black double doors with horizontal push bars, set in a dark wall under a glowing green "EXIT" sign. Copy from <<<video_2>>> exactly: the crowd, the dance floor, the giant screen, the lasers, the neon, the haze, the dark wall, the black double doors and the green "EXIT" sign. Take from <<<video_2>>> only the place; the girl's action, the crowd's behavior and the camera follow this prompt.
@loc_club: the club's main floor: a huge, dark, arena-sized club with blue and red neon strips high on the walls, a dense crowd packing the dance floor, fans of thin green laser beams criss-crossing through haze, thick fog rolling through the club, densest in the far background, and a giant LED screen showing a colossal android woman with rainbow fiber-optic hair, playing on the screen like a video inside its frame. Use it for the look of the club, matching <<<video_2>>>. In this clip the girl is on the ground floor, among the crowd.
@bathroom: the bathroom from the earlier loops. It does not appear in this clip; use it only as the film's standard for skin tones and contrast.
@toilet: the stall from the earlier loops. It does not appear in this clip; use it only as the film's standard for skin tones and contrast.
@char_talia: early-20s young woman with warm olive skin, dark brown hair slicked back with a middle part in a wet look with a few loose strands, smudged mascara, patchy silver glitter on her cheekbones; silver satin halter top, black leather straight-leg pants, pointed black ankle boots; gold hoops, a gold ear cuff and a thin gold chain; a neon-green wristband on her left wrist. At the start she is walking through the crowd, face first, straight toward the camera. 100% matches the reference.
@char_granny: woman in her late sixties with a platinum-white blunt bob with bangs, thin oval silver glasses on a silver chain and red lipstick; dusty-pink cable-knit cardigan, cream lace-collar blouse, long pearls, grey pleated midi skirt, fuzzy mauve slippers. She does not appear in this clip.
LOCATION MAP
Exactly the club floor and exit of <<<video…
````

**Prompt video** · seedance_2_5 · 20 dtk · elements+multi_shot · Elements: toilet, char_talia, char_granny
````text
SCENE CONTEXT
A hungover young woman wakes up slumped in the corner of a red toilet stall in a nightclub bathroom. A sweet voice outside the door asks if she is okay, and she pushes herself up to standing, answering that she needs a second.

ACTIVE REFERENCES
@toilet: the inside of the stall. Use it for geography, materials and light only, not for camera angle.
@char_talia: early-20s young woman with warm olive skin, dark brown hair slicked back with a middle part in a wet look with a few loose strands, smudged mascara, patchy silver glitter on her cheekbones; silver satin halter top, black leather straight-leg pants, pointed black ankle boots; gold hoops, a gold ear cuff and a thin gold chain; a neon-green wristband on her left wrist. Hungover and groggy. 100% matches the reference.
@char_granny: only her fuzzy mauve slippers and grey tights at the ankles are visible, under the stall door. 100% matches the reference.

LOCATION MAP
@toilet: a narrow stall about one meter wide in a nightclub bathroom: glossy red partitions left and right, white subway tile on the back wall, a white toilet with a tank and a closed lid against the back wall, the red stall door facing the toilet, shut and latched, with a one-foot gap beneath it showing the terrazzo floor outside.

FIRST FRAME AND SPATIAL BLOCKING
The first visible frame is already a close-up of @char_talia inside the stall, slumped on the closed toilet lid in the back corner where the red partition meets the tiled back wall, the top of her head resting in the corner, eyes closed. No empty establishing frame.
@char_talia stays inside the stall for the whole sequence. @char_granny is outside the closed stall door, seen only as her slippers in the gap under the door, toes facing the door, 20 centimeters away. Her body is never visible.

FORMAT MODE
Controlled multi-shot sequence of 3 shots with 2 HARD CUTS. Real-time motion. No fades, no dissolves, no transition effects. The sequence ends as she reaches full standing.

OPTICS
Shot 1: 63° diagonal field of view, camera 0.6 meters from her face, close perspective, the red partition and white tile visible at the frame edges.
Shots 2 and 3: 47° diagonal field of view, natural human-eye perspective.
Every shot has anamorphic character: oval bokeh and thin blue horizontal flares from the fluorescent light. Shot on RED V-Raptor with Laowa Proteus anamorphic lenses.

SHOT LIST AND ACTION TIMING
Shot 1, 0:00–0:08: close-up on her face and neck, heavy handheld shake with operator breath and organic corrections. Eyes closed, she slowly surfaces, squeezing her eyes tight against the headache; her hand drifts up toward the side of her head and stops before touching it. At 0:06, @char_granny's voice from outside the door: "Are you okay, sweetheart?" Her eyes drift down toward the gap under the door.
Shot 2, 0:08–0:10: low view from inside the stall toward the door gap: fuzzy mauve slippers standing perfectly still in the gap, toes to the door.
Shot 3, 0:10–0:15: medium close-up, upper body and outfit visible, handheld tracking shake. One hand flat on the red partition, she pushes herself up off the lid and sniffs, congested. At 0:12, as she rises: "Yeah... one se…
````

**Prompt video** · seedance_2_5 · 17 dtk · elements+multi_shot · Elements: bathroom, toilet, char_talia, char_granny, demon
````text
SCENE CONTEXT
A new time loop in the same nightclub bathroom. This time she knows exactly what she is going to do. She wakes on the toilet in her stall, slightly scared but assured: with no gasp, she just opens her eyes and goes. She slides off the toilet and crawls on her stomach from the toilet stall she woke up in to the toilet stall next to it, under the red side wall between them, going left across the screen. As she crawls, granny's sweet voice asks from outside her first stall: "Are you okay, sweetheart?" In the stall next to it, she stands with her back to us and gets ready, adjusting her head like she is about to do something, confidently. The red walls of her stall vibrate hard, then the vibration stops and everything is still and normal. Two seconds later she opens her stall door with speed, walks out fast, turns left and heads straight for the black exit door. She reaches it, holds the handle and looks back: from far down the aisle, the demon's deep, evil voice says: "You forgot to wash your hands." Then we hear the demon launch and fly toward her.
ACTIVE REFERENCES
@video1: the last 30 seconds of the film so far: the previous loop in the same bathroom, where she crawled into the stall next to hers, walked to the black exit door and the giant demon came for her. Use it for continuity (the bathroom, the stalls, the toilets, and the girl's face, hair and wardrobe) and as the standard for the look and color. This loop is at the usual brightness of the earlier loops. Do not copy its framings, camera moves or acting.
@bathroom: the nightclub bathroom: a long aisle with a row of glossy red stalls along one side and a long white counter with white sinks along the other, white subway tile, a grey terrazzo floor, fluorescent tubes overhead, and the black exit door at the end of the aisle. Use it for the layout, materials and light.
@toilet: the toilet stall interior: glossy red side walls about 1.8 meters tall with open space above them and a gap of about 30 centimeters between their bottom edge and the floor, a white subway-tile back wall, and a white ceramic toilet with a white tank against the back wall, its white seat and lid closed. Her starting stall and the stall next to it are identical copies of @toilet.
@char_talia: early-20s young woman with warm olive skin, dark brown hair slicked back with a middle part in a wet look with a few loose strands, smudged mascara, patchy silver glitter on her cheekbones; silver satin halter top, black leather straight-leg pants, pointed black ankle boots; gold hoops, a gold ear cuff and a thin gold chain; a neon-green wristband on her left wrist. At the start she is asleep, seated on the closed toilet in her starting stall, slumped sideways, eyes closed. 100% matches the reference.
@char_granny: woman in her late sixties with a platinum-white blunt bob with bangs, thin oval silver glasses on a silver chain and red lipstick; dusty-pink cable-knit cardigan, cream lace-collar blouse, long pearls, grey pleated midi skirt, fuzzy mauve slippers. In this part she is only heard, once, in her sweet human voice, from outside the girl's starting stall.
@demon: granny's demon form: charcoal-black skin with cra…
````

**Prompt gambar (character sheet)** · soul_cinematic
````text
Three studio photographs of one woman in her early sixties arranged side by side on a seamless dark charcoal-grey studio backdrop, a film character sheet: full-body front photo on the left, full-body back photo in the middle, close-up portrait photo on the right, one real person in all three panels, consistent across panels. Soft directional key light from camera left at a gentle 2:1 ratio, smooth shadow falloff into the dark backdrop, clean neutral cinematic look.

The woman: petite and slim, with an upright, energetic posture, a soft round face with fine smile lines at the eyes, rosy cheeks, healthy glowing skin, berry-red lips, pale grey-blue eyes, and a short silver bob with soft side-swept bangs. Small round silver wire-rimmed glasses on a thin silver chain.

Wardrobe, consistent in all panels: a dusty-rose cable-knit cardigan worn open over a cream blouse with a lace collar, a long strand of pearls, a pleated charcoal-grey wool skirt to mid-calf, sheer grey tights, fuzzy pale-pink slippers, and a small structured burgundy leather handbag with a gold clasp, held by its handle in her left hand.

On the left panel she stands straight facing the camera, both arms relaxed at her sides, feet together, full figure from head to slippers. In the middle panel that pose is seen from behind. On the right panel a close-up head-and-shoulders portrait: lips gently closed in a sweet, soft smile, warm kind eyes, her glasses sitting low on her nose, her gaze perfectly still into the lens.

Palette of 60% deep charcoal grey, 30% dusty rose and cream, 10% burgundy and pearl white. Shot on ARRI Alexa Mini LF with ARRI Signature Prime lens, clean modern digital capture, crisp natural detail, natural living skin tones, medium contrast.
````

**Prompt gambar (location)** · soul_cinematic
````text
Eye-level wide shot from the back corner of a narrow nightclub bathroom, the camera standing beside the last stall and looking down the length of the room toward the exit door at the far end, rule of thirds composition. Along the left wall runs a row of four stalls with glossy red lacquered metal partitions and doors, chrome hinges and latches, raised on steel legs with a one-foot gap under each door and partition. Along the right wall, a long white counter holds three white ceramic sinks with chrome taps beneath one long frameless mirror. At the far end stands a plain white door with a steel push plate. Floor-to-ceiling white glossy subway tiles with grey grout, a speckled grey terrazzo floor with a faint damp sheen, worn scuffs and chips on the red paint. Overhead fluorescent tubes cast a cold white light with a cyan tint, flat clinical top light, soft shadows pooling under the sinks and stall doors, one tube near the door burning dimmer than the rest. Empty deserted bathroom, still air, an uneasy late-night quiet. Palette of 60% cyan-tinted white, 30% saturated lacquer red, 10% cool steel grey and shadow. Cinematic film still, modern horror cinematography, crisp natural detail.
````

### 10,000 hours (Talent Contest, Nomination: Art Direction · $30,000)

- Proyek: https://higgsfield.ai/@anime-revised/projects/10-000-hours · pembuat @anime-revised
- Cerita: Haunted by monsters only he can see, a numb young man gives himself 10,000 hours to learn how to love, or finally give in to them.
- Catatan juri: A striking take on 90s anime with mystical Japanese atmosphere, carried by original creature and character designs that hold together across the film.
- Durasi film 7:00 · 321 generasi · 856 kredit · 151 klip video · 168 gambar
- Model: Seedream 4.5 159, Seedance 2.5 137, Seedance 2.0 12, Seedream 5.5 6, Topaz Video 2, GPT Image 2.6 2, Soul Cinematic 1, Cinematic Video Editor 1
- Kombinasi lampiran terbanyak: still_ref+video_ref 88%, still_ref 9%, video_ref 3%, start_frame+video_ref+video_edit 1% · gambar referensi per klip (tengah) 6 · Elements per klip (rata-rata) 0.0
- Folder: Characters (22), Locations (5), Music (2), Used assets (5), Used clips (41), Watermarks (4)
- Contoh edit gambar pendek: "don't change anything" · "Edit this image: remove all text and numbers from the frame"

**Prompt video** · seedance_2_5 · 7 dtk · still_ref+video_ref+audio_ref · lampiran: image, image, image, image, image, video, audio
````text
GEN_N3B：车窗（0秒–7秒），中文版

参考说明
<<<image_1>>> —— "雫"的角色设计参考：约160厘米的年轻日本女性兽医，外形与服装严格按照参考图，冬天在外面穿一件外套。不要复制构图或背景。
<<<image_2>>> —— 雫的怪物"假面"的设计参考：一张巨大的面具般的脸，奶油色与珊瑚色，脸几乎和她的身高一样宽。严格按照参考图。不要复制构图或背景。
<<<image_3>>> —— 雫的怪物"怀疑"的设计参考：一个小小的粉色云朵状怪物，不比一只猫大。严格按照参考图。不要复制构图或背景。
<<<image_4>>> —— 雫的怪物"压力"的设计参考：一个极其高大的人形怪物，直立时有雫的两倍高。严格按照参考图。不要复制构图或背景。
<<<image_5>>> —— 雫的怪物"阿特拉斯"的设计参考：弓着腰的怪物，背上背着一块地球仪般的巨石；它的身体到雫的胸口高度，巨石比她略高。严格按照参考图。不要复制构图或背景。
<<<video_1>>> —— 上一段生成，仅作为画风与剧情衔接的连贯性参考。 <<<video_1>>> 中9.58秒之前的最后一个镜头是：冬天深夜下着雪的车站月台，他背对着一列停靠的电车站着（银色车身、橙色条纹的中央线风格电车），离车窗只有几步，低头看着手机；布满眼球的淡蓝色高大怪物站在他的左侧，长着绿色脸和黑色长发的漂浮怪物在它上方。本段从那列电车的车厢内部开始。不要从 <<<video_1>>> 的任何一帧开始，不要重复 <<<video_1>>> 的内容。
<<<audio_1>>> —— 仅作为"他"的声音参考，只用于旁白。

出场规则：只有 <<<image_1>>> 和她的四只怪物 <<<image_2>>> <<<image_3>>> <<<image_4>>> <<<image_5>>> 被标记。站台上的"他"与他的怪物没有参考图，只是按文字描述的、失焦的身影。

人物设定（无参考图，按文字设计）
站台上的他：一个高瘦的年轻男人，深藏青色长大衣，黑发，背对着电车，低头看着手机，脸始终看不见。他的左侧站着一个高大的淡蓝色人形怪物，全身布满许多眼球；那只怪物的上方漂浮着一个长着蜡黄的橄榄绿色脸、发光红眼睛和长长黑发的怪物。他们始终在玻璃外的站台上。从车厢里看，他的左侧在画面左侧。
车厢里的乘客：疲惫的上班族与学生，每个人身上都有一只小小的、没有人注意到的怪物：一个上班族的脖子上趴着一只灰色的小怪物，一个学生的兜帽里窝着一只像飞蛾一样的小东西。这些小怪物外形与雫的怪物完全不同。

配色铁律：车厢内是中央线风格的车厢，温暖的白色荧光灯光，橙色的扶手与座椅；窗外是冬夜飘雪的站台，冷蓝色。雫的'假面'与'怀疑'是她身边唯一柔和的颜色。

声音铁律：只有旁白，画面中没有人说话。旁白是他的声音（ <<<audio_1>>> ）：日语，二十六岁男性，完全平淡、麻木、机械，没有任何感情，像在读别人的报告。旁白响起时，现场的声音变得沉闷、遥远，像隔着水听到的一样。环境音：车厢里低沉的电车嗡鸣，车门的提示音"叮咚"，车门关闭的声音，电车启动、加速离去的轰鸣。禁止任何背景音乐。

雫的怪物队形（全部以 <<<image_1>>> 的身体为准）
在车厢里：车厢的天花板很低， <<<image_2>>> 被挤扁贴在她头顶正上方的天花板上，巨大的脸向下俯视着她，绝不戴在她头上； <<<image_3>>> 紧贴在她的左耳旁，小嘴无声地动着； <<<image_4>>> 弓着身子站在她身后、右肩后方，头被天花板压弯，填满她身后的空间； <<<image_5>>> 坐在她左脚边的地板上，巨石靠在座位旁。
在站台上： <<<image_2>>> 漂浮在她头顶正上方约1米处； <<<image_3>>> 在她的左耳旁； <<<image_4>>> 弓着身子站在她身后右肩后方，有她的两倍高，她只到它的腰部； <<<image_5>>> 在她左侧落后半步。
每只怪物都只待在她身边。

时间铁律：共四个镜头，严格按照时间轴，不添加任何额外内容。

前情提要
他在约会中一次又一次地失败，时间飞逝，季节变换。冬天的深夜，他背对着一列停靠的电车，站在下着雪的车站月台上，低头看着没有回复的手机。

00s_02s_倒影（本镜头中的角色：倒影中的 <<<image_1>>> <<<image_2>>> <<<image_3>>> <<<image_4>>> ；窗外是他）：
camera: "硬切，车厢内部，镜头对着车窗玻璃，她本人刚好在画面之外，画面中只出现她在玻璃上的倒影。玻璃上隐约映出 <<<image_1>>> 疲惫的脸，像幽灵一样叠在窗外的景色上；窗外几步远的站台上，是他背对着电车的、略微失焦的背影，正好与她的倒影重叠——两个孤独的人叠在同一个画面里，谁都没有注意到对方。玻璃的倒影中还能隐约看到她的怪物： <<<image_2>>> 压在天花板上的巨大的脸、 <<<image_3>>> 在她耳旁、 <<<image_4>>> 的轮廓在她身后。窗外，他左侧（画面左侧）是淡蓝色怪物布满眼球的身体，上方是绿色脸怪物的长发。镜头极缓慢地推近。"
action: " <<<image_1>>> 的倒影眼神空洞，几乎要闭上眼睛。窗外的他低着头，一动不动。雪在玻璃外飘落。"
lighting: "车厢里温暖的荧光灯光映出她淡淡的倒影，窗外是冷蓝色的雪夜站台，他的手机屏幕在他身前发出微弱的冷光。"
dialogue: "（旁白 —— <<<audio_1>>> ，完全平淡、麻木、机械的单调声音，0.4–4.9秒）'そして正直…いつの間にか、恋ってもの自体を恨むようになってた。'（意思：而且说实话…不知不觉间，我开始憎恨'恋爱'这件事本身。仅供参考，不念出）"
sfx: "车厢里低沉的嗡鸣，在旁白下变得沉闷。"

02s_03.5s_乘客（本镜头中的角色： <<<image_1>>> <<<image_2>>> <<<image_3>>> <<<image_4>>> <<<image_5>>> 与乘客）：
camera: "硬切，车厢内，她的侧面特写，浅景深，她握着橙色的吊环；背景中是虚化的疲惫乘客。镜头极缓慢地横移。"
action: " <<<image_1>>> 抓着吊环，疲惫地看着周围的乘客：一个上班族脖子上趴着灰色的小怪物，一个学生的兜帽里窝着像飞蛾一样的小东西。她用一种温柔又疲惫的眼神看着它们——她每天都看得见这些。 <<<image_2>>> 压在她头顶的天花板上， <<<image_3>>> 在她耳旁， <<<image_4>>> 在她身后被天花板压弯了头， <<<image_5>>> 坐在她脚边。然后，窗外的什么东西吸引了她的目光，焦点从她的眼睛转移到车窗上。"
lighting: "温暖的荧光灯光，她的脸上带着疲惫的阴影。"
dialogue: "旁白延续。"
sfx: "电车的嗡鸣，在旁白下变得沉闷。"

03.5s_05s_对视（本镜头中的角色：窗外的他与他的怪物）：
camera: "硬切，她的视角，隔着车窗玻璃望向站台，玻璃上有融化的雪痕，镜头极缓慢地推近。"
action: "站台上，他依然背对着电车，低头看手机，脸看不见。他左侧（画面左侧）那只淡蓝色怪物身上的许多眼球同时转过来，隔着玻璃直直地盯着她；它上方的绿色脸怪物也缓缓转过头，用发光的红眼睛看着她。"
lighting: "冷蓝色的雪夜站台，眼球在站台灯光下反光。"
dialogue: "旁白在4.9秒结束。"…
````

**Prompt video** · seedance_2_5 · 16 dtk · still_ref+video_ref+audio_ref · lampiran: video, image, image, image, audio
````text
GEN_N3A：搭讪、季节与领带（0秒–16秒），中文版

参考说明
<<<image_1>>> —— 主角"他"的角色设计参考：二十六岁的日本成年男性，身高约186厘米，高瘦，写实的成年人比例，绝不Q版。这是一张三格设定图：三格是同一个人的三个视角，不是三个人，画面中只出现一个他。脸和头发以左格特写为准：黑发，侧分，长刘海斜扫过额头，灰色眼睛，苍白皮肤，面无表情。服装：扣到领口的白色长袖衬衫，细长的深藏青色领带，深色长裤，黑色细腰带；冬天的镜头中，他在衬衫外面穿一件深藏青色的长大衣，领带仍然系在领口。不要复制设定图的构图、灰色背景、分格或地面影子。
<<<image_2>>> —— 他的怪物"抑郁"的设计参考：一个漂浮的怪物，蜡黄的橄榄绿色脸庞，下垂的、像蟾蜍一样的脸，沉重的眼皮下是一双发光的红色眼睛，长长的、纠结的黑发，双手托着脸颊，神情阴郁。严格按照参考图。不要复制构图或背景。
<<<image_3>>> —— 他的怪物"注视者"的设计参考：高约2.4米的细长淡蓝色人形怪物，全身布满许多眼球。严格按照参考图。不要复制构图或背景。
<<<video_1>>> —— 上一段生成，作为画风、他与他的怪物的外观、涩谷背景与剧情衔接的连贯性参考。 <<<video_1>>> 的开头是他在涩谷的正面中景：身后是高楼、一块播放着柴犬画面的巨大广告屏与湛蓝的天空， <<<image_3>>> 站在他的左侧（画面右侧）， <<<image_2>>> 漂浮在 <<<image_3>>> 的头顶上方。 <<<video_1>>> 结束于涩谷街头的侧面双人镜头：网恋对象刚热情地向他打完招呼，他面无表情地盯着她。本段以从她的位置看到的他的正面反应特写硬切开始，背景与 <<<video_1>>> 开头的涩谷背景一致。不要从 <<<video_1>>> 的任何一帧开始，不要重复 <<<video_1>>> 的内容。
<<<audio_1>>> —— 仅作为他的声音参考，只用于旁白。

出场规则：每个角色只在写有它标签的镜头中出现。整段中只有 <<<image_1>>> 和他的两只怪物 <<<image_2>>> <<<image_3>>> 、搭讪对象，以及没有怪物的普通路人。

人物设定（无参考图，按文字设计）
搭讪对象：二十出头的日本女性，身高约155厘米，明显比他矮很多，她的头顶只到他的肩膀；染成金色的短发，宽大的牛仔外套，单肩包。她看不见任何怪物。

摄影风格：电影级的构图与镜头语言，绝不平淡、绝不使用远景大全景。大量使用浅景深与长焦压缩，前景有虚化的光斑、落叶、雪花与路人的剪影划过画面；逆光与轮廓光勾勒人物；每个镜头都有明确的视觉焦点与情绪。

配色铁律：初夏白天的涩谷（高楼、柴犬广告屏、湛蓝的天空）；夏末夜晚的新宿风格霓虹街道（粉色、青色、紫色的光倒映在玻璃橱窗与光亮的地砖上）；夏夜的烟花大会（红、金、紫色的烟花光）；秋天傍晚的金黄银杏；冬夜飘雪的车站月台（冷白色）；冬夜的灯海大道（蓝白色的LED灯光，轻雪）。他与他的怪物始终显得冰冷、灰暗。整段没有雨。

声音铁律：只有旁白，第一个镜头（0–2秒）中没有任何旁白，只有环境音与他的一声轻叹；旁白从2.3秒、切换到霓虹街道之后才第一次响起。他在画面中始终闭着嘴，嘴唇完全不动，一句话也不说。旁白是他的声音（ <<<audio_1>>> ）：日语，二十六岁男性，完全平淡、麻木、机械，没有任何感情，像在读别人的报告；最后一句更轻、更慢，几乎是自言自语。旁白响起时，现场的声音变得沉闷、遥远，像隔着水听到的一样。季节镜头中，一个钟表的滴答声每切换一次就更快，最后被进站电车的轰鸣突然盖过。禁止任何背景音乐。

他的怪物： <<<image_3>>> 始终站在 <<<image_1>>> 的左侧——在他的正面镜头中位于画面右侧，在越过他左肩的反打镜头中位于画面左侧边缘——绝不站到他与别人之间； <<<image_2>>> 始终漂浮在 <<<image_1>>> 或 <<<image_3>>> 的头顶上方，与他的头之间有明显空隙，绝不落在他头上，绝不像帽子；季节每变换一次， <<<image_2>>> 就压得更低一些， <<<image_3>>> 的眼球就离他更近一些。

时间铁律：共七个镜头，严格按照时间轴，不添加任何额外内容。

前情提要
他的第一次约会，对方带着包借口离开；他又一次赴约，来的却是和照片完全不同的人，她刚刚向他热情地打完招呼。他还在继续尝试。

00s_02s_反应（本镜头中的角色： <<<image_1>>> <<<image_2>>> <<<image_3>>> ）：
camera: "硬切，初夏白天的涩谷，从网恋对象的位置看过去的他的正面特写（胸口以上），他正对镜头，浅景深。背景与 <<<video_1>>> 开头一致：虚化的高楼、一块播放着柴犬画面的巨大广告屏、湛蓝的天空与人群。 <<<image_3>>> 布满眼球的淡蓝色身体站在他的左侧（画面右侧）， <<<image_2>>> 漂浮在 <<<image_3>>> 的头顶上方。镜头极缓慢地推近。"
action: "00–00.8秒： <<<image_1>>> 面无表情地正对镜头，眼神空洞，嘴唇紧闭。00.8–01.6秒：他用鼻子轻轻地、几乎无声地呼出一口气，肩膀微微一沉，视线向下垂落了一点点——一个几乎看不出来的、'又来了'的反应。01.6–02秒：他极慢地眨了一下眼睛，在眨眼中硬切。"
lighting: "初夏明亮的阳光照在他苍白的脸上。"
dialogue: "无。本镜头中没有旁白。"
sfx: "涩谷的人潮声与远处的蝉鸣，他鼻子里一声极轻的呼气。"

02s_04s_霓虹（本镜头中的角色： <<<image_1>>> <<<image_2>>> <<<image_3>>> ）：
camera: "硬切，匹配剪辑：同样构图的正面特写，但地点已经变成夏末夜晚的新宿风格霓虹街道，前景有虚化的霓虹光斑与路人剪影划过，霓虹灯光在他脸上流动。 <<<image_3>>> 仍在他的左侧（画面右侧）， <<<image_2>>> 在上方。"
action: " <<<image_1>>> 嘴唇紧闭，喉结动了一下，咽了口口水，视线向下看向站在他面前、画面下方的某个人，像是终于鼓起了勇气。"
lighting: "粉色与青色的霓虹光从两侧照在他脸上，轮廓光勾勒出他的头发。"
dialogue: "（旁白 —— <<<audio_1>>> ，完全平淡、麻木、机械的单调声音，2.3–4.5秒）'直接、声をかけてみたりもした。'（意思：我甚至试过直接搭讪。仅供参考，不念出）"
sfx: "新宿的霓虹嗡鸣与人群声，在旁白下变得沉闷、遥远。"

04s_06.5s_拒绝（本镜头中的角色： <<<image_1>>> <<<image_3>>> 与搭讪对象）：
camera: "硬切，反打，越过他左肩的中近景，低机位略向上：他的左肩与后脑勺在前景画面左侧，失焦；搭讪对象在画面右侧，面对着他，比他矮很多，头顶只到他的肩膀；背景是虚化的霓虹。 <<<image_3>>> 站在他的左侧，身体被画面左侧边缘切掉一部分，布满眼球的头高高地出现在画面左上角，俯视着她；它始终在他的左侧，绝不站到他和她之间。"
action: "04–05秒：他朝她走近一步，抬起一只手，做出一个小小的、犹豫的手势，像是要开口说'不好意思'，嘴唇仍然紧闭。05–05.7秒：他还没来得及开口，她就抬头冷冷地看了他一眼，把耳机塞进耳朵。05.7–06.5…
````

**Prompt video** · seedance_2_5 · 22 dtk · still_ref+audio_ref · lampiran: image, image, image, image, image, image, image, audio
````text
GEN_G：决定与梦想（0秒–22秒）

参考说明

**<<<image_1>>> ：**仅作为房间布局、光线、画风与怪物位置的参考：
左侧桌上的旧CRT电脑，CRT右边的后墙上是窗户与远处的城市夜景，桌前是椅子，桌下有一个抽屉。
右侧是地上的被褥，然后是衣柜与门。
天花板上一盏微弱的裸灯泡，晾衣绳上挂着衣服，满地泡面杯与衣服。
严禁复制 <<<image_1>>> 的构图与镜头位置（从右侧门口、站立高度望向桌子的广角），不要从这张图开始，所有镜头都使用全新的角度。
注意：在 <<<image_1>>> 中他的椅子是斜的、 <<<image_7>>> 面朝镜头；本段不同，见场景方位图。
**<<<image_2>>> ：**仅作为成年主角的设计参考：约26岁、瘦高，凌乱黑发，眼皮半垂，深色连帽衫。只使用设计。
**<<<image_3>>> ：**仅作为回忆中约5岁主角的设计参考：圆脸黑发、笑容灿烂的小男孩，奶油色背带短裤，珊瑚红与奶油色条纹长袖T恤。只使用设计。
**<<<image_4>>> ：**仅作为回忆中母亲的设计参考，但更年轻、更有活力、气色更好。只使用设计。
**<<<image_5>>> ：**仅作为怪物"中指"的设计参考。只使用设计，不复制背景与构图。
**<<<image_6>>> ：**仅作为怪物"口罩"的设计参考。只使用设计，不复制背景与构图。
**<<<image_7>>> ：**仅作为怪物"忧郁"的设计参考。只使用设计，不复制背景与构图。

体型对比

<<<image_7>>> 是三个怪物中最大的：它的头约是主角头部的三倍大，黑色鬃毛像一团乌云一样在他头顶铺开。
<<<image_5>>> 很小，约一只猫的大小。
<<<image_6>>> 约一只大型犬的大小。

场景方位图

主角坐在左侧桌前的椅子上，身体与脸正对着CRT屏幕，不侧坐，不转身。
<<<image_7>>> 漂浮在他头顶正上方（不贴在墙上），与他朝向同一个方向，不面向镜头：
从他身后拍时，只看到它鬃毛的背面。
从正面拍时，它的脸在他的脸上方。
他移动时，它跟着他，始终与他朝向同一方向。
<<<image_5>>> 坐在桌面上（不在地上）、他的左侧：
从他身后拍时，在画面左侧。
从正面拍他时，在画面右侧。
<<<image_6>>> 趴在他身后右侧地上的被褥上。
天花板上的灯泡从头到尾一直亮着，但非常微弱。
没有其他怪物。

配色铁律

现在：深夜，房间大部分沉在深蓝色的昏暗中。
天花板上只有一盏非常微弱的裸灯泡，发出一小圈冷淡苍白的光，照不亮房间。
CRT的淡蓝色光是他脸上最强的光。
CRT关闭后，他的脸几乎沉入黑暗，只剩灯泡的微弱光。
窗外有远处城市的微光。
回忆：全片唯一温暖明亮的画面，柔和奶油色阳光与淡淡光晕，干净温暖，不是脏旧的棕褐色。
没有橙色。

声音铁律

日语对白。
成年主角的声音为 <<<audio_1>>> ：平淡、毫无起伏的单调语气，像念购物清单，没有灵魂，语速缓慢。
回忆中小男孩的声音：约5岁男孩，明亮、天真、充满喜悦与骄傲，与成年后的麻木声音形成强烈对比。
母亲在回忆中不说话。
怪物们不说话。
无背景音乐。

镜头铁律

电影化2D运镜，镜头始终轻微移动，绝不完全静止。

时间铁律

六个段落，严格遵守时间，不添加内容。
前两秒没有任何对白。

前情提要
他刚回忆完自己的过去，情感已完全麻木。上一个镜头：深夜，他坐在桌前，正对CRT，脸被CRT的蓝光照亮， <<<image_7>>> 漂浮在他头顶，他面无表情地盯着屏幕。

00s_02s_寂静：

camera："硬切至反打的高角度广角：镜头位于被褥的一角上方，前景下方是趴在被褥上的 <<<image_6>>> 的背影。中景是坐在桌前、背对镜头、正对CRT的他，巨大的 <<<image_7>>> 漂浮在他头顶正上方，也背对镜头。小小的 <<<image_5>>> 坐在桌面上他的左侧（画面左侧）。镜头极缓慢地推近。"
action："寂静。他一动不动地坐着，嘴巴紧闭。 <<<image_6>>> 在前景中缓缓抬起头， <<<image_7>>> 巨大的鬃毛缓缓向下沉，笼罩住他。"
lighting："房间沉在深蓝色的昏暗中，微弱的灯泡只有一小圈光，CRT的淡蓝色光勾出他与 <<<image_7>>> 的轮廓。"
dialogue："无。这两秒内没有任何人说话。"
sfx："CRT的低沉嗡鸣，灯泡轻微的嗡嗡声，远处夜晚街道的模糊环境音，怪物们低沉的呼吸声。"

02s_06s_决定：

camera："镜头一边推近一边缓缓绕到他的右侧，成为他的侧面中近景：他的侧脸正对画面左侧的CRT，巨大的 <<<image_7>>> 在他头顶，同样朝向CRT， <<<image_5>>> 在CRT旁边。"
action："他始终正对屏幕，不转头，嘴唇几乎不动，用宣布小事般的平静语气缓慢地开口，两句话之间停顿一拍。 <<<image_5>>> 慢慢转过身看向他。"
lighting："CRT的淡蓝色光照亮他的侧脸，其余部分在黑暗中。"
dialogue："（ <<<audio_1>>> —— 平淡单调，缓慢）'…決めた。' （停顿一拍）'…今日、俺は死ぬ。'（意思仅供参考，不说出：我决定了。……今天，我会死。）"
sfx："CRT的低沉嗡鸣。"

06s_09s_关机：

camera："06–08秒：从他的视角看CRT屏幕的特写，镜头缓慢推近。08–09秒：从下方仰拍的低角度镜头。"
action："06–07秒：他的手指按下CRT的开关，画面向中心坍缩成一条横线，再缩成一个白点，然后熄灭。07–08秒：熄灭的深色玻璃屏幕像一面镜子，映出他麻木的脸，以及他头顶巨大的 <<<image_7>>> 的脸，它的靶心眼睛在倒影中微微闪光。08–09秒：他从椅子上站起来，巨大的 <<<image_7>>> 跟着他升起，微弱的灯泡挂在他头后上方，像一圈苍白的光环。"
lighting："CRT的蓝光消失，他的脸几乎沉入黑暗，只剩头后微弱的灯泡光勾出他头发的轮廓。"
dialogue："无。"
sfx："CRT关机时尖锐的电流声与"嘣"的一声，然后片刻死寂，只剩灯泡的嗡嗡声，椅子被推开的摩擦声。"

09s_13s_收拾：

camera："正面的中近景，近而亲密：他面朝镜头，腰部以上，站在被褥旁，巨大的 <<<image_7>>> 在他头顶，镜头随他缓慢移动。"
action："他弯腰从被褥上捡起空泡面杯和垃圾，一个个机械地扔进手里的大垃圾袋，动作缓慢而有条理，眼皮半垂，边收拾边低声自言自语。 <<<image_6>>> 就趴在他旁边的被褥上，一动不动地看着他。"
lighting："昏暗的房间，微弱的灯泡光从头顶照下，投下长而模糊的阴影。 <<<image_7>>> 的鬃毛在他身后的墙上投出巨大的影子。"
dialogue："（ <<<audio_1>>> —— 平淡单调，低声）'…こんな部屋、大家さんに残していけないな。'（意思仅供参考，不说出：这样的房间，不能留给房东。）"
sfx："泡面杯落进塑料袋的咔嗒声，袋子窸窣声，拖沓的脚步声。"

13s_17s_发现：

camera："13–15秒：桌边的侧面中景，前景是桌面上的 <<<image_5>>> ，他站在桌旁。15–17秒：切到他双手的特写插入镜头，缓慢推近。"
action："13–15秒：他站在桌旁，拉开桌子的抽屉，把里面的杂物一股脑倒进垃圾袋。一张揉皱对折的旧纸从杂物中滑出，在空中轻轻飘落到他脚边的地上。他一开始没有注意到，过了一拍才看见它， <<<image_5…
````

**Prompt gambar (character sheet)** · seedream_v4_5
````text
A character reference sheet of one young man, three panels in a row, same plain flat neutral mid-grey background in all three panels, even spacing, the same man in all three panels. The backdrop is a fixed, unchanging photography-studio grey: pure neutral grey with no hue, not blue-grey, not warm-grey, not tinted toward any colour, identical grey value behind all three panels as if it were one continuous unbroken backdrop. The backdrop is studio set dressing only, outside of and not counted in the palette below.
Left panel: large three-quarter close-up of his head, neck and shoulders, head turned slightly off camera, not straight-on, his face clearly readable. Center panel: full body from behind, head to feet, standing straight, arms relaxed at his sides. Right panel: full body from the front, head to feet, standing straight and slightly slouched, arms relaxed at his sides, facing the camera.
From the reference image take only his face, his hair, his clothing, the linework and the colour style. Do not take the background, the monsters or creatures, the bench, the smoke, the cigarette or the sitting pose. Nothing from the reference background appears in any panel.
Character: a 26-year-old Japanese man, an adult, not a teenager; thin, narrow shoulders, slightly slouched posture. Pale skin. Messy, shaggy black hair with heavy, uneven bangs falling over his eyes and covering his ears, the same haircut as in the reference. Tired grey eyes with dark circles underneath, faint stubble along the jaw, a completely blank, apathetic expression, mouth closed. An oversized, dark navy, loose robe-like jacket with a hood resting on his shoulders, hanging past his hips, with long sleeves covering half his hands. Wide, baggy, dark navy trousers falling over his ankles. Grey socks and worn grey sneakers. No jewellery and no accessories. The same face, the same hair, the same clothes and the same proportions in all three panels.
Soft directional light from camera left, with flat, hard-edged shadow shapes, the same light position in all three panels. Flat, even light on the grey backdrop, no cast shadows on the backdrop itself, no colour tint on the backdrop in any panel.
Art style …
````

**Prompt gambar (location)** · seedream_v4_5
````text
Keep the centre of the image exactly as it is: the young man, his proportions, his pose, his hands at his mouth, the smoke, the red bench and the giant hairy head with red eyes, unchanged and not resized, in the same flat grainy risograph anime print style and colours. Make only these changes:
Fill the empty strips on the left and right edges with the same dense, colourful monster collage, blending seamlessly into the existing image.
In the new right-side area, a tall, thin, pale-blue creature with long arms covered in many red eyes crawls in from the edge, its eyes staring at the young man.
Replace the small white owl-like creature at the bottom right with a small pale furry creature shaped like a human hand, standing on its fingers, its index finger pointing at the young man and a small face in its palm.
Add two long, thin, olive-green hands reaching out of the giant head’s black hair, hovering on either side of the young man’s ears, almost covering them but not touching.
Make the young man look 26, with faint stubble on his jaw and dark circles under his tired grey eyes; keep his face, hair and expression otherwise identical.
No text.

````

### FLORES LA CANDELA (Talent Contest, Nomination: Character Performance · $30,000)

- Proyek: https://higgsfield.ai/@seeyousoonx/projects/flores-la-candela · pembuat @seeyousoonx (Film Director)
- Cerita: In a whitewashed Andalusian village, three generations of Gypsy florists make funeral wreaths for husbands who aren't dead yet.

- Catatan juri: The performances are heightened on purpose, almost like a theatrical act, and every exaggerated character reinforces the story instead of distracting from it. It's a bold, controlled performance style, used with clear intent.
- Durasi film 6:14 · 307 generasi · 15763 kredit · 96 klip video · 210 gambar
- Model: Soul Cinematic 139, Seedance 2.5 96, GPT Image 2.6 44, Nano Banana 2 16, Seedream 4.5 9, Seedream 5.5 2, Seed Audio 1.0 1
- Kombinasi lampiran terbanyak: still_ref 54%, still_ref+video_ref 29%, video_ref 8%, elements+still_ref 5%, elements+still_ref+video_ref 3% · gambar referensi per klip (tengah) 4 · Elements per klip (rata-rata) 0.4
- Elements (12): `FLC_Trastienda_noche` (environment, 4×), `FLC_Salon_Paco` (environment, 4×), `FLC_Paco` (character, 4×), `FLC_Tienda_interior` (environment, 4×), `FLC_Alambre` (prop, 3×), `FLC_Corona_fresca` (prop, 3×), `FLC_Candela` (character, 3×), `FLC_Tijeras` (prop, 3×), `FLC_Peine` (prop, 3×), `FLC_Luz` (character, 3×), `FLC_Rosario` (character, 3×), `FLC_Fachada` (environment, 1×)
- Folder: 1080 - MONTAJE 01 (29), ASSETS (208), Alambre floral (1), Alianza (1), Campanita (1), Characters (17), Candela (2), Lucía (2), Luz (6), Mari Carmen (7), Coronas (11), Cucurucho de papel (1), Familia de la leyenda (2), Flor azul (12), Lata Cola Cao (1), Locations (83), Cementerio (2), Fachadas (72), Interior floristería (9), Navaja de Albacete (2), Nueva clienta (2), Objetos del oficio - fichas conjuntas (2), Paco (34), Patio del limonero (3)
- Judul bagian yang berulang di prompt: `REFERENCES`, `AUDIO`, `FRAMING`, `TIMELINE`, `EXCLUSIONS`, `LOCATION`

**Prompt video** · seedance_2_5 · 20 dtk · still_ref · lampiran: image, image, image
````text
FLORES LA CANDELA plaza epilogue,20seconds,4:3. Wong Kar-wai-inspired long exposure and step printing: shoot8fps with long shutter approximately1/8sec, repeat frames for stuttering cadence, visibly smeared motion trails on running child, flapping pigeons and small gestures, static architecture remains sharp. Saturated Kodak16mm with heavy organic grain, rich colour and deep shadows, hot summer sunlight. @image1 FLC_Plaza exact whitewashed southern Spanish village square, yellow bench and tree. @image2 FLC_Lucia_recuperada exact girl's identity: healthy8yearold, very short newly growing dark hair, light cotton dress and sandals, no headscarf. @image3 FLC_Mari_recuperada_pueblo exact mother's face and outfit: plain salmon blouse, navy skirt, brown flat sandals. No bruise, no sunglasses, NO wedding ring or other rings. Natural ordinary village woman, not fashion styling. Three locked tripod shots with oblique three-quarter composition, no camera moves. 0–8sec medium-wide35mm across plaza: Lucia runs after pigeons, birds scatter naturally, mother seated yellow bench behind watching. Heavy long exposure movement smear and discontinuous8fps cadence, real-time action, NOT slow motion. CUT8sec. 8–12sec close detail of Mari's relaxed bare left hand resting on yellow bench, ring finger clearly naked, salmon sleeve, natural skin; subtle hand motion leaves soft exposure trails. CUT12sec. 12–20sec eye-height three-quarter medium-close portrait of Mari on bench in SAME salmon blouse. She looks toward daughter offscreen and laughs spontaneously, face recognizable through expressive soft motion blur as she moves; relief, warm unforced, never posing for camera. Keep these shot durations. No extra people or cuts, no subtitles or titles. SILENT video, no music, no piano, no score; original full scene audio will be restored unchanged in editing.
````

**Prompt video** · seedance_2_5 · 30 dtk · still_ref · lampiran: image, image, image, image, image, image, image
````text
FLORES LA CANDELA scene11 NEW DIRECTION.30seconds native4:3, nine distinct fixed-camera shots. Tactile terrifying southern Spanish domestic witchcraft. Hot summer NIGHT, no cold-November motif. Saturated dirty ochre and cobalt, heavy Kodak16mm organic grain, dense blacks, imperfect naturalistic exposure. REAL backroom, never a studio. Light ONLY motivated by one dim old warm bare bulb above worktable and weak blue night light through barred window. Uneven falloff, hands cast hard irregular shadows, faces partly dark. No softbox, beauty light, rim light, seamless grey, product advertising backdrop or floating isolated flower. OLD WHITE TILE joints and clutter remain visible behind EVERY close-up, including final shots. All cameras locked, oblique3/4, extreme close wide perspectives for hands; portraits natural height.

@image1 @FLC_Candela old woman exact face, black mourning dress, tight bun, huge hoops, old hands GOLD RINGS/chipped RED polish. @image2 @FLC_Rosario exact face, mahogany hair, floral housecoat, younger hands long RHINESTONE NAILS. Keep hands distinct. @image3 @FLC_Trastienda_noche room geometry, old tiles, barred window, HUGE wide terracotta pot on floor, bead curtain. Add believable scarred wooden florist WORKTABLE beside this pot. @image4 @FLC_Corona_seca dead brown brittle carnation wreath, purple ribbon, laid FLAT on this table. @image5 @FLC_Navaja Albacete knife. @image6 @FLC_Cucurucho small plain cream paper cone. @image7 mature cobalt flower shape. Sheets are identity only, never layout.

0–4s SHOT1 extreme24mm close at TABLE height, diagonal along dead wreath lying flat. Candela's old ringed red-nailed fingers GRIP several brown carnation heads firmly and PULL them free from wire binding. Visible resistance, stems snap loose, dry fragments fall onto scratched wood. One slow physical tug. Rotten brittle petals huge foreground, tiled room behind.
HARD CUT4s.
4–7s SHOT2 DIFFERENT extreme20mm oblique steep view from above table corner. Rosario's rhinestone nails dig into another part of same wreath and strip dried flowers from stems, fragments gather on tabletop. Tight tactile decay, wire and purple ribbon edge visible, no pot action yet.
HARD CUT7s.
7–10s SHOT3 fixed40mm natural-height three-quarter close portrait Candela looking down at work, hand continuing below frame. Severe quiet concentration, half face in warm shadow, hoop and wrinkles. Old tiles and table edge situate her.
HARD CUT10s.
10–13s SHOT4 fixed35mm different oblique close portrait Rosario from opposite side of table, eyes lowered, chewing stopped, sombre absorbed face, tiny dry petal in fingers foreground. No smile. Worklight partially cuts across her face, tiles behind.
HARD CUT13s.
13–17s SHOT5 extreme24mm oblique close from just above HUGE pot's curved rim, it fills whole lower frame. Hands tip accumulated table scraps into dark soil; hands withdraw, soil slowly folds and SWALLOWS dead petals and stems. Tangible earthy implosion, no monster mouth, no glow or sparkles.
HARD CUT17s.
17–21s SHOT6 locked oblique macro at base of parent flower's green stem IN SAME HUGE POT. One SMALL side-shoot bud swells and opens into hand-sized cobalt blossom, pointed th…
````

**Prompt video** · seedance_2_5 · 30 dtk · still_ref+video_ref · lampiran: image, video
````text
Precise SET CONTINUITY correction of @video1, preserve its shot order, cuts, actors, hands, flower emergence/unfolding, knife cutting and wrapping actions, duration and all other visuals. In the close flower shots at12–24seconds REPLACE the small cylindrical terracotta nursery pot with the SAME enormous wide terracotta pot from beginning of video and @image1. It is so large that its curved thick rim and soil fill the entire lower foreground, with side walls OUTSIDE close framing; no miniature pot can appear. New flower grows on a side stem of parent plant inside this large pot. Replace flat grey studio backdrop of ALL close-ups12–30seconds with the actual aged white tiled backroom wall, softly out of focus, cold night light matching @image1. Keep original flower size and cobalt shape, hands, blade and exact actions. NO grey seamless backdrop, no small planter, no daylight studio. Native4:3, locked cameras, saturated Kodak16mm heavy grain. SILENT audio; no piano, no music.
````

**Prompt gambar (character sheet)** · soul_cinematic
````text
Create a cinematic character reference sheet for the Andalusian short film FLORES LA CANDELA. One landscape 16:9 image arranged as THREE equal-width photographic panels: left a complete full-body FRONT view including shoes and head; middle a complete full-body BACK view including shoes and head; right a large head-and-shoulders THREE-QUARTER portrait. All three panels depict EXACTLY THE SAME person, identical facial identity, age, body proportions, hairstyle, clothes and accessories. Generous headroom and space below feet. No text, labels, borders or graphic decorations.
SETTING AND LIGHT: neutral warm medium-grey matte seamless backdrop and grey floor in all panels. A real large window off camera left lets southern Spanish summer daylight enter from one direction, with irregular soft-edged shadows from outdoor tree branches and leaves grazing the grey wall and parts of the clothing. Broad natural sky fill keeps both eyes and garment details readable; gentle shadow-side falloff, grounded contact shadows. The window and trees themselves remain outside the frame. It feels photographed in an ordinary daylight room, with naturally imperfect light, not studio flash. Consistent light direction across all three photographs.
LOOK: tactile saturated 16mm colour negative, visible organic fine-to-medium film grain, rich colour density, gentle highlight halation, deep but detailed shadows, real pores and fabric weave, natural skin hues. Precise expressive costume design: Pedro Almodovar's vivid domestic colour and bold pattern, Jean-Paul Goude's graphic silhouette and playful controlled exaggeration, Ruven Afanador's sculptural portrait presence and tactile fabric. Exaggeration belongs to costume volume and pattern, while bodies and faces remain anatomically natural. Honest southern Spanish everyday life, unretouched characterful faces. The poses must clearly communicate identity and costume.
CHARACTER AND COSTUME:
CANDELA is an 80-year-old Spanish Romani grandmother and florist. A short, solid, elderly woman, deeply lined lived-in face with several distinct facial moles, alert dark eyes and a closed unsmiling mouth. Grey-black hair pulled into a severely tight low bun. Ver…
````

**Prompt gambar (location)** · soul_cinematic
````text
FLORES LA CANDELA, an Andalusian magical-realist film in an intensely hot August. Photorealistic saturated 16mm colour negative, organic grain, tactile weathered materials, natural skin, dense geranium reds and lemon yellows, chalk whites and cobalt accents, directional natural light with honest falloff. Lived-in southern Spain, expressive bold domestic costume silhouettes and oversized prints. No captions, no labels, no graphic borders. Landscape character continuity sheet, three equal panels: complete front full-body including feet, complete back full-body including feet, close three-quarter portrait. Exactly the same person in all panels. Matte neutral grey background and floor with natural window light from camera left and irregular outdoor leaf shadows, readable faces and grounded foot shadows. 8-year-old Spanish girl, pale round face, dark hazel eyes, a few faint freckles, visibly different identity from Luz, dark hair concealed by a soft cream headscarf with tiny pale green print. Age-appropriate natural child anatomy and stance, no makeup. Loose pale mint cotton short-sleeved dress with small yellow embroidered flowers, simple brown flat sandals. Tired attentive expression, slight slumped shoulders, natural bare hands. No medical equipment, no dramatic suffering.
````

### Not a Christmas Movie (Talent Contest, Nomination: Storytelling · $30,000)

- Proyek: https://higgsfield.ai/@mjay_ia/projects/not-a-christmas-movie · pembuat @mjay_ia
- Cerita: Rio sells you the postcard. He shows you the hill.
A good-hearted kid with a dream that fits in his backpack.
This is not a Christmas story.
- Catatan juri: A fluid piece of storytelling in the style of a music video. It takes on an important issue, a real human tragedy, and tells it through the eyes of its main character. It never drags, and the story builds from introduction to resolution so its message lands with real weight.
- Durasi film 4:56 · 59 generasi · 8023 kredit · 45 klip video · 14 gambar
- Model: Seedance 2.5 45, Seedream 5.0 Pro 8, GPT Image 2.6 6
- Kombinasi lampiran terbanyak: still_ref 87%, tanpa lampiran 13% · gambar referensi per klip (tengah) 2 · Elements per klip (rata-rata) 0.0
- Folder: 01_SHEETS_PERSONAGENS (1), 02_SHEETS_LOCACOES_PROPS (2), 03_STILLS (10), 04_VIDEOS (45), 99_DESCARTES (1), Watermarks (4)

**Prompt video** · seedance_2_5 · 30 dtk · still_ref+multi_shot · lampiran: image
````text
CAMERA — THIS BLOCK OVERRIDES EVERYTHING ELSE: an EDITED SEQUENCE of 7 handheld shots with HARD CUTS, 30 seconds total, real-time speed. Every shot is handheld on the shoulder with a heavy 35mm film camera inside the crowd, documentary style: the frame shakes hard, bobs, tilts, gets pushed by bodies, never locked, never level, loose, alive and chaotic. Different angles and distances every shot: following from behind, walking backwards on his face, low from waist height among dancing legs, tight on faces and hands, over shoulders, looking up at arms raised against the night sky. Vintage lens wide open, very shallow depth of field, focus pulled by hand and often lost: it hunts, slips onto a shoulder in the foreground, onto a string of bulbs, onto a speaker cone, finds faces late, goes soft and returns.

REFERENCES: image 1 is ONLY the identity (face, skin, hair) of the main character: the same adult man, 21 years old, very dark deep ebony-brown skin, short bleached platinum-blond cropped hair with dark fade, thin moustache and light chin stubble, thin silver chain. TONIGHT HE IS DRESSED UP, different clothes from the reference: a good plain black short-sleeved button shirt, clean and well ironed, top button open with the silver chain showing, dark straight trousers, clean plain white sneakers, a plain watch. He looks proud of how he looks. The image is not the first frame.

PLACE: Saturday night, a big street party (baile funk) on a football court and the street around it in a hillside favela in Rio de Janeiro. A wall of stacked black loudspeakers with no brand, strings of plain warm bulbs across the street, bare brick houses with people on the rooftops and at the windows, a small low stage under a canvas roof. Hundreds of people packed together, all adults, real Rio faces of every skin tone: women in tops, shorts and dresses, men in plain shirts and caps, everybody dancing, laughing, singing along, plastic cups in the air, glitter on skin, sweat. Light comes only from the warm bulbs, a few plain white work lamps on the stage and phone screens; faces go in and out of shadow.

SHOT 1 (0-5s): from behind and beside him, he walks down a narrow alley of stairs toward the glow and the noise, adjusting the collar of his black shirt, smelling his own wrist, a small private smile. The bass shakes the image a little. Two friends at a corner greet him loudly; he answers in Brazilian Portuguese with a Rio accent, lips clearly moving: "Hoje eu tô bonito, hein!" and they laugh and shove him forward.
SHOT 2 (5-9s): walking backwards in front of him as he enters the crowd: his face lit warm then dark, eyes shining, he starts to move his shoulders to the beat, people brushing past the lens.
SHOT 3 (9-13s): low angle from waist height inside the dancing crowd: legs, hips, sneakers and sandals stamping on the concrete court, cups, spilled drink, a hand pulling another hand, the camera knocked around.
SHOT 4 (13-18s): the stage, shot over raised arms: a singer of about 30, dark skin, shaved head, plain white t-shirt, gold chain, microphone in hand, leaning to the crowd and pointing the mic at them; behind him a small live pagode band of adult men playing a tambou…
````

**Prompt video** · seedance_2_5 · 30 dtk · still_ref+multi_shot · lampiran: image, image, image
````text
CAMERA — THIS BLOCK OVERRIDES EVERYTHING ELSE: an EDITED SEQUENCE of 8 different handheld shots with HARD CUTS between them, 30 seconds total, real-time speed. Every shot is from a DIFFERENT angle and a different distance: from inside the cars looking out, from outside in profile, over his shoulder, extreme close-ups of hands, low angle from the asphalt, through a windscreen. Every shot is handheld on the shoulder with a heavy 35mm film camera, documentary style: the frame shakes, bobs, tilts and breathes, never locked, never level, loose, alive and chaotic. Vintage lens wide open, very shallow depth of field, focus pulled by hand and often lost: it hunts, slips onto reflections in glass, onto a mirror, onto the candies, finds faces late, goes soft and returns. Mostly tight framing.

REFERENCES: image 1 is ONLY the identity of the main character: the same adult man, 21 years old, very dark deep ebony-brown skin, short bleached platinum-blond cropped hair with dark fade, thin moustache and light chin stubble, thin silver chain, clean off-white tank top, navy shorts, black flip-flops, small black crossbody bag. He looks exactly the same young man in every shot. Image 2 is the reference for the avenue, the light and the colour only. Image 3 shows the real Brazilian banknotes: every banknote must look like those, the blue-toned 2 reais note and the purple-toned 5 reais note. None of the images is the first frame.

PLACE: hot afternoon on a wide one-way avenue in the North Zone of Rio de Janeiro, traffic stopped at a red light, every vehicle still and facing the same direction. He works on the painted lane line between two rows of stopped ordinary cars. Heat haze, dusty glass, sun flaring on chrome.

PEOPLE, all adults, real Rio faces: the main character, with an open cardboard box of small plain wrapped candies pressed against his hip under his left arm in every shot, and small transparent bags of candies in his right hand. He is pure sympathy: quick, funny, respectful, never begging. Driver 1: a woman of about 45, brown skin, curly hair tied up, plain work blouse. Driver 2: a heavy man of about 60, grey stubble, plain polo shirt. Driver 3: a young woman of about 28 with sunglasses pushed up on her head.

SHOT 1 (0-4s), FROM INSIDE car 1, camera on the passenger seat looking across the woman driver at her half-open window: his smiling face appears in the window frame, bending down, lifting a bag of candies. He says in Brazilian Portuguese with a relaxed Rio accent, lips clearly moving: "Boa tarde, minha rainha! Vai uma balinha hoje?"
SHOT 2 (4-7s), OUTSIDE, tight profile two-shot at the window: she smiles in spite of herself and says: "Me vê duas."
SHOT 3 (7-11s), EXTREME CLOSE-UP of hands at the window sill: her hand holds out ONE purple 5 reais note; his fingers close on the note and TAKE it, pulling it fully out of her hand; with the same movement his other hand places two bags of candies in her open palm. The note is clearly in his hand now. Off-frame he says: "Valeu, meu amor!"
SHOT 4 (11-14s), LOW ANGLE from the asphalt between the cars, looking up: he walks to the next car, flip-flops on the hot road, slipping the purple note into the open…
````

**Prompt video** · seedance_2_5 · 30 dtk · multi_shot
````text
CAMERA — THIS BLOCK OVERRIDES EVERYTHING ELSE: the whole film is shot at 60 frames per second and played back in smooth SLOW MOTION. Every shot is handheld on a vintage lens wide open, filmed by an operator moving among the people: the camera has weight, it sways and breathes with the operator's body, the frame is never locked, the horizon is never perfectly level. Unusual angles all the time: very low from the ground looking up, over a shoulder, through a gap between two people, from behind a raised phone, tilted. Extremely shallow depth of field: focus is pulled by hand, it hunts, slips off the subject into soft blur and is found again late; out-of-focus shoulders, backpacks, railings and raised phones cross the foreground. Each shot has ONE clear motivated movement and every shot uses a DIFFERENT movement: push-in, arc, lateral drift, tilt up, pull-back, low tracking. Sequence of 10 shots joined by hard cuts.

PLACE: tourist viewpoints of Rio de Janeiro at golden hour: a mountain-top viewing deck with a railing high above the city, a cable car cabin crossing between two granite peaks, and the beachfront promenade with its black-and-white wave-pattern stone pavement. Behind everything, always soft and hazy: the bay, the rounded Sugarloaf rock, the long beaches, the green mountains. A warm family-friendly travel documentary. The people are families and foreign tourists of many origins, European, North American, Asian, African, Latin American, all ages, fully dressed in ordinary travel clothes: T-shirts, shirts, shorts, sun hats, sneakers, small backpacks, cameras around their necks. Everyone is happy, relaxed, amazed by the view.

SHOT 1, 0-3s: very low angle on the viewing deck: sneakers and sandals of a family walking to the railing, a small backpack swinging, long golden shadows; camera tracking low beside them.
SHOT 2, 3-6s: over the shoulder of a tall sunburnt tourist in a sun hat as he lifts an old film camera to his eye; beyond him the bay and the Sugarloaf completely out of focus; focus racks from the camera to the view.
SHOT 3, 6-9s: a family of four, parents and two young kids in T-shirts and caps, squeeze together at the railing for a photo, the father's arm stretched out with the phone; seen from behind the phone, their laughing faces sharp on the screen and blurred in reality; slow push-in.
SHOT 4, 9-12s: close on a grandmother's hands carefully holding a phone with both hands to photograph her family, her gold bracelet catching the sun; tilt up to her proud smile.
SHOT 5, 12-15s: inside the cable car cabin, faces of tourists pressed toward the window, reflections of the mountains sliding across the glass, a child on a father's shoulders pointing at the view with an open mouth; handheld arc through the cabin.
SHOT 6, 15-18s: a young couple of backpackers kiss on the cheek for a selfie, wind throwing her hair across the lens; shot through the gap between two other tourists; focus slipping.
SHOT 7, 18-21s: on the wave-pattern promenade, low angle: a group of friends jumps in the air at the same time for a photo, frozen at the top of the jump in slow motion, palm trees and sea behind; camera on the ground tilting up.
SHOT 8, 21-24s…
````

**Prompt gambar (character sheet)** · gpt_image_2_6
````text
Photorealistic character reference sheet of ONE single original fictional character, the same man repeated in six views on one clean sheet. He is an adult Black Brazilian man from Rio de Janeiro, clearly 21 years old, unmistakably a grown adult: defined jawline, adult facial bone structure, a thin trimmed moustache and light stubble along the chin, adult neck and shoulders. Slim, wiry, athletic build from walking hills all day, about 1.78 m, long limbs, relaxed confident posture with a slight streetwise swagger. Deep brown skin with real texture: visible pores, slight sheen on forehead and nose, tiny scar crossing the left eyebrow, natural uneven skin tone, no retouching, no makeup. Dark brown eyes, sharp and alert, a hint of a half-smile, expression warm but guarded. Hair: very short tight fade on the sides, the short cropped top bleached to a slightly yellowed platinum blond with dark roots showing, crisp barber-cut hairline. One thin plain silver chain on the neck. 

Wardrobe, identical in every view: a plain off-white sleeveless cotton tank top, slightly worn and soft, no print; plain dark navy knee-length swim-style shorts, no stripes, no print; plain black rubber flip-flops; a small plain black nylon crossbody bag worn across the chest. Absolutely no logos, no brand marks, no crests, no numbers, no text on any garment or object.

Layout on a seamless light warm-grey studio backdrop, evenly spaced, nothing overlapping: on the left two thirds, four full-body standing views head to toe at the same scale and same height, in this order: front view, three-quarter view, side profile view, back view. On the right third, two large head-and-shoulders portraits stacked: front-facing portrait on top, left profile portrait below. Same face, same hair, same body proportions, same clothes and same accessories in all six views. Feet fully visible and resting on the floor with a soft natural contact shadow.

Light: large soft diffused overhead daylight source, neutral white balance, gentle shadow under chin and arms, no coloured light, no rim glow, no fake fill. Shot like a real casting photo session on an ARRI Alexa with a spherical 50mm prime, natural colour, true skin t…
````

**Prompt gambar (location)** · gpt_image_2_6
````text
Cinematic film cover, 16:9, photorealistic, for an original short film. Use the attached character sheet ONLY as identity reference for the man: same face, same very dark deep-brown skin, same short bleached platinum hair with fade, same thin silver chain, same clean off-white tank top, navy shorts and small black crossbody bag. He is an adult man, 21 years old. Do not copy the sheet layout or its grey studio background; create a new real scene.

Scene: early morning on a hillside favela in Rio de Janeiro, seen from high up. The man stands in the right third of the frame on a narrow concrete stairway between colourful, well-kept brick and painted houses, shot from a low three-quarter front angle, waist-up, his body turned slightly toward the view, face in soft warm side light. He looks out over the city with a calm, hopeful, kind half-smile and bright gentle eyes, the look of someone who believes today is his day. Behind and below him the hillside of stacked houses falls away to the bay: blurred rooftops, water tanks, a tangle of overhead wires, then far below a soft out-of-focus strip of beach, sea and rounded green mountains in morning haze. Above his head, crossing the alley from one house to another, a single sagging string of small Christmas lights, switched off in the daylight, a few bulbs catching the sun. A handful of tiny distant figures on rooftops and stairways, softly blurred, a kite high in the sky.

Title typography, the only text in the image: the words NOT A CHRISTMAS MOVIE in bold, tall, condensed uppercase sans-serif letters, off-white, perfectly spelled, set flat in the left half of the frame over the hazy sky and city, stacked on three lines reading NOT A / CHRISTMAS / MOVIE, left-aligned, clean sharp edges, generous margins, no outline, no glow, no drop shadow. Nothing else written anywhere.

Look: shot on ARRI Alexa with a spherical 35mm prime, shallow depth of field with the man tack sharp and the city falling into soft blur, real early-morning sun low from the left, natural light only, warm highlights, lifted milky blacks, open bright image, slightly desaturated palette of terracotta, ochre, faded blue and sea green, authentic dark skin t…
````
