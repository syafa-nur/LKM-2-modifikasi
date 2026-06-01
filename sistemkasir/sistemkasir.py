class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok


class Keranjang:
    def __init__(self, member=False):
        self.daftar_barang = []
        self.member = member  
        
    def cek_stok(self, produk, jumlah):
        return produk.stok >= jumlah

    def tambah_produk(self, produk_baru, jumlah):
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
        elif self.cek_stok(produk_baru, jumlah):
            self.daftar_barang.append((produk_baru, jumlah))
            produk_baru.stok -= jumlah
            print(f"Berhasil menambah: {produk_baru.nama} x{jumlah}")
        else:
            print(f"Stok {produk_baru.nama} tidak cukup!")

    def hapus_produk(self, produk_nama):
        for barang in self.daftar_barang:
            if barang[0].nama == produk_nama:
                self.daftar_barang.remove(barang)
                print(f"{produk_nama} dihapus dari keranjang")
                return
        print("Produk tidak ditemukan di keranjang")

    def hitung_total(self):
        total = 0
        for produk, jumlah in self.daftar_barang:
            total += produk.harga * jumlah
        return total

    def cetak_struk(self):
        print("Struk Belanja")
        for produk, jumlah in self.daftar_barang:
            print(f"- {produk.nama} x{jumlah} : Rp{produk.harga * jumlah}")

        total = self.hitung_total()

        if self.member:
            diskon_member = total * 0.05
            print(f"Diskon Member (5%) : -Rp{diskon_member}")
            total -= diskon_member

        if total > 100000:
            diskon = total * 0.1
            print(f"Diskon (10%) : -Rp{diskon}")
            total -= diskon

        ppn = total * 0.11
        print(f"PPN (11%) : Rp{ppn}")
        total += ppn

        print(f"Total Akhir : Rp{total}")
        return total

    def bayar(self, uang_diterima):
        total = self.cetak_struk()

        if uang_diterima >= total:
            kembalian = uang_diterima - total
            print(f"Pembayaran berhasil. Kembalian: Rp{kembalian}")
        else:
            print("Uang tidak cukup!")