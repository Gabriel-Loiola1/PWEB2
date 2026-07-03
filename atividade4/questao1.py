class Pessoa:
    def __init__(self, nome, idade, altura, estudante, hobbies):
        self.nome = nome
        self.idade = idade
        self.altura = altura
        self.estudante = estudante
        self.hobbies = hobbies
    
    def __str__(self):
        hobbies_str = ', '.join(self.hobbies)
        return f"{self.nome}, {self.idade} anos, {self.altura}m, Estudante: {self.estudante}, Hobbies: {hobbies_str}"

Lista_Pessoas = []
i = 's'

while i == 's':
    i = str(input("Deseja cadastrar uma nova pessoa?: ")).lower()
    if i == 's':
        nome = str(input("Nome: "))
        idade = int(input("Idade: "))
        altura = float(input("Altura: "))
        estudante_input = str(input("Estudante? (s/n): ")).lower()
        estudante = estudante_input == 's'
        hobbies_input = str(input("Hobbies (separe por virgula): "))
        hobbies = [h.strip() for h in hobbies_input.split(',')]

        nova_pessoa = Pessoa(nome, idade, altura, estudante, hobbies)
        Lista_Pessoas.append(nova_pessoa)
    
    else: break

for pessoa in Lista_Pessoas:
    print(pessoa)