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
sistema_por_numero = organizar_por_numero(sistema)

def numeros_que_faltam(origem, destino):
    faltando = []
    for numero in origem:
        if numero not in destino:
            faltando.append(numero)
    return faltando

faltando_no_sistema = numeros_que_faltam(dia_por_numero, sistema_por_numero)
sobrando_no_sistema = numeros_que_faltam(sistema_por_numero, dia_por_numero)

print("Atividades que estão faltando no sistema: ", faltando_no_sistema)
print("Atividades que estão sobrando no sistema: ", sobrando_no_sistema)

def campos_diferentes(ficha_dia, ficha_sistema):
    diferentes = []
    for campo in ficha_dia:
        if ficha_dia[campo] != ficha_sistema[campo]:
            diferentes.append(campo)
    return diferentes
