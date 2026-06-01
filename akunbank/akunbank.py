class AkunBank:
    def __init__(self, nomor, pemilik, saldo_awal):
        self.nomor = nomor 
        self.pemilik = pemilik
        self.saldo = saldo_awal
        self.riwayat=[]
  
    def cek_saldo(self):
        print(f"Saldo {self.pemilik}: Rp{self.saldo}")
    
    def tarik_tunai(self, jumlah):
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
        elif self.saldo >= jumlah:
            self.saldo -= jumlah
            print(f"Tarik tunai Rp{jumlah} berhasil")
            self.tambah_riwayat(f"Tarik tunai Rp{jumlah}")
        else:
            print("Saldo tidak cukup!")
        
    def biaya_admin(self):
        biaya = 2500
        if self.saldo >= biaya:
            self.saldo -= biaya
            print(f"{self.pemilik} membayar biaya admin Rp {biaya}.")
        else:
            print("Saldo tidak cukup untuk membayar dengan biaya admin.")
            
    def transfer(self, tujuan, jumlah):
        biaya = 2500
        total = jumlah + biaya

        if jumlah <= 0:
            print("Jumlah transfer harus lebih dari 0!")
        elif self.saldo >= total:
            self.saldo -= total
            tujuan.saldo += jumlah 
            print(f"Transfer Rp{jumlah} ke {tujuan.pemilik} Berhasil! (Biaya admin Rp{biaya})")
        
            self.tambah_riwayat(f"Transfer Rp{jumlah} ke {tujuan.pemilik}")
            tujuan.tambah_riwayat(f"Menerima Rp{jumlah} dari {self.pemilik}")
        
        else:
            print("Transfer Gagal: Saldo tidak cukup.")
    
    def tambah_riwayat(self, transaksi):
        self.riwayat.append(transaksi) 
    def tampilkan_riwayat(self):
        print(f"Riwayat Transaksi {self.pemilik}:")
        for transaksi in self.riwayat:
            print(transaksi)    
            
        
