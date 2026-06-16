import hashlib
import os

banco_eleitores = {}

def cadastrar_eleitor(cpf, senha):
    salt = os.urandom(16)
    hash_senha = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, 100000)
    banco_eleitores[cpf] = {"salt": salt, "hash": hash_senha}
    print("Eleitor cadastrado com sucesso.")
    print("Salt:", salt.hex())
    print("Hash:", hash_senha.hex())

def fazer_login(cpf, senha_digitada):
    if cpf not in banco_eleitores:
        print("CPF nao encontrado.")
        return
    dados = banco_eleitores[cpf]
    novo_hash = hashlib.pbkdf2_hmac("sha256", senha_digitada.encode(), dados["salt"], 100000)
    if novo_hash == dados["hash"]:
        print("Login realizado com sucesso.")
    else:
        print("Senha incorreta.")

def menu_parte1():
    print("\n--- Parte 1: Autenticacao de Eleitor ---")
    while True:
        print("\n1 - Cadastrar eleitor")
        print("2 - Fazer login")
        print("0 - Voltar")
        opcao = input("Opcao: ")

        if opcao == "1":
            cpf = input("CPF: ")
            senha = input("Senha: ")
            cadastrar_eleitor(cpf, senha)

        elif opcao == "2":
            cpf = input("CPF: ")
            senha = input("Senha: ")
            fazer_login(cpf, senha)

        elif opcao == "0":
            break

repositorio = {} 

def salvar_versao(conteudo):
    hash_id = hashlib.sha1(conteudo.encode()).hexdigest()
    if hash_id in repositorio:
        print("Conteudo identico ja existe. Hash:", hash_id)
    else:
        repositorio[hash_id] = conteudo
        print("Versao salva. Hash:", hash_id)
    return hash_id

def listar_versoes():
    if not repositorio:
        print("Nenhuma versao salva.")
        return
    for h, conteudo in repositorio.items():
        print(f"  {h[:12]}... -> {conteudo}")

def menu_parte2():
    print("\n--- Parte 2: Versionamento de Boletim (Git simplificado) ---")
    while True:
        print("\n1 - Salvar versao de boletim")
        print("2 - Listar versoes salvas")
        print("0 - Voltar")
        opcao = input("Opcao: ")

        if opcao == "1":
            conteudo = input("Conteudo do boletim: ")
            salvar_versao(conteudo)

        elif opcao == "2":
            listar_versoes()

        elif opcao == "0":
            break

cadeia = []

def adicionar_bloco(dados):
    hash_anterior = cadeia[-1]["hash_atual"] if cadeia else "0" * 64
    conteudo = dados + hash_anterior
    hash_atual = hashlib.sha256(conteudo.encode()).hexdigest()
    bloco = {
        "numero": len(cadeia) + 1,
        "dados": dados,
        "hash_anterior": hash_anterior,
        "hash_atual": hash_atual
    }
    cadeia.append(bloco)
    print(f"Bloco {bloco['numero']} adicionado. Hash: {hash_atual[:20]}...")

def exibir_cadeia():
    if not cadeia:
        print("Cadeia vazia.")
        return
    for bloco in cadeia:
        print(f"\nBloco {bloco['numero']}")
        print(f"  Dados:          {bloco['dados']}")
        print(f"  Hash anterior:  {bloco['hash_anterior'][:20]}...")
        print(f"  Hash atual:     {bloco['hash_atual'][:20]}...")

def validar_cadeia():
    for i in range(1, len(cadeia)):
        atual = cadeia[i]
        anterior = cadeia[i - 1]
        hash_recalculado = hashlib.sha256(
            (atual["dados"] + atual["hash_anterior"]).encode()
        ).hexdigest()
        if hash_recalculado != atual["hash_atual"]:
            print(f"Bloco {atual['numero']} com hash invalido. Cadeia corrompida.")
            return
        if atual["hash_anterior"] != anterior["hash_atual"]:
            print(f"Bloco {atual['numero']} nao encadeia com o anterior. Cadeia corrompida.")
            return
    print("Cadeia integra.")

def adulterar_bloco():
    exibir_cadeia()
    if not cadeia:
        return
    try:
        num = int(input("Numero do bloco a adulterar: "))
        novo_dado = input("Novo conteudo: ")
        cadeia[num - 1]["dados"] = novo_dado
        print(f"Bloco {num} adulterado (hash nao foi recalculado).")
    except (ValueError, IndexError):
        print("Bloco invalido.")

def menu_parte3():
    print("\n--- Parte 3: Blockchain de Votos ---")
    while True:
        print("\n1 - Adicionar voto (novo bloco)")
        print("2 - Exibir cadeia")
        print("3 - Validar cadeia")
        print("4 - Adulterar um bloco (simulacao de fraude)")
        print("0 - Voltar")
        opcao = input("Opcao: ")

        if opcao == "1":
            voto = input("Dados do voto: ")
            adicionar_bloco(voto)
        elif opcao == "2":
            exibir_cadeia()
        elif opcao == "3":
            validar_cadeia()
        elif opcao == "4":
            adulterar_bloco()
        elif opcao == "0":
            break

def main():
    while True:
        print("\n=== Sistema de Votacao Eletronica ===")
        print("1 - Autenticacao de eleitor (senhas com hash)")
        print("2 - Versionamento de boletim (Git simplificado)")
        print("3 - Blockchain de votos")
        print("0 - Sair")
        opcao = input("Opcao: ")

        if opcao == "1":
            menu_parte1()
        elif opcao == "2":
            menu_parte2()
        elif opcao == "3":
            menu_parte3()
        elif opcao == "0":
            print("Encerrando.")
            break

if __name__ == "__main__":
    main()