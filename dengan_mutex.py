import threading

saldo = 1000000
kunci = threading.Lock() # mutex

def tarik_aman (nama, jumlah) :
    global saldo
    kunci.acquire() # Lock
    try :
        if saldo >= jumlah :
            saldo = saldo - jumlah
            print (nama, 'berhasil')
        else :
            print (nama, 'ditolak')
    finally :
        kunci.release() #unlock

#thread sama seperti kiri
#hasil : selalu benar
#saldo akhir : 300000