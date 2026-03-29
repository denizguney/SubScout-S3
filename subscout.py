import requests
import subprocess
import sys

# Renk kodları (Terminalde profesyonel görünüm için)
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def check_subdomain(url):
    full_url = f"http://{url}"
    print(f"{YELLOW}[*] Testing: {url}{RESET}")

    try:
        # 1. Adım: DNS kontrolü (dig benzeri mantık)
        # Eğer IP çözümlenemiyorsa subprocess ile kontrol edebiliriz
        
        # 2. Adım: HTTP Header Analizi (S3 tespiti)
        response = requests.get(full_url, timeout=5, allow_redirects=True)
        server = response.headers.get('Server', 'Unknown')
        
        # Bugün bulduğumuz "NoSuchBucket" veya "404" durumu
        if "AmazonS3" in server and response.status_code == 404:
            print(f"{GREEN}[!] POTENTIAL TAKEOVER FOUND: {url}{RESET}")
            print(f"{GREEN}    Reason: Server is AmazonS3 and returned 404 Not Found.{RESET}")
        else:
            print(f"{RED}[-] Not Vulnerable (Server: {server}, Status: {response.status_code}){RESET}")

    except requests.exceptions.ConnectionError:
        # DNS çözümlenemediğinde veya bağlantı reddedildiğinde buraya düşer
        # Senin bugün yaşadığın "Invalid Host" durumu burada manuel kontrol gerektirir
        print(f"{YELLOW}[?] Connection Error: {url} (Check manually for dangling DNS){RESET}")
    except Exception as e:
        print(f"{RED}[-][ERROR] {e}{RESET}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"{YELLOW}Usage: python3 subscout.py <subdomain_list.txt>{RESET}")
        sys.exit()

    file_path = sys.argv[1]
    with open(file_path, 'r') as f:
        domains = f.read().splitlines()
        for domain in domains:
            if domain.strip():
                check_subdomain(domain.strip())
