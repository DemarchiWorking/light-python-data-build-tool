import os
import subprocess
import sys

def criar_ambiente(diretorio):
    if not os.path.exists(diretorio):
        print("O diretório informado não existe")
    venv_path = os.path.join(diretorio, 'venv')
    if os.path.exists(venv_path):
        print("O ambiente virtual já existe")
        return
    try:
        subprocess.run([sys.executable, '-m', 'venv', venv_path], check=True)
        #subprocess.run(['virtualenv', venv_path], check=True)
        print("Ambiente virtual criado com exito")

    except subprocess.CalledProcessError as e:
        print(f"Erro ao criar o ambiente: {e}")

def instalar_dependencias(diretorio,requirements):
    if not os.path.exists(requirements):
        print("O arquivo requirements.txt não existe")
        return

    venv = os.path.join(diretorio, 'venv', 'bin', 'activate')
    subprocess.run(['source', venv], shell=True)

    try:
        subprocess.run(['pip', 'install', '-r', requirements], check=True)
        print("Dependencias instaladas com sucesso")
    except subprocess.CalledProcessError as e:
        print(f"Erro ao instalar as dependências: {e}")

def main():
    diretorio = sys.argv[1]
    requirements = os.path.join(diretorio, 'requirements.txt')
    criar_ambiente(diretorio)
    instalar_dependencias(diretorio, requirements)

if __name__ == "__main__":
    main()