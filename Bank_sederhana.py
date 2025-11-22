from datetime import datetime as dt

class Nasabah:
    def __init__(self,nama,no_rek,saldo):
        self.nama = nama
        self._no_rek = no_rek
        self.__saldo = saldo
        self.__poin = 0
        self.__riwayat = []
        
    def menabung(self,jumlah):
        cashback =jumlah * 0.001
        total = jumlah + cashback
        self.__saldo += total
        self.__catat("Menabung", f"Setor Rp{jumlah:,} + cashback Rp{cashback:,.0f}")
        
    def belanja(self,jumlah):
        if jumlah > self.__saldo:
            print("saldo anda tidak cukupp")
            return
        self.__saldo -= jumlah
        poin = jumlah // 10000
        self.__poin += poin
        self.__catat("Belanja", f"telah keluar Rp{jumlah:,} (dapat {poin} poin)")
        
    def reward(self, jenis):
        if jenis == 100 and self.__poin >= 100:
            self.__poin -= 100
            hadiah = "Voucher Belanja Rp50.000"
        elif jenis == 200 and self.__poin >= 200:
            self.__poin -= 200
            hadiah = "Saldo Rp100.000"
            self.__saldo += 100000
        elif jenis == 500 and self.__poin >= 500:
            self.__poin -= 500
            hadiah = "Smartwatch BCN Edition"
        else:
            hadiah = "Poin tidak cukup"
            self.__catat("Reward Gagal", hadiah)
            return  
        
        self.__catat("Reward", f"Tukar {jenis} poin dengan {hadiah}")

    def tampil_info(self):
        print("\n==== INFORMASI NASABAH ====")
        print(f"Nama : {self.nama}\nNo. Rekening : {self._no_rek}\nSaldo : Rp{self.__saldo:,.0f}\nPoin : {self.__poin}")
        print("============================\n")
         
    def cek_saldo(self):
        print(f"Saldo saat ini: Rp{self.__saldo:,.0f}")
    
    def cek_poin(self):
        print(f"Jumlah poin: {self.__poin}")
        
    def __catat(self,tindakan,keterangan):
        waktu = dt.now().strftime("%d/%m/%Y %H:%M:%S")
        self.__riwayat.append(f"{waktu} : {tindakan} : {keterangan}")
        
    def generate_riwayat_transaksi(self):
        print("\n=========== RIWAYAT TRANSAKSI BANK CERDAS NUSANTARA ===========")
        print("No | Waktu              | Jenis    | Keterangan")
        print("--------------------------------------------------------------")
        for i, r in enumerate(self.__riwayat, start=1):
            print(f"{i}. {r}")
        print("--------------------------------------------------------------")
        print(f"Saldo Akhir : Rp{self.__saldo:,.0f}")
        print(f"Poin Akhir  : {self.__poin}")
        print("==============================================================\n")
            
nasabah1 = Nasabah("Rayyan Indra Mardhani", "524041126", 0)
nasabah1.menabung(10000000)
nasabah1.belanja(250000)
nasabah1.belanja(125000)
nasabah1.belanja(3000000)
nasabah1.menabung(6000000)
nasabah1.reward(500)
nasabah1.reward(200)

nasabah1.tampil_info()
nasabah1.generate_riwayat_transaksi()
        
        
        