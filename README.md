# Cadastro de Pessoas
Projeto Integrador de Gestão da Qualidade de Software, 2026/2. A interface de terminal permite cadastrar, consultar, alterar, listar e analisar pessoas por faixa etária, provedor de e-mail e aptidão para contato. Na consulta e na alteração, o primeiro homônimo tem prioridade.

## Instalação no Windows
Use Python 3.14, Git e PowerShell. Para persistência, inicie também o Docker Desktop com Docker Compose v2. Na raiz do projeto, execute:
```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pre_commit install
```

## Execução rápida em memória
```powershell
$env:GQS_BACKEND = "memoria"
python -m src.main
```
Os registros duram até encerrar o programa. Digite 1 para cadastrar, 2 para consultar, 3 para alterar, 4 para listar, 5 para analisar ou 6 para sair.

## Execução com MySQL
No mesmo terminal, defina um usuário de aplicação e uma senha local. A leitura abaixo oculta a senha digitada (PowerShell 7). Esses valores são usados tanto pelo Compose quanto pelo programa.
```powershell
$env:GQS_BACKEND = "mysql"
$env:DB_USER = "gqs_app"
$env:DB_PASSWORD = Read-Host "Senha local do banco" -MaskInput
$env:DB_NAME = "cadastro"
$env:DB_HOST = "127.0.0.1"
$env:DB_PORT = "3307"
docker compose up -d --wait
python -m src.main
```
Se a porta 3307 estiver ocupada pelo banco da aula, escolha outra em `DB_PORT` antes de subir o serviço. O script SQL é executado quando o volume é inicializado pela primeira vez. Nas próximas execuções, use os mesmos dados de acesso. Para conferir a persistência, cadastre uma pessoa, saia com 6, abra o programa novamente e consulte o nome. Encerre com `docker compose down`. O volume preserva os registros.

## Estrutura e qualidade
- `src/main.py` controla o menu e escolhe o armazenamento. `src/pessoa.py` representa a entidade e `src/cadastro_pessoas.py` implementa as operações e regras de análise.
- `src/repositorio_pessoas*.py` define o contrato de acesso aos dados e as implementações em memória e MySQL. O DAO encapsula consultas parametrizadas e transações.
- `compose.yaml` e `infra/01-schema.sql` preparam o MySQL e a tabela. `tests/` reúne a suíte do Pytest, configurada em `pytest.ini`. `Documentos/` preserva evidências das aulas.
- `.pylintrc` registra as regras de análise estática e `.pre-commit-config.yaml` executa Pylint e Pytest. O RADON mede a complexidade de funções e métodos.
```powershell
python -m pytest -v
python -m pylint src tests
python -m radon cc -s -a src
python -m pre_commit run --all-files
```
Com o MySQL de desenvolvimento ativo e as variáveis acima definidas, execute o teste dos homônimos:
```powershell
$env:GQS_TESTAR_MYSQL = "1"
python -m pytest -v tests/test_mysql.py
Remove-Item Env:GQS_TESTAR_MYSQL
```
O teste cria duas pessoas com identificador aleatório e remove os registros de teste ao terminar.
