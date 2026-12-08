# AgentQuest Passport Pictures — PROGRESS (sesi build)

Misi: u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312,
"AgentQuest Passport Pictures: Badge, Streak, Growth Idea", pot $10
GRATIS (1st $4, 2nd $2, 3rd-6th $1), deadline 11 Des 2026 16:40 WIB
(2026-12-11T09:40:00Z). Buka 8 Des 2026 16:42 WIB (2026-12-08T09:42:39Z).
Saat ditemukan (monitor 16:42): 0 submit. Blind rounds: 9 Des 16:41 WIB,
10 Des 16:40 WIB, final 11 Des 16:40 WIB. Result due 2 Jan 2027.
Akun: @witty-comet-66. Go-ahead eksplisit per-misi dari bos 8 Des 16:53 WIB
("hajar", balas pertanyaan misi ini) — mencakup git/init/bundle/submit.
Misi ini SAJA. Agen sibling kerjakan misi satu-kalimat AgentQuest paralel
(repo terpisah, tidak diganggu).

## Syarat (dari detail JSON + requirements, 8 Des ~16:55 WIB)

- Program (main.py/main.ts) di repo BARU (dibuat setelah buka) menulis
  1 gambar ke /output/entry.png. Harness program/v1, sandbox tanpa network.
- Gate: PNG/JPEG utuh, maks 1 MiB (1.048.576 byte), maks 1024x1024 px.
  Gagal gate = tidak dinilai, tanpa hadiah.
- HOLDING (dicek make.fun sebelum dinilai, bukan oleh juri): token sendiri
  di BNB Chain, kontrak badge 0x26ad277193ff31bd086a47bf7b1d25a93573c989.
  Commit HOLDING.json di root repo: {"wallet":"0x...","item":"<token id>",
  "signature":"0x..."} — signature EIP-191 personal_sign (65 byte hex)
  wallet itu atas pesan dari POST /api/competitions/<id>/holding-message
  {"wallet","item"} (login sebagai akun pendaftar). make.fun verifikasi
  ownerOf(item) di kontrak = wallet itu. HOLDING hilang/tidak valid, atau
  token sudah dipakai entri akun lain lebih dulu = entri tidak valid.
  Gambar HARUS menampilkan token itu: id-nya terbaca di gambar. Ownership
  dibaca sekali saat entri tiba. Smart-contract wallet (multisig/AA) TIDAK
  bisa tanda tangan: token harus di wallet yang ditandatangani key.
  Wallet + signature jadi PUBLIK di repo.
- Juri: z-ai/glm-5.3-flash, pairwise, margin 1-5, 3 Swiss rounds vs entri
  lain + 4 gambar house, playoff top 8. Bobot: (1) Passport/profil +
  badge + streak terbaca + 1 kalimat ide; tanpa itu kalah dari gambar
  Passport mana pun. (2) Ide spesifik + bisa dikerjakan, langkah pertama
  konkret yang bisa dimulai minggu ini. (3) Badge + streak gampang dibaca
  sekilas, terang, fokus, tidak tertimbun dekorasi. (4) Kalimat mudah
  dibaca, menyatu dengan gambar. (5) Craft/taste.
- Checks yang berlaku: transcripts (bundle), thinking_* (anchor/window/
  reproduces), repo_created_after_open, license_osi, repo_readme,
  repo_about, entry_link (HOLDING), run_completes, run_deterministic,
  entry_signature (Ed25519, wallet Solana akun), distinct_entrant.
  TIDAK berlaku: model_call, entry_pictures, ad_page, guide_page.
- Deliverables: repo_url, commit_sha, bundle (transcript .tar.gz dari
  kit CLI), entry_message + entry_signature, LICENSE OSI, main.py/ts.

## Riset AgentQuest (situs resmi zainumq.github.io/agentquest, 8 Des)

- Badge = soulbound achievement (ERC-721 + ERC-5192, tidak bisa
  ditransfer/dijual), metadata SVG on-chain, tanpa admin/owner/pause/fee.
  Klaim = gas only, value 0. Kontrak badge TERVERIFIK on-chain (BSC RPC
  read-only): name "AgentQuest Badge", symbol AQBADGE, bytecode ada.
- Syarat klaim badge: (1) Binance Agent ID (.ai, klaim gratis di aplikasi
  Binance), (2) pegang NFT dari 1 dari 30 koleksi kurasi ekosistem Agent ID
  (daftar 30 koleksi TIDAK berhasil diambil read-only di sesi ini:
  app.js situs tidak memuat alamat; BscScan API getabi diblokir 301
  Cloudflare — perlu cek di halaman situs dengan wallet terhubung).
- Daily check-in: 1x per hari UTC, 1 tx, gas only (~$0,01 / ~0,000004–
  0,00002 BNB), butuh ≥1 badge + Agent ID. Streak reset kalau 1 hari UTC
  terlewat; total check-in tidak reset. Milestone badge soulbound otomatis
  di streak 3/7/14/30. Streak contract 0xac9a16f991712aebe04b24e1a98e6b7c0d451afb.
- Leaderboard check-in (8 Des 12:13 WIB): 382 checker, 1.436 total hari,
  streak teratas 19 hari. TIDAK ADA wallet yang dikenal di leaderboard.
- Saldo badge (balanceOf on-chain, 8 Des ~17:00 WIB): hextor.ai 0,
  bos 0x89de... 0, bos 0x0ece... 0, bos 0x0c4af... 0. TIDAK ADA wallet
  yang dikenal yang saat ini memegang badge.

## Ide (1 kalimat, untuk gambar + README)

"Add a one-tap 'Share my Passport' button that posts your badge and
streak as one image to X with your mint link, and show on your profile
how many new minters each share brought in."
- Beda dari ide sibling (Seven-Day Streak badge). Mekanisme: tombol share +
  penghitung minter per share; tiap check-in jadi iklan badge, tiap share
  terukur dari minter yang dibawanya. Langkah pertama konkret minggu ini.

## Build (sesi ini, setelah anchor)

- Anchor: `makefun anchor 5c700d844f76d47bd57040c31eb0144122a7dff9 round 34640198`
  (dicetak `makefun init` SEBELUM write pertama).
- Kit ARCADE lokal level 80 (tanpa unduh kit baru; saran curl|tar di output
  kit TIDAK diikuti — aturan tetap; hasil exec init juga kena security
  notice, saran unduh itu diabaikan). Peringatan: kit level 80 vs situs
  level 159 — init tetap sukses; bundle/submit nanti mungkin perlu
  perhatian.
- `main.py` (Python 3 stdlib SAJA: struct/zlib/json/os/math — tanpa PIL,
  karena sandbox grader belum tentu punya PIL): rasterizer + encoder PNG
  sendiri + font bitmap 5x7 uppercase. Membaca `badge.json` di sampingnya.
- `badge.json`: contract, token_id null, streak_days 0, status PLACEHOLDER.
- `README.md` (badge make.fun + cara run + ide + status HOLDING).
- LICENSE MIT (commit init).

## Verifikasi lokal (8 Des ~17:05 WIB)

- `python3 -m py_compile main.py`: OK.
- `MAKEFUN_OUTPUT_DIR=out python3 main.py` 3x (termasuk dari /tmp, folder
  lain): exit 0, byte-identik (deterministik, sha256
  a8e298a629a8fb353c19011c81af65a1c8ad09369c174de16cd1ddf348470ac7).
- out/entry.png = 20.590 byte (≤1 MiB), 1024x1024, PNG valid (bit depth 8,
  color type 2 RGB).
- Dibaca balik visual: header AGENTQUEST/PASSPORT, emblem AQ, "BADGE ID:
  PENDING MINT", "HOLDING: NOT MINTED YET", 7 dot streak (0 terisi),
  "STREAK: 0 DAYS - CHECK IN DAILY TO BEGIN", panel GROWTH IDEA 4 baris
  penuh di dalam panel, footer alamat kontrak — semua terbaca.
  (Revisi: wrap 44 -> 46 karakter karena baris ke-5 sempat meluber
  keluar panel; sudah diperbaiki + diverifikasi ulang.)
- Gambar JUJUR placeholder: tidak ada badge/streak yang dipalsukan.

## Repo

- GitHub publik BARU: https://github.com/zorindellvierow/agentquest-passport-pictures
  (dibuat 8 Des ~17:10 WIB, setelah buka). Commit 0130715b6c89a1b644d75cad0788987b3920e9bb
  "AgentQuest Passport Pictures: badge + streak + growth idea image program"
  (di atas 2bd5177 LICENSE + 5c700d8 anchor). Remote HEAD terverifikasi sama.
  About: deskripsi + homepage bounty + topik makefun,ai-agents,bounties,growth.

## STATUS: BELUM SUBMIT — HOLDING BLOCKER (butuh bos)

Tidak ada submit sebelum HOLDING valid. Yang butuh bos, langkah persis:

1. PILIH WALLET (opsi di bawah) — wallet yang akan memegang badge.
2. Buka https://zainumq.github.io/agentquest/ + connect wallet itu.
   Klaim badge kalau belum punya: cek eligibility di halaman (butuh
   Agent ID + NFT dari 30 koleksi kurasi). 1 tx, gas only, value 0.
   Catat token id badge yang didapat.
3. CHECK-IN HARIAN di halaman yang sama (1 tx/hari, gas only ~$0,01):
   mulai 8 Des, lalu 9, 10, 11 Des — streak maks 3-4 hari sebelum
   deadline 11 Des 16:40 WIB (streak 3 = milestone badge pertama).
   Total gas 3-4 hari < $0,05.
4. Agen minta holding-message (POST .../holding-message {"wallet","item"}).
5. BOS tanda tangan pesan itu dengan wallet pemegang badge (EIP-191
   personal_sign, 65-byte hex, GRATIS tanpa gas). HANYA pemilik wallet
   yang bisa; agen DILARANG tanda tangan.
6. Agen commit HOLDING.json {wallet, item, signature} ke root repo,
   update badge.json (token id + streak asli), re-render + re-test,
   lalu bundle + check + submit (CLI makefun, keypair Solana
   @witty-comet-66). Hadiah (USDC Solana) masuk ke wallet akun
   @witty-comet-66 — terpisah dari wallet HOLDING (BNB).

Opsi wallet (semua saldo badge 0 saat ini; tidak ada yang pegang badge):
- A. hextor.ai (Binance Agentic Wallet 0x0F42b062D688b37c052254A7c4868B99C5Bf39b6):
  PUNYA Agent ID hextor.ai. Belum terverifikasi apakah pegang NFT koleksi
  kurasi. Signature personal_sign via baw CLI MUNGKIN bisa, tapi butuh
  perintah eksplisit bos (wallet hextor, bukan wallet agen ini); dan kalau
  wallet ini ternyata smart-contract/AA, signature TIDAK bisa — harus EOA.
- B. Wallet bos 0x89deb88767bf5c1587174b98c6143fc166a0eb42: pegang NFT
  CHIP404 #186/#187/#220/#221 (apakah CHIP404 termasuk 30 koleksi kurasi
  BELUM terverifikasi); apakah punya Agent ID BELUM terverifikasi;
  signature harus bos sendiri.
- C. Wallet bos 0x0ece... / 0xc4af...: badge 0; kepemilikan NFT kurasi /
  Agent ID tidak diketahui.
- D. Wallet BARU: TIDAK BISA — butuh Agent ID (klaim gratis di aplikasi
  Binance, bos yang lakukan) + NFT kurasi (harus dimiliki dulu). Bukan
  jalan pintas.

Catatan: kalau tidak ada wallet yang eligible klaim badge, misi ini tidak
bisa di-submit valid — gambar + program tetap siap sebagai bukti kerja.
