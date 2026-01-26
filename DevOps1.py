#-------------------------------------------------------
def print_indian_flag():
    saffron = "🟧" * 15
    white = "⬜" * 7 + "🔵" + "⬜" * 7
    green = "🟩" * 15

    print("\n" + saffron)
    print(white)
    print(green)


def republic_day_message():
    print("\n🇮🇳 HAPPY REPUBLIC DAY 🇮🇳")
    print("Unity • Integrity • Sovereignty")
    print("Jai Hind 🇮🇳")


if __name__ == "__main__":
    print_indian_flag()
    republic_day_message()
