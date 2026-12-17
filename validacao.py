PRIORIDADES_PERMITIDAS = ("baixa", "media", "alta")
STATUS_PERMITIDOS = ("aberto", "em_andamento", "fechado")


def validar_dados(dados, atualizacao=False):
    if not isinstance(dados, dict):
        return False, {"corpo": "Envie um JSON válido no corpo da requisição."}

    if atualizacao:
        campos_obrigatorios = ("titulo", "descricao", "solicitante", "prioridade", "status")
    else:
        campos_obrigatorios = ("titulo", "descricao", "solicitante", "prioridade")

    campos_permitidos = set(campos_obrigatorios)
    erros = {}

    for chave in dados.keys():
        if chave not in campos_permitidos:
            erros[chave] = "Campo não permitido nesta operação."

    for campo in campos_obrigatorios:
        if campo not in dados:
            erros[campo] = "Campo obrigatório."
            continue

        valor = dados[campo]

        if valor is None:
            erros[campo] = "O campo não pode ser nulo."
            continue

        if not isinstance(valor, str):
            erros[campo] = "O campo deve ser um texto."
            continue

        if not valor.strip():
            erros[campo] = "O campo não pode ser vazio ou conter apenas espaços."
            continue

        if campo == "prioridade" and valor not in PRIORIDADES_PERMITIDAS:
            erros[campo] = "Use um dos seguintes valores: baixa, media, alta."

        if campo == "status" and valor not in STATUS_PERMITIDOS:
            erros[campo] = "Use um dos seguintes valores: aberto, em_andamento, fechado."

    if erros:
        return False, erros

    return True, None
