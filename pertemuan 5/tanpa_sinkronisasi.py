import threading

saldo = 1000000

def tarik (nama, jumlah):
    global saldo

    if saldo >= jumlah:
        saldo = saldo - jumlah
        print (nama, 'berhasil')
    else:
        print (nama, 'ditolak')

t1 = threading.Thread(
    target = tarik, args= ('Andi', 700000))
t2 = threading.Thread(
    target= tarik, args= ('Budi', 700000))
t1.start(); t2.start()
t1.join(); t2.join()
