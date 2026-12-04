
print("===== BASIC NETWORK SNIFFER =====")
print("Network Sniffer Demo Mode\n")

packets = [
    ("192.168.1.10", "192.168.1.1", "TCP"),
    ("192.168.1.10", "8.8.8.8", "UDP"),
    ("192.168.1.5", "192.168.1.1", "TCP")
]

for source, destination, protocol in packets:
    print("Packet Captured")
    print("Source IP      :", source)
    print("Destination IP :", destination)
    print("Protocol       :", protocol)
    print("-" * 40)

print("Demo Completed Successfully!")
