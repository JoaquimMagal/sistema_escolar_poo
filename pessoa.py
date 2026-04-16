#Classe abstract, ou seja, não pode ser instanciada(clonada). 
# é uma superclass(herança)
class Pessoa: 
    def __init__(self, nome, idade, cpf, endereco, telefone): #Método construtor
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.endereco = endereco
        self.telefone = telefone
    
    def mostrar_detalhes(self):
        return f'''
        Nome:{self.nome}
        Idade:{self.idade}
        CPF:{self.cpf}
        Enderço:{self.endereco}
        Telefone:{self.telefone}
    '''