"""Prepara o ambiente e inicia a aplicação: python iniciar.py"""
import os
import subprocess
import sys
import venv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
VENV_DIR = BASE_DIR / 'venv'
PYTHON = VENV_DIR / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')

# Usuários de demonstração, apenas para uso local.
CRIAR_USUARIOS = """
from django.contrib.auth import get_user_model

User = get_user_model()
for email in ('teste@example.com', 'teste2@example.com'):
    if not User.objects.filter(email=email).exists():
        User.objects.create_user(email, 'senha-teste-123')
"""


def executar(*args):
    subprocess.run([str(PYTHON), *args], cwd=BASE_DIR, check=True)


def main():
    if sys.version_info < (3, 12):
        sys.exit('É necessário Python 3.12 ou superior.')

    if not PYTHON.exists():
        print('Criando o ambiente virtual...')
        venv.create(VENV_DIR, with_pip=True)

    print('Instalando as dependências...')
    executar('-m', 'pip', 'install', '--quiet', '-r', 'requirements.txt')
    executar('manage.py', 'migrate', '--verbosity', '0')
    executar('manage.py', 'shell', '--verbosity', '0', '-c', CRIAR_USUARIOS)

    print('\nUsuários de teste: teste@example.com e teste2@example.com')
    print('Senha: senha-teste-123\n')
    # Argumentos extras vão para o runserver (ex.: python iniciar.py 8080).
    executar('manage.py', 'runserver', *sys.argv[1:])


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        pass
