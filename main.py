from fritzconnection import FritzConnection

FRITZ_IP = ""
FRITZ_USER = ""
FRITZ_PASSWORD = ""
MAC = ""

def wake_from_fritz():
    print(f"Connecting to FritzBox to {FRITZ_IP}")

    try:

        fc = FritzConnection(address=FRITZ_IP, user=FRITZ_USER, password=FRITZ_PASSWORD)
        print(f"Sending magic packet via {FRITZ_IP} to {MAC}")
        fc.call_action('Hosts', 'X_AVM-DE_WakeOnLANByMACAddress', NewMACAddress=MAC)
        print(f"magic packet sent")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    wake_from_fritz()