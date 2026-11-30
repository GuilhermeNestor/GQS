# Orientações de contribuição

Prepare e ative o ambiente conforme o README. Instale os hooks com `python -m pre_commit install` dentro do clone. A ativação do ambiente também disponibiliza o Python usado pelos hooks locais.

## Desenvolvimento
Parta da versão atualizada da branch de integração. Em um fork, sincronize a base com o repositório de origem. Crie uma branch por mudança, por exemplo `git switch -c fix/consulta-por-nome`. Mantenha entidade, serviço, interface e acesso aos dados em seus respectivos módulos. Use nomes descritivos, constantes em maiúsculas, docstrings e linhas de até 100 caracteres. Preserve o comportamento nas refatorações e acrescente um teste ao corrigir um defeito.

## Revisão e integração
Rode `python -m pytest -v`, `python -m pylint src tests`, `python -m radon cc -s -a src` e `python -m pre_commit run --all-files`. Para mudanças no DAO, execute também o teste MySQL descrito no README. Examine os blocos de maior complexidade e explique mudanças relevantes no PR.

Confira o diff e selecione os arquivos pertinentes. Escreva mensagens como `fix: preserva o segundo homônimo na alteração` e `test: verifica consulta por nome`. Use também feat, refactor, docs e chore conforme a finalidade. Mantenha ambientes, bytecode e credenciais fora do Git.

Envie a branch com `git push -u origin HEAD`. Abra um Pull Request para a branch combinada, descreva a motivação, os arquivos afetados e os resultados dos testes. Peça revisão ao colega, responda aos apontamentos com alterações rastreáveis e integre a contribuição aprovada. Preserve o histórico e o vínculo com o PR.
