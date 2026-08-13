# Gema Darah — Brief Development MVP (Ren'Py)

Dokumen ini adalah panduan teknis untuk membangun prototype/MVP di Ren'Py, dirancang supaya bisa langsung dipakai sebagai brief pertama ke Antigravity (atau tool agentic coding lain). Semua aset masih placeholder (warna solid, teks) — fokus MVP ini adalah memvalidasi *flow* cerita dan *mekanik*, bukan visual final.

---

## 1. Ringkasan Proyek

- **Judul**: Gema Darah
- **Genre**: Visual Novel gothic dark-fantasy, POV Arion
- **Durasi target**: 15–30 menit sekali baca
- **Mekanik tambahan**: (1) choice reaktif dengan variabel `trust` tersembunyi, (2) "ingatan darah" — replay singkat momen masa lalu di titik tertentu
- **Engine**: Ren'Py

---

## 2. Variabel Global

Definisikan di awal `script.rpy` (atau file terpisah `variables.rpy`):

```python
default trust = 0                # -3 s.d. +3, memengaruhi nuansa dialog & baris epilog
default memory_archive_seen = False   # sudah lihat blood-memory di Bab Tiga?
default memory_climax_seen = False    # sudah lihat blood-memory di Bab Empat?
default arion_gema_status = "unknown" # "unknown" -> "confronted" setelah Bab Tiga
```

`trust` **tidak ditampilkan ke pemain** (bukan meter kayak dating sim) — cuma memengaruhi baris dialog/narasi di titik-titik tertentu dan baris penutup epilog. Ini penting dipertahankan supaya nggak merusak tone gothic-melankolis cerita.

---

## 3. Struktur File yang Disarankan

```
game/
├── script.rpy          # jump antar label utama, alur cerita
├── labels_bab1.rpy      # isi lengkap Bab Satu
├── labels_bab2.rpy      # isi lengkap Bab Dua
├── labels_bab3.rpy      # isi lengkap Bab Tiga (+ blood-memory #1)
├── labels_bab4.rpy      # isi lengkap Bab Empat (+ blood-memory #2)
├── labels_epilog.rpy    # epilog dengan variasi trust
├── mechanics.rpy         # implementasi sistem blood-memory (reusable)
├── characters.rpy         # definisi Character() dan placeholder image
└── variables.rpy           # default variabel (lihat bagian 2)
```

Alasan dipisah begini: supaya revisi dialog (yang kemungkinan besar sering berubah) tidak menyentuh file mekanik (`mechanics.rpy`), dan sebaliknya.

---

## 4. Flow Diagram Label

```
start
  └─> prolog                (NVL mode, flashback Kaelen, tanpa choice)
        └─> bab1
              ├─ CHOICE #1: Serang / Bicara / Ancam  → trust ±1, funnel ke titik sama
              └─> bab2                (bonding + investigasi, tanpa choice besar)
                    └─> bab3
                          ├─ BLOOD MEMORY #1 (opsional, trigger otomatis saat baca arsip)
                          ├─ CHOICE #2: setelah tahu status gema →
                          │     "Percaya Lyraelle" / "Kembali ke Ordo dulu" / "Coba kabur sendiri"
                          │     → trust ±1, funnel ke titik sama (semua berujung ke katedral)
                          └─> bab4
                                ├─ BLOOD MEMORY #2 (trigger saat konfrontasi Vantor)
                                ├─ CHOICE #3: "Bacakan gulungan sendiri" / "Biarkan Lyraelle bicara"
                                │     → trust ±1, variasi baris dialog Vantor
                                └─> epilog
                                      └─ IF trust >= 2   → baris "kepercayaan lebih kokoh"
                                      └─ ELIF trust <= -2 → baris "kepercayaan nyaris tak ada"
                                      └─ ELSE             → baris default (rapuh, diuji terus)
                                      └─> return (TAMAT)
```

**Prinsip funneling**: semua cabang choice bertemu kembali ke baris yang sama beberapa saat kemudian. Pilihan memengaruhi *nuansa* (variabel trust, baris dialog spesifik), bukan mengubah struktur cerita jadi banyak jalur paralel. Ini menjaga scope tetap kecil sambil pilihan tetap terasa berarti.

---

## 5. Mekanik "Ingatan Darah" (Blood Memory)

Konsep: di titik tertentu, Lyraelle bisa "membaca" jejak ingatan dari darah/objek. Ini trigger flashback pendek yang **bisa direplay sekali** dengan pilihan berbeda, tapi hasil akhirnya tetap sama (echo tragedi — detail yang terungkap beda, takdirnya tidak).

Contoh implementasi dasar di `mechanics.rpy`:

```python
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
```

Pemanggilan di Bab Tiga:

```python
label bab3_archive:
    "Arion membuka gulungan tua itu, dan tangannya menyentuh noda darah kering di sudut halaman."
    call blood_memory(
        "archive",
        "Ia melihat sekilas: tangan Kaelen gemetar menandatangani laporan ritual, jauh sebelum malam robek langit.",
        "Ia menahan diri—rasanya seperti melanggar privasi seseorang yang sudah lama tiada.",
        "Apa pun yang ia lihat atau tidak lihat, satu hal tetap sama: nama itu, tertulis jelas, adalah namanya sendiri."
    )
    $ memory_archive_seen = True
    jump bab3_confrontation
```

---

## 6. Placeholder Aset (tanpa gambar asli)

```python
# characters.rpy
define ar = Character("Arion", color="#a3c9ff")
define ly = Character("Lyraelle", color="#c9a3ff")
define va = Character("Vantor", color="#ff6b6b")
define narrator = Character(None, kind=nvl)

# Background placeholder — ganti Solid(...) dengan path gambar nanti
image bg crypt = Solid("#1a1410")
image bg archive = Solid("#2a2a35")
image bg cathedral_day = Solid("#e8dcc8")
image bg wine_cellar = Solid("#241418")
image bg tower_moonlit = Solid("#10101f")   # untuk prolog
image bg memory_flash = Solid("#3d0000")     # untuk blood-memory

# CG placeholder
label show_cg_placeholder(desc):
    show text "[CG: [desc]]" at truecenter with dissolve
    return
```

Saat aset asli siap, tinggal ganti baris `Solid("#...")` jadi path file gambar — tidak ada perubahan struktur kode lain yang dibutuhkan.

---

## 7. Breakdown Task untuk Antigravity (kerjakan bertahap, jangan sekaligus)

1. **Task 1 — Scaffold**: Buat struktur folder/file sesuai Bagian 3, definisikan semua variabel (Bagian 2) dan placeholder karakter/background (Bagian 6). Semua label dibuat kosong dulu, cuma berisi `jump` ke label berikutnya sesuai flow diagram (Bagian 4). Test: game bisa dijalankan dari start sampai epilog tanpa error (dialog masih placeholder "TODO").
2. **Task 2 — Isi Prolog + Bab Satu**: Masukkan naskah asli, implementasikan Choice #1 dengan funneling ke titik sama, update `trust`.
3. **Task 3 — Isi Bab Dua**: Naskah bonding, tanpa choice besar.
4. **Task 4 — Implementasi mekanik blood-memory**: Bangun `mechanics.rpy` sesuai Bagian 5, uji coba dengan 1 dummy call dulu sebelum dipasang di naskah asli.
5. **Task 5 — Isi Bab Tiga**: Naskah + Choice #2 + pemanggilan blood-memory #1.
6. **Task 6 — Isi Bab Empat**: Naskah + Choice #3 + blood-memory #2.
7. **Task 7 — Isi Epilog**: Implementasikan percabangan baris berdasarkan `trust` (Bagian 4).
8. **Task 8 — Playtest penuh**: Jalankan dari awal sampai akhir minimal 3x dengan kombinasi choice berbeda, catat bug/inkonsistensi variabel.

Beri satu task per sesi ke Antigravity, minta dia commit (git) setiap task selesai, dan jalankan Ren'Py launcher untuk verifikasi sebelum lanjut ke task berikutnya.

---

## 8. Yang Masih Perlu Diputuskan Sebelum Mulai

- [ ] Apakah blood-memory butuh sound effect placeholder juga, atau visual saja dulu?
- [ ] Apakah Arion perlu sprite (kotak warna) sama sekali, atau full POV tanpa sprite sendiri?
- [ ] Nama file save/branding sementara untuk build MVP (title screen bisa placeholder teks polos dulu)
