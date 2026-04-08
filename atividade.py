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
            
