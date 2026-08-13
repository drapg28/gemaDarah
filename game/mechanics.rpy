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
