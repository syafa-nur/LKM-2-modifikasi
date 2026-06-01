from akunbank.akunbank import AkunBank

akun1 = AkunBank("123", "Hafidz", 10000)
akun2 = AkunBank("234", "Almira", 10000)


akun1.tarik_tunai(3000)
akun2.transfer(akun1, 2000)

akun1.tampilkan_riwayat()

akun1.cek_saldo()
akun2.cek_saldo()