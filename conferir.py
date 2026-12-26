import csv

def ler_atividades(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))

dia = ler_atividades("atividades_dia.csv")
sistema = ler_atividades("sistema_interno.csv")

print("Atividades na planilha do dia: ", len(dia))
print("Atividades no sistema interno: ", len(sistema))

def organizar_por_numero(atividades):
    resultado = {}
    for atividade in atividades:
        numero = atividade["numero_atividade"]
        resultado[numero] = atividade
    return resultado

dia_por_numero = organizar_por_numero(dia)
sitema_por_numero = organizar_por_numero(sistema)

