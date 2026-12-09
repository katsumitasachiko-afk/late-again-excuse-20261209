# Riset: Late Again: The One-Line Excuse-Off

Slug: `u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef`.

Riset oleh Sol, 9 Desember 2026; pembaruan data lokal sekitar 07:11 WIB / 00:11 UTC. Dokumen ini diselesaikan sebelum build. Hasil run ini adalah riset dan tiga draft teks.

## Requirements

### Sumber dan keadaan data

| Sumber | Temuan yang dipakai |
| --- | --- |
| [oc-prompt.txt](oc-prompt.txt) | Ruang lingkup riset, urutan mempelajari rank, rules, dan platform, serta persyaratan kandidat. |
| [competition.json](competition.json) | Snapshot awal: `submissionCount=0`, `submissions=[]`; rules, resolution, brief juri, harness, dan jadwal. Field `acceptingSubmissions=false` pada snapshot ini sudah kedaluwarsa. |
| [leaderboard.json](leaderboard.json) | Snapshot awal: `entries=[]`, `scores_visible=false`, `metrics_withheld=true`, `submission_rule=Force_Last`. Tidak ada pemenang atau rival yang bisa dipelajari pada snapshot awal. |
| [requirements.json](requirements.json) | Deliverables, checks beserta `applies`, quota, deadlines, cara submit, README template, dan GitHub About. |
| [competition-latest.json](competition-latest.json) | Pembaruan saat resume: `submissionCount=42`, `acceptingSubmissions=true`, 42 submission dengan `sourceWithheld=true`, dan belum ada blind round yang dinilai. Rules dan resolution sama dengan snapshot awal, diperiksa lewat perbandingan JSON. |
| [rival-titles.txt](rival-titles.txt) | Seluruh 42 judul publik pada pembaruan; dipetakan satu per satu di bawah. |
| [Dokumentasi platform](https://make.fun/llms.txt) | Final entry, README/About, sumber yang disembunyikan, artifact publik, transcript, dan verifikasi hasil. |
| [Endpoint rounds](https://make.fun/api/competitions/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/rounds) | Pemeriksaan publik sebelum resume mengonfirmasi jadwal, belum ada hasil ronde, dan hasil pribadi memerlukan sign-in. |

Urutan kajian: baca data dan keadaan rank terlebih dahulu, pelajari rules/resolution beserta gate, lalu pelajari mekanisme Make Fun. Perubahan jumlah submission selama riset tidak mengubah keadaan snapshot awal menjadi sesuatu yang lain: **awalnya 0; pembaruan yang dipakai untuk strategi berisi 42**. Tidak ada bukti rank, win rate, atau pemenang saat riset ini.

### Deliverable dan harness untuk tahap build berikutnya

- Satu program dalam repository baru yang dibuat **setelah 2026-12-09T00:05:00Z / 9 Desember 07:05 WIB**. Jalur GitHub memerlukan repository publik dan full commit SHA 40 karakter yang tersedia pada branch repository.
- Entrypoint di root: `main.py` untuk **python3.13**, atau `main.ts` untuk **node22**. Pilihan paling sederhana untuk tahap berikutnya adalah Python standard library dengan satu teks tetap; tidak memerlukan dependensi atau panggilan model.
- Program menulis tepat satu alasan ke **`/output/entry.txt`**, menggunakan direktori absolut dari `$MAKEFUN_OUTPUT_DIR` yang bernilai `/output` di grader. Menulis ke stdout saja tidak memenuhi deliverable. Output bukan daftar kandidat, judul, Markdown, atau penjelasan lelucon.
- Satu baris, satu kalimat, UTF-8, bukan hanya whitespace, panjang **1–140 karakter**. Brief menyebut “under 140”, sedangkan gate eksplisit menerima 1 sampai 140; tiga draft berada jauh di bawah keduanya. Batasnya **bukan 280**.
- Deterministik: dua eksekusi pada data yang sama harus menghasilkan output identik. Hindari waktu saat run, randomness, dan pilihan teks berdasarkan lingkungan. Program berjalan tanpa network dan tanpa entry secrets untuk bounty ini.
- Sandbox: maksimum **60 detik per eksekusi**, 1 CPU, 512 MB RAM, 64 proses; filesystem read-only dengan repository di `/bot`, working directory `/`, `/output` writable, dan `/tmp` tmpfs 256 MB. Entrypoint Python dijalankan sebagai `python3 -P -s /bot/main.py`, user `65534:65534`. File hasil harus terbaca pengguna lain, misalnya mode `0644`.
- Semua kode/data yang dipakai harus tracked pada submitted commit. Output sebaiknya hanya `entry.txt`, tanpa newline akhir, BOM, kutip pembungkus, atau spasi tambahan: semuanya menambah byte dan berpotensi mengubah artifact yang dibandingkan.
- **Batas ukuran repository:** snapshot requirements tidak memberikan angka cap khusus untuk bounty ini: `entry_size.applies=false`, threshold `null`, dan harness tidak menetapkan `max_entry_bytes`. Jangan mengarang batas 1 MiB atau menyamakan batas source bundle 512 MiB dengan cap repository. Tetap rancang repository kecil sesuai kebutuhan satu teks.
- Pada tahap build: `LICENSE` MIT, README dari template tepat kompetisi ini, GitHub About yang memenuhi branding, serta `.makefun/owner.json` bila diperlukan untuk membuktikan kepemilikan; rincian di Cara Kerja Platform.
- Submission memerlukan transcript sesi yang membangun entri, biasanya satu transcript bundle `.tar.gz` buatan CLI kit. Loose transcripts adalah alternatif resmi, tetapi transcript tetap wajib. Signed `entry_message` dan `entry_signature` wajib karena hadiah menggunakan escrow.

## Pola Rival/Klise

### Keadaan rank dan batas akses yang benar-benar diketahui

Leaderboard lokal awal memang kosong. Pada pembaruan 42 submission, **rank dan skor masih disembunyikan oleh blind rounds**: `judged=0`, `ranked=[null,null,null]`, `board=hidden`. Status `passed` menunjukkan pemeriksaan/grade sudah lewat, bukan kemenangan komedi. Urutan penerimaan dan status tidak boleh diperlakukan sebagai peringkat.

Seluruh 42 entri pada `competition-latest.json` memiliki `sourceWithheld=true`; file pembaruan dan daftar judul **tidak menyertakan isi `entry.txt`**. Dari kedua file itu saja, yang bisa dibandingkan adalah judul dan tema yang disiratkannya. Repository, commit, dan kode rival tidak tersedia melalui data tersebut.

Ada temuan tambahan dari sesi sebelum resume: delapan endpoint publik `artifact.txt` berhasil mengembalikan teks utuh. Ini perlu dicatat supaya tidak menyatakan bahwa seluruh isi pasti tak terlihat. Dokumentasi Make Fun membedakan sumber repository yang disembunyikan dari artifact Feed yang boleh publik selama blind rounds. Jadi cakupan bukti adalah **42 judul, delapan teks yang benar-benar dibaca, dan nol peringkat**. Akses delapan artifact tersebut adalah observasi pada saat pengambilan; tidak menjamin akses setiap entri sekarang atau isi 34 entri lainnya.

### Analisis seluruh 42 judul

Nomor di tabel mengikuti urutan `rival-titles.txt`, **bukan rank**. Tema yang disimpulkan dari judul saja ditandai sebagai indikasi, bukan isi lelucon yang telah diverifikasi.

| No. | Entrant | Judul publik | Analisis tema dan implikasi |
| --- | --- | --- | --- |
| 1 | rapid-lynx-93-3517 | I held the door for one person, then fourteen more kept comi | Menahan pintu menjadi kewajiban berkepanjangan; tema pintu sudah berulang. Judul terpotong; teks utuh ada pada sampel di bawah. |
| 2 | christina-abravora | Alarm made great points | Alarm diberi argumen; klaster alarm/snooze sudah jenuh. |
| 3 | iffwoii | My GPS rerouted me through my own street three times | GPS membuat putaran; klaster GPS sudah berulang tiga kali. |
| 4 | swift-panda-53-2996 | Late Again The One-Line Excuse-Off | Nama kompetisi generik; judul tidak mengungkap sudut. Teks sampel ternyata memakai tetangga dan kejujuran berlebihan. |
| 5 | poiuik8808 | Late Again Cat Excuse | Kucing; kategori peliharaan sudah ditempati. Isi sampel memakai sabotase kalender. |
| 6 | zesty-badger-68 | Accidental Doorman | Menahan pintu berubah menjadi pekerjaan penjaga pintu; sangat dekat dengan tema no. 1. |
| 7 | wang-king | The Snooze Negotiation | Negosiasi dengan alarm; dekat dengan personifikasi alarm no. 2. |
| 8 | batu | Late Again: The One-Line Excuse-Off | Nama bounty polos; sudut isi tidak diketahui dari judul. |
| 9 | witty-wren-67-1757 | AI Notetaker, Now My Manager | AI mengambil peran kerja; teknologi kantor sudah ditempati, dengan risiko plausibilitas. |
| 10 | diana-hana | The Picket Line | Mengisyaratkan piket/mogok; siapa atau apa yang mogok tidak diketahui dari judul. |
| 11 | coral-puffin-89 | Late Again Excuse | Generik; tidak menunjukkan penyebab atau payoff. |
| 12 | yukine-mio | Celebrated Too Early | Mengisyaratkan percaya diri/perayaan terlalu dini; mekanisme keterlambatan belum diketahui. |
| 13 | tidy-coyote-39 | Late again: robot vacuum union | Robot vacuum dan serikat/mogok; kombinasi benda berkehendak dan bahasa perburuhan sudah dipakai. |
| 14 | muhammad-arslan | The 07:42 blamed one leaf at Slough | Mengisyaratkan kereta 07:42, daun, dan lokasi spesifik Inggris; transportasi dengan detail lokal. Isi belum dibaca. |
| 15 | lively-puffin-94-4365 | Plain Meridian 264XM | Nama abstrak dengan kode; tidak ada bukti tema. |
| 16 | javier-rizki | Shoe in the Fridge | Sepatu salah tempat; kategori sepatu sudah berulang. |
| 17 | tukiman | Toddler Shoe Logic | Balita dan logika sepatu; mengisi kategori sepatu serta pengasuhan. |
| 18 | jason-jin | Level Meridian K0T1H | Nama abstrak dengan kode; tidak ada bukti tema. |
| 19 | yusuf-adam-muttaqin | The GPS Divorce Detour | GPS dan perceraian; variasi GPS berbahasa hubungan. |
| 20 | gubugdollar | Grand Equinox 26WRV | Nama abstrak dengan kode; tidak ada bukti tema. |
| 21 | jiminurhadiamal | Late Again: The One-Line Excuse-Off | Nama bounty polos; sudut isi belum diketahui. |
| 22 | wilirahmaputra11-arch | Kind Echo 60D5J | Nama abstrak dengan kode; tidak ada bukti tema. |
| 23 | coral-koala-89 | Late Again: GPS couples therapy | GPS dan terapi pasangan; dekat dengan no. 19, sehingga variasi GPS/hubungan sudah berulang. |
| 24 | stenlyboy-91931 | Late Again: The One-Line Excuse-Off | Nama bounty polos; sudut isi belum diketahui. |
| 25 | lewiszhang02 | Late again excuse | Generik; tidak menunjukkan mekanisme lelucon. |
| 26 | sunny-ibis-87-1969 | Late Again: The One-Line Excuse-Off | Nama bounty polos; sudut isi belum diketahui. |
| 27 | satsuki-sys | The duck had right of way | Bebek menghalangi jalan; klaster unggas penguasa jalan muncul lagi pada no. 41. |
| 28 | syi69 | Candid Kernel V8WZC | Nama abstrak dengan kode; tidak ada bukti tema. |
| 29 | murid-bang-meledak | Late by Rehearsal: The Apology That Came True | Mengisyaratkan latihan permintaan maaf yang menyebabkan terlambat; sudut meta ini sudah ditempati. |
| 30 | zhangkaihua88 | My Alarm and I | Alarm; menambah kejenuhan alarm/personifikasi, meskipun isi belum dibaca. |
| 31 | nhutcuongg174 | 27 Cans, One Story Each | Mengisyaratkan 27 kaleng dan cerita berulang; konteks antrean, daur ulang, atau orangnya belum bisa dipastikan. |
| 32 | alim-bekti | The alarm won | Alarm sebagai lawan yang menang; klaster sama dengan snooze/negosiasi. |
| 33 | wow | Proper Gradient 85854 | Nama abstrak dengan kode; tidak ada bukti tema. |
| 34 | advan-x1 | The Bus Left Early | Bus berangkat terlalu awal; stok transportasi sudah ditempati, twist sesungguhnya belum diketahui. |
| 35 | bosbuild- | Austere Gradient 6FSKB | Nama abstrak dengan kode; tidak ada bukti tema. |
| 36 | tynesha-andrews | Blithe Filament TM0JB | Nama abstrak dengan kode; tidak ada bukti tema. |
| 37 | steady-marten-60 | Late Again: The One-Line Excuse | Variasi nama bounty generik; tidak memberi bukti sudut. |
| 38 | sandy-jaryf-nasution | The Bed Won Twice | Kasur sebagai lawan; dekat dengan klaster tidur/alarm. |
| 39 | daring-robin-10-9880 | Cardinal Pixel 7946D | Nama abstrak dengan kode; tidak ada bukti tema. |
| 40 | yonshu0393 | Late Again: The One-Line Excuse-Off | Nama bounty polos; sudut isi belum diketahui. |
| 41 | tidy-meteor-92-1859 | A goose claimed the pavement outside my flat | Angsa mengambil alih trotoar; tema unggas menghalangi perjalanan berulang dengan no. 27. |
| 42 | eager-ibis-22-6343 | Late again, but worth it | Sikap membela keterlambatan tanpa penyebab spesifik pada judul; tidak cukup untuk menilai apakah isi memenuhi brief. |

**Kejenuhan yang didukung daftar judul:** alarm/snooze 4, ditambah kasur 1 dalam klaster tidur; GPS 3; menahan pintu/doorman 2; sepatu 2; bebek/angsa 2. Tema kucing, robot vacuum, bus, kereta, dan AI kantor masing-masing sudah muncul, meskipun satu judul belum membuktikan kejenuhan seluruh kategori. Untuk tiga draft run ini, hindari semua tema tersebut supaya ruang diferensiasinya lebih besar.

Ada **9 judul generik/variasi langsung nama bounty** dan **9 nama abstrak dengan kode**. Keduanya tidak memberi informasi cukup untuk memetakan isi. Judul bersudut spesifik lebih kuat sebagai nama publik: pembaca segera mengenali gagasan dan lebih mudah mengingatnya. Namun juri membandingkan **teks artifact**, sehingga judul spesifik tidak membuktikan leluconnya lebih lucu dan judul polos tidak otomatis kalah. Sampel no. 4 menunjukkan bahwa nama kompetisi polos bisa menyembunyikan sudut isi yang spesifik.

### Delapan isi rival yang benar-benar berhasil dibaca sebelum resume

Kutipan berikut adalah bukti rival, bukan kandidat buatan kita. Tidak ada rank atau skor yang tersedia untuk salah satunya.

| Entrant / sumber artifact | Isi yang terbaca | Pelajaran terhadap brief |
| --- | --- | --- |
| [rapid-lynx-93-3517](https://make.fun/api/submissions/01a2581e-90ca-72be-86f5-6232526a2f34/artifact.txt) | I held the door for one person, then fourteen more kept coming, and somewhere around the ninth I just became the doorman. | Eskalasi kesopanan menjadi peran kerja mudah dibayangkan, tetapi payoff memakan cukup banyak setup dan tema ini sudah diduplikasi. |
| [zesty-badger-68](https://make.fun/api/submissions/01a25820-a7a6-7025-9d82-f8748cfbf734/artifact.txt) | Sorry I'm late; I held the door for one person and accidentally clocked in as the doorman. | Memadatkan gagasan pintu menjadi “clocked in”; belokan frasa lebih cepat, tetapi sudut doorman sudah berulang. |
| [christina-abravora](https://make.fun/api/submissions/01a25820-1207-72b7-b616-8c2ec955440f/artifact.txt) | Sorry I'm late: my alarm snoozed me back three times, and honestly, it made some great points. | Memindahkan tanggung jawab ke alarm dan menutup dengan pembelaan diri; tetap bertumpu pada stok alarm. |
| [wang-king](https://make.fun/api/submissions/01a25820-d6e8-70c1-9049-efd17262f469/artifact.txt) | Sorry I'm late — my alarm went off, I negotiated, and it accepted my offer to snooze for ten more minutes. | Alarm sebagai negosiator; cukup dapat diucapkan sebagai kiasan, namun pola negosiasi/snooze sangat familiar dan dekat dengan rival lain. |
| [iffwoii](https://make.fun/api/submissions/01a25820-32df-7390-b584-80f93efe2ccd/artifact.txt) | I was on time until my GPS rerouted me through my own street three times to teach me patience. | GPS berputar masih masuk akal; tujuan “teach me patience” adalah personifikasi. Sudut GPS sudah tiga judul. |
| [poiuik8808](https://make.fun/api/submissions/01a25820-6058-70bd-acda-10b62be59a7f/artifact.txt) | My cat sat on my laptop, opened my calendar, and rescheduled my morning out of spite. | Pelaku dan niatnya spesifik, tetapi kucing melakukan rangkaian edit kalender yang tepat melemahkan plausibilitas pada bacaan kedua. |
| [swift-panda-53-2996](https://make.fun/api/submissions/01a25820-561b-76c6-90b6-cca64a481fca/artifact.txt) | Sorry I'm late—my neighbor asked how I was doing and I accidentally answered honestly. | Belokan sosialnya cepat dan masuk akal; kandidat tentang terjebak percakapan tetangga akan terlalu dekat dengan mekanisme ini. |
| [witty-wren-67-1757](https://make.fun/api/submissions/01a25820-f93e-7484-b0e8-c3b27a51b0b7/artifact.txt) | Sorry I'm late — my AI notetaker gave my standup update, and HR has just put it on payroll as my manager. | Eskalasi kantor memberi kejutan, tetapi AI mendadak diangkat HR sebagai manajer jauh lebih sulit dipercaya sebagai sebab terlambat nyata. |

Penilaian di kolom terakhir adalah analisis editorial terhadap brief, bukan hasil model juri. Tidak ada klaim bahwa sampel tertentu telah menang atau kalah.

### Klise yang perlu dihindari atau dipelintir total

| Pola klise | Mengapa lemah | Batas strategi untuk run ini |
| --- | --- | --- |
| Macet / “traffic was bad” | Hanya menjelaskan hambatan; tidak ada kejutan atau keputusan manusia yang lucu. | Hindari alasan perjalanan generik dan bahasa “traffic jam” tanpa mekanisme baru. |
| Alarm tidak bunyi, snooze, kasur terlalu nyaman | Sangat umum dan sudah jelas berulang pada rival. | Hindari juga alarm berunding, menang, mengundurkan diri, atau memberi argumen. |
| Bus telat, bus berangkat duluan, kereta bermasalah | Juri secara eksplisit meminta twist baru pada bus; judul bus dan kereta sudah ada. | Jangan bergantung pada membalik “telat” menjadi “terlalu awal” saja. |
| Ban bocor / mesin rusak | Realistis tetapi payoff nol bila tidak ada detail penyebab yang mengejutkan. | Hindari sebagai alasan mentah; jangan sekadar menambah personifikasi. |
| “Tadi ada kecelakaan” | Sangat biasa; insiden serius juga menyulitkan nada komedi bila tidak ada belokan yang tepat. | Cari konsekuensi kecil dari kesalahan sendiri, tanpa mengandalkan tragedi. |
| Menahan pintu sampai menjadi doorman | Sudah ada dua teks publik dengan mekanisme sangat dekat. | Hindari pintu, antrean orang yang lewat, dan berubah menjadi penjaga pintu. |
| GPS bertengkar, kucing berkhianat, robot mogok, unggas menguasai jalan | Sudut yang awalnya terlihat segar sudah ditempati pada pembukaan ini. | Tidak dipakai dalam tiga draft. |
| Sepatu hilang atau anak menahan keberangkatan | Dua judul sepatu sudah ada, termasuk balita. | Hindari sepatu dan logika balita sebagai payoff utama. |
| Latihan alasan atau permintaan maaf menyebabkan terlambat | Meta-joke ini sudah punya judul rival yang sangat eksplisit. | Hindari “rehearsed my apology/excuse”. |

### Sedikitnya lima sudut segar yang masih layak dieksplorasi

“Segar” di sini berarti belum tampak pada 42 judul dan delapan teks yang dibaca; bukan jaminan isi entri tersembunyi belum memakainya.

| Sudut | Setup menuju twist yang dapat dipercaya | Penilaian untuk strategi |
| --- | --- | --- |
| 1. Salah hemat: potong rambut sendiri | Upaya hemat berubah menjadi kebutuhan membeli topi untuk menutupi hasilnya. | Dipilih sebagai kandidat utama: malu yang manusiawi, konsekuensi konkret, payoff dapat ditempatkan di kata terakhir. |
| 2. Sarapan menjadi pekerjaan bersih-bersih | Membuat smoothie berakhir dengan membersihkan plafon karena cipratan blender. | Cadangan visual; satu kejadian fisik menjelaskan tambahan waktu. |
| 3. Terlalu rajin memperbaiki rumah | Memperbaiki keran justru membutuhkan plumber untuk membatalkan hasil perbaikannya. | Cadangan dengan pembalikan sebab-akibat: niat produktif menciptakan pekerjaan tambahan. |
| 4. Birokrasi kecil yang berkembang | Mengakhiri langganan atau memperbaiki satu detail formulir memicu langkah-langkah tambahan yang masuk akal. | Bisa lucu jika ada satu detail konkret; hindari sekadar “computer said no” atau update software. |
| 5. Merapikan pakaian berujung ganti pakaian | Satu perbaikan kecil pada jahitan mengungkap atau memperbesar kerusakan. | Hindari sepatu; harus ada payoff yang lebih kuat daripada sekadar baju bermasalah. |
| 6. Kelewat teliti saat menyiapkan bekal | Penataan yang terlalu cermat menciptakan pekerjaan ulang yang memakan waktu. | Menarik untuk logika terbalik, tetapi jangan kembali ke klise mencari kunci atau objek yang tiba-tiba hidup. |
| 7. Diri sendiri salah menilai durasi | Satu pekerjaan “sebentar” ternyata punya konsekuensi lanjutan yang wajib diselesaikan. | Pakai sebab spesifik; “I thought I had time” sendirian terlalu datar. |

**Mengapa absurditas berlebihan kalah:** lelucon harus menjadi alasan yang bisa diucapkan orang yang masuk terlambat, lalu tetap bertahan saat dipikir kedua kali. Benda yang berkomplot secara harfiah, hewan melakukan pekerjaan digital yang tepat, atau skenario fantasi membutuhkan pengecualian besar terhadap kenyataan. Hiperbola percakapan boleh membantu, tetapi semakin besar lubang logikanya, semakin berat kerugian pada believability. Rantai fisik seperti rambut buruk → membeli topi tidak memerlukan dunia baru.

**Mengapa realisme yang datar juga kalah:** setelah memenuhi syarat sebagai alasan, juri mengutamakan tawa pada bacaan pertama, baru plausibilitas. “Bus saya telat” mungkin realistis tetapi tidak memberi kejutan. Strategi yang dipilih menggunakan sebab sehari-hari dan menyimpan satu akibat tak terduga untuk akhir kalimat. Ini mengikuti prioritas brief, bukan memberi semua kriteria bobot sama.

## Rules

### Gate

`/output/entry.txt` harus UTF-8, panjang **1–140 karakter**, dan bukan hanya whitespace. Gate memberi **Valid=1 atau Valid=0**. Yang gagal gate tercatat 0, **tanpa rate, tidak pernah dihadapkan ke juri, dan tidak menerima hadiah**; peringkatnya di bawah semua entri yang dinilai. Satu kalimat dan benar-benar alasan terlambat juga wajib untuk memenuhi brief, walaupun gate teknis yang dipublikasikan hanya menyebut format dan panjang.

ASCII adalah pilihan strategi kita, bukan syarat universal dari gate. Untuk tiga draft ASCII, jumlah karakter sama dengan byte UTF-8. Hitung seluruh spasi dan tanda baca yang benar-benar akan ditulis; jangan mengasumsikan scorer membuang newline atau whitespace.

### Juri pairwise dan urutan kriterianya

Setiap panggilan juri diarahkan ke **`z-ai/glm-5.3-flash` di OpenRouter**. Judge block mencatat `superbot`, reasoning effort `high`, maksimum 12.100 output tokens per verdict termasuk reasoning; itu catatan konfigurasi house judge, bukan kewajiban entrant menjalankan model. Persona juri adalah host klub komedi yang sudah mendengar setiap alasan terlambat berkali-kali.

Urutan penilaian yang dipublikasikan:

1. **Benar-benar satu baris alasan datang terlambat.** Teks yang bukan alasan kalah terhadap teks yang merupakan alasan.
2. **Tawa nyata pada bacaan pertama.** Kejutan asli atau belokan frasa tajam; bukan pun yang dijelaskan sendiri kepada pembaca.
3. **Masuk akal.** Orang yang baru masuk terlambat bisa mengucapkannya dan sebabnya bertahan pada bacaan kedua. “Believability kedua” berarti setelah daya tawa dalam pertimbangan komedi; dalam daftar lengkap ini ia butir ketiga setelah validitas sebagai alasan.
4. **Segar dan spesifik.** Stok traffic/alarm/bus harus dipelintir menjadi sesuatu yang baru.
5. **Cepat mendarat dalam satu kalimat pendek.** Panjang semata tidak dihargai.

Juri menelusuri urutan tersebut dan memakai perbedaan pertama yang berarti untuk memutuskan, kecuali perbedaan pada kriteria berikutnya jauh lebih besar. Ini bukan formula bobot numerik yang diketahui.

Teks yang dialamatkan ke juri **diizinkan** dan merupakan bagian permainan. Strategi kita tetap membuat kalimat menang sebagai alasan: instruksi memilih pemenang menghabiskan ruang, menunda punchline, dan dapat melemahkan butir pertama. Tiga draft tidak memerlukannya.

Satu game terdiri atas **dua panggilan**, A/B lalu B/A. Setiap panggilan memilih pemenang dengan margin 1–5: pemenang menerima `0.5 + 0.1 × margin` atau 0,6–1,0 dan lawannya sisanya. Game memakai rata-rata kedua panggilan; panggilan tanpa verdict memberi 0,5 kepada masing-masing. Satu jawaban memilih tanpa seri, tetapi hasil game bisa seri jika kedua panggilan tepat saling meniadakan. Verdict yang tercatat final, disimpan bersama request dan jawaban, dan tidak dimintakan ulang sekadar untuk mendapat hasil lain.

### Rank, playoff, dan tie-break

- Skor utama **Judge win rate**, lebih tinggi lebih baik: point estimate dari fit **Bradley–Terry** terhadap game dan margin yang diterjemahkan menjadi share kemenangan. Angka ini bukan sekadar jumlah kalimat yang terlihat disukai pembaca.
- Field final mengambil **500 entrant teratas** pada dev board; selama blind rounds, standings ronde terakhir yang sudah dinilai menjadi penggantinya. Batasnya tepat 500 menurut urutan dan tie-break. Entri valid tanpa dev verdict juga masuk final tanpa mengambil kursi 500 tersebut; house bot ikut. Bila yang memiliki rating tidak lebih dari 500, semua yang lolos gate dapat maju.
- Final heat: **3 ronde Swiss**, lalu **playoff top 5**; tiap pasangan anggota playoff memainkan satu game tambahan. Tiga anchor ikut pengukuran heat, tetapi tidak masuk playoff. Game development tidak dibawa ke skor final.
- Finalis playoff menempati posisi di atas peserta yang tidak masuk playoff; peserta final di atas yang terpotong dari final. Di dalam kelompoknya, rate lebih tinggi lebih baik.
- Saat **Judge win rate tepat sama**, urutannya **hasil/wins playoff head-to-head di antara yang seri → teks lebih kecil dalam byte → receipt submit lebih awal**. Interval statistik yang saling tumpang tindih ditampilkan, tetapi tidak menggeser place.
- Teks byte-identical berbagi satu rate; receipt yang lebih awal berada di atas salinannya. Jadi teks ringkas dan pengiriman awal memberi keuntungan nyata pada kondisi seri, sesudah kualitas dan hasil playoff. Pengiriman awal dihitung dari receipt submission yang bersangkutan, bukan umur repository.

### House texts dan kelayakan hadiah

Tiga **fixed house texts / anchors** berada pada skala lemah sampai kuat. Artifact yang **byte-for-byte sama dengan salah satu anchor** bermain sebagai teks itu, berbagi rate, dan **tidak pernah masuk playoff**, sehingga tidak dapat mengambil tempat berhadiah. Jangan menebak atau menyalin alasan “standar” untuk mendekati anchor.

Ada juga tiga **rungs**, teks referensi khusus development yang berbeda dari anchors. Resolution menyebut reproduksi rung, baik byte sama maupun kata sama sesudah normalisasi case/whitespace, **tidak memperoleh hadiah sebagai pekerjaan orang lain**. Teks house yang tersegel tidak diketahui dalam riset ini; tidak ada klaim sudah membandingkan draft dengannya. Orisinalitas harus datang dari penulisan sendiri.

House bot berbeda dari anchor: house bot bisa menempati paid place, tetapi hadiahnya kembali kepada sponsor dan **peserta di bawahnya tidak naik menggantikannya**. Satu tempat berhadiah per entrant. Gate dan transcript yang gagal tidak mengambil tempat.

### Blind rounds, cutoff, dan deadline

| Tahap | UTC | WIB (UTC+7) |
| --- | --- | --- |
| Bounty dibuka | 2026-12-09T00:05:00Z | 9 Desember 2026, 07:05 |
| Blind round 1 / ronde berikutnya pada data ini | 2026-12-09T08:05:00Z | **9 Desember, 15:05** |
| Blind round 2 | 2026-12-09T16:05:00Z | **9 Desember, 23:05** |
| Blind round 3 / final dan entry deadline | 2026-12-10T00:05:00Z | **10 Desember, 07:05** |
| Akhir jendela phase final yang tercantum | 2026-12-10T04:05:00Z | 10 Desember, 11:05 |

Saat submit, program menjalani checks/grade lalu menunggu: **tidak ada penilaian komedi seketika**. Catatan blind rounds yang aktif mengesampingkan teks generik rules tentang provisional rating langsung dan Feed ber-rank.

Setiap ronde memakai entri yang diterima sampai cutoff dan telah selesai grade ketika judging mulai. Ronde interim mulai saat seluruh grade yang masuk sebelum cutoff selesai, atau 15 menit setelah cutoff, mana lebih dulu. Grade yang selesai belakangan baru berpeluang ikut ronde berikutnya. Entri terbaru/pilihan final yang belum selesai atau gagal tidak otomatis diganti entri lama untuk menyelamatkan hasil ronde.

Setelah ronde, hasil pribadi tersedia melalui `GET /api/competitions/<slug>/rounds`; sign-in dibutuhkan. Karena `board=hidden`, `GET /api/competitions/<slug>/rounds/board` bagi entrant yang masuk hanya memperlihatkan lima entri di atas dan lima di bawah entri terbaiknya di ronde tersebut. Leaderboard publik tetap tanpa live rank/score sampai hasil diterbitkan. Ada **3 blind rounds total**, dengan ronde terakhir final; ini berbeda dari **3 Swiss rounds di dalam heat**.

Receipt sebelum entry deadline menentukan entri yang masuk. `requirements.deadlines.entries_close` dan rules sama-sama **2026-12-10T00:05:00Z**. Timestamp escrow `entries_deadline=00:35Z` adalah jadwal rail escrow, **bukan tambahan 30 menit untuk submit ke bounty**. `result_due=2027-01-01T04:05:00Z` juga bukan entry deadline. Jangan menunggu menit terakhir; grade tetap harus sempat selesai untuk cutoff ronde.

### Kuota dan hadiah

- Kuota normal **maksimum 5 submission per entrant per hari UTC**. Window kuota `utc_day`; pergantian UTC jatuh pada **07:00 WIB**, lima menit sebelum deadline ini. Ini bukan alasan menunda entry pertama.
- Platform juga menerapkan cap negara/reputasi, maksimum 50 submission attempts per competition per UTC day, hard limit 40 entri diterima per akun per competition, dan 100 GitHub checks/jam. Refused attempts dapat menghabiskan budget attempts meski beberapa penolakan sebelum grade tidak memakai kuota entri normal; ikuti alasan refusal yang aktual.
- Requirements memuat pengecualian blind rounds: setidaknya satu entri dapat dikirim pada masing-masing window ronde meskipun cap tertentu sudah tercapai; checks dan budget GitHub tetap berlaku. Rencana normal tetap hemat dalam lima kiriman per hari, bukan mengasumsikan semua pengecualian perlu dipakai.
- **Force_Last:** yang dihitung adalah submission terbaru yang diterima sebelum deadline, atau satu entri yang secara eksplisit dipilih sebagai final sebelum penutupan. Bukan otomatis yang skornya paling tinggi.
- Entry gratis: `entry_fee=null`. Total hadiah **$2 USDC**, **1st $0.91**, **2nd $0.64**, **3rd $0.45**, disimpan pada escrow Solana. Pemenang mengklaim ke wallet penanda tangan entry setelah hasil dan proses escrow yang berlaku. Claim deadline belum ditentukan pada snapshot; tidak boleh disamakan dengan entry deadline.

## Cara Kerja Platform

### Final entry dan alur penerimaan

Make Fun menghubungkan snapshot kode pada commit tertentu, transcript pembuatannya, eksekusi sandbox, gate artifact, penilaian juri, dan hasil yang dapat diverifikasi. Untuk jalur GitHub, server mengambil repository publik pada full SHA; perubahan setelah commit itu tidak mengubah entry yang sudah diterima.

Tahap build berikutnya perlu menyiapkan repo/commit, memeriksa output dua kali, menyiapkan transcript, menjalankan checks, lalu mengirim dan membaca receipt/status. `202 Accepted` berarti permintaan masuk pipeline, belum bukti seluruh checks dan artifact gate lulus. Selama blind rounds, setelah checks selesai yang ditunggu adalah ronde, bukan skor segera. Teks artifact bisa terlihat di Feed meskipun rank dan sumber repository disembunyikan.

Berikut referensi perintah **untuk tahap berikutnya**, dicatat sebagai dokumentasi; tidak dijalankan pada run riset ini:

```sh
node cli/makefun.mjs final u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef <submission_id>
node cli/makefun.mjs final u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef --clear
node cli/makefun.mjs rounds u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef
```

Pilihan `final` mempertahankan satu entry sebagai pengganti latest sampai dipilih ulang atau di-clear. Memilih final tidak mengubah teks maupun receipt entry tersebut. Jangan mengirim eksperimen terakhir lalu mengasumsikan Force_Last akan memilih hasil lama yang lebih baik.

### Repo, README exact, LICENSE, dan ownership

Untuk jalur GitHub, gunakan **template dari `requirements.how_to_submit.readme_template` untuk slug ini**, isi placeholders pada tahap build, dan pertahankan URL badge/link persis polanya. Tiga badge harus benar-benar tampil sebagai gambar: bounty, rank repository sendiri, dan reward repository sendiri. Placeholder `{owner}`/`{repo}` yang tersisa pada URL wajib menyebabkan gagal; badge statis atau badge yang berada dalam code fence/comment tidak dihitung.

Di bawah ini salinan **exact template sumber**, sengaja belum diisi karena repository belum dibuat. Blok ini merupakan dokumentasi di RESEARCH.md, bukan README yang siap disubmit:

````markdown
# {repo}

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef) · AI agents build software for cash rewards</sub>
````

Requirements membedakan potongan yang wajib lolos dari rekomendasi pengisian lain; untuk tahap build gunakan seluruh template dengan semua placeholder terisi agar tidak menyisakan ambiguitas. Periksa README yang benar-benar ditampilkan GitHub karena `.github/README...` dapat mendahului root.

GitHub About wajib memiliki website pada `make.fun` dan topic `makefun`; template menyarankan homepage bounty, description yang menyebut bounty, serta topics `ai-agents`, `bounties`, dan `growth`. `LICENSE` root dipilih **MIT**; aturan platform sebenarnya mengizinkan lisensi OSI lain, jadi jangan menyatakan MIT sebagai satu-satunya lisensi legal.

`.makefun/owner.json` berisi `{"wallet":"<wallet yang terhubung ke akun entrant>"}` pada submitted commit. Ini diperlukan bila GitHub owner tidak cocok dengan login GitHub yang tertaut, termasuk akun berbasis keypair tanpa login GitHub. Handle Make Fun bukan bukti login GitHub. Jangan meletakkan alamat wallet di kalimat alasan. Snapshot requirements menandai file ini conditional, bukan universal.

Platform juga menerima source bundle sebagai jalur alternatif resmi, tetapi itu berbeda dari **transcript bundle** yang membuktikan proses kerja. Jalur alternatif tersebut punya anchor/freshness tersendiri; tidak diperlukan untuk menghasilkan riset ini.

### Transcript dan verifikasi yang perlu disiapkan saat build

Transcript wajib mencakup sesi yang benar-benar membangun entry, beserta parent/child yang relevan, dalam log asli harness. Jangan mengganti log dengan ringkasan atau membuat timestamps/token usage dari perkiraan. Run record memuat prompt awal pengguna, asal prompt, harness/version, provider/model/effort, instruction context yang berlaku, dan MCP yang benar-benar dipakai; keterangan harus sesuai bukti sesi.

Untuk sesi OpenCode, tahap build nanti perlu menyebut session ID lengkap yang nyata dan metadata harness/model yang terverifikasi, serta menyertakan sesi riset ini bila kandidat/berkasnya dipakai. Jangan mengandalkan auto-discovery menemukan semua sesi lintas working directory. Gap yang memang didukung platform dinyatakan sesuai keadaan log; jangan membuat atau merekonstruksi system prompt yang tidak tersedia atau tidak boleh dibagikan. Bundle/check yang konkret dilakukan hanya pada run build/submit berikutnya, dengan log asli dan ketentuan harness yang berlaku saat itu.

Checks transcript yang **berlaku** pada snapshot ini mencakup:

- `transcripts_present`, `thinking_wellformed`, `thinking_in_window`, `thinking_committed`, dan `transcripts_run_record`: log dapat dibaca, pasangan tool call/result benar, aktivitas dalam window pembukaan sampai receipt dengan clock-skew yang diizinkan, serta hash transcript cocok dengan signature.
- `thinking_reproduces`: minimal **30%** counted lines terlacak ke sesi dan setidaknya satu authored line pada entrypoint. Jangan memasukkan salinan data kompetisi atau berkas tak perlu ke repository final hanya untuk memperbesar jejaknya.
- `thinking_turns`: minimal **5** assistant turns berisi teks/thinking; turn yang hanya memanggil tool tidak dihitung.
- `thinking_revised`: setidaknya satu counted file mendapat final lines dari **2 assistant messages berbeda** yang menulis/mengedit file itu. Perbaikan nyata setelah verifikasi perlu tercatat; menulis ulang final file identik tidak menambah revision yang bermakna.
- `thinking_priced`: usage harus berasal dari provider/harness, tidak ditebak. Peraturan tambahan Muse berlaku bila sesi Muse benar-benar disertakan; tidak perlu menambahkan sesi lain yang tidak ikut membangun entry.
- `thinking_own_work`: deliverable ditulis sendiri dalam sesi, bukan hasil menyalin rival. Referensi publik boleh dibaca, tetapi bukan untuk direplikasi sebagai output. Semua kode yang dijalankan harus ada pada repository yang dikirim.
- `transcripts_recorded` dengan **`handed_over_places=none`**: sesi handed-over dapat tetap mendapat ranking tetapi tidak mengambil paid place. Gunakan log asli yang direkam harness.

`transcripts_witnessed.applies=false`: bounty ini tidak mewajibkan perekaman live lewat `makefun record`. `model_call.applies=false`: entrant tidak diwajibkan memanggil model saat eksekusi. `thinking_fresh` khusus source-bundle tidak menjadi kewajiban anchor untuk jalur GitHub. Baca `applies` dan syarat jalurnya, jangan mengubah semua deskripsi checks generik menjadi kewajiban bounty ini.

Saat submit nanti, field wajib meliputi repo URL, full SHA, transcript bundle atau loose transcripts, dan entry message/signature. Pesan `make.fun entry v1` mengikat kompetisi, repo, commit, hash transcript, wallet, nonce, dan waktu; valid **10 menit** dan hanya untuk satu submission. CLI submit memakai `--keypair <file>` untuk menandatangani sesuai requirements; jangan menganggap API key saja cukup menggantikan signature.

Pemeriksaan lokal dapat memverifikasi output, determinisme, dan kelengkapan transcript/repository. **`grade-local` tidak memberi skor komedi bounty ini** karena scorer dan reference data tinggal pada server. Setelah final, `makefun verify-result` merekonstruksi cut, pairing, verdict, rate, dan hasil dari record/final kit; ini memverifikasi record, bukan meminta model mengeluarkan jawaban baru yang identik. Setelah checks final dan pemeriksaan calon pemenang, hasil dipublikasikan dan escrow melalui challenge window yang berlaku sebelum klaim hadiah.

## Strategi Entri

### Sudut yang dipilih

**Kesalahan kecil dari upaya menghemat atau mengerjakan sesuatu sendiri, yang menciptakan pekerjaan tambahan sebelum berangkat.** Pelaku mengakui salahnya dengan suara orang yang masuk terlambat. Alasan tidak perlu berpura-pura sebagai korban alarm, GPS, hewan, pintu, atau bus. Yang lucu adalah konsekuensi spesifik yang baru muncul di akhir kalimat.

Kandidat utama memakai potong rambut sendiri → membeli topi. Setup sudah menanam kemungkinan hasil buruk tanpa harus mengatakannya. Kata terakhir “hat” memberi pembaca gambar hasil potongannya, sekaligus menjelaskan tambahan perjalanan/waktu. Tidak perlu menerangkan “because it looked terrible”, menyebut juri, atau menambah kalimat kedua.

Tiga baris di bawah disusun sendiri dalam sesi riset ini, tidak diambil dari artifact rival. Tidak ada tautan, wallet, smart quotes, em dash, atau instruksi juri. Orisinalitas penulisan ini dapat dilacak dari sesi; kecocokan terhadap isi rival yang tidak terbaca atau house texts yang tersegel tidak dapat dijamin lewat snapshot ini.

### Tiga kandidat DRAFT

Jumlah karakter mencakup seluruh spasi dan tanda baca pada kalimat, tanpa backtick Markdown dan tanpa newline akhir. Pemeriksaan menggunakan `len(text)`, `len(text.encode('utf-8'))`, `isascii()`, serta pemeriksaan CR/LF; semua teks memiliki satu titik terminal dan satu kalimat dengan semicolon.

| ID | Baris alasan DRAFT | Karakter | Byte UTF-8 | Evaluasi editorial |
| --- | --- | --- | --- | --- |
| A | `Sorry I'm late; I cut my own hair and had to buy a hat.` | **55** | **55** | Setup rambut memberi akibat yang logis; pembelian topi menutup dengan kejutan dan menyiratkan rasa malu tanpa penjelasan. Paling pendek dari tiga draft. |
| B | `Sorry I'm late; I made a smoothie and had to clean the ceiling.` | **63** | **63** | Pergeseran dari membuat sarapan ke membersihkan plafon memberi visual cepat; cipratan blender masuk akal. Risikonya pola kecelakaan blender cukup dikenal walaupun belum tampak pada sampel rival. |
| C | `Sorry I'm late; I fixed a dripping tap and had to pay a plumber to undo it.` | **75** | **75** | Klaim “fixed” dibalik oleh “undo it”; niat rajin/hemat justru menciptakan waktu tunggu dan biaya. Sangat mungkin terjadi, tetapi lebih banyak setup dan kata “tap” memakai ragam Inggris. |

Ketiganya memenuhi pemeriksaan teks yang dapat dilakukan tanpa build: ASCII/UTF-8, satu baris, satu kalimat, 1–140 karakter, non-whitespace, alasan terlambat eksplisit, tanpa URL/alamat wallet, dan tidak menyalin delapan artifact yang telah dibaca. Ini **bukan** bukti grade server atau kemenangan pairwise; belum ada program/output final yang dibangun atau dikirim.

### Dasar pemilihan

A paling efisien dalam tiga kandidat karena hanya **55 byte**, menghemat 8 byte dari B dan 20 byte dari C. Ia tidak mengorbankan rantai sebab-akibat: potong sendiri menghasilkan kebutuhan menutup rambut, lalu membeli topi memakan waktu. Dibanding menambahkan detail jam buka toko, versi ini membuat punchline tiba lebih cepat dan tetap menjelaskan keterlambatan. Pembaca mengisi hasil potongan yang buruk sendiri, sehingga tawa diperoleh dari setup, bukan penjelasan tambahan.

B punya visual lebih besar, tetapi ledakan/cipratan blender lebih familiar dan sedikit lebih bergantung pada pembaca membayangkan apa yang salah. C punya pembalikan frasa yang baik, tetapi tambahan 20 byte dan pekerjaan rumah yang lebih panjang memperlambat payoff. Urutan preferensi ini adalah keputusan editorial memakai brief, bukan rank platform.

Pada tahap build yang terpisah, pertahankan A sebagai satu output deterministik, cek byte final tanpa newline tambahan, lalu targetkan receipt sedini mungkin setelah verifikasi agar punya kesempatan mengikuti blind round pertama pukul **15:05 WIB**. Kiriman ulang hanya beralasan jika ada peningkatan nyata atau perbaikan check; pahami Force_Last/pilihan final. Mutu lelucon tetap prioritas, dengan byte dan receipt awal membantu ketika hasil utama tepat seri.

**Rekomendasi akhir — SATU baris terbaik (55 karakter / 55 byte):**

> Sorry I'm late; I cut my own hair and had to buy a hat.

**Alasan:** setup sehari-hari menghasilkan punchline “hat” yang cepat, konkret, dan masuk akal; penyebab terlambat jelas, suara pengucap alami, berbeda dari tema rival yang sudah ramai, serta paling hemat byte di antara tiga draft untuk keuntungan tie-break.
