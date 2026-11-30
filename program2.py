from urllib.parse import unquote, urlsplit, urlunsplit
import subprocess
import sys


def decode_url_to_readable(encoded_url: str) -> str:
    cleaned = encoded_url.strip()
    unquoted = unquote(cleaned)
    parts = urlsplit(unquoted)

    hostname = parts.hostname
    if hostname:
        try:
            decoded_host = hostname.encode("ascii").decode("idna")
            netloc = parts.netloc.replace(hostname, decoded_host, 1)
        except UnicodeError:
            netloc = parts.netloc
    else:
        netloc = parts.netloc

    return urlunsplit((parts.scheme, netloc, parts.path, parts.query, parts.fragment))


def copy_to_clipboard(text: str) -> bool:
    try:
        import pyperclip  # type: ignore

        pyperclip.copy(text)
        return True
    except Exception:
        pass

    try:
        if sys.platform.startswith("win"):
            subprocess.run(
                ["cmd", "/c", "clip"],
                input=text.encode("utf-16le"),
                check=True,
            )
            return True
        if sys.platform == "darwin":
            subprocess.run(["pbcopy"], input=text.encode("utf-8"), check=True)
            return True
        # Linux (xclip / xsel)
        for cmd in (["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"]):
            try:
                subprocess.run(cmd, input=text.encode("utf-8"), check=True)
                return True
            except FileNotFoundError:
                continue
    except Exception:
        return False

    return False


def main() -> None:
    encoded_url = input("Введіть інтернет-посилання у форматі (II): ").strip()
    if not encoded_url:
        encoded_url = (
            "https://uk.wikipedia.org/wiki/"
            "%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_"
            "%D1%96%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"
        )

    decoded_url = decode_url_to_readable(encoded_url)
    print("Перетворене посилання (формат I):")
    print(decoded_url)

    if copy_to_clipboard(decoded_url):
        print("Посилання успішно скопійовано у буфер обміну.")
    else:
        print("Не вдалося автоматично скопіювати у буфер обміну (встановіть pyperclip або перевірте утиліти буфера ОС).")


if __name__ == "__main__":
    main()