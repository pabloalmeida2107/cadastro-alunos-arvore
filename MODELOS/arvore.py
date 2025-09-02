from MODELOS.aluno import Aluno

class Arvore:
    def __init__(self):
        self.raiz = None

    # Inserir aluno
    def adicionar(self, novo_aluno):
        self.raiz = self._adicionar_recursivo(self.raiz, novo_aluno)

    def _adicionar_recursivo(self, raiz, novo_aluno):
        if raiz is None:
            return novo_aluno
        elif novo_aluno.matricula < raiz.matricula:
            raiz.esq = self._adicionar_recursivo(raiz.esq, novo_aluno)
        elif novo_aluno.matricula > raiz.matricula:
            raiz.dir = self._adicionar_recursivo(raiz.dir, novo_aluno)
        return raiz

    # Buscar aluno por matrícula
    def buscar(self, matricula):
        return self._buscar_recursivo(self.raiz, matricula)

    def _buscar_recursivo(self, raiz, matricula):
        if raiz is None:
            return None
        if matricula == raiz.matricula:
            return raiz
        elif matricula < raiz.matricula:
            return self._buscar_recursivo(raiz.esq, matricula)
        else:
            return self._buscar_recursivo(raiz.dir, matricula)

    # Salvar em arquivo
    def salvar(self, nome_arquivo="alunos_salvos.txt"):
        with open(nome_arquivo, "w") as arquivo:
            self._salvar_recursivo(self.raiz, arquivo)

    def _salvar_recursivo(self, raiz, arquivo):
        if raiz is None:
            return
        self._salvar_recursivo(raiz.esq, arquivo)
        arquivo.write(f"{raiz.matricula},{raiz.nome},{raiz.idade},{raiz._cpf}\n")
        self._salvar_recursivo(raiz.dir, arquivo)

    # Carregar de arquivo
    def carregar(self, nome_arquivo="alunos_salvos.txt"):
        try:
            with open(nome_arquivo, "r") as arquivo:
                for linha in arquivo:
                    if linha.strip():
                        matricula, nome, idade, cpf = linha.strip().split(',')
                        aluno = Aluno(nome, int(idade), cpf, int(matricula))
                        self.adicionar(aluno)
            print("Árvore carregada com sucesso!")
        except FileNotFoundError:
            print("Arquivo de dados não encontrado. Iniciando com uma árvore vazia.")
        except Exception as e:
            print(f"Erro ao carregar a árvore: {e}")

    # Listar em formato bonito
    def listar(self, nome_arquivo="arquivo.txt"):
        try:
            with open(nome_arquivo, "r") as arquivo:
                print(arquivo.read())
        except FileNotFoundError:
            print("Nenhum aluno cadastrado ainda.")

    # Salvar aluno em formato bonito
    def salvar_formatado(self, aluno, nome_arquivo="arquivo.txt"):
        with open(nome_arquivo, "a") as arquivo:
            arquivo.write(f"NOME DO ALUNO: {aluno.nome}\n")
            arquivo.write(f"IDADE DO ALUNO: {aluno.idade}\n")
            arquivo.write(f"CPF DO ALUNO: {aluno.cpf}\n")
            arquivo.write(f"MATRICULA DO ALUNO: {aluno.matricula}\n\n")
    
        