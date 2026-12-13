from scapy.all import IP, TCP, UDP, ICMP, wrpcap

packets = [
    IP(src="10.0.0.1", dst="10.0.0.2") / TCP(),
    IP(src="10.0.0.3", dst="10.0.0.4") / UDP(),
    IP(src="10.0.0.5", dst="10.0.0.6") / ICMP()
]

wrpcap("sample.pcap", packets)

print("Sample PCAP file created successfully!")