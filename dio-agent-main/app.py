import sqlite3

# Criação do banco de dados temporário
conexao = sqlite3.connect(':memory:')
cursor = conexao.cursor()

# Criação da tabela
cursor.execute("""
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    nome TEXT,
    email TEXT
)
""")

# Cadastro de usuários ficticios 
cursor.executemany(
    "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
    [
        ("Ana", "ana@exemplo.com"),
        ("Carlos", "carlos@exemplo.com")
    ]
)

# Consulta parametrizada
email = input("Digite seu e-mail: ")

cursor.execute(
    "SELECT nome FROM usuarios WHERE email = ?",
(email,)
)
resultado = cursor.fetchone()

if resultado:
    print("Usuário encontrando:", resultado[0])
else:
    print("Usuário não encontrado.")

conexao.close()
