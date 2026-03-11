import socket 
from rich import print
from rich.panel import Panel 

def abertas():
    print(Panel(f'Porta {porta_aberta}: [green]Aberta'))

def fechadas():
    print(Panel(f'Porta {porta_fechada}: [red]Fechada'))

porta_aberta = []
porta_fechada = []

HOST = input(': ')
portas = [80, 443, 22, 21, 3306]
socket.setdefaulttimeout(1)

for scanner in portas:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    resultado = s.connect_ex((HOST, scanner))
    s.close()

    if resultado == 0:
        porta_aberta.append(scanner)
        abertas()
    else:
        porta_fechada.append(scanner)
        fechadas()