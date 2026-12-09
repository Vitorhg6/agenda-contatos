"""Prepara o ambiente e inicia a aplicação: python iniciar.py"""
import getpass
import os
import re
import socket
import subprocess
import sys
import threading
import time
import venv
import webbrowser
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
VENV_DIR = BASE_DIR / 'venv'
PYTHON = VENV_DIR / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')

# Usuários de demonstração, apenas para uso local.
CRIAR_USUARIOS = """
import os
from django.contrib.auth import get_user_model

User = get_user_model()
for email in ('teste@example.com', 'teste2@example.com'):
    if not User.objects.filter(email=email).exists():
        User.objects.create_user(email, 'senha-teste-123')

email = User.objects.normalize_email(os.environ.get('NOVO_EMAIL', ''))
if email:
    if User.objects.filter(email=email).exists():
        print(f'{email} já existe: a senha anterior foi mantida.')
    else:
        User.objects.create_user(email, os.environ['NOVA_SENHA'])
        print(f'Usuário {email} criado.')
"""


def executar(*args, **variaveis):
    env = {**os.environ, **variaveis}
    subprocess.run([str(PYTHON), *args], cwd=BASE_DIR, env=env, check=True)


def pedir_usuario():
    """Pergunta os dados de um usuário próprio. Retorna vazio se for pulado."""
    print('\nCrie seu usuário ou pressione Enter para usar só os de teste.')
    try:
        while True:
            email = input('E-mail: ').strip()
            if not email:
                return {}
            if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email):
                print('E-mail inválido.')
                continue
            senha = getpass.getpass('Senha (não aparece ao digitar): ')
            if senha and senha == getpass.getpass('Repita a senha: '):
                return {'NOVO_EMAIL': email, 'NOVA_SENHA': senha}
            print('Senha vazia ou diferente. Tente novamente.')
    except EOFError:
        return {}


def abrir_navegador(porta):
    """Abre a aplicação assim que o servidor responder."""
    for _ in range(60):
        try:
            socket.create_connection(('127.0.0.1', porta), timeout=1).close()
        except OSError:
            time.sleep(0.5)
        else:
            webbrowser.open(f'http://127.0.0.1:{porta}/')
            return


def main():
    if sys.version_info < (3, 12):
        sys.exit('É necessário Python 3.12 ou superior.')

    if not PYTHON.exists():
        print('Criando o ambiente virtual...')
        venv.create(VENV_DIR, with_pip=True)

    print('Instalando as dependências...')
    executar('-m', 'pip', 'install', '--quiet', '--disable-pip-version-check', '-r', 'requirements.txt')
    executar('manage.py', 'migrate', '--verbosity', '0')
    executar('manage.py', 'shell', '--verbosity', '0', '-c', CRIAR_USUARIOS,
             **pedir_usuario())

    print('\nUsuários de teste: teste@example.com e teste2@example.com')
    print('Senha: senha-teste-123\n')
    # Argumentos extras vão para o runserver (ex.: python iniciar.py 8080).
    porta = next((int(a) for a in sys.argv[1:] if a.isdigit()), 8000)
    threading.Thread(target=abrir_navegador, args=(porta,), daemon=True).start()
    executar('manage.py', 'runserver', *sys.argv[1:])


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
