# Program Python — Analisis Sustainability Kampus

Program ini ditulis menggunakan bahasa **Python 3** untuk menganalisis data
sustainability kampus dari file CSV dan menghasilkan laporan dalam format `.txt`.

---

## Persyaratan Sistem

| Kebutuhan | Keterangan                       |
|:----------|:---------------------------------|
| Python    | Python 3.6 atau lebih baru       |
| Library   | Hanya bawaan Python (csv, os)    |
| OS        | Windows / Linux / macOS          |

Tidak perlu install library tambahan apapun.

---

## Cara Instalasi Python (jika belum ada)

**Windows / macOS:**
1. Download Python di python.org
2. Saat install, centang **"Add Python to PATH"**
3. Cek dengan perintah: `python --version`

**Linux:**
```bash
sudo apt install python3
```

---

## Cara Menjalankan Program

Program bisa dijalankan dari **folder mana saja** karena path sudah otomatis:

**Dari folder utama:**
```bash
python python/main.py
```

**Dari dalam folder python/:**
```bash
cd python
python main.py
```

Tidak perlu compile, program langsung berjalan.

---

## Struktur Kode

| Fungsi / Variabel    | Kegunaan                                            |
|:---------------------|:----------------------------------------------------|
| `hitung_rating()`    | Menentukan rating Green / Warning / Critical        |
| `BASE_DIR`           | Path otomatis ke folder utama proyek                |
| `database_mentah`    | Menyimpan nilai harian per gedung per parameter     |
| `semua_energy` dst   | Menyimpan nilai harian untuk mencari nilai maksimum |
| `avg`                | Menyimpan rata-rata per gedung per parameter        |
| `main()`             | Fungsi utama yang menjalankan seluruh program       |

---

## Alur Program

```
Baca CSV → Kumpulkan nilai per gedung per parameter
         → Hitung nilai maks global per parameter
         → Hitung rata-rata per gedung
         → Hitung Score = (rata-rata / maks) × 100%
         → Tentukan rating (Green/Warning/Critical)
         → Tampilkan & simpan laporan ke .txt
```

---

## Cara Menentukan Sustainability Rating

### Rumus:
```
Score = (Rata-rata Gedung ÷ Nilai Maksimum Parameter) × 100%
```

### Klasifikasi:
| Score      | Rating   |
|:-----------|:---------|
| 0% – 40%   | Green    |
| 40% – 70%  | Warning  |
| > 70%      | Critical |

### Contoh Gedung_A Energy:
```
Rata-rata Gedung_A Energy = 162.77 kWh
Nilai maksimum Energy     = 249.98 kWh

Score = (162.77 ÷ 249.98) × 100% = 65.1% → Warning
```

---

## Output Program

Setelah dijalankan:
1. **Tampil di terminal** secara langsung
2. **Tersimpan otomatis** di `output/laporan_sustainability.txt`

Isi output:
- Ringkasan data (jumlah record, gedung, parameter)
- Analisis statistik per parameter (rata-rata, maksimum, minimum)
- Gedung dengan rata-rata tertinggi per parameter
- Klasifikasi sustainability rating setiap gedung

---

## Perbedaan Python vs C++

| Aspek          | Python                | C++                    |
|:---------------|:----------------------|:-----------------------|
| Perlu compile  | Tidak, langsung jalan | Ya, harus compile dulu |
| Kemudahan kode | Lebih mudah dibaca    | Lebih kompleks         |
| Kecepatan      | Lebih lambat          | Lebih cepat            |
| Hasil output   | Identik dengan C++    | Identik dengan Python  |

