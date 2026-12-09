# Agenda de Contatos

Aplicação web em Django em que cada usuário entra com e-mail e senha e gerencia a própria agenda de contatos.

## Funcionalidades

- Login com e-mail e senha, e logout.
- Cadastro, listagem, edição e exclusão (com confirmação) de contatos.
- Busca por nome, telefone ou e-mail.
- Isolamento por usuário: cada um acessa somente os próprios contatos.
- Registro dos contatos no Django Admin.

Cada contato tem nome (obrigatório), telefone, e-mail, empresa e observações (opcionais).

## Stack

- Python 3.12 ou superior
- Django 6.1
- SQLite
- HTML e Bootstrap 5.3 (via CDN)
- Django Test Framework

## Como executar localmente

Requisitos: Git, Python 3.12+ e acesso à internet (para instalar as dependências e carregar o Bootstrap).

1. Clone o repositório:

   ```bash
   git clone https://github.com/Vitorhg6/agenda-contatos.git
   cd agenda-contatos
   ```

2. Crie o ambiente virtual:

   ```bash
   python -m venv venv
   ```

3. Ative o ambiente virtual:

   ```bash
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1

   # Windows (cmd)
   venv\Scripts\activate.bat

   # Linux / macOS
   source venv/bin/activate
   ```

   Se o PowerShell bloquear o script, execute antes `Set-ExecutionPolicy -Scope Process RemoteSigned`.

4. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

5. Aplique as migrations (o `db.sqlite3` já vem no repositório; o comando garante que está atualizado):

   ```bash
   python manage.py migrate
   ```

6. Crie um usuário de teste, informando e-mail e senha quando solicitado:

   ```bash
   python manage.py createsuperuser
   ```

7. Inicie o servidor:

   ```bash
   python manage.py runserver
   ```

Acesse http://127.0.0.1:8000/ e entre com o usuário criado.

### Como testar o isolamento entre usuários

Crie um segundo usuário com `python manage.py createsuperuser`, cadastre contatos com um deles e entre com o outro em http://127.0.0.1:8000/: os contatos do primeiro não aparecem. Use a aplicação, e não o `/admin/`, onde superusuários veem tudo.

## Testes automatizados

```bash
python manage.py test
```

São 20 testes, executados em um banco temporário:

| Arquivo | Cobertura |
|---|---|
| `accounts/tests.py` | Redirecionamento sem login, login por e-mail, senha incorreta e logout via POST |
| `contacts/tests.py` | Cadastro, listagem, edição, exclusão, busca e isolamento por usuário |

## Estrutura

```
config/     configurações e URLs do projeto
accounts/   modelo de usuário e rotas de login/logout
contacts/   modelo, formulário, views, templates e testes dos contatos
templates/  layout base e tela de login
```

## Decisões técnicas

- **Recursos nativos do Django:** `LoginView`, `LogoutView`, views genéricas (`ListView`, `CreateView`, `UpdateView`, `DeleteView`), `ModelForm` e o framework de mensagens. A única dependência instalada diretamente é o Django.
- **Usuário customizado:** `accounts.User` herda de `AbstractUser`, remove o `username` e usa o e-mail como identificador (`USERNAME_FIELD`). Foi definido antes da primeira migration, porque trocar o modelo de usuário depois é trabalhoso.
- **Isolamento centralizado:** o `OwnerContactMixin` (`contacts/views.py`) exige login e filtra as consultas por `request.user`. Acessar o ID de um contato alheio retorna 404, sem revelar que ele existe. No cadastro, o dono é definido no servidor e não faz parte do formulário.
- **Ações que alteram dados via POST:** logout, cadastro, edição e exclusão, com proteção CSRF.
- **Banco versionado:** o `db.sqlite3` está no repositório, com as migrations aplicadas e sem usuários ou contatos.
- **Simplicidade:** templates renderizados no servidor, sem API, build de frontend ou camadas extras.

## Limitações conhecidas

- **Somente para execução local:** a `SECRET_KEY` está no código e `DEBUG` está ativado. Não publique em produção sem mudar isso.
- **Busca e acentos:** no SQLite, "jose" não encontra "José", e a busca só ignora maiúsculas e minúsculas em letras sem acento. A ordenação também posiciona nomes iniciados por letra acentuada depois do "Z".
- **E-mail no login:** diferencia maiúsculas de minúsculas.
- **Django Admin:** superusuários veem e editam os contatos de todos os usuários (comportamento padrão). O modelo de usuário não está registrado no Admin.
- **Banco versionado:** usuários e contatos criados localmente aparecem como alteração no Git. Não faça commit do `db.sqlite3` com dados pessoais.

## Não implementado / próximos passos

- Cadastro de usuário pela interface e recuperação de senha.
- Paginação da listagem.
- Busca e ordenação que ignorem acentos.
- Configuração por variáveis de ambiente para produção.

## Uso de IA

O projeto foi desenvolvido com o Claude Code (Anthropic).

- **Autor:** definiu os requisitos, a stack e as regras de trabalho (`CLAUDE.md`), dividiu o desenvolvimento em etapas com instruções específicas e conferiu a interface no navegador.
- **IA:** escreveu o código, os testes e esta documentação, executou as verificações e fez os commits e o envio ao GitHub.

Os commits feitos com apoio da IA estão identificados com `Co-Authored-By`.
