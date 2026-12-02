from datetime import date
import sys
import inflect


def main():
    user_input = input("Date of Birth: ").strip()
    try:
        dob = parse_birth_date(user_input)
    except ValueError:
        sys.exit("Invalid date")

    total_minutes = get_minutes_lived(dob)
    print(format_minutes_in_words(total_minutes))


def parse_birth_date(date_text: str) -> date:
    if not isinstance(date_text, str):
        raise ValueError("Date must be a string")
    parts = date_text.split("-")
    if len(parts) != 3 or len(parts[0]) != 4 or len(parts[1]) != 2 or len(parts[2]) != 2:
        raise ValueError("Invalid date format")
    try:
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
        return date(year, month, day)
    except ValueError:
        raise ValueError("Invalid calendar date")


def get_minutes_lived(birth_date: date, current_date: date | None = None) -> int:
    if current_date is None:
        current_date = date.today()
    if birth_date > current_date:
        raise ValueError("Birth date cannot be in the future")
    days_passed = (current_date - birth_date).days
    return days_passed * 1440


def format_minutes_in_words(minutes: int) -> str:
    if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes < 0:
        raise ValueError("Minutes must be a non-negative integer")
    engine = inflect.engine()
    words = engine.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
