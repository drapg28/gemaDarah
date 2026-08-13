label blood_memory(memory_id, memory_text_a, memory_text_b, outcome_text):
    scene bg memory_flash
    with vpunch
    "Kilasan ingatan menyeruak—darah yang mengalir membawa gema masa lalu."

    menu:
        "Coba lihat lebih dekat":
            "[memory_text_a]"
        "Biarkan berlalu":
            "[memory_text_b]"

    "[outcome_text]"
    return

label blood_thread_sequence:
    "Lyraelle mengarahkan jarum-jarum darah ke arah pasukan yang mendekat—tapi presisi butuh fokus penuh."
    "{b}KLIK TARGET SESUAI URUTAN (1, 2, 3, 4) SEBELUM WAKTU HABIS!{/b}"
    
    call screen blood_sequence_ui
    $ blood_sequence_result = _return

    if blood_sequence_result == "success":
        "Setiap jarum menemukan sasarannya dengan presisi mematikan."
        "Barisan depan pasukan Ordo tumbang serentak."
    elif blood_sequence_result == "partial":
        "Sebagian jarum meleset—cukup untuk menahan laju mereka, tapi tidak menghentikannya sepenuhnya."
    else:
        "Kekacauan. Jarum-jarum berhamburan tanpa arah."
        "Untuk sesaat, Lyraelle harus mundur, kewalahan."
    return

screen blood_sequence_ui():
    zorder 10
    default current_index = 0
    default order = [3, 1, 4, 2] 

    timer 4.0 action Return("partial" if current_index > 0 else "failed")

    frame:
        align (0.5, 0.2)
        text "Sisa waktu: Terbatas!" size 28

    for i, target_num in enumerate(order):
        if target_num == current_index + 1:
            textbutton str(target_num):
                pos (300 + i * 200, 400)
                text_size 80
                action [
                    SetScreenVariable("current_index", current_index + 1),
                    If(current_index + 1 == len(order), true=Return("success"))
                ]
        elif target_num <= current_index:
            textbutton str(target_num):
                pos (300 + i * 200, 400)
                text_size 80
                text_color "#555555"
                action NullAction()
        else:
            textbutton str(target_num):
                pos (300 + i * 200, 400)
                text_size 80
                action Return("partial" if current_index > 0 else "failed")

label reach_hand_interaction:
    "Tangan Lyraelle terulur, menunggu."
    "{b}ARAHKAN KURSOR KE TOMBOL DI BAWAH (TANPA DIKLIK) UNTUK MERAIHNYA.{/b}"
    
    call screen reach_hand_ui
    $ reach_hold_duration = _return

    if reach_hold_duration < 1.0:
        "Ia meraihnya cepat—terlalu cepat, seolah takut kesempatan itu akan hilang jika ia ragu sedetik saja."
    elif reach_hold_duration < 2.5:
        "Ia meraih tangan Lyraelle."
    else:
        "Ia meraihnya perlahan, tangannya sempat berhenti di udara—bukan karena ragu pada Lyraelle, tapi ragu pada dirinya sendiri yang berani berharap lagi."
    return

screen reach_hand_ui():
    zorder 10
    default hover_duration = 0.0
    default is_hovering = False

    # Menggunakan timer sederhana tanpa dependensi modul python waktu
    timer 0.1 repeat True action [
        If(is_hovering, true=SetScreenVariable("hover_duration", hover_duration + 0.1)),
        If(hover_duration >= 3.0, true=Return(3.0))
    ]

    frame:
        align (0.5, 0.7)
        text "Arahkan dan diamkan kursor ke tombol di bawah..." size 28

    textbutton "TANGAN LYRAELLE":
        align (0.5, 0.85)
        text_size 50
        action Return(hover_duration)
        hovered SetScreenVariable("is_hovering", True)
        unhovered Return(hover_duration)

label duel_reflex_beat:
    "Jarum-jarum darah melesat ke arah lehernya."
    "{b}KLIK TOMBOL SECEPAT MUNGKIN!{/b}"
    call screen duel_reflex_ui
    $ duel_reflex_result = _return

    if duel_reflex_result == "fast":
        "Arion refleks melompat mundur setengah langkah—instingnya masih menyala."
    else:
        "Arion tidak sempat bergerak sama sekali. Ia hanya bisa menahan napas."
    return

screen duel_reflex_ui():
    zorder 10
    timer 1.2 action Return("slow")
    textbutton "TAHAN!":
        align (0.5, 0.6)
        text_size 50
        action Return("fast")
