class Aluno:
    def __init__(self, nome, idade, cpf, matricula):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf
        self.matricula = matricula
        self.dir = None
        self.esq = None

    
    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if valor.strip() == "":
            raise ValueError("Nome não pode ser vazio.")
        self._nome = valor.strip().title()  # organiza: primeira letra maiúscula

   
    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("Idade deve ser um número inteiro maior que 0.")
        self._idade = valor

   
    @property
    def cpf(self):
        
        return "***" + self._cpf[-3:]

    @cpf.setter
    def cpf(self, valor):
        valor = str(valor)
        if not (valor.isdigit() and len(valor) == 11):
            raise ValueError("CPF deve conter exatamente 11 números.")
        self._cpf = valor

    
    @property
    def matricula(self):
        return self._matricula

    @matricula.setter
    def matricula(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("Matrícula deve ser um número inteiro positivo.")
        self._matricula = valor

    
    def __str__(self):
        return f"{self.nome} | {self.idade} anos | CPF: {self.cpf} | Matrícula: {self.matricula}"
