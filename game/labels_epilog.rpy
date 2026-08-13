label epilog:
    scene bg wine_cellar
    with fade

    "Berita tentang Upacara Kanonisasi yang berakhir kacau menyebar lebih cepat daripada yang bisa dibendung Ordo."
    "Dalam hitungan minggu, salinan gulungan itu beredar dari tangan ke tangan."

    "Ordo tidak runtuh."
    "Tapi ia retak—untuk pertama kalinya dalam sembilan abad, terbelah menjadi mereka yang bersikeras riwayat lama tetap suci, dan mereka yang mulai bertanya."
    "Vantor menghilang dari catatan resmi tiga hari setelah upacara itu—entah disingkirkan, entah melarikan diri sendiri."
    "Tak seorang pun benar-benar tahu."

    "Lyraelle tidak pernah pulih sepenuhnya dari cahaya hari itu."
    "Separuh wajahnya menyimpan jejak seperti guratan pualam retak—hampir seperti milik Vantor, meski ia tak pernah membandingkannya keras-keras."
    "Ia tidak menyesalinya."
    "Untuk pertama kalinya, ada bekas luka di tubuhnya yang berasal dari pilihan, bukan kehilangan."

    "Mereka berdua kini hidup sebagai buronan—bukan lagi legenda yang bersembunyi sendirian, dan bukan pula pemburu suci Ordo, melainkan sesuatu di antaranya yang tak punya nama resmi."

    "Suatu malam, di sebuah gudang anggur tua di luar kota, Arion bertanya sesuatu yang telah lama ia tahan."

    ar "\"Apa ini akan cukup?\""

    "Lyraelle tidak punya jawaban yang bisa menenangkannya sepenuhnya, dan ia sudah berhenti berpura-pura bisa memberikannya."

    ly "\"Aku tidak tahu,\" katanya. \"Aku sudah hidup cukup lama untuk tahu bahwa kebenaran tidak selalu menang secepat yang kita mau.\""
    ly "\"Kadang ia hanya menyala kecil selama beberapa generasi.\""
    "Ia menoleh kepadanya."
    ly "\"Tapi setidaknya kali ini, ia menyala karena pilihan. Bukan karena kecelakaan yang kusesali sembilan abad kemudian.\""

    if trust >= 2:
        "Kepercayaan di antara mereka masih rapuh—tapi lebih kokoh dari yang berani ia akui."
    elif trust <= -2:
        "Kepercayaan di antara mereka nyaris tak ada, dijaga oleh kebutuhan, bukan keyakinan."
    else:
        "Kepercayaan di antara mereka masih rapuh, diuji setiap kali salah satu melangkah mundur tanpa penjelasan."

    call reach_hand_interaction

    "Apakah kepercayaan yang masih rapuh di antara mereka akan sempat menguat sebelum salah satu dari mereka kembali mendorong yang lain pergi—tak seorang pun, bahkan mereka berdua, benar-benar tahu."

    scene black
    with fade
    show text "{size=80}TAMAT{/size}" at truecenter with dissolve
    pause 3.0
    return
