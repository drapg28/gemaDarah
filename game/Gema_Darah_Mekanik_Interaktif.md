# Gema Darah — Desain Mekanik Interaktif Tambahan

Dokumen ini adalah lanjutan dari `Gema_Darah_MVP_Brief.md`. MVP dasar (Task 1–8) sudah selesai dan berjalan, tapi terasa terlalu pasif — pemain cuma klik "lanjut" dan pilih menu tanpa ada aksi fisik nyata. Dua mekanik di bawah ini dirancang untuk menambah rasa keterlibatan tanpa mengubah scope besar-besaran: keduanya reuse sistem yang sudah ada (screen, timer, variabel), tidak butuh sprite/CG baru, dan tetap nyambung ke tema cerita (sihir darah, momen penutup emosional).

---

## Mekanik 1: Blood-Thread Sequence (Bab Empat — pertempuran katedral)

### Konsep
Saat pertempuran meletus di katedral (setelah baris "Penjaga bergerak..."), alih-alih pertarungan cuma dinarasikan, pemain diberi sequence pendek bergaya "ikuti urutan": beberapa titik target (jarum darah yang diarahkan Lyraelle ke pasukan Ordo) muncul dengan nomor urut acak, pemain harus klik sesuai urutan nomor **dalam waktu terbatas**.

### Variabel baru
```python
default blood_sequence_result = "none"  # "success" / "partial" / "failed"
```

### Implementasi

```python
# mechanics.rpy — tambahan

default sequence_current_index = 0
default sequence_order = [3, 1, 4, 2]  # urutan target yang harus diklik (posisi 1-4)

label blood_thread_sequence:
    $ sequence_current_index = 0
    show screen blood_sequence_ui
    "Lyraelle mengarahkan jarum-jarum darah ke arah pasukan yang mendekat—tapi presisi butuh fokus penuh."
    "[KLIK TARGET SESUAI URUTAN YANG MUNCUL, SEBELUM WAKTU HABIS]"
    call screen blood_sequence_wait
    hide screen blood_sequence_ui

    if blood_sequence_result == "success":
        "Setiap jarum menemukan sasarannya dengan presisi mematikan. Barisan depan pasukan Ordo tumbang serentak."
    elif blood_sequence_result == "partial":
        "Sebagian jarum meleset—cukup untuk menahan laju mereka, tapi tidak menghentikannya sepenuhnya."
    else:
        "Kekacauan. Jarum-jarum berhamburan tanpa arah, dan untuk sesaat, Lyraelle harus mundur, kewalahan."
    return

screen blood_sequence_ui():
    zorder 10
    timer 4.0 action [SetVariable("blood_sequence_result", "failed"), Return()]

    frame:
        align (0.5, 0.9)
        text "Klik sesuai urutan!" size 28

    for i, target_num in enumerate(sequence_order):
        button:
            pos (150 + i * 150, 300)
            text str(target_num) size 40
            action Function(check_sequence_click, target_num, i)

screen blood_sequence_wait():
    # screen kosong, hanya menunggu hasil dari blood_sequence_ui
    timer 0.1 action Return() if blood_sequence_result != "none" else NullAction()

init python:
    def check_sequence_click(clicked_num, position_index):
        global sequence_current_index, blood_sequence_result
        expected = min(sequence_order) + sequence_current_index  # urutan 1,2,3,4
        if clicked_num == sequence_current_index + 1:
            sequence_current_index += 1
            if sequence_current_index == len(sequence_order):
                blood_sequence_result = "success"
        else:
            blood_sequence_result = "partial"
```

**Catatan implementasi**: contoh kode di atas adalah kerangka logika, bukan kode final siap-pakai — Antigravity perlu menyesuaikan detail Ren'Py screen language (khususnya soal `call screen` + `timer` + `Return()` yang perlu ditest langsung karena rawan race condition). Yang penting dipertahankan: **klik dalam urutan benar dalam batas waktu, hasil memengaruhi baris narasi pertempuran berikutnya** (success/partial/failed), bukan game-over.

### Titik integrasi ke naskah
Disisipkan tepat setelah baris:
> "Penjaga bergerak. Arion mengangkat gulungan tinggi-tinggi..."

dan sebelum baris:
> "Kulitnya mulai terbakar di detik pertama..."

---

## Mekanik 2: Reach-Hand Interaction (Epilog — momen penutup)

### Konsep
Baris "Arion meraih tangan Lyraelle" dijadikan interaksi kecil: pemain menahan tombol (hold) untuk menggerakkan kursor/indikator mendekat pelan-pelan ke arah tangan Lyraelle. **Kecepatan pemain menahan** (terlalu cepat vs pelan-pelan/ragu) menentukan variasi baris penutup — tanpa mengubah "hasil" cerita (Arion tetap meraih tangannya), hanya nuansa baris terakhir.

### Variabel baru
```python
default reach_hold_duration = 0.0
default reach_speed_result = "steady"  # "rushed" / "steady" / "hesitant"
```

### Implementasi

```python
# mechanics.rpy — tambahan

label reach_hand_interaction:
    show screen reach_hand_ui
    "Tangan Lyraelle terulur, menunggu."
    call screen reach_hand_wait
    hide screen reach_hand_ui
    return

screen reach_hand_ui():
    zorder 10
    frame:
        align (0.5, 0.7)
        text "Tahan untuk meraih..." size 24

    key "K_RETURN" action SetVariable("reach_holding", True)

    button:
        align (0.5, 0.85)
        text "TAHAN"
        action [SetVariable("reach_holding", True)]
        hovered SetVariable("reach_holding", True)
        unhovered [SetVariable("reach_holding", False), Function(evaluate_reach_speed)]

screen reach_hand_wait():
    timer 0.1 action Return() if reach_speed_result != "none" else NullAction()

init python:
    reach_start_time = None

    def evaluate_reach_speed():
        global reach_hold_duration, reach_speed_result
        if reach_hold_duration < 1.0:
            reach_speed_result = "rushed"
        elif reach_hold_duration < 2.5:
            reach_speed_result = "steady"
        else:
            reach_speed_result = "hesitant"
```

**Catatan implementasi**: mekanisme "tahan tombol dan ukur durasi" ini juga kerangka — Antigravity kemungkinan perlu pakai kombinasi `renpy.time.get_time()` sebelum/sesudah hold untuk hitung durasi dengan akurat, karena `hovered`/`unhovered` di atas tidak otomatis menangani timing. Yang penting dipertahankan: **input fisik yang butuh pemain menahan sesuatu**, bukan sekadar klik sekali, dan hasilnya memengaruhi baris penutup.

### Variasi baris penutup berdasarkan hasil

```python
label epilog_ending_line:
    if reach_speed_result == "rushed":
        "Ia meraihnya cepat—terlalu cepat, seolah takut kesempatan itu akan hilang jika ia ragu sedetik saja."
    elif reach_speed_result == "hesitant":
        "Ia meraihnya perlahan, tangannya sempat berhenti di udara—bukan karena ragu pada Lyraelle, tapi ragu pada dirinya sendiri yang berani berharap lagi."
    else:
        "Ia meraih tangan Lyraelle."
    return
```

### Titik integrasi ke naskah
Menggantikan baris tunggal:
> "Ia meraih tangan Lyraelle."

di bagian akhir Epilog (sebelum baris penutup "Apakah itu awal dari sesuatu...").

---

## Prioritas & Batasan Scope

- Kedua mekanik ini **tidak mengubah hasil akhir cerita** — cuma mengubah nuansa/baris teks di sekitarnya. Ini penting dipertahankan supaya scope tetap kecil (tidak perlu multiple ending baru).
- Kedua mekanik **reuse placeholder yang sudah ada** — tidak butuh sprite atau CG baru sama sekali.
- Kalau salah satu terasa buggy atau terlalu ribet saat ditest, boleh disederhanakan (misal: Blood-Thread Sequence dikurangi jadi 3 target alih-alih 4, atau Reach-Hand Interaction diganti jadi pilihan menu sederhana "Raih cepat / Raih pelan-pelan" tanpa timing measurement) — jangan dipaksakan kalau bikin bug lebih banyak daripada manfaatnya.
