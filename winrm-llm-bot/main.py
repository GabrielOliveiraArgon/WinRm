from executor import run_one
from winrm_tools.winrm_broadcast import run_broadcast

def main():
    print("=" * 50)
    print(" Remote Executor - WinRM ")
    print("Digite 'exit' para sair")
    print("=" * 50)

    print("\nComo deseja executar?")
    print("[1] IP fixo")
    print("[2] Todos da rede (broadcast)")

    choice = input("> ").strip()

    if choice == "1":
        targets = input("Digite IP(s) separados por vírgula: ")
        targets = [ip.strip() for ip in targets.split(",")]
        mode = "single"
    elif choice == "2":
        network = input("Digite a rede (ex: 192.168.40.0/24): ")
        mode = "broadcast"
    else:
        print("Opção inválida")
        return

    shell = input("Shell [powershell/cmd] (default powershell): ").strip() or "powershell"

    while True:
        cmd = input("\nexecutor> ").strip()

        if cmd.lower() == "exit":
            break

        if mode == "single":
            for ip in targets:
                print(f"\n🔹 Executando em {ip}")
                try:
                    r = run_one(ip, shell, cmd)
                    print(r.std_out.decode(errors="ignore"))
                except Exception as e:
                    print(f"ERRO: {e}")

        else:
            run_broadcast(network, cmd, shell)


if __name__ == "__main__":
    main()
