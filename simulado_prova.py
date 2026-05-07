# Ex 1 -> mostre numeros de 1 a 10:

# for x in range(1, 11):
#     print(x)

# Ex 2 -> Mostre apenas pares entre 1 e 20:

# for x in range(1, 20):
#     if x % 2 == 0:
#         print(x)

# Ex 3 -> Leia 5 numeros e calcule a media:

# notas = []
# cont = 1

# for x in range(5):
#     notas.append(float(input(f"Digite a {cont}ª nota: ")))
#     cont += 1

# print(f"Média: {sum(notas) / 5:.1f}")

# Ex 4 -> Numeros negativos digitados:

# neg_num = 0

# while True:
#     try:
#         num = int(input("Digite numeros inteiros(Digite qualquer letra para sair): "))
#     except ValueError:
#         break

#     if num < 0:
#         neg_num += 1

# print(f"Numeros negativos digitados: {neg_num}")

# Ex 5 -> soma de numeros:

# soma = 0

# while True:
#     num = int(input("Digite numeros inteiros: "))

#     if num == 0:
#         break

#     soma += num

# print(f"Soma dos números: {soma}")

# Ex 6 -> Quantos maiores q 5:

# maior_cinco = 0

# for x in range(10):
#     num = int(input("Digite um número: "))
#     if num > 5:
#         maior_cinco += 1

# print(f"Quant de numeros maiores que cinco: {maior_cinco}")

# Ex 7 -> Numeros pares ate negativo:

# num = int(input("Digite um número inteiro positivo: "))
# neg_num = -num
# quant_pares = 0

# while num != neg_num:
#     if num % 2 == 0:
#         print(num)
#         quant_pares += 1
    
#     num -= 1

# print(f"Quantidade de pares: {quant_pares}")

# Ex 8 -> Fatorial:

# num = int(input("Digite um número inteiro: "))
# fatorial = 1

# for x in range(1, num + 1):
#     fatorial *= x

# print(f"{num}! = {fatorial}")

# Ex 9 -> Tabuada:

# num = int(input("Digite um número inteiro: "))

# for x in range(1, 11):
#     print(f"{num} x {x} = {num * x}")

# Ex 10 - > Notas acima de 7:

# quant_notas_altas = 0
# cont = 1

# for x in range(5):
#     nota = float(input(f"Digite a {cont}ª nota: "))
#     cont += 1
#     if nota >= 7:
#         quant_notas_altas += 1

# print(f"Quant notas acima ou igual a sete: {quant_notas_altas}")

