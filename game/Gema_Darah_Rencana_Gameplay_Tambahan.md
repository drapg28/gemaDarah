# Gema Darah — Rencana Gameplay Tambahan (Anti-"Baca Doang")

Dokumen ini adalah lanjutan dari `Gema_Darah_MVP_Brief.md` dan `Gema_Darah_Mekanik_Interaktif.md`. MVP dasar + dua mekanik (blood-thread sequence, reach-hand) sudah jalan, tapi playtest menunjukkan game masih terasa pasif — pemain mostly baca dan klik lanjut, dengan cuma satu titik "aksi fisik" nyata (klimaks Bab Empat). Dokumen ini merancang perbaikan dan penambahan supaya interaktivitas tersebar merata dari Bab Satu, bukan menumpuk di akhir.

**Prinsip yang dipegang** (sama seperti dokumen sebelumnya): tidak mengubah struktur cerita jadi banyak jalur paralel baru, reuse sistem yang sudah ada (`menu`, `screen`, `timer`, pattern `blood_memory`/`blood_thread_sequence`), tidak butuh aset baru di luar placeholder yang sudah ada.

---

## 1. Diagnosis Masalah

1. **Choice di Bab Satu dan Bab Tiga bersifat ilusi** — baris narasi setelah `menu:` identik terlepas dari opsi yang dipilih. Cuma variabel `trust` yang berubah, tanpa umpan balik tekstual langsung. Bandingkan dengan menu di Bab Empat (siapa yang bicara di katedral) yang beneran mengubah 2 baris dialog — itu jadi acuan kualitas minimum.
2. **Bab Dua 100% pasif** — didesain sengaja tanpa choice besar, tapi hasilnya satu chapter penuh tanpa interaksi sama sekali, di tengah dua chapter lain yang juga minim interaksi.
3. **Blood memory (`mechanics.rpy` baris 1-13) secara hasil juga ilusi** — `outcome_text` sama untuk kedua opsi menu, cuma beda satu baris flavor di tengah.
4. **Blood-thread sequence** (satu-satunya mekanik "aksi fisik" di game) baru muncul di klimaks Bab Empat tanpa pemanasan — kerasa seperti lompatan genre mendadak.
5. **Tidak ada exploration/agency** di titik yang seharusnya paling pas untuk itu: investigasi arsip terlarang di Bab Tiga saat ini murni narator yang menyuapi fakta.

---

## 2. Variabel Baru

Tambahkan di `variables.rpy`:

```python
default duel_reflex_result = "none"      # "fast" / "slow" — Bab Satu
default bab2_topics_seen = []            # list topik yang sudah ditanyakan di Bab Dua
default echo_hook_seen = False           # sudah lihat blood echo misterius di Bab Dua?
default door_puzzle_result = "none"      # "success" / "failed" — segel arsip Bab Tiga
default archive_hotspots_seen = []       # list hotspot arsip yang sudah diklik
```

---

## 3. Rencana Per Bab

### Bab Satu — Fix Branching + Micro-Reflex Beat

**3.1 Perbaiki menu utama.** Sebelum funnel balik ke baris "Arion menyerang lebih dulu...", tulis 2-4 baris reaksi berbeda per opsi (Serang / Bicara / Ancam) supaya pemain merasa pilihannya diakui, baru funnel ke baris yang sama.

**3.2 Micro-reflex QTE di momen jarum darah berhenti.** Ini "wow moment" pertama di game (ratu vampir berkuasa penuh, memilih tidak membunuh) — sayang kalau cuma dinarasikan. Sisipkan tepat sebelum baris "Jarum-jarum itu berhenti sejengkal dari lehernya":

```python
# mechanics.rpy — tambahan
label duel_reflex_beat:
    "Jarum-jarum darah melesat ke arah lehernya."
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
```

Hasilnya tidak mengubah outcome (jarum tetap berhenti), cuma variasi 1 baris deskripsi fisik Arion. Tujuannya menanam "bahasa mekanik" sejak menit pertama, biar blood-thread sequence di Bab Empat nggak kerasa mendadak.

### Bab Dua — Topic-Select Menu + Blood Echo Hook

**3.3 Ubah narasi bonding jadi menu topik yang bisa dieksplor bebas** (looping menu, item yang sudah dipilih hilang dari daftar):

```python
label bab2_conversation:
    menu:
        "Tanya soal masa lalunya sebagai manusia" if "past" not in bab2_topics_seen:
            $ bab2_topics_seen.append("past")
            "..." # isi dialog
            jump bab2_conversation
        "Tanya soal Kaelen" if "kaelen" not in bab2_topics_seen:
            $ bab2_topics_seen.append("kaelen")
            "..."
            jump bab2_conversation
        "Tanya kenapa dia masih di kripta ini" if "crypt" not in bab2_topics_seen:
            $ bab2_topics_seen.append("crypt")
            "..."
            jump bab2_conversation
        "(cukup, lanjutkan)" if len(bab2_topics_seen) >= 1:
            jump bab2_echo_hook
```

Pemain bebas memilih urutan dan cakupan eksplorasi, tapi opsi "(cukup, lanjutkan)" baru muncul setelah minimal 1 topik dipilih — memastikan pemain benar-benar berinteraksi dengan chapter ini sebelum lanjut, bukan langsung skip. Mengubah Bab Dua dari "dibacain" jadi "digali sendiri", tanpa nambah percabangan struktur cerita.

**3.4 Blood echo hook** — reuse `blood_memory` yang sudah ada, tapi isinya kilasan yang **belum dipahami Arion** (bukan soal identitasnya, cuma gambar aneh yang bikin dia bingung kenapa dia bisa "melihat" itu). Trigger saat Arion menyentuh benda lama milik Lyraelle:

```python
label bab2_echo_hook:
    "Tanpa sengaja, tangan Arion menyentuh sisi jubah tua yang tergeletak di sudut kripta."
    call blood_memory(
        "echo_hook_b2",
        "Sekilas gambar aneh menyeruak—wajah yang tak ia kenal, tempat yang tak pernah ia datangi. Kenapa ia bisa 'melihat' ini?",
        "Ia menarik tangannya cepat-cepat, gambar itu terlalu asing untuk dipahami.",
        "Ia tidak bilang apa-apa pada Lyraelle. Tapi pertanyaan itu terus mengganggunya sepanjang malam."
    )
    $ echo_hook_seen = True
    jump bab3
```

Ini menanam pertanyaan ("kenapa aku bisa lihat ini?") yang baru terjawab di reveal Bab Tiga — dorongan naratif buat lanjut baca, bukan cuma variasi teks.

### Bab Tiga — Door Puzzle + Hotspot Exploration + Fix Branching

**3.5 Puzzle segel pintu arsip ("Gema" pattern-echo).** Ditaruh sebelum baris pertama Bab Tiga, sebagai gerbang masuk ke investigasi. Nama puzzle sengaja nyambung ke tema judul: pemain **menggemakan (echo)** pola yang ditunjukkan segel, bukan sekadar klik urutan angka statis.

```python
# mechanics.rpy — tambahan
default door_pattern = [2, 4, 1, 3]
default door_input_index = 0
default door_attempts = 0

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
    default phase = "showing"
    default reveal_index = 0

    timer 0.8 repeat True action If(phase == "showing", true=[
        SetScreenVariable("reveal_index", reveal_index + 1),
        If(reveal_index + 1 >= len(door_pattern), true=SetScreenVariable("phase", "input"))
    ])

    frame:
        align (0.5, 0.3)
        text ("Perhatikan..." if phase == "showing" else "Ulangi urutannya!") size 28

    for i, num in enumerate(door_pattern):
        if phase == "showing" and i == reveal_index:
            text str(num) size 60 color "#ff3b3b" at truecenter
            # placeholder SFX — ganti dengan file audio asli saat aset siap
            if reveal_index == i:
                $ renpy.play("audio/sfx_blood_pulse_placeholder.ogg") if renpy.loadable("audio/sfx_blood_pulse_placeholder.ogg") else None
        elif phase == "input":
            textbutton str(num):
                pos (250 + i * 150, 400)
                text_size 50
                action Function(check_door_click, num)

init python:
    def check_door_click(clicked_num):
        global door_input_index, door_attempts
        if clicked_num == door_pattern[door_input_index]:
            door_input_index += 1
            if door_input_index == len(door_pattern):
                renpy.run(Return("success"))
        else:
            door_attempts += 1
            door_input_index = 0
            if door_attempts >= 2:
                renpy.run(Return("failed"))
```

Gagal tidak menyebabkan game over — dikasih 2 percobaan, gagal semua tetap lanjut cerita dengan variasi 1 baris flavor text.

**Cue visual/sound saat fase "showing":** setiap simbol yang tampil diberi warna merah darah (`#ff3b3b`) sebagai highlight, dibarengi placeholder SFX (`sfx_blood_pulse_placeholder.ogg`) yang dicek dulu keberadaannya lewat `renpy.loadable(...)` supaya tidak crash kalau file audio belum ada — ganti dengan aset asli begitu siap, tidak ada perubahan struktur kode lain yang dibutuhkan (pola yang sama dengan penggantian `Solid(...)` di `Gema_Darah_MVP_Brief.md` Bagian 6).

**Catatan implementasi (rawan bug, perlu ditest langsung):** kombinasi `timer repeat` + transisi `phase` + `SetScreenVariable` ini rawan race condition, sama seperti disclaimer yang sudah ada untuk `blood_thread_sequence` di `Gema_Darah_Mekanik_Interaktif.md`. Kalau di-test kerasa buggy atau ribet, sederhanakan jadi 3 simbol atau hilangkan attempt limit (gagal cuma ubah flavor text, tanpa hitungan percobaan).

**3.6 Hotspot exploration di ruang arsip.** Setelah pintu terbuka, ganti narasi langsung ("di sana ia menemukan...") jadi scene dengan beberapa objek yang bisa diklik:

```python
default archive_hotspot_all = ["scroll", "notebook", "mirror"]

screen archive_hotspots():
    zorder 10
    textbutton "Gulungan ritual lama" action Jump("archive_hotspot_scroll") sensitive ("scroll" not in archive_hotspots_seen)
    textbutton "Buku catatan Ordo" action Jump("archive_hotspot_notebook") sensitive ("notebook" not in archive_hotspots_seen)
    textbutton "Cermin retak" action Jump("archive_hotspot_mirror") sensitive ("mirror" not in archive_hotspots_seen)

    if set(archive_hotspot_all).issubset(set(archive_hotspots_seen)):
        textbutton "(lanjutkan)" action Jump("bab3_archive")
    else:
        text "Masih ada yang belum diperiksa..." size 18 color "#888888"
```

Setiap label hotspot (`archive_hotspot_scroll`, dst.) menambahkan id-nya ke `archive_hotspots_seen` sebelum `jump` balik ke screen ini, jadi tombol yang sudah dibuka jadi non-aktif (`sensitive False`) dan tidak bisa diklik ulang. Tombol "(lanjutkan)" baru muncul setelah ketiga hotspot diperiksa semua — memastikan pemain menemukan semua fakta penting (termasuk daftar 37 nama) sebelum cerita lanjut, bukan cuma opsional. Sebagian hotspot cuma flavor/worldbuilding, satu yang trigger `call blood_memory(...)` yang sudah ada (menggantikan pemanggilan langsung yang sekarang). Pemain "menemukan" fakta itu sendiri, bukan disuapin narator — selaras dengan tema cerita (menggali kebenaran yang disembunyikan).

**3.7 Perbaiki menu kedua** ("Percaya Lyraelle" / "Kembali ke Ordo" / "Coba kabur sendiri") dengan pola yang sama seperti 3.1 — 2-4 baris reaksi berbeda sebelum funnel balik.

### Bab Empat — Iterasi Kedua (opsional, setelah pattern di atas terbukti jalan)

**3.8 Multi-threat decision panel** saat "Penjaga bergerak" — 2-3 ancaman muncul bersamaan (penjaga kiri, penjaga kanan, Vantor maju ke Lyraelle), pemain cuma bisa fokus ke 1-2 dalam waktu terbatas. Yang tidak ditangani → konsekuensi kecil di narasi setelahnya (bukan game over). **Ditunda ke iterasi kedua** karena kompleksitas timer/state bersamaan lebih tinggi dan risiko bug lebih besar dibanding item 3.1-3.7 — kerjakan setelah pattern screen+timer di atas sudah stabil.

---

## 4. Breakdown Task untuk Antigravity (satu task per sesi, commit tiap task selesai)

1. **Task 1 — Bab Satu**: perbaiki branching menu (3.1) + implementasi `duel_reflex_beat` (3.2). Test: dua opsi menu di Bab Satu menghasilkan baris reaksi berbeda; reflex beat berjalan tanpa error dan tidak mengubah outcome duel.
2. **Task 2 — Bab Dua**: implementasi topic-select menu (3.3) + blood echo hook (3.4). Test: opsi "(cukup, lanjutkan)" tidak muncul sebelum minimal 1 topik dipilih; pemain bisa mengeksplor 1-3 topik dalam urutan bebas setelahnya; echo hook trigger sekali dan tidak infinite loop.
3. **Task 3 — Mekanik door puzzle**: bangun `archive_door_puzzle` (3.5) sesuai kerangka di atas, uji coba standalone dengan 1 dummy call dulu sebelum dipasang di naskah Bab Tiga. Perhatikan catatan race condition.
4. **Task 4 — Hotspot arsip**: implementasi `archive_hotspots` screen (3.6), pindahkan pemanggilan `blood_memory` existing ke salah satu hotspot. Test: tiap hotspot cuma bisa diklik sekali (nonaktif setelah dibuka), tombol "(lanjutkan)" baru muncul setelah ketiga hotspot diperiksa semua, tidak muncul lebih awal.
5. **Task 5 — Fix menu Bab Tiga**: perbaiki branching menu kedua (3.7).
6. **Task 6 — Playtest penuh**: jalankan dari start sampai epilog minimal 3x dengan kombinasi pilihan berbeda + kombinasi hasil puzzle/reflex berbeda (sukses/gagal), catat bug atau inkonsistensi variabel.
7. **Task 7 (opsional, sesi terpisah)** — Bab Empat multi-threat panel (3.8), hanya dikerjakan setelah Task 1-6 stabil.

---

## 5. Prioritas & Batasan Scope

- Semua item di atas **tidak mengubah hasil akhir cerita** — cuma menambah lapisan interaksi dan variasi teks di sekitarnya, konsisten dengan prinsip di `Gema_Darah_Mekanik_Interaktif.md`.
- Item 3.1, 3.3, 3.4, 3.7 (fix branching + topic menu + echo hook) adalah **prioritas tertinggi** — effort kecil (reuse `menu:` biasa), tidak ada risiko race condition, dan langsung menyerang akar masalah "kerasa baca doang".
- Item 3.2 dan 3.5 (reflex beat, door puzzle) reuse pattern `screen` + `timer` yang sudah terbukti jalan di `blood_thread_sequence`, tapi tetap perlu ditest langsung karena melibatkan timing.
- Item 3.6 (hotspot exploration) murni UI/navigation, risiko rendah.
- Item 3.8 (multi-threat panel Bab Empat) **ditunda** sampai pattern di atas stabil — kompleksitas dan risiko bug lebih tinggi.
- Kalau ada mekanik yang buggy atau terlalu ribet saat ditest, boleh disederhanakan (misal door puzzle dikurangi jadi 3 simbol, atau reflex beat dihilangkan timer-nya jadi klik-kapan-saja) — jangan dipaksakan kalau bikin bug lebih banyak daripada manfaatnya.

---

## 6. Keputusan Desain (sudah difinalkan)

- [x] **Topic-select menu Bab Dua**: minimal **1 topik** harus dipilih sebelum opsi "(cukup, lanjutkan)" muncul. Lihat 3.3.
- [x] **Door puzzle**: **ya**, pakai sound/visual cue tambahan saat fase `showing` — highlight warna merah darah (`#ff3b3b`) + placeholder SFX yang dicek keberadaannya lewat `renpy.loadable(...)`. Lihat 3.5.
- [x] **Hotspot arsip**: **ya**, wajib diklik semua (`archive_hotspot_all`) sebelum tombol "(lanjutkan)" muncul — bukan bebas skip. Lihat 3.6.
