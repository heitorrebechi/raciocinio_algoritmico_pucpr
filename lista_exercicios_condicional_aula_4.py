# LISTA DE EXERCICIOS - CONDICIONAIS - AULA 4 :
# Heitor Rebechi Peres

# Ex 1 -> Votação:

# idade = int(input("Digite sua idade: "))

# if idade >= 16:
#     print("Você já pode votar!")
# else:
#     print("Você ainda não tem idade pra votar")

#--------------------------------------------------------#

# Ex 2 -> Positivo, Negativo ou Zero:

# num = int(input("Informe um número inteiro: "))

# if num > 0:
#     print(f"O número {num} é positivo")
# elif num < 0:
#     print(f"O número {num} é negativo")
# else:
#     print("O número é Zero")

#--------------------------------------------------------#

# Ex 3 -> Desconto do Cliente:

# valor = float(input("Digite o valor total da compra: R$"))

# if valor > 100:
#     valor *= 0.9
#     print(f"Valor final a ser pago (10% desconto): R${valor:.2f}")
# else:
#     print(f"Valor da compra: R${valor:.2f}")
#     print("Nas compras acima de R$100.00, você ganha 10% de desconto")

#--------------------------------------------------------#

# Ex 4 -> Sistema de Notas:

# nota = float(input("Digite uma nota: "))

# if nota > 10 or nota < 0:
#     print("Valor inválido")
# elif nota >= 9:
#     print("Parabéns!! Você foi aprovado!")
# elif 7 <= nota <= 8.9:
#     print("Aprovado")
# elif 4 <= nota <= 6.9:
#     print("Em Recuperação")
# else:
#     print("Reprovado")

#--------------------------------------------------------#

# Ex 5 -> Par ou ímpar:

# num = int(input("Digite um número inteiro: "))

# if num % 2 == 0:
#     print(f"O número {num} é Par")
# else:
#     print(f"O número {num} é Ímpar")

#--------------------------------------------------------#

# Ex 6 -> Comparando dois números:

# n1 = int(input("Digite o primeiro número: "))
# n2 = int(input("Digite o segundo número: "))

# print(f"Maior número: {max(n1, n2)}")
# print(f"Menor número: {min(n1, n2)}")

#--------------------------------------------------------#

# Ex 7 -> Verificação de Login:

# usuario_correto = "admin"
# username = input("Digite o nome de usuário: ")

# if username == usuario_correto:
#     print("Acesso concedido")
# else:
#     print("Usuário desconhecido")

#--------------------------------------------------------#

# Ex 8 -> Calculadora de IMC Simples:

# peso = float(input("Digite seu peso em Kg: "))
# altura = float(input("Digite sua altura em metros: "))

# imc = peso / (altura ** 2)
# print(f"IMC: {imc:.2f}")

# if imc > 25:
#     print("Acima do peso ideal")
# else:
#     print("Peso dentro da normalidade")

#--------------------------------------------------------#

# Ex 9 -> Classificação de Triângulos:

# print("Informe os lados de um triângulo:")
# l1 = float("Tamanho do 1º lado: ")
# l2 = float("Tamanho do 2º lado: ")
# l3 = float("Tamanho do 3º lado: ")

# if l1 == l2 == l3:
#     print("Triângulo Equilátero")
# elif l1 != l2 != l3:
#     print("Triângulo Escaleno")
# else:
#     print("Triângulo Isósceles")

#--------------------------------------------------------#

# Ex 10 -> Múltiplos de 5:

# num = int(input("Digite um número inteiro: "))

# if num % 5 == 0:
#     print(f"O número {num} é múltiplo de 5")
# else:
#     print(f"O número {num} não é múltiplo de 5")

#--------------------------------------------------------#

# Ex 11 -> Categorias de Atleta:

# idade = int(input("Digite sua idade: "))

# if idade < 5:
#     print("Você não tem idade para ser atleta")
# elif 5 <= idade <= 7:
#     print("Infantil A")
# elif 8 <= idade <= 10:
#     print("Infantil B")
# elif 11 <= idade <= 13:
#     print("Juvenil A")
# elif 14 <= idade <= 17:
#     print("Juvenil B")
# else:
#     print("Adulto")

#--------------------------------------------------------#

# Ex 12 -> Calculadora de Viagem:

# dist = int(input("Distância da viagem em Km: "))

# if dist <= 0:
#     print("Distância inválida")
# elif dist > 200:
#     valor = dist * 0.45
# else:
#     valor = dist * 0.50

# print(f"Valor da viagem: R${valor:.2f}")

#--------------------------------------------------------#

# Ex 13 -> Verificação Ano Bissexto:

# ano = int(input("Informe um ano: "))

# if ano % 4 == 0:
#     print(f"O ano {ano} é Bissexto")
# else:
#     print(f"O ano {ano} não é Bissexto")

#--------------------------------------------------------#

# Ex 14 -> Aumento Salarial:

# salario = float(input("Informe o valor do salário: R$"))

# if salario > 1621:
#     salario *= 1.1
#     print(f"Salário novo (aumento de 10%): R${salario:.2f}")
# else:
#     salario *= 1.15
#     print(f"Salário novo (aumento de 15%): R${salario:.2f}")

#--------------------------------------------------------#

# Ex 15 -> Simulador de Radar:

# vel = int(input("Informe a velocidade do carro em Km/h: "))

# if vel > 80:
#     print(f"Multa por excesso de velocidade: R${(vel - 80) * 7:.2f}")
# else:
#     print("Sem multas")

#--------------------------------------------------------#

# Ex 16 -> Conversor de Temperatura:

# c = int(input("Temperatura em Celsius: "))
# conv = input("Converter para Kelvin ou Fahrenheit (k / f): ").lower()

# if conv == "k":
#     k = c + 273.15
#     print(f"{c}C° em Kelvin: {k}K")
# elif conv == "f":
#     f = (c * 9/5) + 32
#     print(f"{c}C° em Fahrenheit: {f}F°")
# else:
#     print("Resposta Inválida")

#--------------------------------------------------------#

# Ex 17 -> Loja de Tintas:

# import math

# area = int(input("Area a ser pintada em m²: "))
# cobertura_tinta = 18 * 3
# quant_latas = math.ceil(area / cobertura_tinta)
# print(f"Quantidade de latas de tinta: {quant_latas}")
# print(f"Valor: R${quant_latas * 80:.2f}")

#--------------------------------------------------------#

# Ex 18 -> Aprovação de Empréstimo:

# valor_casa = float(input("Valor da Casa: R$"))
# salario = float(input("Salário do comprador: "))
# anos = int(input("Quantidade de anos a pagar: "))
# prestacao = valor_casa / (anos * 12)
# print(f"Valor prestação: R${prestacao:.2f}")

# if prestacao > salario * 0.3:
#     print("Empréstimo Negado")
# else:
#     print("Empréstimo Aprovado")