#!/usr/bin/env python3
"""
Aplikace pro generování pokračování povídek pomocí Claude AI
"""

import os
import sys
from dotenv import load_dotenv
from story_generator import generate_story


def print_header():
    """Vytiskne hlavičku aplikace"""
    print("=" * 60)
    print("🖊️  Generátor pokračování povídek - ve stylu Miloše Čermáka")
    print("=" * 60)
    print()


def get_multiline_input(prompt):
    """
    Získá víceřádkový vstup od uživatele.
    Ukončení: prázdný řádek (2x Enter)
    """
    print(prompt)
    print("(Pro ukončení zadávání stiskněte Enter 2x)")
    print("-" * 60)

    lines = []
    empty_line_count = 0

    while True:
        try:
            line = input()
            if line == "":
                empty_line_count += 1
                if empty_line_count >= 2:
                    break
            else:
                empty_line_count = 0
                lines.append(line)
        except EOFError:
            break

    return "\n".join(lines).strip()


def save_to_file(story, filename=None):
    """Uloží povídku do souboru"""
    if filename is None:
        filename = "povidka_output.txt"

    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(story)
        print(f"\n✅ Povídka byla uložena do souboru: {filename}")
        return True
    except Exception as e:
        print(f"\n❌ Chyba při ukládání souboru: {str(e)}")
        return False


def main():
    """Hlavní funkce aplikace"""
    # Načtení proměnných prostředí
    load_dotenv()

    # Kontrola API klíče
    if not os.environ.get('ANTHROPIC_API_KEY'):
        print("❌ Chyba: ANTHROPIC_API_KEY není nastaven!")
        print("Prosím nastavte API klíč:")
        print("  export ANTHROPIC_API_KEY='váš-api-klíč'")
        print("nebo vytvořte soubor .env s obsahem:")
        print("  ANTHROPIC_API_KEY=váš-api-klíč")
        sys.exit(1)

    print_header()

    # Získání vstupu od uživatele
    print("Zadejte začátek povídky (první větu nebo několik vět):")
    first_sentence = get_multiline_input("")

    if not first_sentence:
        print("❌ Nebyl zadán žádný text. Ukončuji.")
        sys.exit(1)

    print("\n⏳ Generuji pokračování povídky...")
    print("(Toto může trvat několik sekund)")
    print()

    try:
        # Generování povídky
        story = generate_story(first_sentence)

        # Zobrazení výsledku
        print("=" * 60)
        print("📖 Vygenerovaná povídka:")
        print("=" * 60)
        print()
        print(story)
        print()
        print("=" * 60)

        # Nabídka uložení
        save_choice = input("\nChcete uložit povídku do souboru? (a/n): ").lower()
        if save_choice in ['a', 'ano', 'y', 'yes']:
            filename = input("Název souboru (Enter pro 'povidka_output.txt'): ").strip()
            if not filename:
                filename = "povidka_output.txt"
            elif not filename.endswith('.txt'):
                filename += '.txt'
            save_to_file(story, filename)

        print("\n✨ Hotovo!")

    except Exception as e:
        print(f"❌ Chyba při generování povídky: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
