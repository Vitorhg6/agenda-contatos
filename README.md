# Agenda de Contatos

Agenda web com login por e-mail, cadastro, edição, exclusão e busca de contatos. Cada usuário acessa somente os próprios contatos.

## Como executar

Requer Python 3.12+ e acesso à internet.

**Windows (sem comandos):**

1. Nesta página do GitHub, clique em **Code > Download ZIP**.
2. Extraia o ZIP (botão direito > **Extrair Tudo**).
3. Dê dois cliques em `abrir-agenda.bat`. Se o Windows exibir um aviso de segurança, confirme a execução.

**Pelo terminal (requer Git):**

```bash
git clone https://github.com/Vitorhg6/agenda-contatos.git
cd agenda-contatos
python iniciar.py
```

No Linux/macOS, use `python3 iniciar.py`. Nos dois casos, o navegador abre automaticamente.

O script pergunta um e-mail e uma senha para criar seu usuário (pressione Enter para pular). Acesse http://127.0.0.1:8000/ com ele ou com um dos usuários de teste:

| E-mail | Senha |
|---|---|
| `teste@example.com` | `senha-teste-123` |
| `teste2@example.com` | `senha-teste-123` |

São dois para conferir que um não vê os contatos do outro. O script cria o ambiente virtual, instala as dependências, cria os usuários e inicia o servidor. Para encerrar, use `Ctrl+C`.

## Testes

Após a primeira execução:

```bash
venv\Scripts\python manage.py test    # Linux/macOS: venv/bin/python manage.py test
```

São 20 testes, cobrindo autenticação, CRUD, busca e isolamento entre usuários.

## Stack

| Tecnologia | Motivo |
|---|---|
| Python e Django | Autenticação, ORM, formulários, proteção CSRF e testes já inclusos |
| SQLite | Não exige instalar nem configurar um servidor de banco |
| Bootstrap via CDN | Interface responsiva sem etapa de build no frontend |
| Django Test Framework | Testes sem dependências extras |

## Estrutura

```
config/     configurações e URLs do projeto
accounts/   modelo de usuário e rotas de login/logout
contacts/   modelo, formulário, views, templates e testes dos contatos
templates/  layout base e tela de login
```

## Decisões técnicas

- **Usuário customizado (`accounts.User`):** o login é por e-mail, então ele substitui o `username` como identificador. Foi definido antes da primeira migration, porque trocar o modelo de usuário depois é trabalhoso.
- **Views nativas (`LoginView`, `ListView`, `CreateView` etc.):** resolvem autenticação e CRUD com pouco código e comportamento já testado pelo Django.
- **Isolamento em um só lugar:** o `OwnerContactMixin` exige login e filtra os contatos pelo usuário logado, evitando repetir (e esquecer) o filtro em cada view.
- **404 para contato alheio:** não revela que o registro existe.
- **Dono definido no servidor:** o campo não faz parte do formulário, então não pode ser forjado na requisição.
- **Logout e exclusão via POST:** um simples link não consegue encerrar a sessão nem apagar dados.
- **Banco versionado:** o `db.sqlite3` vai no repositório com as migrations aplicadas e sem dados.
- **Sem API ou frontend separado:** os requisitos são atendidos com templates renderizados no servidor.

## Limitações conhecidas

- Somente para uso local: `SECRET_KEY` no código, `DEBUG` ativado e usuários de teste com senha pública.
- A busca não ignora acentos ("jose" não encontra "José").
- O e-mail no login diferencia maiúsculas de minúsculas.
- No `/admin/`, superusuários veem os contatos de todos (para criar um: `manage.py createsuperuser`).
- Não há cadastro de usuário pela interface, recuperação de senha nem paginação.
- Os dados criados localmente alteram o `db.sqlite3`; não faça commit deles.

## Uso de IA

Desenvolvido com o Claude Code: o autor definiu os requisitos, conduziu as etapas e conferiu a interface no navegador; a IA escreveu o código, os testes e a documentação e fez os commits.
