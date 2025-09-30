import requests
from bs4 import BeautifulSoup

def check_sql_injection(url):
    payload = "' OR '1'='1"
    test_url = f"{url}?id={payload}"
    try:
        response = requests.get(test_url, timeout=5)
        if "mysql" in response.text.lower() or "syntax" in response.text.lower():
            print("[!] Possível SQL Injection detectada!")
        else:
            print("[-] Nenhuma SQL Injection aparente.")
    except Exception as e:
        print(f"[Erro] Falha ao testar SQL Injection: {e}")

def check_xss(url):
    payload = "<script>alert('XSS')</script>"
    test_url = f"{url}?q={payload}"
    try:
        response = requests.get(test_url, timeout=5)
        if payload in response.text:
            print("[!] Vulnerabilidade XSS detectada!")
        else:
            print("[-] Nenhuma XSS aparente.")
    except Exception as e:
        print(f"[Erro] Falha ao testar XSS: {e}")

def check_headers(url):
    try:
        response = requests.get(url, timeout=5)
        headers = response.headers
        if "X-Frame-Options" not in headers:
            print("[!] Cabeçalho X-Frame-Options ausente!")
        if "Content-Security-Policy" not in headers:
            print("[!] Cabeçalho Content-Security-Policy ausente!")
        if "Strict-Transport-Security" not in headers:
            print("[!] Cabeçalho HSTS ausente!")
        else:
            print("[-] Cabeçalhos de segurança parecem estar presentes.")
    except Exception as e:
        print(f"[Erro] Falha ao verificar cabeçalhos: {e}")

def main():
    print("=== Scanner de Vulnerabilidades Web ===")
    target = input("Digite a URL alvo (ex: https://exemplo.com): ").strip()
    if not target.startswith("http"):
        print("[Erro] A URL deve começar com http:// ou https://")
        return
    check_sql_injection(target)
    check_xss(target)
    check_headers(target)

if __name__ == "__main__":
    main()