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
