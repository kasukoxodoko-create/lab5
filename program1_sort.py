from pathlib import Path
import re


UKRAINIAN_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
UK_RANK = {ch: idx for idx, ch in enumerate(UKRAINIAN_ALPHABET)}


def classify_word(word: str) -> int:
    """
    0 — слово починається з української літери
    1 — слово починається з латинської літери
    2 — інші символи/цифри
    """
    for ch in word:
        low = ch.lower()
        if low in UK_RANK:
            return 0
        if "a" <= low <= "z":
            return 1
    return 2


def sort_key(word: str):
    """
    Ключ сортування:
    - спочатку українські літери (незалежно від регістру), потім латинські (незалежно від регістру);
    - всередині групи порівняння без урахування регістру (і з урахуванням позиції літери в українському алфавіті);
    - у разі однакової нормалізованої форми — стабільне порівняння за вихідним рядком.
    """
    group = classify_word(word)
    normalized_chars = []
    for ch in word.lower():
        if ch in UK_RANK:
            normalized_chars.append((0, UK_RANK[ch], ch))
        elif "a" <= ch <= "z":
            normalized_chars.append((1, ord(ch), ch))
        else:
            normalized_chars.append((2, ord(ch), ch))
    return (group, normalized_chars, word)


def sort_words(words: list[str]) -> list[str]:
    """Сортує список слів за правилами: українські літери (без регістру), латинські літери (без регістру)."""
    return sorted(words, key=sort_key)


def extract_words(text: str) -> list[str]:
    """Виділяє слова (включно з літерами, цифрами та підкресленням, без розділових знаків)."""
    return re.findall(r"[A-Za-zА-Яа-яІіЇїЄєҐґ0-9_]+(?:'[A-Za-zА-Яа-яІіЇїЄєҐґ]+)?", text)


def run_program1(file_path: str = "text_input.txt") -> None:
    path = Path(file_path)
    text = path.read_text(encoding="utf-8")

    print("=== Вихідний текст із файлу ===")
    print(text)

    words = extract_words(text)
    sorted_words = sort_words(words)

    print("=== Відсортовані слова ===")
    print(" ".join(sorted_words))


if __name__ == "__main__":
    run_program1()

    sample_input = [
        "English",
        "інформація",
        "android",
        "Windows",
        "Добрий_день",
        "матриця",
        "актова_зала",
        "біоресурси",
        "єдиний",
        "кава",
    ]
    sample_sorted = sort_words(sample_input)
    print("\n=== Перевірка контрольного прикладу ===")
    print("Вхід:", sample_input)
    print("Вихід:", sample_sorted)