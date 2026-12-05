n = int(input('masukkan banyak peserta = '))

print(f'\n PROGRAM DIMULAI\n ')
for i in range(n):
    nama = input('masukkan nama = ')
    umur = int(input('masukkan umur = '))
    gender = input('masukkan gender = ')

    peserta = [nama, umur, gender]

    print(f'\npeserta ke-{i+1}: ')
    print(f'\nnama = {peserta[0]}')
    print(f'umur = {peserta[1]}')
    print(f'gender = {peserta[2]}\n')