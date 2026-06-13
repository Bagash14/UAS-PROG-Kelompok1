#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <map>
#include <set>
#include <algorithm>
#include <iomanip>
#include <numeric>
using namespace std;

struct Record { string tanggal, lokasi, parameter, satuan; double nilai; };

vector<string> PARAMS = {"Energy","Water","CO2","Waste"};
map<string,string> SATUAN = {{"Energy","kWh"},{"Water","L"},{"CO2","ppm"},{"Waste","kg"}};

// ── Baca CSV ──────────────────────────────────────────────────
vector<Record> bacaCSV(const string& path) {
    vector<Record> data;
    ifstream f(path);
    if (!f.is_open()) { cerr << "Error: File tidak ditemukan!\n"; exit(1); }
    string line;
    getline(f, line); // skip header
    while (getline(f, line)) {
        if (line.empty()) continue;
        istringstream ss(line); Record r; string v;
        getline(ss,r.tanggal,','); getline(ss,r.lokasi,',');
        getline(ss,r.parameter,','); getline(ss,v,','); getline(ss,r.satuan,',');
        r.nilai = stod(v);
        data.push_back(r);
    }
    return data;
}

// ── Rating ────────────────────────────────────────────────────
string getRating(double score) {
    if (score <= 40) return "Green";
    else if (score <= 70) return "Warning";
    else return "Critical";
}

// ── Tulis ke terminal dan file sekaligus ──────────────────────
void tulis(ofstream& f, const string& s) { cout << s; f << s; }

int main() {
    string dataPath = "../dataset/sustainability_data.csv";
    string outPath  = "../output/laporan_sustainability_cpp.txt";

    auto data = bacaCSV(dataPath);
    ofstream f(outPath);

    // Kumpulkan gedung
    set<string> gedungSet;
    for (auto& r : data) gedungSet.insert(r.lokasi);
    vector<string> gedungList(gedungSet.begin(), gedungSet.end());
    sort(gedungList.begin(), gedungList.end());

    // ── 1. Ringkasan ──────────────────────────────────────────
    string SEP  = string(58,'=') + "\n";
    string SEP2 = string(40,'-') + "\n";

    tulis(f, SEP);
    tulis(f, "   LAPORAN ANALISIS SUSTAINABILITY KAMPUS (C++)\n");
    tulis(f, SEP);

    tulis(f, "\n1. RINGKASAN DATA\n" + SEP2);
    tulis(f, "   Jumlah Record    : " + to_string(data.size()) + "\n");
    tulis(f, "   Jumlah Gedung    : " + to_string(gedungList.size()) + "\n");
    tulis(f, "   Jumlah Parameter : " + to_string(PARAMS.size()) + "\n");
    tulis(f, "   Parameter        : Energy, Water, CO2, Waste\n");

    // ── 2. Statistik ──────────────────────────────────────────
    map<string,double> pSum, pMax, pMin; map<string,int> pCnt;
    for (auto& p:PARAMS){pSum[p]=0;pMax[p]=-1;pMin[p]=999999;pCnt[p]=0;}
    for (auto& r:data) {
        pSum[r.parameter]+=r.nilai; pCnt[r.parameter]++;
        pMax[r.parameter]=max(pMax[r.parameter],r.nilai);
        pMin[r.parameter]=min(pMin[r.parameter],r.nilai);
    }

    tulis(f, "\n2. ANALISIS STATISTIK\n" + SEP2);
    for (auto& p:PARAMS) {
        ostringstream os; os << fixed << setprecision(2);
        os <<"\n   ["<<p<<"] ("<<SATUAN[p]<<")\n";
        os <<"   Rata-rata : "<<pSum[p]/pCnt[p]<<"\n";
        os <<"   Maksimum  : "<<pMax[p]<<"\n";
        os <<"   Minimum   : "<<pMin[p]<<"\n";
        tulis(f, os.str());
    }

    // ── 3. Analisis Kampus ────────────────────────────────────
    // Rata-rata per gedung per parameter
    map<string,map<string,double>> sumG, cntG;
    for (auto& r:data) { sumG[r.lokasi][r.parameter]+=r.nilai; cntG[r.lokasi][r.parameter]++; }
    map<string,map<string,double>> avg;
    for (auto& [g,pm]:sumG) for (auto& [p,s]:pm) avg[g][p]=s/cntG[g][p];

    map<string,string> labelMap = {{"Energy","Energi Tertinggi"},{"Water","Air Tertinggi"},
                                   {"CO2","CO2 Tertinggi"},{"Waste","Sampah Tertinggi"}};
    tulis(f, "\n3. ANALISIS KAMPUS (Rata-rata Tertinggi per Parameter)\n" + SEP2);
    for (auto& p:PARAMS) {
        string best; double bv=-1;
        for (auto& g:gedungList) if (avg[g][p]>bv){bv=avg[g][p];best=g;}
        ostringstream os; os<<fixed<<setprecision(2);
        os<<"   "<<left<<setw(18)<<labelMap[p]<<": "<<best<<" ("<<bv<<" "<<SATUAN[p]<<")\n";
        tulis(f, os.str());
    }

    // ── 4. Rating ─────────────────────────────────────────────
    // Rumus: (rata-rata gedung / nilai maks parameter) x 100%
    tulis(f, "\n4. KLASIFIKASI SUSTAINABILITY RATING\n");
    tulis(f, "   Rumus  : (Rata-rata Gedung / Nilai Maks Parameter) x 100%\n");
    tulis(f, "   0-40%  = Green  |  40-70% = Warning  |  >70% = Critical\n");
    tulis(f, SEP2);

    for (auto& g:gedungList) {
        tulis(f, "\n   " + g + ":\n");
        for (auto& p:PARAMS) {
            double score  = (avg[g][p] / pMax[p]) * 100.0;
            string rating = getRating(score);
            ostringstream os; os<<fixed<<setprecision(2);
            os<<"   "<<left<<setw(8)<<p<<": Rata="<<setw(7)<<right<<avg[g][p]
              <<" "<<left<<setw(4)<<SATUAN[p]<<" | Score="
              <<setw(5)<<right<<fixed<<setprecision(1)<<score
              <<"% | ["<<rating<<"]\n";
            tulis(f, os.str());
        }
    }

    tulis(f, "\n" + SEP);
    tulis(f, "   Laporan dibuat oleh program C++\n");
    tulis(f, SEP);

    f.close();
    cout << "\n   Laporan disimpan: " << outPath << "\n\n";
    return 0;
}
