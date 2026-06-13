# Program C++ — Analisis Sustainability Kampus

Program ini ditulis menggunakan bahasa **C++** dengan standar **C++17** untuk
menganalisis data sustainability kampus dari file CSV dan menghasilkan laporan
dalam format `.txt`.

---

## Persyaratan Sistem

| Kebutuhan | Keterangan                          |
|:----------|:------------------------------------|
| Compiler  | g++ dengan dukungan C++17           |
| OS        | Windows / Linux / macOS             |
| Library   | Hanya Standard Library (STL bawaan) |

---

## Cara Instalasi Compiler (jika belum ada)

**Windows:**
1. Download MinGW dari mingw-w64.org
2. Install dan tambahkan ke PATH
3. Cek dengan perintah: `g++ --version`

**Linux:**
```bash
sudo apt install g++
```

**macOS:**
```bash
xcode-select --install
```

---

## Cara Menjalankan Program

### Step 1 — Masuk ke folder cpp
```bash
cd cpp
```

### Step 2 — Compile program
```bash
g++ -std=c++17 -o main main.cpp
```
Jika tidak ada pesan error, compile berhasil.

### Step 3 — Jalankan program

**Linux / macOS:**
```bash
./main
```

**Windows:**
```bash
main.exe
```

---

## Struktur Kode

| Fungsi / Variabel | Kegunaan                                              |
|:------------------|:------------------------------------------------------|
| `struct Record`   | Menyimpan satu baris data CSV (lokasi, parameter, dll)|
| `PARAMS`          | List nama parameter: Energy, Water, CO2, Waste        |
| `SATUAN`          | Map satuan per parameter                              |
| `bacaCSV()`       | Membaca file CSV baris per baris ke dalam vector      |
| `getRating()`     | Menentukan rating Green / Warning / Critical          |
| `tulis()`         | Menulis teks ke terminal dan file sekaligus           |
| `main()`          | Fungsi utama yang menjalankan seluruh program         |

---

## Alur Program

```
Baca CSV → Kumpulkan nilai per gedung per parameter
         → Hitung nilai maks, min, rata global per parameter
         → Hitung rata-rata per gedung per parameter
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

### Contoh Gedung_E CO2:
```
Rata-rata Gedung_E CO2 = 638.60 ppm
Nilai maksimum CO2     = 899.94 ppm

Score = (638.60 ÷ 899.94) × 100% = 71.0% → Critical
```

---

## Output Program

Setelah dijalankan:
1. **Tampil di terminal** secara langsung
2. **Tersimpan otomatis** di `output/laporan_sustainability_cpp.txt`

Isi output:
- Ringkasan data (jumlah record, gedung, parameter)
- Analisis statistik per parameter (rata-rata, maksimum, minimum)
- Gedung dengan rata-rata tertinggi per parameter
- Klasifikasi sustainability rating setiap gedung

---

## Perbedaan C++ vs Python

| Aspek          | C++                   | Python                 |
|:---------------|:----------------------|:-----------------------|
| Perlu compile  | Ya (g++ -std=c++17)   | Tidak                  |
| Kecepatan      | Lebih cepat           | Lebih lambat           |
| Kemudahan kode | Lebih kompleks        | Lebih mudah dibaca     |
| Hasil output   | Identik dengan Python | Identik dengan C++     |
