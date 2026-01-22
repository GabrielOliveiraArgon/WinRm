import os
import winrm

def get_credentials():
    user = os.getenv("WIN_USER")
    passwd = os.getenv("WIN_PASS")

    if not user or not passwd:
        raise RuntimeError("Defina WIN_USER e WIN_PASS")

    return user, passwd


def run_one(ip, shell, command):
    user, passwd = get_credentials()

    session = winrm.Session(
        f"http://{ip}:5985/wsman",
        auth=(user, passwd),
        transport="ntlm"
    )

    if shell == "powershell":
        r = session.run_ps(command)
    else:
        r = session.run_cmd(command)

    return r
