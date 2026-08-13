label bab3:
    "Malam berikutnya, Arion menyelinap ke arsip terlarang markas Ordo."
    "Namun, sebuah segel darah menutupi pintu besi tua di hadapannya."
    call archive_door_puzzle

    scene bg archive
    with fade

    "Di dalam ruang arsip yang lembap, udara terasa berat oleh rahasia berabad-abad."

label bab3_archive_hotspots_loop:
    call screen archive_hotspots

label archive_hotspot_scroll:
    $ archive_hotspots_seen.append("scroll")
    "Arion membuka gulungan tua itu, dan tangannya menyentuh noda darah kering di sudut halaman."
    
    call blood_memory(
        "archive",
        "Ia melihat sekilas—tangan Kaelen gemetar menandatangani laporan ritual, jauh sebelum malam robek langit.",
        "Ia menahan diri—rasanya seperti melanggar privasi seseorang yang sudah lama tiada.",
        "Apa pun yang ia lihat atau tidak lihat, satu hal tetap sama: nama itu, tertulis jelas, adalah namanya sendiri."
    )
    $ memory_archive_seen = True
    jump bab3_archive_hotspots_loop

label archive_hotspot_notebook:
    $ archive_hotspots_seen.append("notebook")
    "Ia membuka buku catatan tebal berdebu milik Ordo."
    "Di sana ia menemukan catatan asli Malam Pemurnian, dan daftar nama—tiga puluh tujuh nama, masing-masing dengan catatan:"
    "\"Gema teridentifikasi. Dinetralisir sesuai protokol keheningan.\""
    "Di halaman terakhir, dengan tinta yang masih basah:"
    "{i}Arion Veskarth. Gema penuh kedua sejak angka 19. Status: dalam pengawasan. Rekomendasi: netralisasi setelah misi selesai.{/i}"
    jump bab3_archive_hotspots_loop

label archive_hotspot_mirror:
    $ archive_hotspots_seen.append("mirror")
    "Sebuah cermin retak bersandar di dinding. Arion menatap pantulannya."
    "Wajahnya tampak lelah, lebih tua dari usianya yang sebenarnya. Beban kebenaran mulai terasa menekan bahunya."
    jump bab3_archive_hotspots_loop

label bab3_archive_done:
    "Semua bukti telah ia kumpulkan."
    "Untuk sesaat, pikiran yang lebih gelap menyusup: bagaimana jika Lyraelle sendiri sudah tahu?"
    "Bagaimana jika belas kasihannya malam itu bukan kelembutan, melainkan naluri seekor pemangsa yang mengenali buruan paling berharga yang pernah ada, dan sengaja membiarkannya hidup untuk alasan yang belum ia pahami?"

    scene bg crypt
    with fade

    "Ia tetap berlari ke reruntuhan katedral malam itu—bukan sepenuhnya karena percaya, tapi karena tak punya tempat lain untuk pergi."

    ar "\"Kau tahu,\" tuduhnya begitu sampai, sebelum sempat menjelaskan apa pun, \"kau tahu aku gema penuh sejak awal, dan kau membiarkanku hidup untuk apa? Supaya aku menjadi Kaelen yang baru untukmu?\""

    "Lyraelle berdiri diam, terkejut oleh tuduhan itu lebih dari yang ingin ia akui."
    ly "\"Jika aku tahu,\" katanya, suaranya tajam menahan amarah yang jarang ia tunjukkan, \"aku akan membunuhmu sendiri malam pertama kau turun ke sini—sebelum Ordo sempat melakukannya lebih dulu, supaya setidaknya kematianmu berarti sesuatu bagiku, bukan sekadar nomor lain di daftar mereka.\""

    "Ketegasan itu, anehnya, lebih meyakinkan Arion daripada kelembutan mana pun."

    "Ia menunjukkan gulungan itu, amarahnya belum reda, hanya berpindah arah—dari Lyraelle, kembali ke Ordo."
    ar "\"Mereka mengirimku untuk membunuhmu,\" katanya, terengah, \"supaya mereka bisa membunuhku setelahnya tanpa ada saksi.\""

    "Untuk pertama kalinya dalam sembilan abad, Lyraelle merasakan sesuatu selain duka menguasai dadanya: amarah yang telah lama membeku, kini mencair—tapi bersamanya, muncul pula ketakutan lama yang jauh lebih akrab."

    "Ia melangkah mundur, bukan maju."
    ly "\"Pergi,\" katanya tiba-tiba, suaranya kembali dingin. \"Pergi sekarang, sebelum aku mulai peduli lebih dari yang seharusnya. Aku sudah menguburkan tiga puluh tujuh wajah sepertimu. Aku tidak akan bertahan mengubur yang kedelapan puluh.\""

    menu:
        "Percaya Lyraelle":
            $ trust += 1
            "Bagi Arion, berlari dari Ordo berarti melepaskan satu-satunya identitas yang pernah ia kenal."
            "Tapi menatap mata Lyraelle, ia menyadari bahwa Ordo tak pernah memberinya kehidupan, hanya menunggunya mati."
        "Kembali ke Ordo dulu":
            $ trust += 0
            "Logika Arion berteriak untuk kembali dan menuntut penjelasan langsung dari para tetua."
            "Tapi ia tahu, melangkah kembali ke markas Ordo saat ini sama dengan berjalan masuk ke peti matinya sendiri."
            "Satu-satunya peluangnya bertahan hidup ada di ruangan ini."
        "Coba kabur sendiri":
            $ trust -= 1
            "Ia bisa saja lari. Pergi sejauh mungkin dari Ordo dan dari sang Ratu Darah."
            "Namun ke mana ia akan bersembunyi? Tanpa Lyraelle, ia hanyalah buronan buta tanpa perlindungan di dunia yang memburunya."

    ar "\"Kau tidak bisa terus mendorongku pergi setiap kali sesuatu mulai terasa nyata.\" Arion tidak mundur. \"Aku sudah melihat cukup banyak untuk tahu kau bukan cuma takut kehilanganku. Kau takut aku akan menyalahkanmu, seperti caramu menyalahkan dirimu sendiri.\""

    "Lyraelle tidak menjawab segera."
    "Untuk pertama kalinya, seseorang membaca ketakutannya dengan tepat, alih-alih menawarkan penghiburan kosong."

    ly "\"Baiklah,\" katanya akhirnya, nyaris berbisik. \"Kalau begitu biar mereka yang datang mencari kita. Tapi aku tidak menjanjikan apa pun selain aku akan mencoba tetap di sini—alih-alih lari seperti biasanya.\""

    $ arion_gema_status = "confronted"
    jump bab4
