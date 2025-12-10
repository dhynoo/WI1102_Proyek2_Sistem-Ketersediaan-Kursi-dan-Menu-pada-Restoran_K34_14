A = ['O','O','O','O']
B = ['O','O','O','O']
C = ['O','O','O','O']
D = ['O','O','O','O']

stok_miayam = 30
stok_lemontea = 30

A_space = 4
B_space = 4
C_space = 4
D_space = 4
total_space = 16

a ="TERSEDIA"
b = "HABIS"
c = a
d = a

buka = 1

def makanan(stok_miayam,stok_lemontea):
    int_miayam = int(input("Masukkan porsi mi ayam dipesan : "))
    int_lemon_tea = int(input("Masukkan porsi lemon tea dipesan : "))
    stok_miayam-=int_miayam
    stok_lemontea-=int_lemon_tea 
        
    return stok_miayam,stok_lemontea

def cek2kursi(x) :
    temp_a = 0
    for i in range (0,2,1):
            if x[i] == x[i+2] and x[i] == 'O':
                temp_a+=1
                break
    if temp_a >0 :
        return True
    else :
        return False


def isi(meja,orang):
    if orang == 1 :
        isi_1(meja)
    if orang == 2 :
        isi_2(meja)
    if orang == 3 :
        isi_3(meja)
    if orang ==4 :
        isi_4(meja)

def isi_1(x):
    for i in range (4):
            if x[i] == 'O' :
                x[i] = 'X'
                break
            else :
                continue

def isi_2(x):
    for i in range (0,2,1):
            if x[i] == x[i+2] and x[i] == 'O':
                x[i] = 'X'
                x[i+2] = 'X'
                break
            else :
                continue

def isi_3(x):
    temp_awal = 0
    temp_akhir = 4
    for i in range(2) :
        if x[temp_awal] =='O'and x[temp_awal + 2]=='O':
            if x[temp_akhir-3] == 'O' :
                x[temp_awal] = 'X'
                x[temp_akhir-3] = 'X'
                x[temp_awal + 2] ='X'
                break
            elif x[temp_akhir-1] == 'O':
                x[temp_akhir-1] = 'X' 
                x[temp_awal] = 'X'
                x[temp_awal+2] ='X'
                break
        else :
            temp_awal+=1
            temp_akhir-=1

def isi_4(x):
    for i in range(4) :
        x[i] = 'X'

def tampil():
    print(" ")
    print(f"Kursi tersedia : {total_space}")
    print("==========================")
    print("|","\t" , A[0] , A[1] ,"  ", B[0] , B[1], " \t",'|')
    print("|","\t" , A[2] , A[3] ,"  ", B[2] , B[3], " \t",'|')
    print("|", "\t \t \t |")
    print("|","\t" ,C[0] , C[1] ,"  ", D[0] , D[1], " \t", '|')
    print("|","\t" ,C[2] , C[3] ,"  ", D[2] , D[3], " \t", '|')
    print("==========================")
    print("Mi ayam  \t" + c)
    print("Lemon tea\t" + d)

def tampilakhir():
    print(" ")
    print("Terima kasih atas kunjungannya ")
    print("==========================")
    print("|","\t" , A[0] , A[1] ,"  ", B[0] , B[1], " \t",'|')
    print("|","\t" , A[2] , A[3] ,"  ", B[2] , B[3], " \t",'|')
    print("|", "\t \t \t |")
    print("|","\t" ,C[0] , C[1] ,"  ", D[0] , D[1], " \t", '|')
    print("|","\t" ,C[2] , C[3] ,"  ", D[2] , D[3], " \t", '|')
    print("==========================")
    print("Besok buka pukul 08.00 - 11.00")

def keluar(meja,orang,space):
    pelanggan_di_meja = space
    temp_i = 0
    while (pelanggan_di_meja > 0) :
        if meja[temp_i] == 'X':
            meja[temp_i] = 'O'
            pelanggan_di_meja-=1
        else :
            temp_i+=1

while (buka == 1):
    if stok_miayam <= 0 :
        c = b
    if stok_lemontea <= 0 :
        d = b
    print('')
    print("Selamat datang di Warung Mi Ayam Pak Ruly")
    tampil()    
    kondisi = int(input("Masukkan Perintah!\n1. Pelanggan keluar\n2. Pelanggan masuk\n3. Tutup Toko\nMasukkan : "))
    if kondisi == 3 :
        buka = 0
    elif kondisi == 1 :
        meja_keluar = str(input("Masukkan meja pelanggan : "))
        orang_keluar = int(input("Masukkan jumlah pelanggan : "))
        if meja_keluar == 'A' :
            keluar(A,orang_keluar,4-A_space)
            total_space+=orang_keluar
            A_space += orang_keluar
        elif meja_keluar == 'B' :
            keluar(B,orang_keluar,4-B_space)
            total_space+=orang_keluar
            B_space += orang_keluar
        elif meja_keluar == 'C' :
            keluar(C,orang_keluar,4-C_space)
            total_space+=orang_keluar
            C_space += orang_keluar
        else :
            keluar(D,orang_keluar,4-D_space)
            total_space+=orang_keluar
            D_space += orang_keluar

    elif kondisi == 2:
        temp_check = 0
        temp_batas = 0

        temp_meja = str(input("Masukkan meja pelanggan : "))
        temp_orang = int(input("Masukkan jumlah pelanggan : "))
        if temp_meja == 'A' and A_space >= temp_orang :
            if temp_orang == 2 :
                batas_cek2kursi = cek2kursi(A)
                if batas_cek2kursi == True :
                    isi(A, temp_orang)
                    stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                    A_space-=temp_orang
                    total_space-=temp_orang
                else :
                    print("Meja Penuh!")
                    temp_batas = input("(Tekan enter untuk melanjutkan)")
            else :
                isi(A, temp_orang)
                stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                A_space-=temp_orang
                total_space-=temp_orang
        elif temp_meja == 'B' and B_space >= temp_orang :
            if temp_orang == 2 :
                batas_cek2kursi = cek2kursi(B)
                if batas_cek2kursi == True :
                    isi(B, temp_orang)
                    stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                    B_space-=temp_orang
                    total_space-=temp_orang
                else :
                    print("Meja Penuh!")
                    temp_batas = input("(Tekan enter untuk melanjutkan)")
            else :
                isi(B, temp_orang)
                stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                B_space-=temp_orang
                total_space-=temp_orang
        elif temp_meja == 'C' and C_space >= temp_orang :
            if temp_orang == 2 :
                batas_cek2kursi = cek2kursi(C)
                if batas_cek2kursi == True :
                    isi(C, temp_orang)
                    stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                    C_space-=temp_orang
                    total_space-=temp_orang
                else :
                    print("Meja Penuh!")
                    temp_batas = input("(Tekan enter untuk melanjutkan)")
            else :
                isi(C, temp_orang)
                stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                C_space-=temp_orang
                total_space-=temp_orang
        elif temp_meja =='D' and D_space >= temp_orang :
            if temp_orang == 2 :
                batas_cek2kursi = cek2kursi(D)
                if batas_cek2kursi == True :
                    isi(D, temp_orang)
                    stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                    D_space-=temp_orang
                    total_space-=temp_orang
                else :
                    print("Meja Penuh!")
                    temp_batas = input("(Tekan enter untuk melanjutkan)")
            else :
                isi(D, temp_orang)
                stok_miayam , stok_lemontea = makanan(stok_miayam,stok_lemontea)
                D_space-=temp_orang
                total_space-=temp_orang
        else :
            print("Meja Penuh!")
            temp_batas = input("(Tekan enter untuk melanjutkan)")

tampilakhir()

