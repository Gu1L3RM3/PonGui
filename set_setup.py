import os
import subprocess
import sys
from pathlib import Path

def main():
    # Caminho do ambiente virtual
    venv_path = Path(".venv")

    # Passo 1: Criar o ambiente virtual
    if not venv_path.exists():
        print("📦 Criando ambiente virtual...")
        subprocess.check_call([sys.executable, "-m", "venv", str(venv_path)])
    else:
        print("✅ Ambiente virtual já existe.")

    # Passo 2: Determinar o executável do pip dentro do venv
    if os.name == "nt":  # Windows
        pip_executable = venv_path / "Scripts" / "pip.exe"
    else:  # Linux / macOS
        pip_executable = venv_path / "bin" / "pip"

    # Passo 3: Instalar dependências do requirements.txt
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("❌ Arquivo requirements.txt não encontrado!")
        return

    print("📥 Instalando dependências...")
    subprocess.check_call([str(pip_executable), "install", "-r", str(requirements_file)])

    # Passo 4: Confirmar as instalações
    print("\n✅ Instalação concluída! Bibliotecas instaladas:")
    subprocess.check_call([str(pip_executable), "list"])

    print("-------------GUARANAAAAAAAAAA------------")


if __name__ == "__main__":
    main()
