# Sistema de notas para três alunos

class Aluno:
    def __init__(self, nome):
        self.nome = nome
        self.notas = []

    def adicionar_nota(self, nota):
        self.notas.append(nota)

    def calcular_media(self):
        if len(self.notas) == 0:
            return 0
        return sum(self.notas) / len(self.notas)

    def verificar_situacao(self):
        media = self.calcular_media()
        return "Aprovado" if media >= 7 else "Reprovado"


# Criando três alunos
aluno1 = Aluno("Maria")
aluno2 = Aluno("João")
aluno3 = Aluno("Ana")

# Adicionando notas
aluno1.adicionar_nota(8)
aluno1.adicionar_nota(6)
aluno1.adicionar_nota(7)

aluno2.adicionar_nota(5)
aluno2.adicionar_nota(6)
aluno2.adicionar_nota(4)

aluno3.adicionar_nota(9)
aluno3.adicionar_nota(8)
aluno3.adicionar_nota(10)

# Lista de alunos
alunos = [aluno1, aluno2, aluno3]

# Exibindo resultados
for aluno in alunos:
    print(f"Aluno: {aluno.nome}")
    print(f"Notas: {aluno.notas}")
    print(f"Média: {aluno.calcular_media():.2f}")
    print(f"Situação: {aluno.verificar_situacao()}")
    print("-" * 30)
