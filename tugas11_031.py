# Variabel global untuk analisis sentimen (sesuai ketentuan soal)
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

# Penyimpanan ulasan yang sudah dibersihkan
daftar_ulasan = []


def bersihkan_teks(teks):
    """Membersihkan spasi berlebih, mengubah ke huruf kecil, dan menghapus tanda baca."""
    hasil = teks.strip().lower()
    tanda_baca = ["!", "?", ".", ","]
    for tanda in tanda_baca:
        hasil = hasil.replace(tanda, "")
    return hasil


def tambah_ulasan(database_ulasan):
    """Fitur 1: Input, pembersihan, validasi, dan simpan ulasan ke list."""
    print("\n--- Input Ulasan Pengguna ---")
    try:
        ulasan_mentah = input("Masukkan kalimat ulasan: ")
    except EOFError:
        print("Input dibatalkan.")
        return

    ulasan_bersih = bersihkan_teks(ulasan_mentah)

    # Pastikan kalimat tidak kosong setelah dibersihkan
    if not ulasan_bersih:
        print("Error: Ulasan tidak boleh kosong setelah dibersihkan. Data tidak disimpan.")
        return

    database_ulasan.append(ulasan_bersih)
    print("Ulasan berhasil dibersihkan dan disimpan!")
    print(f"Hasil simpan: \"{ulasan_bersih}\"")


def analisis_sentimen(database_ulasan):
    """Fitur 2: Menghitung skor positif/negatif dari setiap ulasan tersimpan."""
    print("\n--- Analisis Sentimen Sederhana ---")
    if not database_ulasan:
        print("Belum ada ulasan tersimpan. Silakan input ulasan terlebih dahulu di menu 1.")
        return

    for idx, ulasan in enumerate(database_ulasan, start=1):
        kata_kata = ulasan.split()
        skor_pos = 0
        skor_neg = 0

        for kata in kata_kata:
            if kata in kata_positif:
                skor_pos += 1
            if kata in kata_negatif:
                skor_neg += 1

        if skor_pos > skor_neg:
            kesimpulan = "Ulasan cenderung POSITIF"
        elif skor_neg > skor_pos:
            kesimpulan = "Ulasan cenderung NEGATIF"
        else:
            kesimpulan = "Ulasan NETRAL / SEIMBANG"

        print(f"{idx}. \"{ulasan}\"")
        print(f"   Skor Positif: {skor_pos} | Skor Negatif: {skor_neg} -> {kesimpulan}")


def kata_paling_sering_muncul(database_ulasan):
    """Fitur 3: Menghitung frekuensi kata dengan dictionary dan menampilkan Top 3."""
    print("\n--- Top 3 Kata Paling Sering Muncul ---")
    if not database_ulasan:
        print("Belum ada ulasan tersimpan untuk dianalisis.")
        return

    teks_gabungan = " ".join(database_ulasan)
    semua_kata = teks_gabungan.split()

    frekuensi = {}
    for kata in semua_kata:
        frekuensi[kata] = frekuensi.get(kata, 0) + 1

    # Urutkan dari frekuensi tertinggi ke terendah
    terurut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

    print("Top 3 kata terpopuler:")
    for peringkat, (kata, jumlah) in enumerate(terurut[:3], start=1):
        print(f"{peringkat}. '{kata}' (muncul {jumlah} kali)")


def cek_keunikan_kata(database_ulasan):
    """Fitur 4: Menampilkan total kata dan jumlah kata unik menggunakan set."""
    print("\n--- Cek Keunikan Kata ---")
    if not database_ulasan:
        print("Belum ada ulasan tersimpan.")
        return

    daftar_kata = " ".join(database_ulasan).split()
    kata_unik = set(daftar_kata)

    print(f"Total jumlah kata dari semua ulasan : {len(daftar_kata)}")
    print(f"Total jumlah kata unik (tanpa duplikat): {len(kata_unik)}")


def tampilkan_menu():
    print("\n==========================================")
    print("   NLP TEXT PREPROCESSING & ANALYZER CLI   ")
    print("==========================================")
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen Sederhana")
    print("3. Kata Paling Sering Muncul (Top 3)")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")
    print("==========================================")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            tambah_ulasan(daftar_ulasan)
        elif pilihan == "2":
            analisis_sentimen(daftar_ulasan)
        elif pilihan == "3":
            kata_paling_sering_muncul(daftar_ulasan)
        elif pilihan == "4":
            cek_keunikan_kata(daftar_ulasan)
        elif pilihan == "5":
            print("\nTerima kasih telah menggunakan program analisis ulasan. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 1 sampai 5.")


if __name__ == "__main__":
    main()