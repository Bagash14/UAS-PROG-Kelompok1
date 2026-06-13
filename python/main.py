import csv
import os

def hitung_rating(score):
    if score <= 40.0:
        return "Green"
    elif score <= 70.0:
        return "Warning"
    else:
        return "Critical"

def main():
    BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_input  = os.path.join(BASE_DIR, 'dataset', 'sustainability_data.csv')
    file_output = os.path.join(BASE_DIR, 'output', 'laporan_sustainability.txt')

    if not os.path.exists(os.path.join(BASE_DIR, 'output')):
        os.makedirs(os.path.join(BASE_DIR, 'output'))

    semua_energy, semua_water, semua_co2, semua_waste = [], [], [], []
    database_mentah = {}
    total_baris_csv = 0

    # 1. MEMBACA DATA
    try:
        with open(file_input, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                total_baris_csv += 1
                gedung = row['lokasi'].strip()
                param  = row['parameter'].strip()
                nilai  = float(row['nilai'])

                if gedung not in database_mentah:
                    database_mentah[gedung] = {'Energy': [], 'Water': [], 'CO2': [], 'Waste': []}
                if param in database_mentah[gedung]:
                    database_mentah[gedung][param].append(nilai)

                if param == 'Energy': semua_energy.append(nilai)
                elif param == 'Water': semua_water.append(nilai)
                elif param == 'CO2':   semua_co2.append(nilai)
                elif param == 'Waste': semua_waste.append(nilai)

    except FileNotFoundError:
        print(f"Error: File '{file_input}' tidak ditemukan.")
        return

    # Nilai maks, min, rata global
    max_energy = max(semua_energy); min_energy = min(semua_energy)
    max_water  = max(semua_water);  min_water  = min(semua_water)
    max_co2    = max(semua_co2);    min_co2    = min(semua_co2)
    max_waste  = max(semua_waste);  min_waste  = min(semua_waste)

    rata_energy = sum(semua_energy) / len(semua_energy)
    rata_water  = sum(semua_water)  / len(semua_water)
    rata_co2    = sum(semua_co2)    / len(semua_co2)
    rata_waste  = sum(semua_waste)  / len(semua_waste)

    # Rata-rata per gedung per parameter
    nama_gedung_sorted = sorted(database_mentah.keys())
    avg = {}
    for g in nama_gedung_sorted:
        avg[g] = {
            'Energy': sum(database_mentah[g]['Energy']) / len(database_mentah[g]['Energy']),
            'Water' : sum(database_mentah[g]['Water'])  / len(database_mentah[g]['Water']),
            'CO2'   : sum(database_mentah[g]['CO2'])    / len(database_mentah[g]['CO2']),
            'Waste' : sum(database_mentah[g]['Waste'])  / len(database_mentah[g]['Waste']),
        }

    # Gedung tertinggi per parameter
    gedung_max_energy = max(nama_gedung_sorted, key=lambda g: avg[g]['Energy'])
    gedung_max_water  = max(nama_gedung_sorted, key=lambda g: avg[g]['Water'])
    gedung_max_co2    = max(nama_gedung_sorted, key=lambda g: avg[g]['CO2'])
    gedung_max_waste  = max(nama_gedung_sorted, key=lambda g: avg[g]['Waste'])

    # 2. MENYUSUN LAPORAN
    SEP  = '=' * 58
    SEP2 = '-' * 40
    L    = []

    L.append(SEP)
    L.append('   LAPORAN ANALISIS SUSTAINABILITY KAMPUS (PYTHON)')
    L.append(SEP)

    # Ringkasan
    L.append('\n1. RINGKASAN DATA')
    L.append(SEP2)
    L.append(f'   Jumlah Record    : {total_baris_csv}')
    L.append(f'   Jumlah Gedung    : {len(database_mentah)}')
    L.append(f'   Jumlah Parameter : 4')
    L.append(f'   Parameter        : Energy, Water, CO2, Waste')

    # Statistik
    L.append('\n2. ANALISIS STATISTIK')
    L.append(SEP2)
    L.append(f'\n   [Energy] (kWh)')
    L.append(f'   Rata-rata : {rata_energy:.2f}')
    L.append(f'   Maksimum  : {max_energy:.2f}')
    L.append(f'   Minimum   : {min_energy:.2f}')
    L.append(f'\n   [Water] (L)')
    L.append(f'   Rata-rata : {rata_water:.2f}')
    L.append(f'   Maksimum  : {max_water:.2f}')
    L.append(f'   Minimum   : {min_water:.2f}')
    L.append(f'\n   [CO2] (ppm)')
    L.append(f'   Rata-rata : {rata_co2:.2f}')
    L.append(f'   Maksimum  : {max_co2:.2f}')
    L.append(f'   Minimum   : {min_co2:.2f}')
    L.append(f'\n   [Waste] (kg)')
    L.append(f'   Rata-rata : {rata_waste:.2f}')
    L.append(f'   Maksimum  : {max_waste:.2f}')
    L.append(f'   Minimum   : {min_waste:.2f}')

    # Analisis Kampus
    L.append('\n3. ANALISIS KAMPUS (Rata-rata Tertinggi per Parameter)')
    L.append(SEP2)
    L.append(f'   {"Energi Tertinggi":18s}: {gedung_max_energy} ({avg[gedung_max_energy]["Energy"]:.2f} kWh)')
    L.append(f'   {"Air Tertinggi":18s}: {gedung_max_water} ({avg[gedung_max_water]["Water"]:.2f} L)')
    L.append(f'   {"CO2 Tertinggi":18s}: {gedung_max_co2} ({avg[gedung_max_co2]["CO2"]:.2f} ppm)')
    L.append(f'   {"Sampah Tertinggi":18s}: {gedung_max_waste} ({avg[gedung_max_waste]["Waste"]:.2f} kg)')

    # Rating
    L.append('\n4. KLASIFIKASI SUSTAINABILITY RATING')
    L.append('   Rumus  : (Rata-rata Gedung / Nilai Maks Parameter) x 100%')
    L.append('   0-40%  = Green  |  40-70% = Warning  |  >70% = Critical')
    L.append(SEP2)

    for gedung in nama_gedung_sorted:
        score_energy = (avg[gedung]['Energy'] / max_energy) * 100
        score_water  = (avg[gedung]['Water']  / max_water)  * 100
        score_co2    = (avg[gedung]['CO2']    / max_co2)    * 100
        score_waste  = (avg[gedung]['Waste']  / max_waste)  * 100

        L.append(f'\n   {gedung}:')
        L.append(f'   {"Energy":8s}: Rata={avg[gedung]["Energy"]:7.2f} kWh  | Score={score_energy:5.1f}% | [{hitung_rating(score_energy)}]')
        L.append(f'   {"Water":8s}: Rata={avg[gedung]["Water"]:7.2f} L    | Score={score_water:5.1f}% | [{hitung_rating(score_water)}]')
        L.append(f'   {"CO2":8s}: Rata={avg[gedung]["CO2"]:7.2f} ppm  | Score={score_co2:5.1f}% | [{hitung_rating(score_co2)}]')
        L.append(f'   {"Waste":8s}: Rata={avg[gedung]["Waste"]:7.2f} kg   | Score={score_waste:5.1f}% | [{hitung_rating(score_waste)}]')

    L.append('\n' + SEP)
    L.append('   Laporan dibuat oleh program Python')
    L.append(SEP)

    teks_laporan = '\n'.join(L)
    print(teks_laporan)

    with open(file_output, mode='w', encoding='utf-8') as f_out:
        f_out.write(teks_laporan)

    print(f'\n   Laporan disimpan: {file_output}')

main()
