
from scapy.all import IP, TCP, UDP, ICMP, rdpcap

packet_count = 0
results = []

protocol_count = {
    "TCP": 0,
    "UDP": 0,
    "ICMP": 0,
    "Other": 0
}


def analyze_packet(packet):
    global packet_count

    if IP not in packet:
        return

    packet_count += 1

    source = packet[IP].src
    destination = packet[IP].dst

    if TCP in packet:
        protocol = "TCP"
    elif UDP in packet:
        protocol = "UDP"
    elif ICMP in packet:
        protocol = "ICMP"
    else:
        protocol = "Other"

    protocol_count[protocol] += 1

    details = (
        f"Packet: {packet_count}\n"
        f"Source IP: {source}\n"
        f"Destination IP: {destination}\n"
        f"Protocol: {protocol}\n\n"
    )

    results.append(details)
    print(details)


# Sample packet analysis
test_packets = [
    IP(src="192.168.1.10", dst="192.168.1.20") / TCP(),
    IP(src="192.168.1.15", dst="192.168.1.25") / UDP(),
    IP(src="192.168.1.30", dst="192.168.1.40") / ICMP()
]

print("===== SAMPLE PACKET ANALYSIS =====")

for packet in test_packets:
    analyze_packet(packet)


# Offline PCAP analysis
pcap_file = "sample.pcap"

print("===== OFFLINE PCAP ANALYSIS =====")

try:
    packets = rdpcap(pcap_file)

    for packet in packets:
        analyze_packet(packet)

except FileNotFoundError:
    print("sample.pcap file not found.")

except Exception as error:
    print("Unable to read PCAP file:", error)


# Protocol summary
summary = "\n===== PROTOCOL SUMMARY =====\n"

for protocol, count in protocol_count.items():
    summary += f"{protocol}: {count}\n"

summary += f"Total Packets: {packet_count}\n"

print(summary)


# Generate report
with open("packet_report.txt", "w") as file:
    file.write("NETWORK SNIFFER REPORT\n\n")
    file.writelines(results)
    file.write(summary)

print("Report saved successfully!")
