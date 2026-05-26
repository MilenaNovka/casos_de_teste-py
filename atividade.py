def login(usuario, senha): #Atividade 1
    senhas = {"teste@gmail.com":"senha1234"}

    if(usuario not in senhas):
        return "Usuário não encontrado"
    elif (senhas[usuario] == senha):
        return True
    else:
        return "Senha incorreta"
    
def cadastro(nome, cpf, email, telefone): #Atividade 2 
    if nome == "": #Vazio
        return "nomeV"
    if cpf == "": #Vazio
        return "cpfV"
    if len(cpf) != 11: #Inválido
        return "cpfI"
    if email == "": #Vazio
        return "emailV"
    if"@" not in email: #Inválido
        return "emailI"
    if telefone == "": #Vazio
        return "telefoneV"
    if len(telefone) != 11: #inválido
        return "telefoneI"
    return True

def carrinho(a, v): #Atividade 3
    estoqueA = 10
    estoqueB = estoqueA
    match a:
        case "adicionar":
            estoqueA += v
            if estoqueB < estoqueA:
                return estoqueA
            else:
                return "adicionarInv"
        case "remover":
            estoqueA -= v
            if estoqueB > estoqueA:
                return estoqueA
            else:
                return "removerInv"
        case "alterar":
            estoqueA = v
            if estoqueB != estoqueA:
                return estoqueA
            else:
                return "alterarInv"

def biblioteca(disponivel, limiteAtingido): #Atividade 4
    if disponivel == False:
        return "indisponivel"
    if limiteAtingido == True:
        return "limiteAtingido"
    return True

def agenda(dataValida, horarioOcupado): #Atividade 5
    if dataValida == False:
        return "dataInv"
    if horarioOcupado == True:
        return "horarioOcupado"
    return True

def recuperacao(enviado, valido, expirado): #Atividade 6
    if enviado == False:
        return "falhaEnvio"
    if valido == False:
        return "codigoInv"
    if expirado == True:
        return "codigoExp"
    return True

def notas(n1, n2): #Atividade 7
    if n1 == "" or n2 == "":
        return "campoVazio"
    resultadoMedia = (n1 + n2) / 2
    return resultadoMedia

def almoxarifado(acao, qtd): #Atividade 8
    estoque = 50
    if acao == "entrada":
        return estoque + qtd
    if acao == "saida":
        if qtd > estoque:
            return "qtdIndisponivel"
        return estoque - qtd

def banco(saldo, valor, contaOrigem, contaDestino): #Atividade 9
    if contaOrigem == contaDestino:
        return "mesmaConta"
    if valor < 0:
        return "valorNegativo"
    if valor == 0:
        return "valorZero"
    if valor > saldo:
        return "saldoInsuficiente"
    return saldo - valor

def matricula(turma_lotada): #Atividade 10
    if turma_lotada == True:
        return "turmaLotada"
    return True