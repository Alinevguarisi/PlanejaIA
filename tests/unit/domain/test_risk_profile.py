from app.domain.risk_profile import get_alocacao_por_perfil, get_descricao_perfil, get_retorno_esperado_anual


def test_conservador_mais_rf():
    rf, rv = get_alocacao_por_perfil("conservador")
    assert rf > rv
    assert abs(rf + rv - 1.0) < 1e-6


def test_arrojado_mais_rv():
    rf, rv = get_alocacao_por_perfil("arrojado")
    assert rv > rf
    assert abs(rf + rv - 1.0) < 1e-6


def test_moderado_meio_a_meio():
    rf, rv = get_alocacao_por_perfil("moderado")
    assert abs(rf - 0.5) < 0.01 and abs(rv - 0.5) < 0.01


def test_descricao_perfil():
    assert "conservador" in get_descricao_perfil("conservador").lower()
    assert "moderado" in get_descricao_perfil("moderado").lower()
    assert "arrojado" in get_descricao_perfil("arrojado").lower()


def test_retorno_esperado_anual():
    media, desvio = get_retorno_esperado_anual("moderado")
    assert 0 < media < 0.5
    assert desvio >= 0
