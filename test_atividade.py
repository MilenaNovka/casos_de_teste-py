# from atividade import login #1
# import pytest

# def test_correto():
#     resultado = login("teste@gmail.com", "senha1234")
#     assert resultado == True

# def test_senha_incorreta():
#     resultado = login("teste@gmail.com", "1234senha")
#     assert resultado == "Senha incorreta"

# def test_usuario_inexistente():
#     resultado = login("teste2@gmail.com", "senha1234")
#     assert resultado == "Usuário não encontrado"

# from atividade import cadastro #2
# import pytest

# def test_correto():
#     resultado = cadastro("teste", "12345678910", "teste@gmail.com", "12345678910")
#     assert resultado == True

# def test_nome_vazio():
#     resultado = cadastro("", "12345678910", "teste@gmail.com", "12345678910")
#     assert resultado == "nomeV"

# def test_cpf_vazio():
#     resultado = cadastro("teste", "", "teste@gmail.com", "12345678910")
#     assert resultado == "cpfV"

# def test_cpf_invalido():
#     resultado = cadastro("teste", "1234567891", "teste@gmail.com", "12345678910")
#     assert resultado == "cpfI"

# def test_email_vazio():
#     resultado = cadastro("teste", "12345678910", "", "12345678910")
#     assert resultado == "emailV"
    
# def test_email_invalido():
#     resultado = cadastro("teste", "12345678910", "testegmail.com", "12345678910")
#     assert resultado == "emailI"

# def test_telefone_vazio():
#     resultado = cadastro("teste", "12345678910", "teste@gmail.com", "")
#     assert resultado == "telefoneV"

# def test_telefone_invalido():
#     resultado = cadastro("teste", "12345678910", "teste@gmail.com", "1234567891")
#     assert resultado == "telefoneI"

# from atividade import carrinho  #Atividade 3
# import pytest

# def test_adicionar_correto():
#     resultado = carrinho("adicionar", 10)
#     assert  resultado == 20

# def test_adicionar_invalido():
#     resultado = carrinho("adicionar", -10)
#     assert  resultado == "adicionarInv"

# def test_remover_correto():
#     resultado = carrinho("remover", 10)
#     assert  resultado == 0

# def test_remover_invalido():
#     resultado = carrinho("remover", -10)
#     assert  resultado == "removerInv"

# def test_alterar_correto():
#     resultado = carrinho("alterar", 100)
#     assert  resultado == 100

# def test_alterar_invalido():
#     resultado = carrinho("alterar", 10)
#     assert  resultado == "alterarInv"

