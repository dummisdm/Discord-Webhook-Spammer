import time
import requests


def trimite_mesaj(webhook_url, mesaj, username=None, avatar_url=None):
    payload = {"content": mesaj}

    if username:
        payload["username"] = username
    if avatar_url:
        payload["avatar_url"] = avatar_url

    try:
        response = requests.post(webhook_url, json=payload, timeout=10)

        if response.status_code == 204:
            return True

        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After")
            if retry_after:
                print(f"Discord a impus o limita temporara (Retry-After: {retry_after}s).")
            else:
                print("Discord a impus o limita temporara. Opreste trimiterea si incearca mai tarziu.")
            return False

        print(f"Trimitere esuata: HTTP {response.status_code}")
        return False

    except requests.RequestException as error:
        print(f"Eroare de conexiune: {error}")
        return False


def cere_configurare():
    print("\n" + "=" * 42)
    print("          DISCORD WEBHOOK")
    print("=" * 42)

    while True:
        webhook_url = "".join(input("\nWebhook URL: ").split())
        if webhook_url.startswith((
            "https://discord.com/api/webhooks/",
            "https://discordapp.com/api/webhooks/",
        )):
            break
        print("URL de webhook invalid.")

    mesaj = input("Mesaj: ").strip() or "Test"

    while True:
        try:
            numar = int(input("Numar de trimiteri (1-5000): ").strip())
            if 1 <= numar <= 5000:
                break
        except ValueError:
            pass
        print("Introdu un numar intreg intre 1 si 5000.")

    while True:
        try:
            interval_text = input("Interval intre trimiteri, in secunde (minimum 0.1): ").strip().replace(",", ".")
            interval = float(interval_text)
            if interval >= 0.1:
                break
        except ValueError:
            pass
        print("Introdu un interval de cel putin 0.1 secunde.")

    username = input("Username personalizat (optional): ").strip() or None
    avatar_url = input("Avatar URL (optional): ").strip() or None

    return webhook_url, mesaj, numar, interval, username, avatar_url


def main():
    try:
        webhook_url, mesaj, numar, interval, username, avatar_url = cere_configurare()

        print("\n" + "-" * 42)
        print("REZUMAT")
        print("-" * 42)
        print(f"Mesaj: {mesaj}")
        print(f"Numar de trimiteri: {numar}")
        print(f"Interval: {interval:g} secunde")
        print(f"Username: {username or 'Implicit'}")
        print(f"Avatar: {'Personalizat' if avatar_url else 'Implicit'}")
        print("-" * 42)

        confirmare = input("\nConfirmi trimiterea? (y/N): ").strip().lower()
        if confirmare != "y":
            print("Operatiune anulata.")
            return

        for index in range(numar):
            if not trimite_mesaj(webhook_url, mesaj, username, avatar_url):
                print("Trimiterea a fost oprita.")
                break

            print(f"Mesaj trimis ({index + 1}/{numar}).")

            if index < numar - 1:
                time.sleep(interval)

        print("Proces incheiat.")

    except KeyboardInterrupt:
        print("\nOperatiune oprita.")


if __name__ == "__main__":
    main()
