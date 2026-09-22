from lenguajes import prefijos, sufijos, cerradura_kleene, cerradura_positiva

def test_cadena_vacia():
    assert prefijos("") == [""]
    assert sufijos("") == [""]

def test_alfabeto_un_simbolo():
    assert cerradura_kleene(["a"], 2) == ["", "a", "aa"]

def test_prefijos_sufijos_longitud_1():
    assert prefijos("x") == ["", "x"]
    assert sufijos("x") == ["x", ""]

def test_diferencia_kleene_positiva_cero():
    # Para longitud 0, Kleene tiene a lambda, la positiva debe estar vacía
    assert cerradura_kleene(["a", "b"], 0) == [""]
    assert cerradura_positiva(["a", "b"], 0) == []