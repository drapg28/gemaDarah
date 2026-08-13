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

label archive_door_puzzle:
    "Segel darah tua berkilau samar di permukaan pintu—empat simbol, menunggu untuk 'diingat kembali'."
    "{b}PERHATIKAN URUTAN KILAUAN, LALU ULANGI.{/b}"
    call screen door_puzzle_ui
    $ door_puzzle_result = _return

    if door_puzzle_result == "success":
        "Simbol-simbol itu menyala serempak, lalu pintu bergeser terbuka—seolah mengenali sesuatu dalam dirinya."
    else:
        "Ia salah mengulang urutan sekali—segel berkedip merah sesaat. Tapi di percobaan kedua, pintu akhirnya menyerah dan terbuka."
    return

screen door_puzzle_ui():
    zorder 10
    default door_pattern = [2, 4, 1, 3]
    default phase = "showing"
    default reveal_index = 0
    default input_index = 0
    default attempts = 0

    on "show" action If(renpy.loadable("audio/sfx_blood_pulse_placeholder.ogg"), Play("sound", "audio/sfx_blood_pulse_placeholder.ogg"))

    if phase == "showing":
        timer 0.8 repeat True action [
            SetScreenVariable("reveal_index", reveal_index + 1),
            If(reveal_index + 1 < len(door_pattern), 
               true=If(renpy.loadable("audio/sfx_blood_pulse_placeholder.ogg"), Play("sound", "audio/sfx_blood_pulse_placeholder.ogg")),
               false=SetScreenVariable("phase", "input"))
        ]

    frame:
        align (0.5, 0.3)
        text ("Perhatikan urutannya..." if phase == "showing" else "Ulangi urutannya!") size 28

    for i, num in enumerate(door_pattern):
        $ is_highlighted = (phase == "showing" and i == reveal_index)
        
        textbutton str(num):
            pos (300 + i * 150, 400)
            text_size 60
            text_color ("#ff3b3b" if is_highlighted else "#ffffff")
            if phase == "input":
                action If(num == door_pattern[input_index], 
                    true=[
                        SetScreenVariable("input_index", input_index + 1),
                        If(input_index + 1 >= len(door_pattern), true=Return("success"))
                    ], 
                    false=[
                        SetScreenVariable("attempts", attempts + 1),
                        SetScreenVariable("input_index", 0),
                        If(attempts + 1 >= 2, true=Return("failed"), false=[
                            SetScreenVariable("phase", "showing"),
                            SetScreenVariable("reveal_index", 0),
                            If(renpy.loadable("audio/sfx_blood_pulse_placeholder.ogg"), Play("sound", "audio/sfx_blood_pulse_placeholder.ogg"))
                        ])
                    ]
                )
            else:
                action NullAction()

default archive_hotspot_all = ["scroll", "notebook", "mirror"]

screen archive_hotspots():
    zorder 10
    frame:
        align (0.5, 0.2)
        text "Periksa ruangan ini:" size 28

    vbox:
        align (0.5, 0.5)
        spacing 20
        textbutton "Gulungan ritual lama" action Jump("archive_hotspot_scroll") sensitive ("scroll" not in archive_hotspots_seen)
        textbutton "Buku catatan Ordo" action Jump("archive_hotspot_notebook") sensitive ("notebook" not in archive_hotspots_seen)
        textbutton "Cermin retak" action Jump("archive_hotspot_mirror") sensitive ("mirror" not in archive_hotspots_seen)

    if set(archive_hotspot_all).issubset(set(archive_hotspots_seen)):
        textbutton "(Lanjutkan)" action Jump("bab3_archive_done") align (0.5, 0.8)
    else:
        text "Masih ada yang belum diperiksa..." size 18 color "#888888" align (0.5, 0.8)

label multi_threat_interaction:
    $ bab4_threats_handled = []
    "{b}KEKACAUAN PECAH. TANGANI MAKSIMAL 2 ANCAMAN DALAM 4 DETIK!{/b}"
    call screen multi_threat_ui
    return

screen multi_threat_ui():
    zorder 10
    
    timer 4.0 action Return("timeout")

    if len(bab4_threats_handled) >= 2:
        timer 0.01 action Return("done")

    frame:
        align (0.5, 0.2)
        text "Pilih tindakan cepat!" size 28

    vbox:
        align (0.5, 0.5)
        spacing 20
        
        if "left_guard" not in bab4_threats_handled:
            textbutton "Tahan penjaga kiri!" action AddToSet(bab4_threats_handled, "left_guard")
            
        if "vantor_magic" not in bab4_threats_handled:
            textbutton "Tangkis sihir Vantor!" action AddToSet(bab4_threats_handled, "vantor_magic")
            
        if "pull_lyraelle" not in bab4_threats_handled:
            textbutton "Tarik Lyraelle mundur!" action AddToSet(bab4_threats_handled, "pull_lyraelle")
