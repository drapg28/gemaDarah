label bab1:
    scene bg crypt
    with fade

    "Arion turun ke kripta dengan pedang perak di satu tangan dan obor di tangan lain, jubah putih Ordo Cahaya Fajar berkibar di balik lututnya."
    "Ia tidak menyangka akan menemukan seorang wanita duduk sendirian di singgasana batu yang retak, membaca buku usang di bawah cahaya lilin tunggal."

    ar "\"Ratu Darah,\" katanya, suaranya bergema di lorong batu. \"Atas nama Ordo Cahaya Fajar, aku datang untuk mengakhiri kutukanmu.\""

    "Lyraelle tidak mendongak segera."
    ly "\"Kalimat itu,\" gumamnya, \"sudah kudengar tiga puluh tujuh kali.\""

    "Ia akhirnya mengangkat wajah—dan untuk pertama kalinya dalam sembilan abad, waktu terasa berhenti mutlak."
    "Mata itu. Rahang itu. Itu bukan Kaelen."
    "Tapi itu adalah gema paling murni yang pernah ia temui."

    menu:
        "Serang langsung":
            $ trust -= 1
        "Coba bicara dulu":
            $ trust += 1
        "Ancam tanpa menyerang":
            $ trust += 0

    "Arion menyerang lebih dulu. Pedang peraknya membelah udara, namun Lyraelle menghilang—hanya sehelai kabut hitam tersisa."
    "Ia muncul kembali di belakangnya, dan dengan satu kibasan tangan, darah dari luka lama di lengan pemburu itu menari keluar dari kulitnya, mengeras menjadi jarum-jarum tipis yang melayang, siap menembus tenggorokannya."
    "Jarum-jarum itu berhenti sejengkal dari lehernya."

    ar "\"Kenapa kau berhenti?\" bisik Arion, suaranya pecah antara ngeri dan penasaran."

    "Lyraelle menjatuhkan darah itu kembali ke lantai batu."
    ly "\"Karena aku lelah,\" katanya, \"mengubur wajah yang sama berulang kali.\""

    "Arion mundur, pedangnya masih di tangan meski tak lagi terangkat."
    ar "\"Kau pikir satu kalimat sedih membuatku percaya kau bukan monster? Aku sudah dengar cerita tentang vampir yang memelas sebelum menggigit.\""

    "\"Aku tidak memintamu percaya apa pun.\" Suara Lyraelle datar, dingin lagi."
    ly "\"Pergilah, pemburu. Aku sudah memberimu lebih banyak belas kasihan daripada yang pernah kuberikan pada siapa pun dalam lima abad terakhir. Jangan menagih lebih.\""

    "Kata-kata itu—bukan permintaan maaf, bukan ajakan tinggal—justru membuat Arion berhenti sejenak di ambang pintu kripta."
    "Ia sudah siap menghadapi kebencian atau tipu daya. Ia tidak siap dengan seseorang yang jelas-jelas tidak peduli apakah ia percaya atau tidak."
    "Ia pergi malam itu tanpa kata lagi. Dan ia bersumpah pada dirinya sendiri untuk tidak kembali."

    jump bab2
