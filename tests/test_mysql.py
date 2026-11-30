"""Teste opcional do DAO contra o banco de desenvolvimento."""

import os
from uuid import uuid4

import mysql.connector
import pytest

from src.cadastro_pessoas import CadastroPessoas
from src.repositorio_pessoas_mysql import RepositorioPessoasMySQL


@pytest.mark.skipif(os.getenv("GQS_TESTAR_MYSQL") != "1", reason="requer MySQL")
def test_edicao_preserva_segundo_homonimo():
    """Dois cadastros com o mesmo nome devem poder ser editados individualmente."""
    nome = f"teste-{uuid4().hex}"
    novo = f"{nome}-editado"
    cadastro = CadastroPessoas(RepositorioPessoasMySQL.a_partir_do_ambiente())
    try:
        cadastro.cadastrar(nome, 20, "primeira@example.com")
        cadastro.cadastrar(nome, 31, "segunda@example.com")
        assert cadastro.alterar(nome, novo, 21, "nova@example.com")
        assert cadastro.consultar(novo).idade == 21
        assert cadastro.consultar(nome).email == "segunda@example.com"
    finally:
        with mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"), port=int(os.getenv("DB_PORT", "3307")),
            user=os.environ["DB_USER"], password=os.environ["DB_PASSWORD"],
            database=os.getenv("DB_NAME", "cadastro"),
        ) as conexao, conexao.cursor() as cursor:
            cursor.execute("DELETE FROM pessoa WHERE nome IN (%s, %s)", (nome, novo))
            conexao.commit()
