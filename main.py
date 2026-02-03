import sqlite3

# Conectando ao banco de dados
conn = sqlite3.connect('meu_perfil_tech.db')
cursor = conn.cursor()

# Criando a tabela de competências
cursor.execute('CREATE TABLE IF NOT EXISTS skills (linguagem TEXT, nivel TEXT)')

# Inserindo suas tecnologias (Focado no seu perfil atual)
minhas_skills = [
    ('Python', 'Intermediário'),
    ('SQL', 'Intermediário'),
    ('Microsoft Azure', 'Certificado (900s)'),
    ('Engenharia de Software', 'Graduação em curso')
]

cursor.executemany('INSERT INTO skills VALUES (?, ?)', minhas_skills)
conn.commit()

# Exibindo de forma organizada
print("=== MEU PORTFÓLIO TECNOLÓGICO ===")
cursor.execute('SELECT * FROM skills')
for item in cursor.fetchall():
    print(f"🚀 {item[0]} -> {item[1]}")

conn.close()
