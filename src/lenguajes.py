import itertools

def prefijos(cadena):
    # Por convención matemática, la cadena vacía siempre es prefijo
    return [cadena[:i] for i in range(len(cadena) + 1)]

def sufijos(cadena):
    # La cadena vacía también figura como sufijo
    return [cadena[i:] for i in range(len(cadena) + 1)]

def subcadenas(cadena):
    # Evitamos repetidos usando un set temporal
    subs = set()
    for i in range(len(cadena)):
        for j in range(i, len(cadena) + 1):
            subs.add(cadena[i:j])
    subs.add("") # lambda siempre es subcadena
    return list(subs)

def _verificar_limite(alfabeto, n_max, es_positiva=False):
    # El crecimiento es n^i. Validamos no exceder las 200,000 cadenas que pide el documento
    rango = range(1 if es_positiva else 0, n_max + 1)
    total = sum(len(alfabeto)**i for i in rango)
    if total > 200000:
        raise ValueError(f"Rechazado: El límite excede las 200,000 cadenas (generaría {total}).")

def cerradura_kleene(alfabeto, n_max):
    _verificar_limite(alfabeto, n_max)
    resultado = []
    for i in range(n_max + 1):
        for p in itertools.product(alfabeto, repeat=i):
            resultado.append("".join(p))
    return resultado

def cerradura_positiva(alfabeto, n_max):
    _verificar_limite(alfabeto, n_max, es_positiva=True)
    resultado = []
    for i in range(1, n_max + 1):
        for p in itertools.product(alfabeto, repeat=i):
            resultado.append("".join(p))
    return resultado