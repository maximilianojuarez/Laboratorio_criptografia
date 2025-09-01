from scapy.all import IP, ICMP, send

def enviar_icmp_string(destino, mensaje, seq_inicio=1, id_icmp=12345):
    """
    Envía un mensaje carácter por carácter via ICMP con sequence numbers incrementales
    
    Args:
        destino: IP de destino
        mensaje: Texto a enviar
        seq_inicio: Número de secuencia inicial (default: 1)
        id_icmp: ID del paquete ICMP (default: 12345)
    """
    seq_num = seq_inicio
    for c in mensaje:
        # Crear paquete ICMP con ID y sequence number
        paquete = IP(dst=destino)/ICMP(id=id_icmp, seq=seq_num)/c.encode()
        print(f"Enviando: '{c}' -> {destino} | ID: {id_icmp} | Seq: {seq_num}")
        send(paquete, verbose=False)
        seq_num += 1

if __name__ == "__main__":
    destino = input("Ingrese la dirección IP de destino: ")
    texto = input("Ingrese el mensaje a enviar: ")
    
    # Opcional: pedir parámetros avanzados
    try:
        seq_inicio = int(input("Número de secuencia inicial (default 1): ") or "1")
        id_icmp = int(input("ID ICMP (default 12345): ") or "12345")
    except ValueError:
        seq_inicio = 1
        id_icmp = 12345
    
    enviar_icmp_string(destino, texto, seq_inicio, id_icmp)
    print(f"\nMensaje enviado completo! {len(texto)} paquetes ICMP enviados.")