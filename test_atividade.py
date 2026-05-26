import pytest
from atividade import login, cadastro, carrinho, biblioteca, agenda, recuperacao, notas, almoxarifado, banco, matricula

# Atividade 1
def test_correto():
    resultado = login("teste@gmail.com", "senha1234")
    assert resultado == True

def test_senha_incorreta():
    resultado = login("teste@gmail.com", "1234senha")
    assert resultado == "Senha incorreta"

def test_usuario_inexistente():
    resultado = login("teste2@gmail.com", "senha1234")
    assert resultado == "Usuário não encontrado"

# Atividade 2
def test_cadastro_correto():
    resultado = cadastro("teste", "12345678910", "teste@gmail.com", "12345678910")
    assert resultado == True

def test_nome_vazio():
    resultado = cadastro("", "12345678910", "teste@gmail.com", "12345678910")
    assert resultado == "nomeV"

def test_cpf_vazio():
    resultado = cadastro("teste", "", "teste@gmail.com", "12345678910")
    assert resultado == "cpfV"

def test_cpf_invalido():
    resultado = cadastro("teste", "1234567891", "teste@gmail.com", "12345678910")
    assert resultado == "cpfI"

def test_email_vazio():
    resultado = cadastro("teste", "12345678910", "", "12345678910")
    assert resultado == "emailV"
    
def test_email_invalido():
    resultado = cadastro("teste", "12345678910", "testegmail.com", "12345678910")
    assert resultado == "emailI"

def test_telefone_vazio():
    resultado = cadastro("teste", "12345678910", "teste@gmail.com", "")
    assert resultado == "telefoneV"

def test_telefone_invalido():
    resultado = cadastro("teste", "12345678910", "teste@gmail.com", "1234567891")
    assert resultado == "telefoneI"

# Atividade 3
def test_adicionar_correto():
    resultado = carrinho("adicionar", 10)
    assert  resultado == 20

def test_adicionar_invalido():
    resultado = carrinho("adicionar", -10)
    assert  resultado == "adicionarInv"

def test_remover_correto():
    resultado = carrinho("remover", 10)
    assert  resultado == 0

def test_remover_invalido():
    resultado = carrinho("remover", -10)
    assert  resultado == "removerInv"

def test_alterar_correto():
    resultado = carrinho("alterar", 100)
    assert  resultado == 100

def test_alterar_invalido():
    resultado = carrinho("alterar", 10)
    assert  resultado == "alterarInv"

# Atividade 4
def test_biblioteca_disponivel():
    resultado = biblioteca(True, False)
    assert resultado == True

def test_biblioteca_indisponivel():
    resultado = biblioteca(False, False)
    assert resultado == "indisponivel"

def test_biblioteca_limite_atingido():
    resultado = biblioteca(True, True)
    assert resultado == "limiteAtingido"

# Atividade 5
def test_agenda_data_valida():
    resultado = agenda(True, False)
    assert resultado == True

def test_agenda_data_invalida():
    resultado = agenda(False, False)
    assert resultado == "dataInv"

def test_agenda_horario_ocupado():
    resultado = agenda(True, True)
    assert resultado == "horarioOcupado"

# Atividade 6
def test_recuperacao_sucesso():
    resultado = recuperacao(True, True, False)
    assert resultado == True

def test_recuperacao_falha_envio():
    resultado = recuperacao(False, True, False)
    assert resultado == "falhaEnvio"

def test_recuperacao_codigo_invalido():
    resultado = recuperacao(True, False, False)
    assert resultado == "codigoInv"

def test_recuperacao_codigo_expirado():
    resultado = recuperacao(True, True, True)
    assert resultado == "codigoExp"

# Atividade 7
def test_notas_normais():
    resultado = notas(7.0, 8.0)
    assert resultado == 7.5

def test_notas_maximas():
    resultado = notas(10.0, 10.0)
    assert resultado == 10.0

def test_notas_minimas():
    resultado = notas(0.0, 0.0)
    assert resultado == 0.0

def test_notas_campo_vazio():
    resultado = notas("", 10.0)
    assert resultado == "campoVazio"

# Atividade 8
def test_almoxarifado_entrada():
    resultado = almoxarifado("entrada", 20)
    assert resultado == 70

def test_almoxarifado_saida_sucesso():
    resultado = almoxarifado("saida", 20)
    assert resultado == 30

def test_almoxarifado_saida_insuficiente():
    resultado = almoxarifado("saida", 60)
    assert resultado == "qtdIndisponivel"

# Atividade 9
def test_banco_saldo_suficiente():
    resultado = banco(100, 50, "contaA", "contaB")
    assert resultado == 50

def test_banco_saldo_insuficiente():
    resultado = banco(100, 150, "contaA", "contaB")
    assert resultado == "saldoInsuficiente"

def test_banco_valor_negativo():
    resultado = banco(100, -50, "contaA", "contaB")
    assert resultado == "valorNegativo"

def test_banco_valor_zero():
    resultado = banco(100, 0, "contaA", "contaB")
    assert resultado == "valorZero"

def test_banco_mesma_conta():
    resultado = banco(100, 50, "contaA", "contaA")
    assert resultado == "mesmaConta"

# Atividade 10
def test_matricula_disponivel():
    resultado = matricula(False)
    assert resultado == True

def test_matricula_lotada():
    resultado = matricula(True)
    assert resultado == "turmaLotada"