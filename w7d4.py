

import sys
import socket
import random
import time

if len(sys.argv) != 4:
    print("usage: python esercizio.py <ip> <porta> <numero_pacchetti>")
    sys.exit(254)


ip    = sys.argv[1]
porta = (sys.argv[2])
npack = int(sys.argv[3])


s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect((ip,int(porta)))

for i in range(npack):
    packet = random.randbytes(1024)
    s.send(packet)
    print(f"inviato pacchetto {i + 1}/{npack} a {ip}:{porta}")

s.close()
print("Tutti i pacchetti sono stati inviati.")