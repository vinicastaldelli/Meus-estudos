# Aula 19 · Exercício 07 (casa, opcional): use o repositório lendo só a documentação
#
# O RepositorioTarefas abaixo está pronto e documentado. Finja que ele veio
# da sua dupla: NÃO leia o código dos métodos, só as docstrings. Para ver
# todas de uma vez, rode uma vez com help(RepositorioTarefas) no fim do
# arquivo (se aparecer -- More --, aperte espaço até o fim) e depois apague
# essa linha.
#
# Escreva, no fim do arquivo, um teste que:
#   1. comece do zero (a documentação diz como);
#   2. cadastre 3 tarefas e mostre cada uma com print;
#   3. conclua a segunda e remova a terceira;
#   4. mostre a lista final e quantas tarefas ainda estão pendentes.
# Ao lado de cada print, escreva num comentário o que você espera que saia.
# Se a saída não bater com o seu comentário, releia a docstring.

import sqlite3
from pathlib import Path

BANCO = Path(__file__).parent / "ex07.db"


class Tarefa:
    """Uma tarefa da lista, que pode estar pendente ou concluída."""

    def __init__(self, titulo, concluida=False, id=None):
        """Cria a tarefa. Ela nasce pendente e sem id."""
        self.titulo = titulo
        self.concluida = concluida
        self.id = id

    def __str__(self):
        """Retorna, por exemplo: [ ] Estudar SQLite (ou [x] se concluída)."""
        if self.concluida:
            return f"[x] {self.titulo}"
        return f"[ ] {self.titulo}"


class RepositorioTarefas:
    """Guarda as tarefas na tabela tarefas do banco ex07.db."""

    def __init__(self, caminho=BANCO):
        """Guarda o caminho do banco e cria a tabela, se ainda não existir."""
        self.caminho = caminho
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("""CREATE TABLE IF NOT EXISTS tarefas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                concluida INTEGER NOT NULL)""")

    def apagar_tudo(self):
        """Apaga todas as tarefas do banco. Use no começo de um teste."""
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM tarefas")

    def salvar(self, tarefa):
        """Grava uma tarefa nova.

        Recebe: um objeto Tarefa.
        Depois de salvar, o tarefa.id passa a ter o id gerado pelo banco.
        """
        with sqlite3.connect(self.caminho) as conexao:
            cursor = conexao.execute(
                "INSERT INTO tarefas (titulo, concluida) VALUES (?, ?)",
                (tarefa.titulo, tarefa.concluida))
            tarefa.id = cursor.lastrowid

    def listar(self):
        """Retorna a lista de objetos Tarefa, na ordem em que foram salvos."""
        with sqlite3.connect(self.caminho) as conexao:
            linhas = conexao.execute(
                "SELECT id, titulo, concluida FROM tarefas ORDER BY id").fetchall()
        tarefas = []
        for linha in linhas:
            id, titulo, concluida = linha
            tarefas.append(Tarefa(titulo, concluida == 1, id))
        return tarefas

    def concluir(self, id):
        """Marca como concluída a tarefa com este id.

        Recebe: o id (um número), não o objeto.
        """
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (id,))

    def remover(self, id):
        """Apaga a tarefa com este id.

        Recebe: o id (um número), não o objeto.
        """
        with sqlite3.connect(self.caminho) as conexao:
            conexao.execute("DELETE FROM tarefas WHERE id = ?", (id,))

    def pendentes(self):
        """Retorna QUANTAS tarefas ainda não foram concluídas (um número)."""
        total = 0
        for tarefa in self.listar():
            if not tarefa.concluida:
                total = total + 1
        return total


# ============================================================
# PARA ENTREGAR
# 1. Rode e cole embaixo de SAÍDA tudo o que apareceu no terminal,
#    com # na frente de cada linha. Mesmo que seja um erro.
# 2. Envie este arquivo para a pasta aula-19. O nome tem que ser ex07.py.
#    (O arquivo ex07.db que o programa cria não precisa ser enviado.)
# ============================================================
# SAÍDA:
