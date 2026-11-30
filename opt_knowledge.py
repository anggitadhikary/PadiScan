# opt_knowledge.py
# Basis pengetahuan statis 10 kelas OPT tanaman padi (Paddy Doctor)
# 100% terverifikasi dari 13 dokumen PDF resmi:
# 1. BBPOPT Kementan RI (2025) — Prakiraan Serangan OPT Utama Padi, Jagung, Kedelai, dan Akabi MT. 2025
# 2. Ditjen TP Kementan RI (2018) — Petunjuk Teknis Pengamatan dan Pelaporan OPT-DPI
# 3. IRRI Rice Knowledge Bank — Fact Sheets (Bacterial blight, Bacterial leaf streak, Blast, Brown spot, Rice hispa, Stem borer, Tungro)
# 4. CABI PlantwisePlus — Pest Management Decision Guide: Bacterial grain rot on rice (Burkholderia glumae)
# 5. LSU AgCenter — Rice Disease Identification Photo Link (Groth, Hollier, & Rush)
# 6. NSW DPI (2013) — Rice field guide to pests, diseases and weeds in southern New South Wales
# 7. University of Illinois Extension (1989) — RPD No. 122: Downy Mildew of Small Grains

BBPOPT_REF = (
    "BBPOPT Kementan RI (2025), Prakiraan Serangan OPT Utama Padi, Jagung, "
    "Kedelai, dan Akabi MT. 2025"
)
JUKNIS_REF = (
    "Ditjen TP Kementan RI (2018), Juknis Pengamatan dan Pelaporan OPT-DPI"
)

OPT_INFO = {
    "normal": {
        "nama_id": "Padi Sehat (Normal)",
        "nama_en": "Healthy Paddy",
        "kategori": "Sehat / Kontrol",
        "patogen": "Tidak terdeteksi gejala OPT utama",
        "relevansi_ri": "Kontrol",
        "gejala": [
            "Helai daun berwarna hijau segar merata tanpa bercak nekrotik, goresan putih, hawar, atau penguningan abnormal.",
            "Rumpun tumbuh seragam dan tidak tampak gejala pucuk mati (sundep) maupun malai hampa."
        ],
        "penanganan_awal": [
            "Lakukan pengamatan berkala sejak persemaian, pertanaman, hingga panen (memantau pertumbuhan tanaman, gejala OPT, musuh alami, dan kondisi cuaca) sebagai langkah preventif dini.",
            "Lakukan patroli keliling pada petakan sawah apabila ada laporan serangan OPT di wilayah sekitar.",
            "Pertahankan pemupukan berimbang (hindari Nitrogen berlebih), sanitasi gulma pematang, serta lestarikan musuh alami (predator dan parasitoid) di ekosistem sawah."
        ],
        "rujukan": f"{JUKNIS_REF} (Bab I & III) & {BBPOPT_REF} (Bab I)"
    },
    "bacterial_leaf_blight": {
        "nama_id": "Hawar Daun Bakteri (HDB / Kresek)",
        "nama_en": "Bacterial Leaf Blight (BLB)",
        "kategori": "Penyakit (Bakteri)",
        "patogen": "Xanthomonas oryzae pv. oryzae",
        "relevansi_ri": "Sangat Tinggi (OPT Utama BBPOPT)",
        "gejala": [
            "Pada bibit/tanaman muda (kresek): daun berubah hijau keabu-abuan, menggulung, menguning seperti jerami, lalu layu dan mati.",
            "Pada tanaman tua: garis bercak kebasahan (water-soaked) kuning-oranye bertepi bergelombang mulai dari ujung/tepi daun menuju pangkal, lalu berubah putih keabu-abuan.",
            "Pada pagi hari lembap tampak tetesan eksudat bakteri putih susu yang kemudian mengering menjadi butiran kecil kekuningan di bawah daun."
        ],
        "penanganan_awal": [
            "Pratanam: Olah tanah (singkal/balik dan rotari), bersihkan gulma inang dan tunggul/jerami, beri kompos jerami, gunakan varietas tahan, serta hindari pemupukan Nitrogen berlebih.",
            "Pesemaian: Seleksi benih dengan larutan air garam (50 g/L air, bilas sebelum diperam); rendam benih berkecambah (15–20 menit) dan semprot agens hayati Paenibacillus polymyxa atau Pseudomonas fluorescens (min. 5 mL/L, sore hari, umur 10–15 HSS).",
            "Pertanaman: Pastikan drainase lahan baik, keringkan lahan saat masa bera, terapkan jarak tanam jajar legowo 2:1 atau 4:1 di daerah endemis, serta aplikasikan agens hayati P. polymyxa atau P. fluorescens pada umur 14, 28, 42, dan 56 HST (min. 5 mL/L, 500 L/ha, sore hari).",
            "Kimiawi: Bakterisida hanya dianjurkan bila intensitas penyakit terus meningkat melampaui ambang pengendalian (gejala HDB > 1%) dengan konfirmasi PPL/POPT."
        ],
        "rujukan": f"{BBPOPT_REF} (Bab V.A.5, hlm. 94–95), IRRI Rice Knowledge Bank (Bacterial blight), & LSU AgCenter"
    },
    "bacterial_leaf_streak": {
        "nama_id": "Hawar Daun Bergaris",
        "nama_en": "Bacterial Leaf Streak (BLS)",
        "kategori": "Penyakit (Bakteri)",
        "patogen": "Xanthomonas oryzae pv. oryzicola",
        "relevansi_ri": "Sedang–Tinggi (Non-OPT Utama MT 2025)",
        "gejala": [
            "Garis-garis sempit kebasahan (water-soaked) di antara tulang daun, awalnya hijau gelap lalu berubah cokelat muda hingga abu-abu kekuningan.",
            "Bercak tampak tembus cahaya (translucent) bila diarahkan ke cahaya; pada infeksi berat seluruh helai daun mengering kecokelatan.",
            "Pada kondisi lembap muncul butiran kecil eksudat bakteri berwarna kuning di permukaan daun."
        ],
        "penanganan_awal": [
            "Gunakan varietas tahan dan lakukan perlakuan benih dengan air panas (hot water treatment).",
            "Jaga kebersihan lahan: bersihkan gulma inang dan bajak/benamkan tunggul, jerami, singgang (ratoon), serta padi liar sisa panen.",
            "Gunakan pupuk secara berimbang (terutama hindari kelebihan Nitrogen), pastikan drainase lahan dan pesemaian baik, serta keringkan lahan saat bera.",
            "Pada infeksi berat yang mengancam hasil menjelang keluar malai (heading), konsultasikan ke PPL/POPT mengenai pengendalian berbahan aktif tembaga."
        ],
        "rujukan": f"IRRI Rice Knowledge Bank (Bacterial leaf streak) & {JUKNIS_REF} (Lampiran 1 & 4)"
    },
    "bacterial_panicle_blight": {
        "nama_id": "Hawar Malai Bakteri",
        "nama_en": "Bacterial Panicle Blight (Bacterial Grain Rot)",
        "kategori": "Penyakit (Bakteri)",
        "patogen": "Burkholderia glumae",
        "relevansi_ri": "Sedang (Non-OPT Utama MT 2025)",
        "gejala": [
            "Sebagian hingga seluruh bulir gabah berubah cokelat pada bagian pangkal/bawah gabah, pengisian terhenti, lalu berubah keabu-abuan/kusam (sementara tangkai malai awal masih hijau).",
            "Malai gagal terisi penuh sehingga tetap tegak dan tidak merunduk seperti malai sehat.",
            "Serangan parah sering dipicu suhu panas; infeksi saat pembungaan menyebabkan gabah hampa."
        ],
        "penanganan_awal": [
            "Gunakan benih bersertifikat bebas penyakit (karena bakteri menular melalui benih) dan pilih varietas yang memiliki ketahanan parsial.",
            "Bersihkan dan musnahkan sisa panen musim sebelumnya sebelum tanam, serta lakukan rotasi dengan tanaman bukan inang seperti legum (kacang hijau/Crotalaria).",
            "Ratakan permukaan lahan, hindari penggenangan air berlebih, dan bila memungkinkan atur waktu tanam pada bulan yang lebih sejuk.",
            "Aplikasikan pupuk hijau dari legum atau agens hayati Trichoderma sesuai anjuran PPL/POPT setempat."
        ],
        "rujukan": "CABI PlantwisePlus (Bacterial grain rot on rice) & LSU AgCenter (Rice Disease ID)"
    },
    "blast": {
        "nama_id": "Blas / Potong Leher",
        "nama_en": "Rice Blast",
        "kategori": "Penyakit (Jamur)",
        "patogen": "Pyricularia oryzae (Magnaporthe oryzae)",
        "relevansi_ri": "Sangat Tinggi (OPT Utama BBPOPT)",
        "gejala": [
            "Blas daun: bercak elips/belah ketupat dengan ujung runcing (panjang 10–15 mm), bagian tengah putih keabu-abuan, dan tepi cokelat kemerahan.",
            "Blas leher/malai (potong leher): pangkal leher malai menghitam/kecokelatan, mengkerut, dan mudah patah sehingga bulir gabah hampa.",
            "Berkembang cepat pada kelembapan tinggi, embun lama, curah hujan intensif, serta pemupukan Nitrogen berlebihan."
        ],
        "penanganan_awal": [
            "Pratanam: Olah tanah (singkal/balik dan rotari), bersihkan gulma pematang, beri kompos jerami bebas penyakit, dan gunakan varietas tahan (mis. Inpari 21, 22, 26, 27 atau Inpago 4, 5, 6, 7, 8).",
            "Pesemaian: Seleksi benih bernas dengan larutan air garam (50 g/L air, bilas sebelum diperam); rendam benih berkecambah (15–20 menit) dan semprot agens hayati Paenibacillus polymyxa (min. 5 mL/L, sore hari, 10–15 HSS).",
            "Pertanaman: Berikan pupuk Nitrogen secara bertahap (split), jaga ketersediaan air (hindari stres kekeringan), dan aplikasikan agens hayati P. polymyxa pada umur 14, 28, 42, dan 56 HST (min. 5 mL/L, 500 L/ha, sore hari).",
            "Kimiawi: Fungisida hanya dianjurkan bila intensitas penyakit terus meningkat melampaui ambang ekonomi setelah konfirmasi PPL/POPT."
        ],
        "rujukan": f"{BBPOPT_REF} (Bab V.A.4, hlm. 93–94), IRRI Rice Knowledge Bank (Blast), LSU AgCenter, & NSW DPI (2013)"
    },
    "brown_spot": {
        "nama_id": "Bercak Coklat",
        "nama_en": "Brown Spot",
        "kategori": "Penyakit (Jamur)",
        "patogen": "Bipolaris oryzae (Cochliobolus miyabeanus)",
        "relevansi_ri": "Tinggi (Non-OPT Utama MT 2025)",
        "gejala": [
            "Bercak bulat hingga oval berwarna cokelat tua hingga cokelat keunguan dengan lingkaran halo kuning; bercak berkembang memiliki pusat cokelat muda/keabu-abuan dengan tepi cokelat kemerahan.",
            "Pada varietas rentan bercak berukuran 5–14 mm dan dapat membuat daun layu; infeksi juga dapat menyerang pelepah dan gabah (pecky rice).",
            "Umum terjadi pada lahan kering/tidak tergenang atau tanah yang mengalami kekurangan unsur hara."
        ],
        "penanganan_awal": [
            "Perbaiki kesuburan tanah sebagai langkah utama: pantau hara tanah secara rutin, berikan pupuk sesuai kebutuhan, dan tambahkan sumber silika (calcium silicate slag) bila tanah kekurangan silika.",
            "Gunakan varietas tahan sesuai rekomendasi dinas pertanian/PPL setempat.",
            "Lakukan perlakuan benih dengan air hangat suhu 53–54 °C selama 10–12 menit sebelum tanam (didahului perendaman air dingin selama 8 jam agar lebih efektif).",
            "Konsultasikan ke PPL/POPT bila diperlukan perlakuan benih fungisida anjuran untuk menekan infeksi awal di pesemaian."
        ],
        "rujukan": "IRRI Rice Knowledge Bank (Brown spot) & LSU AgCenter (Rice Disease ID)"
    },
    "dead_heart": {
        "nama_id": "Sundep (Penggerek Batang Padi)",
        "nama_en": "Dead Heart (Rice Stem Borer)",
        "kategori": "Hama (Serangga)",
        "patogen": "Larva Penggerek Batang Padi (Scirpophaga spp.)",
        "relevansi_ri": "Sangat Tinggi (OPT Utama BBPOPT)",
        "gejala": [
            "Pucuk/anakan tengah mengering dan mati pada fase vegetatif (sundep) serta mudah dicabut dari pangkalnya.",
            "Pada fase generatif, malai keluar berwarna putih dan hampa/tidak terisi gabah (beluk).",
            "Tampak lubang kecil bekas gerekan pada batang/anakan serta kotoran larva (frass) di bagian dalam batang yang dibelah."
        ],
        "penanganan_awal": [
            "Pratanam: Panen dekat permukaan tanah, musnahkan sisa tanaman/tunggul/jerami dan gulma, olah tanah (singkal/balik dan rotari), serta tanam refugia (bunga matahari, kenikir, wijen, kacang-kacangan) di pematang.",
            "Mekanis (Pesemaian & Pertanaman): Kumpulkan kelompok telur secara tuntas dan masukkan ke dalam bumbung bambu agar larva terperangkap sementara parasitoid telur tetap dapat keluar.",
            "Hayati & Budidaya: Tanam serempak, berikan pupuk N bertahap sesuai anjuran, dan lepaskan parasitoid telur Trichogramma sp. saat ada penerbangan ngengat (pertanaman: 12 pias/ha umur 2–4 MST dan 10 pias/ha umur 5–8 MST).",
            "Kimiawi: Insektisida sistemik hanya dianjurkan bila melewati ambang pengendalian (≥ 0,3 kelompok telur/ngengat per m² dan/atau sundep > 10%, efektif pada larva instar 1–3) dengan konfirmasi PPL/POPT."
        ],
        "rujukan": f"{BBPOPT_REF} (Bab V.A.1, hlm. 89–90), IRRI Rice Knowledge Bank (Stem borer), & {JUKNIS_REF} (Lampiran 3)"
    },
    "downy_mildew": {
        "nama_id": "Bulai Padi",
        "nama_en": "Downy Mildew",
        "kategori": "Penyakit (Oomycete)",
        "patogen": "Sclerophthora macrospora",
        "relevansi_ri": "Rendah–Sedang (Non-OPT Utama Padi MT 2025)",
        "gejala": [
            "Daun menunjukkan bercak putih hingga kekuningan (atau bergaris kuning), dapat menebal, kaku, dan melintir pada infeksi berat.",
            "Malai tumbuh tidak beraturan, berukuran kecil, gagal keluar sempurna dari pelepah daun, melintir, tetap hijau lebih lama, dan tidak menghasilkan biji.",
            "Umumnya muncul sporadis sebagai penyakit minor di area lahan rendah yang tergenang air berlebih saat fase bibit."
        ],
        "penanganan_awal": [
            "Perbaiki sistem drainase permukaan dan bawah tanah, olah tanah dengan baik, serta hindari genangan air berlebih terutama di cekungan rendah.",
            "Kendalikan seluruh gulma rerumputan di sekitar sawah karena berperan sebagai tanaman inang alternatif.",
            "Gunakan benih bersih yang berasal dari lahan bebas penyakit dan lakukan rotasi tanaman dengan komoditas bukan serealia (catatan: perlakuan benih/seed treatment tidak efektif untuk patogen ini).",
            "Karena umumnya bersifat minor dan jarang memerlukan pengendalian khusus, konsultasikan langsung ke PPL/POPT bila gejala meluas."
        ],
        "rujukan": "Univ. of Illinois Extension IPM (RPD No. 122, 1989), NSW DPI (2013, hlm. 16), & LSU AgCenter (Rice Disease ID)"
    },
    "hispa": {
        "nama_id": "Hama Hispa Padi",
        "nama_en": "Rice Hispa",
        "kategori": "Hama (Serangga)",
        "patogen": "Dicladispa armigera",
        "relevansi_ri": "Rendah–Sedang (Non-OPT Utama MT 2025)",
        "gejala": [
            "Permukaan atas helai daun tergores membentuk garis-garis putih memanjang sejajar tulang daun (hanya menyisakan epidermis bawah).",
            "Larva menggerek di dalam jaringan daun menimbulkan bercak putih bening (translucent) tidak beraturan sejajar tulang daun.",
            "Pada serangan berat, hamparan sawah tampak memutih seperti terbakar dan dapat ditemukan kumbang kecil berduri di daun."
        ],
        "penanganan_awal": [
            "Hindari pemupukan berlebihan dan bersihkan gulma rerumputan di dalam maupun sekitar sawah yang menjadi inang alternatif.",
            "Potong ujung daun/tunas terserang untuk mencegah peletakan telur; pemangkasan dan pembenaman pucuk ke dalam lumpur dapat menekan populasi larva sebesar 75–92%.",
            "Lestarikan musuh alami di sawah (tawon kecil parasitoid telur/larva, kepik predator reduviid, dan cendawan patogen serangga).",
            "Konfirmasi tingkat kerusakan lapangan bersama PPL/POPT sebelum mengambil tindakan pengendalian lanjutan."
        ],
        "rujukan": "IRRI Rice Knowledge Bank (Rice hispa)"
    },
    "tungro": {
        "nama_id": "Penyakit Tungro",
        "nama_en": "Rice Tungro Disease",
        "kategori": "Penyakit (Virus)",
        "patogen": "RTBV & RTSV (vektor Wereng Daun Hijau / Nephotettix spp.)",
        "relevansi_ri": "Sangat Tinggi (OPT Utama BBPOPT)",
        "gejala": [
            "Daun berubah warna menjadi kuning hingga kuning-oranye dimulai dari ujung daun meluas ke pangkal, terkadang disertai belang atau bercak karat.",
            "Pertumbuhan tanaman terhambat (kerdil), jumlah anakan berkurang, pembungaan tertunda, dan malai kecil/banyak gabah hampa.",
            "Tanaman paling rentan pada fase vegetatif/anakan dan berkaitan dengan keberadaan vektor wereng daun hijau."
        ],
        "penanganan_awal": [
            "Pratanam (Pencegahan Utama): Olah tanah (singkal/balik dan rotari) segera setelah panen untuk memutus inokulum, sanitasi gulma pematang, tanam refugia, serta gunakan varietas tahan tungro (mis. Tukad Patanu, Tukad Unda, Bondoyudo, Kalimas, IR-66, IR-72, IR-74, Inpari 36, Inpari 37).",
            "Kultur Teknis & Eradikasi: Karena tanaman terinfeksi virus tidak dapat disembuhkan, segera cabut dan benamkan tanaman sakit ke lumpur (eradikasi selektif); terapkan tanam serempak, pola tanam jajar legowo 2:1 atau 4:1, serta pergiliran varietas atau tanam palawija 1 musim.",
            "Hayati (Vektor): Aplikasikan agens hayati entomopatogen (Beauveria bassiana, Metarhizium sp., atau Hirsutella citriformis) pada sore hari di pesemaian dan pertanaman untuk menekan wereng daun hijau.",
            "Kimiawi (Vektor): Hanya dilakukan bila populasi wereng daun hijau melampaui ambang pengendalian (20 ekor/25 ayunan tunggal di pesemaian atau 5 ekor/rumpun pada umur > 40 HST) dengan konfirmasi jenis/dosis ke PPL/POPT."
        ],
        "rujukan": f"{BBPOPT_REF} (Bab V.A.6, hlm. 95–96), IRRI Rice Knowledge Bank (Tungro), & {JUKNIS_REF} (Lampiran 3)"
    }
}