# import time
# import os


# print(20*"=", "Nomes", 20*"=")

# nome1 = input("Mede o seu primeiro nome: ").title
# sobre1 = input("Mede agora o sobrenome deste primeiro nome: ").title

# print("Ok, prosequimos")

# nome2 = input("Mede um primeiro nome de outro individuo: ").title
# sobre2 = input("Mede o sbrenome deste outro nome: ").title

# for i in range(5,0, -1):
#         time.sleep(1)
#         os.system('cls')
#         print(f'contagem regressiva...{i}')

# print("Novos nomes-->", nome1, sobre2, " e", nome2, sobre1)

# print(20*"=", "Fim do programa", 20*"=")

nome1 = input("Digite o primeiro nome: ").title
nome2 = input("Digite o segundo nome completo: ").title

#separando nome do sobrenome

parte1 = nome1.split()
parte2 = nome2.split()

#pegar o primeiro nome e sobrenome

primeiro_nome = parte1[0]
sobrenome = parte2[-1]


segundo_nome2 = parte2[0]
sobrenome2 = parte2[-1]

novo_nome1 = primeiro_nome + " " + sobrenome2
novo_nome2 = segundo_nome2 + " " + sobrenome

print(novo_nome1)
print(novo_nome2)
