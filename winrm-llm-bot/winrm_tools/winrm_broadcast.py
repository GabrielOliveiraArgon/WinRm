import nmap
import os
import sys
import winrm

def run_broadcast(network, command, shell="cmd"):
    user = os.getenv("WIN_USER")
    passwd = os.getenv("WIN_PASS")

    if not user or not passwd:
        print("ERRO: defina WIN_USER e WIN_PASS")
        return

    nm = nmap.PortScanner()

    print(f"🔍 Escaneando rede {network} (porta 5985)")
    nm.scan(network, "5985")

    hosts = [
        h for h in nm.all_hosts()
        if nm[h].has_tcp(5985) and nm[h]["tcp"][5985]["state"] == "open"
    ]

    print(f"🎯 {len(hosts)} hosts encontrados\n")

    for ip in hosts:
        print(f"== {ip} ==")
        try:
            session = winrm.Session(
                f"http://{ip}:5985/wsman",
                auth=(user, passwd),
                transport="ntlm"
            )

            if shell == "powershell":
                r = session.run_ps(command)
            else:
                r = session.run_cmd(command)

            print(r.std_out.decode(errors="ignore"))
        except Exception as e:
            print(f"❌ Falha: {e}")
