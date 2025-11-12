from decimal import Decimal, InvalidOperation


def _to_number(value: str):
    """Converte string para int ou float/Decimal de forma simples.
    Tenta int -> Decimal -> float.
    """
    # aceita vírgula como separador decimal
    value = value.replace(",", ".")
    try:
        # Se não há ponto, tenta int primeiro
        if "." not in value:
            return int(value)
    except ValueError:
        pass
    # Usa Decimal para precisão melhor em casos com casas decimais
    try:
        return float(Decimal(value))
    except (InvalidOperation, ValueError):
        return float(value)
