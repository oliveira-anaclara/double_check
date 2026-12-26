#lê as duas planilhas

import csv

def ler_atividades(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))

dia = ler_atividades("atividades_dia.csv")
sistema = ler_atividades("sistema_interno.csv")

#mostra quantas atividades tem em cada planilha

print("Atividades na planilha do dia: ", len(dia))
print("Atividades no sistema interno: ", len(sistema))
