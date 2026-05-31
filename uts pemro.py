print("Nama: Annisa Nailatul Izzah")
print("NRP: 3325600071")
print("Kelas: SDT-C")
print("*********************************")
import re
data = {}

def load_file():
    with open("C:/Users/HP/Downloads/threats.txt") as f:
        threats = f.read()
    # pola untuk menangkap ip
    #id = r'(\d+.\d+.\d+.\d+)'
    #id = r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
    #id = r'\((.*)\)'

    # pola untuk menangkap serangan
    #serangan = r'\) - ([A-Za-z]+)'
    #serangan = r'- (.*) -' # mencari yg diapit oleh -

    # pola id dan serangan
    pattern = r'(\d+.\d+.\d+.\d+)\) - (.*) -'

    #cari ip dan serangan pakai regex
    hasil = re.findall(pattern, threats)

    #simpan semua ip dan jenis serangan yg ditemukan ke dalam dict
    #pasangan key dan value berupa jenis serangan dan daftar ip
    for ip, threats in hasil:
        #apakah thread blm ada di dict?
        if threats not in hasil:
            data[threats] = [ip]
        else:
            data[threats].append(ip)
            data[threats] = list(set(data[threats]))

    load_file()
    while True:
        try:
            page = input("Laman yang dicek: ")
            print(f'Serangan pada laman /{page} terjadi pada {normalize_days(data[page])} April')
        except FileNotFoundError as e:
            print(e)

        if input("Ulangi lagi (y/t) ").lower() != "y":
            break
'''            
    #tgl = re.findall(r"^[-][\d{2,}][-]$", threats)


    data.append(int(tgl))



def normalize_days(days):
    tgl
'''
