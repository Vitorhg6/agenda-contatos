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

Para cada escolha: o que foi escolhido, alternativas consideradas, por quê e o custo.

- **Django com templates no servidor.** Alternativas: Flask, ou API (Django REST/FastAPI) com frontend separado. Django já traz autenticação, ORM, CSRF e testes, e uma aplicação renderizada no servidor tem menos partes para configurar e defender. Custo: sem API para outros clientes (mobile, por exemplo) e páginas recarregam a cada ação.
- **SQLite.** Alternativa: PostgreSQL. Não exige instalar nem configurar servidor, e quem avalia roda o projeto com um comando. Custo: não serve para muitos acessos simultâneos e exigiria migração em produção.
- **Autenticação por sessão do Django.** Alternativas: JWT e provedor externo (Google etc.). Sessão é o padrão do Django, revogável no servidor e sem token para guardar no navegador. Custo: não atende clientes sem cookies.
- **Usuário customizado (`accounts.User`) com login por e-mail.** Alternativa: manter `username` e só pedir o e-mail no cadastro. O requisito é entrar com e-mail, e definir o modelo antes da primeira migration evita uma troca trabalhosa depois. Custo: um app a mais para manter.
- **Views genéricas nativas (`LoginView`, `ListView`, `CreateView` etc.).** Alternativa: views escritas à mão. Menos código e comportamento já testado pelo Django. Custo: personalizações fora do padrão exigem sobrescrever métodos.
- **Isolamento em um só lugar (`OwnerContactMixin`).** Alternativa: filtrar por usuário em cada view. O mixin exige login e filtra pelo dono, então uma view nova não esquece o filtro. Custo: quem criar uma view de contatos precisa lembrar de usar o mixin (os testes de isolamento cobrem esse risco).
- **404 para contato de outro usuário.** Alternativa: 403. O 404 não revela que o registro existe.
- **Dono definido no servidor.** O campo `owner` não está no formulário, então não pode ser forjado na requisição.
- **Logout e exclusão via POST.** Alternativa: links GET. Um link não consegue encerrar a sessão nem apagar dados. Custo: a exclusão passa por uma página de confirmação.
- **Bootstrap por CDN e CSS próprio.** Alternativas: instalar Bootstrap localmente, Tailwind ou um framework JavaScript. Não exige etapa de build. Custo: precisa de internet para carregar o visual.
- **Banco versionado.** O `db.sqlite3` vai no repositório com as migrations aplicadas e sem dados, para o projeto rodar logo após clonar. Custo: risco de commitar dados locais por engano.
- **Script `iniciar.py`.** Alternativa: só documentar os comandos. Reduz os passos de execução a um, inclusive no Windows. Custo: mais código para manter e que não faz parte da aplicação.

## Segurança

**O que foi feito**
- **Senhas:** armazenadas com hash (PBKDF2 do Django, com salt). Os validadores de senha do Django estão configurados, mas só valem em `createsuperuser` e no admin; o `iniciar.py` cria usuários sem passar por eles.
- **Sessão:** gerenciada pelo Django, com cookie de sessão e logout que invalida a sessão no servidor.
- **CSRF:** proteção ativa em todos os formulários, incluindo logout e exclusão.
- **Dados de contatos:** todas as consultas são filtradas pelo usuário logado; contato alheio retorna 404; o dono é definido no servidor. Os testes cobrem listagem, busca, edição e exclusão entre dois usuários.
- **Injeção e XSS:** consultas feitas pelo ORM e escape automático dos templates.

**O que ainda falta**
- `SECRET_KEY` no código e `DEBUG` ativado: o projeto só é adequado para uso local.
- HTTPS e cookies marcados como `Secure`, além de `ALLOWED_HOSTS` configurado.
- Limite de tentativas de login (proteção contra força bruta).
- Recuperação de senha e verificação de e-mail.
- Usuários de teste com senha pública, que devem ser removidos fora do ambiente local.

## O que ficou de fora e por quê

O escopo ficou nos requisitos pedidos. Com mais tempo, ou em produção:

- **Cadastro de usuário pela interface e recuperação de senha:** fora dos requisitos; os usuários são criados pelo `iniciar.py` ou pelo `createsuperuser`. Em produção seriam necessários, com verificação de e-mail.
- **Paginação:** a lista mostra todos os contatos. Em produção, com muitos registros, seria o primeiro ajuste.
- **Busca sem acento:** a busca não ignora acentos ("jose" não encontra "José"). O SQLite não faz isso nativamente; em PostgreSQL seria resolvido com `unaccent`.
- **E-mail no login:** diferencia maiúsculas de minúsculas; o ideal seria normalizar ao salvar e ao autenticar.
- **Configuração de produção:** `SECRET_KEY` em variável de ambiente, `DEBUG` desligado, HTTPS e banco de dados em servidor.
- **Mais recursos do visual de referência** (menu lateral, filtros, notificações): não pedidos, então não foram implementados.

Outros pontos:
- No `/admin/`, superusuários veem os contatos de todos (para criar um: `manage.py createsuperuser`).
- Os dados criados localmente alteram o `db.sqlite3`; não faça commit deles.

## Uso de IA

O projeto foi desenvolvido com o Claude Code (assistente de IA no terminal).

- **Autor:** definiu os requisitos, a stack, a forma de trabalho (commits pequenos e progressivos) e as referências visuais; conduziu cada etapa por instruções, conferiu a interface no navegador e decidiu o que entrava ou não.
- **IA:** escreveu o código, os testes, os scripts de execução e a documentação, seguindo essas instruções, e fez os commits. Também aplicou a estilização a partir das telas de referência enviadas pelo autor.
- **Limites:** a IA não conseguiu abrir o visual com o Bootstrap no ambiente em que trabalhou; a conferência visual foi feita pelo autor.
- **Revisão:** o código e as decisões documentadas aqui foram revisados pelo autor, que responde por eles.
