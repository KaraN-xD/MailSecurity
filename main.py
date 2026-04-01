from analyzer import analyze_email
from colorama import Fore, Style, init
import time

# Initialize colorama for coloring text
init(autoreset=True)

def display_report(results):
    safe_count = 0
    suspicious_count = 0
    malicious_count = 0

    print(Fore.CYAN + "\n📧 ==== SECUREMAIL THREAT DETECTION REPORT ====")
    print(Fore.WHITE + "Scan Time:", time.strftime("%Y-%m-%d %H:%M:%S"))
    print(Fore.CYAN + "=================================================")

    # ------------------ URL REPORT ------------------
    print(Fore.YELLOW + "\n🔗 URL SCAN RESULTS:")
    for url, verdict in results["urls"]:
        if "SAFE" in verdict:
            color = Fore.GREEN
            safe_count += 1
        elif "SUSPICIOUS" in verdict:
            color = Fore.YELLOW
            suspicious_count += 1
        else:
            color = Fore.RED
            malicious_count += 1
        print(f"   {color}{url} → {verdict}{Style.RESET_ALL}")

    # ------------------ FILE REPORT ------------------
    print(Fore.MAGENTA + "\n📎 ATTACHMENT SCAN RESULTS:")
    for file, verdict in results["attachments"]:
        if "SAFE" in verdict:
            color = Fore.GREEN
            safe_count += 1
        elif "SUSPICIOUS" in verdict:
            color = Fore.YELLOW
            suspicious_count += 1
        else:
            color = Fore.RED
            malicious_count += 1
        print(f"   {color}{file} → {verdict}{Style.RESET_ALL}")

    # ------------------ SUMMARY ------------------
    print(Fore.CYAN + "\n📊 SUMMARY:")
    print(f"   {Fore.GREEN}✅ Safe: {safe_count}{Style.RESET_ALL}")
    print(f"   {Fore.YELLOW}⚠️ Suspicious: {suspicious_count}{Style.RESET_ALL}")
    print(f"   {Fore.RED}❌ Malicious: {malicious_count}{Style.RESET_ALL}")
    print(Fore.CYAN + "=================================================")
    print(Fore.WHITE + "✅ Scan completed successfully!\n")

if __name__ == "__main__":
    email_text = open("test_email.txt", "r").read()
    attachments = ["test.pdf"]

    print(Fore.BLUE + "🚀 Initializing SecureMail Scan...")
    time.sleep(1)
    results = analyze_email(email_text, attachments)
    display_report(results)
