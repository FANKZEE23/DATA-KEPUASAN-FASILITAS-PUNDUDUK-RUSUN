import pandas as pd
import matplotlib.pyplot as plt

# Membaca dataset
df = pd.read_csv("Pendataan Penduduk 2026  (Jawaban) - Form Responses 1.csv")

# Informasi dataset
print("=" * 50)
print("INFORMASI DATASET")
print("=" * 50)
print(f"Jumlah Responden : {len(df)}")
print(f"Jumlah Variabel  : {len(df.columns)}")
print("\nDaftar Kolom:")
for col in df.columns:
    print("-", col)

# Menghapus kolom yang tidak dianalisis
analisis_cols = [col for col in df.columns if col not in ["Timestamp", "Nama"]]

# Analisis frekuensi setiap pertanyaan
for col in analisis_cols:
    print("\n" + "=" * 50)
    print(f"PERTANYAAN:\n{col}")
    print("=" * 50)

    frekuensi = df[col].value_counts(dropna=False)

    print("\nFrekuensi Jawaban:")
    print(frekuensi)

    # Membuat grafik
    plt.figure(figsize=(8, 4))
    frekuensi.plot(kind="bar")
    plt.title(col[:50] + "...")
    plt.ylabel("Jumlah Responden")
    plt.tight_layout()

    # Nama file grafik
    nama_file = (
        col.replace("?", "")
        .replace("/", "_")
        .replace(" ", "_")[:30]
        + ".png"
    )

    plt.savefig(nama_file)
    plt.close()

print("\nAnalisis selesai.")
print("Grafik telah disimpan dalam folder project.")
