# Agenda de Contatos

Agenda web com login por e-mail, cadastro, edição, exclusão e busca de contatos. Cada usuário acessa somente os próprios contatos.

**Stack:** Python, Django, SQLite, Bootstrap (CDN) e Django Test Framework.

## Como executar

Requer Python 3.12+ e Git.

```bash
git clone https://github.com/Vitorhg6/agenda-contatos.git
cd agenda-contatos
python -m venv venv
venv\Scripts\activate            # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python manage.py createsuperuser # cria o usuário de teste (e-mail e senha)
python manage.py runserver
```

Acesse http://127.0.0.1:8000/ e entre com o usuário criado.

> Se o PowerShell bloquear a ativação, execute `Set-ExecutionPolicy -Scope Process RemoteSigned`.

## Testes

```bash
python manage.py test
```

Cobrem autenticação, CRUD, busca e isolamento entre usuários.

## Decisões técnicas

- Apenas recursos nativos do Django (views de autenticação, views genéricas, `ModelForm` e mensagens).
- Modelo de usuário próprio, com o e-mail no lugar do `username`.
- Um único mixin (`OwnerContactMixin`) filtra os contatos pelo usuário logado; acessar contato alheio retorna 404.
- O `db.sqlite3` é versionado, já com as migrations aplicadas e sem dados.

## Limitações

- Somente para uso local: `SECRET_KEY` no código e `DEBUG` ativado.
- A busca não ignora acentos ("jose" não encontra "José").
- O e-mail no login diferencia maiúsculas de minúsculas.
- No `/admin/`, superusuários veem os contatos de todos.
- Não há cadastro de usuário pela interface, recuperação de senha nem paginação.

## Uso de IA

Desenvolvido com o Claude Code: o autor definiu os requisitos, conduziu as etapas e conferiu a interface no navegador; a IA escreveu o código, os testes e a documentação e fez os commits.
