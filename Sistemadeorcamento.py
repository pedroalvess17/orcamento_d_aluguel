import csv
print("=== SISTEMA DE ORÇAMENTO DE ALUGUEL - IMOBILIÁRIA R.M ===")

print("\nTipos de imóveis disponíveis:")
print("1 - Apartamento (R$ 700,00 / 1 quarto)")
print("2 - Casa (R$ 900,00 / 1 quarto)")
print("3 - Estúdio (R$ 1200,00)")

#bugsai
while True:
    try:
        tipo = int(input("Digite o tipo desejado (1, 2 ou 3): "))

        if tipo in [1, 2, 3]:
            break  # sai se tivercerto
        else:
            print("Opção inválida! Tente novamente.\n")

    except ValueError:
        print("Erro: digite apenas números!\n")

# selecioan
if tipo == 1:
    tipo_imovel = "Apartamento"
    valor_base = 700
elif tipo == 2:
    tipo_imovel = "Casa"
    valor_base = 900
elif tipo == 3:
    tipo_imovel = "Estúdio"
    valor_base = 1200

if tipo in [1, 2]:  #Apartamento ou Casa
    quartos = int(input("Quantos quartos (1 ou 2)? "))
    garagem = input("Deseja vaga de garagem? (s/n): ").lower()
else:
    quartos = 1  #Estúdio não tem quartos extras
    garagem = input("Deseja vagas de estacionamento? (s/n): ").lower()

#Cal de acrecinmos
#Quartos extras
if tipo == 1 and quartos == 2:
    valor_base += 200
elif tipo == 2 and quartos == 2:
    valor_base += 250

# Garagem / estacionamento
if tipo in [1, 2] and garagem == "s":
    valor_base += 300
elif tipo == 3 and garagem == "s":
    vagas = int(input("Quantas vagas? (mínimo 2): "))
    if vagas >= 2:
        valor_base += 250 + (vagas - 2) * 60

#desconto
if tipo == 1:
    criancas = input("Possui crianças? (s/n): ").lower()
    if criancas == "n":
        desconto = valor_base * 0.05
        valor_base -= desconto
        print(f"Desconto aplicado: R$ {desconto:.2f}")

#calculo do contraro
valor_contrato = 2000
parcelas_contrato = int(input("Em quantas vezes deseja dividir o contrato? (1 a 5): "))
valor_parcela_contrato = valor_contrato / parcelas_contrato

#resultadofinal
print("\n=== ORÇAMENTO FINAL ===")
print(f"Tipo de imóvel: {tipo_imovel}")
print(f"Valor mensal do aluguel: R$ {valor_base:.2f}")
print(f"Valor total do contrato: R$ {valor_contrato:.2f}")
print(f"Parcelas do contrato ({parcelas_contrato}x): R$ {valor_parcela_contrato:.2f} cada")

#aquivo csv
parcelas = []
for mes in range(1, 13):
    parcelas.append([f"Mês {mes}", f"R$ {valor_base:.2f}"])

with open("orcamento_aluguel.csv", "w", newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Mês", "Valor"])
    escritor.writerows(parcelas)

print("\nArquivo 'orcamento_aluguel.csv' gerado com sucesso!")