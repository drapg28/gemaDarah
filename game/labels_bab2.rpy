label bab2:
    scene black
    with fade

    "Arion tidak melapor kembali ke markas Ordo malam itu."
    "Dan ia juga tidak kembali ke katedral runtuh—tidak malam itu, atau malam berikutnya."

    "Ia menghabiskan tiga hari meyakinkan dirinya sendiri bahwa pertemuan itu tidak berarti apa-apa."
    "Ia melatih pedang lebih keras dari biasanya."
    "Ia menghindari tatapan gurunya, takut ekspresinya membocorkan sesuatu yang bahkan ia sendiri belum mengerti."
    "Namun satu kalimat terus kembali tanpa diundang: {i}Aku sudah memberimu lebih banyak belas kasihan daripada yang pernah kuberikan pada siapa pun dalam lima abad terakhir.{/i}"

    "Bukan rasa ingin tahu yang akhirnya menyeretnya kembali pada malam ketiga."
    "Itu amarah—amarah yang tak sepenuhnya ia mengerti arahnya."
    "Marah karena diselamatkan oleh sesuatu yang seharusnya ia bunuh."
    "Marah karena bagian dari dirinya ingin tahu apakah wanita itu benar tidak peduli, atau hanya berpura-pura tidak peduli seperti dirinya sendiri."

    scene bg crypt
    with fade

    ar "\"Aku kembali bukan karena percaya padamu,\" katanya begitu sampai di ambang kripta, sebelum Lyraelle sempat bicara. \"Aku kembali karena ingin tahu kenapa kau membiarkanku hidup, dan aku tidak akan pergi sampai dapat jawaban yang masuk akal.\""

    "Lyraelle menatapnya lama."
    ly "\"Jawaban yang masuk akal,\" ulangnya, hampir menyerupai tawa yang tak pernah keluar. \"Baiklah. Duduklah. Tapi jangan berharap aku memperlakukanmu sebagai tamu. Kau masih pemburu, sampai kau membuktikan sebaliknya.\""

    "Ini dua orang yang saling curiga, dipaksa duduk di ruangan yang sama oleh rasa penasaran yang lebih kuat dari kebencian mereka."

label bab2_conversation:
    menu:
        "Tanya soal masa lalunya sebagai manusia" if "past" not in bab2_topics_seen:
            $ bab2_topics_seen.append("past")
            ar "\"Kau telah hidup sembilan ratus tahun... Apakah kau masih mengingat rasanya menjadi manusia?\""
            ly "\"Sebagian besar pudar,\" jawabnya tanpa menatap Arion. \"Tapi kau tidak pernah lupa rasa hangat mentari, meski kau tak lagi bisa menyentuhnya.\""
            jump bab2_conversation
        "Tanya soal Kaelen" if "kaelen" not in bab2_topics_seen:
            $ bab2_topics_seen.append("kaelen")
            ar "\"Ordo mengajarkan bahwa Kaelen gugur melawan kegelapan. Apa yang sebenarnya terjadi padanya?\""
            "Lyraelle terdiam cukup lama sebelum menjawab."
            "Ia menceritakan sebagian—hanya sebagian. Tentang ritual Malam Pemurnian yang gagal."
            "Kaelen tidak gugur melawan vampir. Ia mengorbankan dirinya menutup robekan langit yang diciptakan oleh Ordo sendiri."
            jump bab2_conversation
        "Tanya tentang tiga puluh tujuh nama" if "names" not in bab2_topics_seen:
            $ bab2_topics_seen.append("names")
            ar "\"Kenapa kau bilang sudah mendengar kalimat itu tiga puluh tujuh kali?\""
            ly "\"Karena Ordo tidak pernah membiarkan orang sepertimu hidup cukup lama.\""
            ly "\"Tiga puluh tujuh nyawa sebelummu. Aku menemukan mereka, dan Ordo selalu mendahuluiku. Semuanya lenyap tanpa tercatat sejarah resmi.\""
            jump bab2_conversation
        "(Cukup, lanjutkan)" if len(bab2_topics_seen) >= 1:
            jump bab2_echo_hook

label bab2_echo_hook:
    "Malam semakin larut."
    "Tanpa sengaja, tangan Arion menyentuh sisi jubah tua yang tergeletak di sudut kripta."
    
    call blood_memory(
        "echo_hook_b2",
        "Sekilas gambar aneh menyeruak—wajah yang tak ia kenal, tempat yang tak pernah ia datangi. Kenapa ia bisa 'melihat' ini?",
        "Ia menarik tangannya cepat-cepat, gambar itu terlalu asing untuk dipahami.",
        "Ia tidak bilang apa-apa pada Lyraelle. Tapi pertanyaan itu terus mengganggunya sepanjang sisa malam."
    )
    $ echo_hook_seen = True

    jump bab3
