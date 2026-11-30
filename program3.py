from pathlib import Path
import json


def create_people_records() -> dict[str, list]:
    """Повертає словник із щонайменше 10 записами: {'Прізвище': ["Ім'я", "По батькові", рік_народження]}."""
    return {
        "Коваленко": ["Олена", "Сергіївна", 1998],
        "Шевченко": ["Тарас", "Григорович", 1814],
        "Франко": ["Іван", "Якович", 1856],
        "Леся": ["Лариса", "Петрівна", 1871],
        "Бондаренко": ["Андрій", "Миколайович", 2001],
        "Ткаченко": ["Марія", "Василівна", 1995],
        "Кравченко": ["Богдан", "Олександрович", 2003],
        "Мельник": ["Ірина", "Володимирівна", 1999],
        "Поліщук": ["Дмитро", "Ігорович", 1997],
        "Савченко": ["Наталія", "Петрівна", 2000],
        "Лисенко": ["Олег", "Вікторович", 1996],
    }


def save_to_json(data: dict[str, list], file_path: str = "people.json") -> Path:
    path = Path(file_path)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    return path


def read_from_json(file_path: str = "people.json") -> dict[str, list]:
    path = Path(file_path)
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    records = create_people_records()
    json_path = save_to_json(records, "people.json")
    print(f"Дані записано у файл '{json_path}' у кодуванні UTF-8 (ensure_ascii=False).\n")

    loaded_records = read_from_json("people.json")
    print("Зчитані записи з JSON-файлу:")
    for surname, details in loaded_records.items():
        name, patronymic, birth_year = details
        print(f"{surname} {name} {patronymic}, {birth_year} р.н.")


if __name__ == "__main__":
    main()