def log_attacker(ip, action):
    print(f"[ALERT] Attacker {ip} tried: {action}")
    return {"ip": ip, "action": action, "risk": "high"}

if __name__ == "__main__":
    log_attacker("192.168.1.10", "port scan")
