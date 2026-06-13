# UAS-PROG-Kelompok1

## Nama Kelompok dan Anggota
- Kelompok: 1
- Anggota 1 - [Bagas Hadi Wibowo] - [25050874155]
- Anggota 2 - [Naufal Al-Kautsar Ibnu Sulton] - [25050874159]
- Anggota 3 - [Rayhan Maheswara Rajendralail] - [25050874164]
- Anggota 4 - [Muchammad Cheyssia Putra Winarko] - [25050874165]

---

## Deskripsi Proyek
Program analisis data sustainability kampus yang membaca dataset CSV berisi
data harian konsumsi energi, air, emisi CO₂, dan produksi sampah dari 20 gedung
kampus selama 1 tahun (29.200 record). Program menghasilkan ringkasan statistik,
identifikasi gedung dengan konsumsi tertinggi, serta klasifikasi sustainability
rating (Green / Warning / Critical) menggunakan rumus normalisasi persentase.
Program dibuat dalam dua bahasa: **C++** dan **Python**.

---

## Struktur Repository
```
UAS-PROG-KelompokXX/
├── cpp/
│   ├── main.cpp       ← Program C++
│   └── README.md      ← Penjelasan program C++
├── python/
│   ├── main.py        ← Program Python
│   └── README.md      ← Penjelasan program Python
├── dataset/
│   └── sustainability_data.csv
├── output/
│   ├── laporan_sustainability.txt      ← Output Python
│   └── laporan_sustainability_cpp.txt  ← Output C++
├── docs/
│   └── flowchart.png
└── README.md
```

---

## Cara Menjalankan Program Python
```bash
# Dari folder utama
python python/main.py

# Atau dari dalam folder python/
cd python
python main.py
```

## Cara Menjalankan Program C++
```bash
cd cpp
g++ -std=c++17 -o main main.cpp
./main
```

---

## Fitur Program
1. **Baca Dataset** — membaca `sustainability_data.csv` (29.200 record)
2. **Ringkasan Data** — jumlah record, gedung, dan parameter
3. **Analisis Statistik** — rata-rata, maksimum, minimum per parameter
4. **Analisis Kampus** — gedung dengan rata-rata tertinggi per parameter
5. **Sustainability Rating** — klasifikasi Green / Warning / Critical per gedung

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

### Contoh Perhitungan Gedung_A:
| Parameter | Rata-rata  | Nilai Maks | Score | Rating  |
|:----------|:-----------|:-----------|:------|:--------|
| Energy    | 162.77 kWh | 249.98     | 65.1% | Warning |
| Water     | 720.27 L   | 1199.71    | 60.0% | Warning |
| CO₂       | 622.51 ppm | 899.94     | 69.2% | Warning |
| Waste     | 34.24 kg   | 59.99      | 57.1% | Warning |

---

## Ringkasan Hasil Analisis

### Statistik Global
| Parameter | Rata-rata  | Maksimum   | Minimum    |
|:----------|:-----------|:-----------|:-----------|
| Energy    | 164.85 kWh | 249.98 kWh | 80.01 kWh  |
| Water     | 704.01 L   | 1199.71 L  | 200.04 L   |
| CO₂       | 624.41 ppm | 899.94 ppm | 350.01 ppm |
| Waste     | 32.31 kg   | 59.99 kg   | 5.03 kg    |

### Gedung dengan Rata-rata Tertinggi
| Parameter | Gedung   | Nilai      |
|:----------|:---------|:-----------|
| Energy    | Gedung_O | 171.59 kWh |
| Water     | Gedung_O | 728.51 L   |
| CO₂       | Gedung_E | 638.60 ppm |
| Waste     | Gedung_A | 34.24 kg   |

---

## Perbandingan C++ vs Python

| Aspek              | C++                  | Python                |
|:-------------------|:---------------------|:----------------------|
| Perlu compile      | Ya (g++ -std=c++17)  | Tidak                 |
| Jumlah baris       | ± 140 baris          | ± 152 baris           |
| Kecepatan eksekusi | Lebih cepat          | Lebih lambat          |
| Kemudahan kode     | Lebih kompleks       | Lebih mudah dibaca    |
| Library            | STL bawaan C++       | csv, os bawaan Python |
| Hasil output       | Identik              | Identik               |

---

## Link Video Presentasi
> [https://youtu.be/2UW9wQAx7As]
