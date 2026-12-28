import csv

duracao_por_tipo = {    
    "Instalação": 90,
    "Modernização": 60,
    "Configuração": 30
}

def ler_atividades(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        return list(csv.DictReader(arquivo))

dia = ler_atividades("atividades_dia.csv")
solicitacoes = ler_atividades("solicitacoes.csv")
sistema = ler_atividades("sistema_interno.csv")
agendas = ler_atividades("agendas_analistas.csv")

def organizar_por_numero(atividades):
    resultado = {}
    for atividade in atividades:
        numero = atividade["numero_atividade"]
        resultado[numero] = atividade
    return resultado

dia_por_numero = organizar_por_numero(dia)
solicitacoes_por_numero = organizar_por_numero(solicitacoes)
sistema_por_numero = organizar_por_numero(sistema)
agenda_por_numero = organizar_por_numero(agendas)

def numeros_que_faltam(origem, destino):
    faltando = []
    for numero in origem:
        if numero not in destino:
            faltando.append(numero)
    return faltando

faltando_no_dia = numeros_que_faltam(solicitacoes_por_numero, dia_por_numero)
faltando_no_sistema = numeros_que_faltam(dia_por_numero, sistema_por_numero)
faltando_na_agenda = numeros_que_faltam(dia_por_numero, agenda_por_numero)
sobrando_no_dia = numeros_que_faltam(dia_por_numero, solicitacoes_por_numero)
sobrando_no_sistema = numeros_que_faltam(sistema_por_numero, dia_por_numero)
sobrando_na_agenda = numeros_que_faltam(agenda_por_numero, dia_por_numero)

def campos_diferentes(ficha_origem, ficha_destino):
    diferentes = []
    for campo in ficha_origem:
        if ficha_origem[campo] != ficha_destino[campo]:
            diferentes.append(campo)
    return diferentes

def divergencias(origem, destino):
    encontradas = {}
    for numero in origem:
        if numero in destino:
            campos = campos_diferentes(origem[numero], destino[numero])
        if campos:
            encontradas[numero] = campos
    return encontradas

def comparar_planilhas(caminho_origem, caminho_destino):
    origem = organizar_por_numero(ler_atividades(caminho_origem))
    destino = organizar_por_numero(ler_atividades(caminho_destino))
    faltando = numeros_que_faltam(origem, destino)
    sobrando = numeros_que_faltam(destino, origem)
    divergentes = divergencias(origem, destino)
    return {"faltando": faltando, "sobrando": sobrando, "divergentes": divergentes}

resultado_solicitacoes = comparar_planilhas("solicitacoes.csv", "atividades_dia.csv")
resultado_sistema = comparar_planilhas("atividades_dia.csv", "sistema_interno.csv")
resultado_agenda = comparar_planilhas("atividades_dia.csv", "agendas_analistas.csv")

def horario_para_minutos(horario):
    partes = horario.split(":")
    horas = int(partes[0])
    minutos = int(partes[1])
    return horas * 60 + minutos

def intervalo_da_atividade(ficha):
    inicio = horario_para_minutos(ficha["horario"])
    fim = inicio + duracao_por_tipo[ficha["tipo"]]
    return inicio, fim

def intervalos_se_cruzam(inicio_a, fim_a, inicio_b, fim_b):
    return inicio_a < fim_b and inicio_b < fim_a
