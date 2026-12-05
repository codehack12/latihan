# # data = [
# #     {"nama": "Andi",  "nim": "A01", "nilai": [80, 75, 90]},
# #     {"nama": "Budi",  "nim": "A02", "nilai": [60, 55, 70]},
# #     {"nama": "Citra", "nim": "A03", "nilai": [95, 88, 92]},
# #     {"nama": "Dewi",  "nim": "A04", "nilai": [40, 50, 45]},
# # ]

# # def rata_rata(nilai):
# #     return sum(nilai)/len(nilai)

# # for i in data:
# #     r = rata_rata(i['nilai'])
# #     print(f"nama: {i['nama']} nilai {r:6.2f}")

# '''
# perulangan (looping)

# for kondisi:
#     aksi

# '''
# '''
# angka1 = [0,1,2,3,4]

# for i in angka1:
#     print(f'i sekarang --> {i}')
# print('akhir')
# '''
# # angka = int(input())

# # data_list = [i**2 for i in range(1,5) if i != angka]
# # print(data_list)

# # data = ['afdal', 'ginaya', 'zulham']

# # data_0 = data[0]
# # print(f'data pertama adalah {data_0}')

# #menambahkan item pada list

# # print(f'list sebelum diubah: {data}')
# #lokasi.insert(posisi,item (yang ingin dimasukkan))
# # data.insert(1,'aya')
# # print(f'data setelah diubah: {data}')

# data1 = ['fitrah','Azzahrah', 'Faizal']

# # data.extend(data1)
# # print(f'data setelah diubah: {data}')

# #operasi list

# # data = [1,2,3,4,1,2,3,4,3,4,3,4]

# # print(f'data angka: {data}')

# # jumlah_data_4 = data.count(4) 
# # print(f'jumlah data angka 4 ada = {jumlah_data_4}')

# # data1 = ['afdal', 'ginaya', 'zulham']
# # index_afdal = data1.index('afdal')
# # print(f'index afdal = {index_afdal}')
# # index_zulham = data1.index('zulham')
# # print(f'index zulham = {index_zulham}')

# # print(f'data sebelum diurutkan = \n{data}')
# # data.sort()
# # print(f'data setelah diurutkan = \n{data}')

# # print(f'data satu sebelum diurutkan = \n{data1}')
# # data1.sort()
# # print(f'data1 setelah diurutkan = \n{data1}')


# # data.reverse()
# # print(f'data direverse = \n{data}')

# '''
# cara copy list
# '''
# # a = ['afdal', 'ginaya', 'zulham']

# # print(f'list sebelum di copy = \n{a}')

# # c = a.copy() #membuat duplikat dari a
# # c[0] = 'fitrah'

# # print(f'list setelah dicopy = \n{c}')

# '''
# nested list
# '''

# data_0 = [1,2]
# data_1 = [3,4]

# data_list_biasa = [1,2,3,4]

# print(f'list biasa = {data_list_biasa}')

# list_2d = [data_list_biasa, data1, data_0]

# print(list_2d)

# peserta1 = ['afdal ginaya', 10, 'laki-laki']
# peserta2 = ['fitrah azzahrah', 9, 'perempuan']

# list_peserta = [peserta1, peserta2]
# print(list_peserta)

# for peserta in list_peserta:
#     print(f'nama = {peserta[0]}')
#     print(f'umur = {peserta[1]}')
#     print(f'gender = {peserta[2]}\n')

for i in range(50):
    print(f'iyh ke-{i+1}')
print('program selesai')