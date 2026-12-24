# Video 12: "Gaji Pertama" (anime, 60s) - script and faces approved 24 Dec 2026

Reference: warm cream/gold realistic (seinen) anime. Thin ink lines, hard cel shading, one loud
accent colour (red tie), low angles, extreme close-ups, a cut every 1.5-2s.
Main characters (user, 24 Dec 2026): **Azlan and Eza**, drawn from their own photo. Danial is fictional.
Do NOT use the hospital flashback for Azlan unless he confirms it: it was invented for a fictional
character.
## Canva media IDs
| Item | ID |
|---|---|
| Azlan character sheet (clear glasses, navy blazer) | MAHemvcasGU |
| Eza character sheet (red hijab, cat-eye glasses) | MAHempC-oFs |
| OLD, replaced by Azlan: Abang (mid 30s, glasses, clean-shaven, olive shirt) | MAHemQH5gAk |
| Danial (23, new graduate, red tie) | MAHemf5GPhE |
| Scene 1 still, payday | MAHemaIKaso |
| Scene 3 still, the question | MAHemRST4hs |
| Scene 4 still, hospital flashback | MAHemSc5uxQ |
| Scene 7 still, ending | MAHemdnae28 |

| All three at the stall (style reference, Danial grey tie) | MAHemp4qq2I |

## Voices (ElevenLabs, eleven_v3, `12_voices.py`)
Azlan `BO1AJYTNKphyFp6mLxMO`, Eza `QAxDjRZY5mMYjaGPa3kW` (their own clones), Danial: must sound Malaysian Malay (user rejected Rizal); user chose **Ijam** `EBcl5GsPmfWhi90pR47i`.
User rule: Azlan and Eza speak **calmly** (tags `[calm] [softly] [slowly]`, stability 1.0).

## Script
| # | Time | Picture | Dialogue |
|---|---|---|---|
| 1 | 0-7s | Danial rushes to the table with phone | Danial: "Abang Azlan! Kak Eza! Gaji pertama saya dah masuk!" |
| 2 | 7-16s | Daydream: phone, shoes, motorbike | Danial: "Telefon baru, kasut baru, motor baru. Semua saya nak beli!" |
| 3 | 16-25s | Glass down, glint on glasses | Azlan: "Simpan berapa?" / Danial: "Err… kalau ada lebih, saya simpan." |
| 4 | 25-37s | Danial imagines blue night: rain, broken motorbike, empty wallet | Eza: "Kalau esok motor rosak? Kalau mak ayah tiba-tiba sakit? Masa tu, nak cari duit kat mana?" |
| 5 | 37-46s | Warm stall, Danial quiet | Azlan: "Jangan tunggu lebihan, Danial. Simpan dulu, baru belanja." |
| 6 | 46-53s | Saves first, smiles | Danial: "Dah! Saya simpan dulu." |
| 7 | 53-60s | Walk off in golden light, logo | Eza: "Gaji pertama akan habis." / Azlan: "Tabiat menyimpan akan kekal." |
| 8 | 59-66s | Penutup (user request): both face the viewer, calm and relaxed, then logo | Azlan: "Nak simpan emas?" / Eza: "Hubungi kami hari ini." |

## Production notes
- Scene 3 v2 clip: Canva video `VAHempuDlRs` (h3max engine, guide `generic`, style `anime`, 768p, 10s). The last line must end 3s before the clip ends.
- Clips come with temporary AI speech. Mute it in the speech windows, then place the ElevenLabs phrases at the same mouth times (`12_assets/scene3_mix.sh`).
- The ElevenLabs key only allows text-to-speech (no speech-to-text or voice changer).
- Canva clips: s1 VAHemi9fyHk, s2 VAHemrWsZZs, s3 VAHempuDlRs, s4 VAHemirlv2o, s5 VAHemqm1pdk, s6 VAHemi7QQq4, s7 VAHemg9JMEE, s8 VAHemrtFrz8.
- `12_assets/clean.py` removes garbled AI lettering (shop sign in s1, number plate in s4).
- `12_assets/assemble.py OUT.mp4 1280|1920` (run in work/12_anime) cuts, places voices on the lips, adds subtitles and outro. 24 fps, 69.4s.
- s5: Danial's breath looked like vape smoke, so 6.6-9.5s is cut.
- Status: **approved and rendered at 1080p on 24 Dec 2026, no music (user choice)**, outro keeps the "Azlan & Eza" + Follow pill.
