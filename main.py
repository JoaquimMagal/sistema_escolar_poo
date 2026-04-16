from professor import Professor
from aluno import Aluno
from funcionario import Funcionario

def main():
    aluno1 = Aluno("Joao Silva", 20, "123.456.789-01", "Rua Bee", "902927384", "2940382")
    professor1 = Professor("Marcelo Machado", 60, "124.653.467-78", "Rua Kalica, 98", "98274-9082", "Matemática")
    funcionario1 = Funcionario("Laura Makita", 30, "858.029.817-12", "Rua Lumberjack, 78", "98261-8273", "Secretária")

    print('          Detalhes do Aluno: ')
    print(aluno1.mostrar_detalhes())
    print('\n ----------------------------------')
    print('          Detalhes do Professor: ')
    print(professor1.mostrar_detalhes())
    print('\n ----------------------------------')
    print('          Detalhes do Funcionário: ')
    print(funcionario1.mostrar_detalhes())
    print('\n ----------------------------------')


if __name__ == "__main__":
    main()