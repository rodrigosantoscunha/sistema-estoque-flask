from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Função para conectar no banco de dados
def get_db():
    conn = sqlite3.connect('estoque.db')
    conn.row_factory = sqlite3.Row
    return conn

# Cria a tabela se ela não existir
def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            preco REAL NOT NULL,
            quantidade INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Rota da Página Principal (Mostrar Tabela)
@app.route('/')
def index():
    conn = get_db()
    produtos = conn.execute('SELECT * FROM produtos').fetchall()
    conn.close()
    return render_template('index.html', produtos=produtos)

# Rota para Adicionar Produto
@app.route('/adicionar', methods=['POST'])
def adicionar():
    nome = request.form['nome']
    preco = request.form['preco']
    quantidade = request.form['quantidade']

    conn = get_db()
    conn.execute('INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)',
                 (nome, preco, quantidade))
    conn.commit()
    conn.close()
    return redirect('/')

# Inicializar o banco ao ligar
init_db()

if __name__ == '__main__':
    app.run(debug=True)