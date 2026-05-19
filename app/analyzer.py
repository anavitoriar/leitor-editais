import re


def find_first_match(patterns: list[str], text: str) -> str | None:
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            return match.group(1).strip()

    return None


def analyze_edital(text: str) -> dict:
    objeto = find_first_match(
        [
            r"objeto[:\s]+(.+?)(?:\n|$)",
            r"constitui objeto.+?[:\s]+(.+?)(?:\n|$)",
        ],
        text,
    )

    modalidade = find_first_match(
        [
            r"(pregão eletrônico)",
            r"(concorrência)",
            r"(dispensa de licitação)",
            r"(inexigibilidade)",
        ],
        text,
    )

    valor_estimado = find_first_match(
        [
            r"valor estimado[:\s]+(R\$[\s\d\.,]+)",
            r"valor total estimado[:\s]+(R\$[\s\d\.,]+)",
        ],
        text,
    )

    data_abertura = find_first_match(
        [
            r"data de abertura[:\s]+(\d{2}/\d{2}/\d{4})",
            r"abertura[:\s]+(\d{2}/\d{2}/\d{4})",
        ],
        text,
    )

    palavras_chave = []

    termos = [
        "engenharia",
        "obra",
        "manutenção",
        "fornecimento",
        "serviço",
        "garantia",
        "vistoria",
        "atestado de capacidade técnica",
        "ART",
        "CREA",
        "medição",
    ]

    text_lower = text.lower()

    for termo in termos:
        if termo.lower() in text_lower:
            palavras_chave.append(termo)

    return {
        "objeto": objeto,
        "modalidade": modalidade,
        "valor_estimado": valor_estimado,
        "data_abertura": data_abertura,
        "palavras_chave": palavras_chave,
        "checklist_inicial": build_checklist(text_lower),
    }


def build_checklist(text_lower: str) -> list[str]:
    checklist = []

    if "atestado de capacidade técnica" in text_lower:
        checklist.append("Verificar atestado de capacidade técnica")

    if "crea" in text_lower:
        checklist.append("Verificar registro no CREA")

    if "art" in text_lower:
        checklist.append("Verificar necessidade de ART")

    if "garantia" in text_lower:
        checklist.append("Verificar exigência de garantia")

    if "vistoria" in text_lower:
        checklist.append("Verificar se há vistoria obrigatória")

    if "certidão" in text_lower:
        checklist.append("Verificar certidões exigidas")

    return checklist