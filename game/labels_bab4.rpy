label bab4:
    scene bg crypt
    with fade

    "Tiga hari kemudian, undangan Upacara Kanonisasi Kaelen tersebar ke seluruh kota."
    "Upacara itu digelar tepat hari matahari jatuh lurus menembus jendela kaca patri katedral."

    ar "\"Mereka merayakan kebohongan itu setiap seratus tahun,\" kata Arion, menyebarkan gulungan curian di atas altar kripta. \"Aku ingin bicara di depan semua orang yang datang.\""
    ar "\"Aku ingin membacakan ini di depan ribuan orang yang datang menyembah kebohongan tentang kematian orang yang kaucintai.\""

    ly "\"Mereka akan membunuhmu sebelum kau selesai membaca kalimat pertama.\""

    ar "\"Mungkin.\""
    ar "\"Tapi kalau aku mati bersembunyi di sini, kematianku jadi nomor tiga puluh delapan yang rapi.\""
    ar "\"Kalau aku mati di depan altar itu—setidaknya ada saksi.\""

    ly "\"Jika kau melakukan ini,\" kata Lyraelle akhirnya, \"aku ikut.\""

    ar "\"Kau tidak bisa masuk ke katedral itu di siang hari.\""

    ly "\"Aku tahu.\" Suaranya tenang, meski tangannya gemetar. \"Aku akan masuk juga.\""

    scene bg cathedral_day
    with fade

    "Katedral Agung penuh sesak."
    "Inkuisitor Vantor berdiri di altar dengan jubah emas kebesaran, membacakan riwayat suci Kaelen."

    "Arion melangkah masuk lewat lorong tengah tepat saat Vantor mengangkat relik untuk diberkati."

    menu:
        "Bacakan gulungan sendiri":
            $ trust += 1
            $ dominan = "arion"
        "Biarkan Lyraelle bicara":
            $ trust += 0
            $ dominan = "lyraelle"

    if dominan == "arion":
        ar "\"Riwayat itu bohong,\" suaranya memecah nyanyian."
        ar "\"Aku memegang catatan asli Malam Pemurnian. Kaelen tidak gugur melawan vampir. Ia mati menutup robekan yang diciptakan ritual gagal Ordo sendiri.\""
    else:
        ly "\"Riwayat itu bohong,\" suaranya memecah nyanyian."
        ly "\"Aku memegang catatan asli Malam Pemurnian. Kaelen tidak gugur melawan vampir. Ia mati menutup robekan yang diciptakan ritual gagal Ordo sendiri.\""

    "Vantor tidak menunjukkan keterkejutan."
    va "\"Gema penuh,\" katanya pelan, hanya barisan depan yang mendengar."
    va "Lalu, lebih keras untuk jemaat: \"Saudara-saudara, pemuda ini telah dijangkiti racun vampir. Tangkap dia.\""

    "Penjaga bergerak."
    
    call multi_threat_interaction

    if "left_guard" not in bab4_threats_handled:
        "Seorang penjaga dari sisi kiri berhasil mendaratkan sabetan dangkal di lengan Arion."
    if "vantor_magic" not in bab4_threats_handled:
        "Sebuah percikan sihir Vantor meleset namun menyambar jubah mereka, membakarnya sedikit."
    if "pull_lyraelle" not in bab4_threats_handled:
        "Lyraelle terpaksa menggunakan sihir darahnya lebih awal untuk melindungi dirinya dari serbuan, membuat napasnya seketika berat."

    "Arion mengangkat gulungan tinggi-tinggi."
    ar "\"Kalau begitu tangkap juga saksi hidup ini!\""
    "Ia menoleh ke pintu utama, tempat Lyraelle melangkah masuk, menembus cahaya matahari musim semi yang jatuh warna-warni dari jendela kaca patri di atasnya."

    call blood_thread_sequence

    "Kulitnya mulai terbakar di detik pertama—bukan seperti api yang membakar daging manusia, melainkan seribu jarum perak yang menusuk dari dalam."
    "Ia tidak berteriak."
    "Ia menggigit dalam-dalam bagian dalam pipinya sendiri, dan terus berjalan."

    scene bg memory_flash
    with vpunch
    "Kilasan singkat menyeruak: Vantor muda, enam puluh tahun lalu, digiring ke ruang ritual yang sama, ketakutan."
    "Memori darah itu hanya sekilas, lalu dunia kembali nyata."
    $ memory_climax_seen = True

    scene bg cathedral_day
    with fade

    ly "\"Kenapa kau begitu membenci apa yang bahkan tidak sepenuhnya kau pahami?\" tanya Lyraelle."
    "Ia menatap wajah tua Vantor yang telah lama ia kenal dari bayang-bayang pemakaman satu demi satu gema yang gagal ia selamatkan."

    "Vantor terdiam—jeda yang aneh untuk seseorang seyakin dirinya."
    va "\"Karena aku pernah menjadi salah satu dari mereka,\" katanya akhirnya, nyaris tak terdengar di antara derap pasukan. \"Enam puluh tahun lalu. Gema ke-19.\""
    va "\"Ordo menemukanku sebelum aku cukup dewasa untuk mengerti mimpi-mimpi anehku.\""
    va "\"Mereka tidak membunuhku. Mereka 'menyucikanku'—ritual yang memutus ikatan darah itu dari dalam.\""
    "Ia mengangkat lengan jubahnya, memperlihatkan guratan putih tipis yang membelah pergelangan tangannya."
    va "\"Aku hidup. Itu lebih dari yang didapat tiga puluh tujuh yang lain.\""
    va "\"Jadi jangan bicara padaku soal kekejaman, gadis vampir. Aku tahu persis harga yang harus dibayar—dan aku membayarnya supaya Ordo tidak perlu membayar dengan cara yang lebih mahal lagi.\""

    "Untuk sepersekian detik, Vantor terlihat seperti manusia, bukan institusi bernapas."
    "Lalu wajahnya mengeras kembali, dan ia memberi aba-aba menyerang."

    "Jemaat yang tadinya siap menyerang kini terbelah."
    "Sebagian berlutut ketakutan, sebagian menjerit \"monster.\""
    "Sebagian lain hanya terdiam menyaksikan seorang vampir berjalan tegak menembus cahaya suci tanpa musnah seketika."

    "Dalam kekacauan itu, Arion menarik Lyraelle keluar lewat pintu samping, ke dalam bayangan lorong biara."
    "Ia ambruk begitu bayangan menyentuhnya, kulitnya melepuh di sepanjang lengan dan wajah."

    ar "\"Kenapa kau lakukan itu,\" bisik Arion, memeluknya di lantai batu, suaranya penuh amarah yang sebenarnya ketakutan."

    ly "\"Kau benar,\" kata Lyraelle lemah. \"Kematian yang disaksikan bukan kematian yang bisa mereka kubur semudah itu.\""

    jump epilog
