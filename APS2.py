from colorama import init, Fore, Style
import pyfiglet
import os
import hashlib
from rich.console import Console
from rich.table import Table
from datetime import datetime
from getpass import getpass
import json
import time

init(autoreset=True)

ArquivoUsuarios = "users.json"
MensagensCriptogradas = "messages.json"
salt = 0

# ============================ Funções Auxiliares ============================
def LimparTela():
    os.system('cls' if os.name == 'nt' else 'clear')

def carregar_usuarios():
    if os.path.exists(ArquivoUsuarios):
        with open(ArquivoUsuarios, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("users", [])
    return []

def salvar_usuarios(users):
    with open(ArquivoUsuarios, "w", encoding="utf-8") as f:
        json.dump({"users": users}, f, indent=4, ensure_ascii=False)

def solicitar_salt():
    salt = "APS_2025_2semestre" 
    print(Fore.GREEN + f"Salt fixo carregado: {salt}")
    return salt

def hash_password(senha: str, salt: str) -> str:
    return hashlib.sha256((senha + salt).encode("utf-8")).hexdigest()

# ============================ Funções decorativas ================================

def titulo_colorido_azul(texto):
    fonte = pyfiglet.figlet_format(texto, font="slant")
    print(Fore.BLUE + fonte + Style.RESET_ALL)

def titulo_colorido_vermelho(texto):
    fonte = pyfiglet.figlet_format(texto, font="slant")
    print(Fore.RED + fonte + Style.RESET_ALL)

# ============================ Cadastro de Usuários ============================
def cadastroUsuario():
    users = carregar_usuarios()
    global salt

    titulo_colorido_vermelho("CADASTRO DE USUARIOS")
    print(Fore.YELLOW + "Digite 's' em qualquer campo para sair\n")

    while True:
        username = input("Digite o Username: ").strip()
        if not username:
            print(Fore.RED + "Digite um Username.")
            continue
        if username.upper() == "S":
            break
        email = input("Digite seu melhor email: ").strip()
        if not email:
            print(Fore.RED + "Digite um Email.")
            continue
        if email.upper() == "S":
            break
        nome = input("Digite seu nome: ").strip()
        if not nome:
            print(Fore.RED + "Digite um nome.")
            continue
        if nome.upper() == "S":
            break
        while True:
            tipo = input("Digite o Tipo (admin/user): ").strip().lower()
            if tipo.upper() == "S":
                break
            if tipo in ["admin", "user"]:
                break
            else:
                print(Fore.RED + "Tipo inválido! Digite apenas 'admin' ou 'user'.")
        if tipo.upper() == "S":
            break

        while True:
            senha = input("Digite a senha (mínimo 6 caracteres): ").strip()
            if senha.upper() == "S":
                break
            if len(senha) < 6:
                print(Fore.RED + "A senha deve ter pelo menos 6 caracteres!")
                continue
            confirmacao = input("Confirme sua senha: ").strip()
            if confirmacao.upper() == "S":
                break
            if confirmacao is None:
                return False
            if senha != confirmacao:
                print(Fore.RED + "As senhas não coincidem! Tente novamente.")
                continue
            break

        password_hash = hash_password(senha, salt)
        print(Fore.GREEN + "Senha confirmada com sucesso!")
        time.sleep(1)
        LimparTela()

        user = {
            "username": username,
            "tipo": tipo,
            "password_hash": password_hash,
            "email": email,
            "nome": nome
        }
        users.append(user)
        salvar_usuarios(users)

        print(Fore.GREEN + f"Usuário '{username}' cadastrado com sucesso!\n")
        return True
    
# =============================== Enviar mensagem Criptografada ======================================
def enviar_mensagem_criptografada(usuario):
    titulo_colorido_azul("ENVIAR MENSAGEM CRIPTOGRAFADA")
    print(Fore.YELLOW + "Digite 's' para sair a qualquer momento.\n")

    destinatario = input("Digite o username do destinatário: ").strip()
    if destinatario.upper() == "S":
        return

    mensagem = input("Digite a mensagem a ser criptografada: ").strip()
    if mensagem.upper() == "S":
        return
    # Criptografar a mensagem
    chave_criptografia = hashlib.sha256((salt + usuario["username"]).encode("utf-8")).hexdigest()[:16]
    mensagem_criptografada = ''.join(chr(ord(c) ^ ord(chave_criptografia[i % len(chave_criptografia)])) for i, c in enumerate(mensagem))

    # Salvar mensagem criptografada
    if os.path.exists(MensagensCriptogradas):
        with open(MensagensCriptogradas, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = {"mensagens": []}

    data["mensagens"].append({
        "remetente": usuario["username"],
        "destinatario": destinatario,
        "mensagem": mensagem_criptografada,
        "data_envio": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(MensagensCriptogradas, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(Fore.GREEN + "Mensagem criptografada e enviada com sucesso!\n")

    LimparTela()

# =================================== Ler mensagens Criptografadas ======================================
def ler_mensagens_criptografadas(usuario):
    titulo_colorido_azul("MENSAGENS")
    if not os.path.exists(MensagensCriptogradas):
        print(Fore.RED + "Nenhuma mensagem criptografada encontrada.\n")
        return

    with open(MensagensCriptogradas, "r", encoding="utf-8") as f:
        data = json.load(f)

    mensagens_usuario = [m for m in data["mensagens"] if m["destinatario"] == usuario["username"]]

    if not mensagens_usuario:
        print(Fore.YELLOW + "Você não tem mensagens criptografadas.\n")
        return

    chave_criptografia = hashlib.sha256((str(salt) + str(usuario["username"])).encode("utf-8")).hexdigest()[:16]

    for msg in mensagens_usuario:
        mensagem_criptografada = msg["mensagem"]
        mensagem_decifrada = ''.join(chr(ord(c) ^ ord(chave_criptografia[i % len(chave_criptografia)])) for i, c in enumerate(mensagem_criptografada))

        print(Fore.CYAN + f"De: {msg['remetente']} | Enviada em: {msg['data_envio']}")
        print(Fore.WHITE + f"Mensagem: {mensagem_decifrada}\n")

    input(Fore.YELLOW + "Pressione Enter para continuar...")
    LimparTela()
# =============================== Login ======================================
def Login():
    users = carregar_usuarios()
    if not users:
        print(Fore.RED + "Nenhum usuário cadastrado. Por favor, cadastre um usuário primeiro.")
        return None
    titulo_colorido_azul("LOGIN DE USUARIOS")
    print(Fore.YELLOW + "Digite 's' em qualquer campo para sair\n")

    while True:
        username = input("Digite o Username: ").strip()
        if username.upper() == "S":
            return None
        senha = getpass("Digite a senha: ").strip()
        if senha.upper() == "S":
            return None

        password_hash = hash_password(senha, salt)

        for user in users:
            if user["username"] == username and user["password_hash"] == password_hash:
                print(Fore.GREEN + f"Login bem-sucedido! Bem-vindo, {user['nome']}.\n")
                return user
        print(Fore.RED + "Username ou senha incorretos. Tente novamente.\n")

        LimparTela()

#================================ Menus =================================
def menu_principal():
    console = Console()
    usuario_atual = None 

    while True:
        LimparTela()
        titulo_colorido_azul("MENU PRINCIPAL")

        if usuario_atual:
            console.print(
                f"[bold cyan]Usuário logado:[/bold cyan] {usuario_atual['username']} "
                f"[bold magenta]| Tipo:[/bold magenta] {usuario_atual['tipo']}\n"
            )
        else:
            console.print("[bold yellow]Nenhum usuário logado.[/bold yellow]\n")

        tabela = Table(
            title="Opções do Sistema",
            title_style="bold green",
            header_style="bold white on blue"
        )
        tabela.add_column("Opção", justify="center", style="bold cyan")
        tabela.add_column("Descrição", style="white")

        tabela.add_row("1", "Cadastro de Usuário (admin)")
        tabela.add_row("2", "Login de Usuário")
        tabela.add_row("3", "Enviar Mensagem Criptografada")
        tabela.add_row("4", "Ler Mensagens Criptografadas")
        tabela.add_row("5", "Sair do Sistema")

        console.print(tabela)

        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            if usuario_atual and usuario_atual.get("tipo") == "admin":
                cadastroUsuario()
            else:
                print(Fore.RED + "Apenas administradores podem cadastrar novos usuários!\n")
                time.sleep(1)

        elif escolha == "2":
            novo = Login()
            if novo:
                usuario_atual = novo
                LimparTela()

        elif escolha == "3":
            if not usuario_atual:
                print(Fore.YELLOW + "Faça login primeiro (opção 2).")
                time.sleep(1)
            else:
                enviar_mensagem_criptografada(usuario_atual)

        elif escolha == "4":
            if not usuario_atual:
                print(Fore.YELLOW + "Faça login primeiro (opção 2).")
                time.sleep(1)
            else:
                ler_mensagens_criptografadas(usuario_atual)

        elif escolha == "5":
            print(Fore.YELLOW + "Saindo do programa. Até mais!")
            break

        else:
            print(Fore.RED + "Opção inválida! Tente novamente.\n")
            time.sleep(1)
    return True

# ============================ Introdução =====================================

salt = solicitar_salt()
LimparTela()
menu = menu_principal()
print(menu)