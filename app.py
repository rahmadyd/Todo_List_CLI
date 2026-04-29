import json 


#ruang tugas kita
tugas = []


def tampilan_menu():
    """ Tampilkan tugas yang harus dikerjakan"""
    print("\n📝 Aplikasi Tugas")
    print("===================")
    print("1. Tambah tugas baru")
    print("2. Tampilkan semua tugas")
    print("3. Tandai tugas selesai")
    print("4. Hapus tugas")
    print("5. Simpan dan Keluar")
    print("===================")


def tambah_tugas():
    """Tambahkan tugas baru ke dalam daftar"""
    nama_tugas = input("Apa yang ingin kamu lakukan?: ")
    if nama_tugas.strip(): 
        tugas.append({
            "tugas": nama_tugas, 
            "Selesai": False})
        print(f"✔ Ditambahkan: '{nama_tugas}'.")
    else:
        print("Maaf, kamu tidak bisa menambahkan tugas yang isinya kosong.")


def tampilkan_tugas():
    """Tampilkan semua tugas yang ada"""
    if not tugas:
        print("\n🎉 Tidak ada tugas!")
        return
    
    print(f"\n📝 Kamu memiliki {len(tugas)} tugas: ")
    print("-" * 30)


    for i, item in enumerate(tugas, 1):
        status = "✅" if item ["Selesai"] else "⏳"

        tugas_teks = item["tugas"]

        if item ["Selesai"]:
            tugas_teks = f"--{tugas_teks}--"

        print(f"{i}. {status} {tugas_teks}")

def tugas_selesai():
    """Tandai tugas yang selesai"""
    if not tugas:
        print("Tidak ada tugas apapun")
        return
    
    tampilkan_tugas()
    try:
        nomor_tugas = int(input("Tugas mana yang sudah selesai?: "))
        if 1<= nomor_tugas <= len(tugas):
            tugas[nomor_tugas - 1]["Selesai"]   = True
            nama_tugas = tugas[nomor_tugas - 1]["tugas"]
            print(f"Tandai '{nama_tugas}' selesai")
        else:
            print("Tugas itu tidak ada dalam daftar")
    except ValueError:
        print("Mohon masukan nomor yang valid")


def hapus_tugas():
    """Hapus tugas dari daftar"""
    if not tugas:
        print("Tidak ada tugas yang dihapus")
        return
    
    tampilkan_tugas()
    try:
        nomor_tugas = int(input("\n Tugas yang mana yang ingin dihapus? (Masukkan nomornya): "))
        if 1 <= nomor_tugas <= len(tugas):
            hapus_tugas = tugas.pop(nomor_tugas-1)
            print(f"Terhapus: '{hapus_tugas['tugas']}'")
        else:
            print("Tugas itu tidak ada dalam daftar")
    except ValueError:
        print("Masukkan nomor yang valid")


def simpan_tugas():
    """Simpan tugas ke dalam file"""
    try:
        with open("tugasku.json", "w") as file:
            json.dump(tugas, file, indent=2)
        print("Tugas berhasil disimpan")
    except:
        print(f"Maaf, tugas tidak dapat disimpan")

def muat_tugas():
    """Memuat tugas dari file"""
    global tugas
    try:
        with open("tugasku.json", "r") as file:
            tugas = json.load(file)
        print(f"Muat {len(tugas)} tugas yang tersimpan!")
    except FileNotFoundError:
        print("Tidak ada yang tersimpan di dalam file")
    except Exception as e:
        print(f"Tidak dapat memuat tugas: {e}")
        

def main():
    """Main Program Perulangan"""
    print("Selamat datang di personal aplikasi tugasku")
    muat_tugas()

    while True:
        tampilan_menu()
        pilih = input("\nMasukan pilihan yang kamu inginkan? (1-5): ").strip()
        print("Kamu pilih nomor: ", pilih)

        if pilih == "1":
            tambah_tugas()
        elif pilih == "2":
            tampilkan_tugas()
        elif pilih == "3":
            tugas_selesai()
        elif pilih == "4":
            hapus_tugas()
        elif pilih == "5":
            simpan_tugas()
            print("Terima kasih telah menggunakan aplikasi ini, bye-bye")
            break
        else:
            print("Hmm, pilihan yang kamu masukan tidak valid. Coba lagi")


if __name__ == "__main__":
    main()    