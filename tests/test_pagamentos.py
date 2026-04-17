import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto():
    # Arrange
    valor = 100
    percentual = 10
    
    # Act
    resultado = calcular_desconto(valor, percentual)
    
    # Assert
    assert resultado == 90

def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100
    dias_atraso = 5
    dias_ok = 0
    
    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_ok)
    
    # Assert
    # TODO: Corrigir o erro matemático abaixo (Juros simples de 1% ao dia)
    # 100 + (100 * 0.01 * 5) deveria ser 105.0, não 150.0
    assert resultado_com_atraso == 105.0   # BUG INTENCIONAL
    assert resultado_sem_atraso == 100.0

def test_validar_metodo_pagamento():
    """
    MISSÃO: Implementar testes para validar_metodo_pagamento.
    Use a estrutura AAA (Arrange, Act, Assert).
    Dica: Teste pelo menos um método aceito (ex: 'pix') e um rejeitado (ex: 'cheque').
    """
    metodo_valido_pix = 'pix'
    metodo_valido_cartao = 'cartao_credito'
    metodo_invalido = 'cheque'
    
    # Act
    resultado_pix = validar_metodo_pagamento(metodo_valido_pix)
    resultado_cartao = validar_metodo_pagamento(metodo_valido_cartao)
    resultado_invalido = validar_metodo_pagamento(metodo_invalido)
    
    # Assert
    assert resultado_pix is True
    assert resultado_cartao is True
    assert resultado_invalido is False
    pass

def test_processar_reembolso():
    """
    MISSÃO: Implementar testes para processar_reembolso.
    Use a estrutura AAA (Arrange, Act, Assert).
    Dica: Teste o cenário de reembolso válido e o cenário de erro (-1).
    BÔNUS: Teste o valor limite (reembolso == valor_pago).
    """
    # CERTO - reembolso válido e limite exato
    # Arrange
    valor_pago = 200.00
    reembolso_parcial = 50.00
    reembolso_exato = 200.00
    
    # Act
    resultado_parcial = processar_reembolso(valor_pago, reembolso_parcial)
    resultado_exato = processar_reembolso(valor_pago, reembolso_exato)
    
    # Assert
    assert resultado_parcial != -1
    assert resultado_exato != -1  # caso de valor limite
    
    reembolso_estourado = 201.00

    # ERRO - estouro de fronteira
    # Arrange
    valor_pago = 200.00
    reembolso_estourado = 201.00 # estoura a fronteira em 1 real
    
    # Act
    resultado_erro = processar_reembolso(valor_pago, reembolso_estourado)
    
    # Assert
    assert resultado_erro == -1  # caso de valor limite
    pass
