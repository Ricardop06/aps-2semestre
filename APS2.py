from colorama import init, Fore, Style
import pyfiglet
import os
import hashlib
from rich.console import Console
from rich.table import Table
from datetime import datetime
from getpass import getpass
import json

init(autoreset=True)

ArquivoUsuarios = "users.json"
MensagensCriptogradas = "settings.json"
SALT = "biblioteca_digital_2025"

# ============================ Funções Auxiliares ============================
def LimparTela():
    os.system('cls' if os.name == 'nt' else 'clear')

def carregar_usuarios():
    if os.path.exists(ArquivoUsuarios):
        with open(ArquivoUsuarios, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_usuarios(users):
    with open(ArquivoUsuarios, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

def hash_password(senha: str) -> str:
    senha_com_salt = senha + SALT
    return hashlib.sha256(senha_com_salt.encode()).hexdigest()


# ============================ Funções frufru ================================

def titulo_colorido_azul(texto):
    fonte = pyfiglet.figlet_format(texto, font="slant")
    print(Fore.BLUE + fonte + Style.RESET_ALL)

def titulo_colorido_vermelho(texto):
    fonte = pyfiglet.figlet_format(texto, font="slant")
    print(Fore.RED + fonte + Style.RESET_ALL)

# ============================ Cadastro de Usuários ============================
def cadastroUsuario():
    users = carregar_usuarios()

    titulo_colorido_vermelho("CADASTRO DE USUARIOS")
    print(Fore.YELLOW + "Digite 's' em qualquer campo para sair\n")

    while True:
        username = input("Digite o Username: ").strip()
        if username.upper() == "S":
            break
        email = input("Digite seu melhor email: ").strip()
        if email.upper() == "S":
            break
        nome = input("Digite seu nome: ").strip()
        if nome.upper() == "S":
            break

        while True:
            senha = input("Digite a senha (mínimo 6 caracteres): "). strip()
            if len(senha) < 6:
                print(Fore.RED + "A senha deve ter pelo menos 6 caracteres!")
                continue
            confirmacao = input("confirme sua senha: ").strip()
            if confirmacao.upper() == "S":
                break
            elif senha == confirmacao:
                print(Fore.GREEN + "Senha confirmada!")
                break
            else:
                print(Fore.RED + "As senhas não coincidem. Tente novamente.")
                break
        
        user = {
            "username": username,
            "password_hash": password_hash,
            "email": email,
            "nome": nome
        }
        
        users.append(user)
        salvar_usuarios(users)

        print(Fore.GREEN + f"Usuário '{username}' cadastrado com sucesso!\n")
        break
    
cu = cadastroUsuario()
print(cu)


















# =============================== Login ======================================

def Login():
    users = carregar_usuarios()
    if not users:
        print(Fore.RED + "Nenhum usuário cadastrado. Por favor, cadastre um usuário primeiro.")
        return None
    
    titulo_colorido_azul("LOGIN")

    print(Fore.YELLOW + "Digite 'x' em qualquer campo para sair\n")

    while True:
        username = input("Digite o username: ").strip()
        if username.upper == "X":
            break

        senha = input("Digite sua senha: ").strip()
        if senha.upper == "X":
            break
        
        
