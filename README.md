# Agenda de Contatos

Agenda web com login por e-mail, cadastro, edição, exclusão e busca de contatos. Cada usuário acessa somente os próprios contatos.

## Como executar

### Pré-requisitos

- **Python 3.12 ou superior** instalado. Se não tiver, baixe em https://www.python.org/downloads/ e, caso o instalador mostre a opção **Add python.exe to PATH**, marque-a.
- Acesso à internet (para instalar o Django na primeira execução e carregar o Bootstrap).

Não é preciso instalar o Django nem configurar o banco de dados.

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

### O que acontece na execução

1. Cria o ambiente virtual e instala as dependências (a primeira vez demora um pouco).
2. Prepara o banco de dados e os usuários de teste.
3. Pergunta um e-mail e uma senha para criar seu próprio usuário. Pressione Enter para pular. A senha não aparece enquanto é digitada.
4. Inicia o servidor e abre o navegador em http://127.0.0.1:8000/.

Mantenha a janela do terminal aberta durante o uso. Para encerrar, use `Ctrl+C` ou feche a janela.

### Usuários de teste

Entre com o usuário que você criou ou com um destes:

| E-mail | Senha |
|---|---|
| `teste@example.com` | `senha-teste-123` |
| `teste2@example.com` | `senha-teste-123` |

São dois para conferir que um não vê os contatos do outro.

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
static/     estilos próprios (css/estilo.css) sobre o Bootstrap
```

## Decisões técnicas

| Escolha | Por quê | Custo |
|---|---|---|
| Django com templates no servidor (em vez de API + frontend separado) | Menos partes para configurar | Sem API para outros clientes; páginas recarregam a cada ação |
| SQLite (em vez de PostgreSQL) | Roda sem instalar servidor | Não serve para muitos acessos simultâneos |
| Autenticação por sessão (em vez de JWT ou provedor externo) | Padrão do Django, revogável no servidor | Não atende clientes sem cookies |
| Usuário customizado (`accounts.User`) com login por e-mail | O requisito é entrar com e-mail; definido antes da primeira migration | Um app a mais para manter |
| Views genéricas do Django | Menos código | Personalizações exigem sobrescrever métodos |
| Isolamento em um só lugar (`OwnerContactMixin`) | Exige login e filtra pelo dono | Toda view nova de contatos precisa usar o mixin |
| Bootstrap via CDN e CSS próprio | Sem etapa de build | Precisa de internet para carregar o visual |
| `db.sqlite3` versionado, sem dados | Roda logo após clonar | Risco de commitar dados locais |
| Script `iniciar.py` | Execução em um passo | Código extra fora da aplicação |

## Segurança

- Senhas armazenadas com hash (PBKDF2, com salt).
- Proteção CSRF nos formulários; logout e exclusão somente via POST.
- Contatos filtrados pelo usuário logado; contato alheio retorna 404, sem revelar que existe; o dono é definido no servidor.
- Consultas pelo ORM e escape automático dos templates (injeção e XSS).

## Limitações e fora do escopo

- **Somente para uso local:** `SECRET_KEY` no código, `DEBUG` ativado, sem HTTPS, cookies `Secure` ou `ALLOWED_HOSTS` configurado.
- **Login:** sem limite de tentativas; o e-mail diferencia maiúsculas de minúsculas.
- **Contas:** sem cadastro pela interface, recuperação de senha ou verificação de e-mail (fora dos requisitos).
- **Senhas:** os validadores do Django valem no `createsuperuser` e no admin, mas não no `iniciar.py`.
- **Usuários de teste:** têm senha pública; remova-os fora do ambiente local.
- **Lista e busca:** sem paginação; a busca não ignora acentos ("jose" não encontra "José").
- **Admin:** superusuários veem os contatos de todos em `/admin/`.
- **Visual:** recursos das telas de referência não pedidos (menu lateral, filtros, notificações) não foram implementados.
- **Banco:** dados criados localmente alteram o `db.sqlite3`; não faça commit deles.

## Minhas considerações

### Impressões
- [PREENCHER COM SUAS PALAVRAS]

### Aprendizados
- [PREENCHER COM SUAS PALAVRAS]

### Próximos passos
- [PREENCHER COM SUAS PALAVRAS]

### Uso do Claude Code
Usei o Claude Code como assistente: defini os requisitos, a stack e as referências visuais, e ele escreveu o código, os testes, os scripts e a documentação, além de fazer commits. A conferência visual foi feita por mim.
