#!/usr/bin/env python3
import os
import sys
import winrm

WIN_USER = os.getenv("WIN_USER")
WIN_PASS = os.getenv("WIN_PASS")

if len(sys.argv) < 4:
    print("Uso: python3 winrm_one.py <IP> <shell> <comando>")
    sys.exit(1)

IP = sys.argv[1]
SHELL = sys.argv[2]
CMD = sys.argv[3]

if not WIN_USER or not WIN_PASS:
    print("❌ ERRO: defina WIN_USER e WIN_PASS")
    sys.exit(1)

try:
    sess = winrm.Session(f"http://{IP}:5985/wsman", auth=(WIN_USER, WIN_PASS), transport="ntlm")
    if SHELL == "powershell":
        r = sess.run_ps(CMD)
    else:
        r = sess.run_cmd(CMD)
    print(r.std_out.decode())
    if r.std_err:
        print("ERRO:", r.std_err.decode())
except Exception as e:
    print(f"❌ Falha: {e}")
