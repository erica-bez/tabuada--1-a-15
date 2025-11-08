
# for n in range(1, 16):
#     print(f' \ntabuada do {n}')
#     for i in range(1, 11):
#         print(f'{n} x {n} = {n * i}')

numero = int(input('Digite um número: '))
print(f'\nTabuada do {numero}\n' + '-' * 20)

for i in range(1, 16):
    print(f'{numero:2} x {i:2} = {numero * i:3}')
