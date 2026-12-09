import random
import time

DELKA_CISLA = 4
ROZDELENI_TEXTU = ("-" * 47)


def uvodni_odstavec() -> None:
    """Vypíše úvodní odstavec/hlavičku hry"""
    print(f"""
Hi there!
{ROZDELENI_TEXTU}
I've generated a random {DELKA_CISLA} digit number for you.
Let's play a bulls and cows game.
{ROZDELENI_TEXTU}
Enter a number:
{ROZDELENI_TEXTU}
""")


def herni_cislo() -> str:
    """Generuje tajné herní číslo
    Returns:
        str: herní číslo
    """
    min_cisla = 10 ** (DELKA_CISLA - 1)
    max_cisla = (10 ** DELKA_CISLA) - 1
    while True:
        vygenerovane_herni_cislo = random.randint(min_cisla, max_cisla)
        if (len(set(str(vygenerovane_herni_cislo)))) == DELKA_CISLA:
            break
    return str(vygenerovane_herni_cislo)


def uzivatel_cislo() -> str:
    """Požádá uživatele o číslo, zkontroluje správnost zadání,
    vrátí vstup uživatele, nebo požádá o znovu zadání z důvodu
    špatného zadání
    Returns:
        str: uživatelovo číslo
    """
    while True:
        vstup_uzivatele = input(f"{ROZDELENI_TEXTU}\nEnter a number:")
        text_zkus_znovu = "Try again"
        if not vstup_uzivatele.isdigit():
            print(f"You must enter only digits, {DELKA_CISLA} in total\n"
                  f"{text_zkus_znovu}")
            continue
        if len(vstup_uzivatele) > DELKA_CISLA:
            print(f"The number is too long\n{text_zkus_znovu}")
            continue
        if len(vstup_uzivatele) < DELKA_CISLA:
            print(f"The number is too short\n{text_zkus_znovu}")
            continue
        if (vstup_uzivatele[0]) == "0":
            print(f"The number must not start with zero\n{text_zkus_znovu}")
            continue
        if len(set(vstup_uzivatele)) != DELKA_CISLA:
            print(f"The number contains duplicate digits\n{text_zkus_znovu}")
            continue
        break
    return vstup_uzivatele


def kontrola_bulls_cows(herni_cislo: str,
                        uzivatelovo_cislo: str) -> tuple[int, int]:
    """Spočítá bulls, cows pro tip hráče.

    Args:
        herni_cislo (str): Tajné herní číslo.
        uzivatelovo_cislo (str): Funkční uživatelovo číslo

    Returns:
        tuple[int, int]: počet bulls a cows
    """
    bull = 0
    cow = 0
    for hra_bull, uzivatel_bull in zip(herni_cislo, uzivatelovo_cislo):
        if hra_bull == uzivatel_bull:
            bull += 1
        elif hra_bull in uzivatelovo_cislo:
            cow += 1
    return bull, cow


def vypis_bulls_cows(bull: int, cow: int) -> tuple[str, str]:
    """Vrací text bull/s a cow/s podle počtu
    Returns:
        tuple[str, str]: tvar v jednotném, nebo množném čísle
    """
    bull_text = "bull" if bull == 1 else "bulls"
    cow_text = "cow" if cow == 1 else "cows"
    return bull_text, cow_text


def herni_smycka() -> int:
    """Vyhodnocení hry dokud uživatel nezadá správné číslo
    Returns:
        int: počet pokusů uhodnutí herního čísla
    """
    start = time.time()
    pocet_pokusu = 1
    uvodni_odstavec()
    tajne_herni_cislo = herni_cislo()
    zadane_uziv_cislo = uzivatel_cislo()
    bull_pocet, cow_pocet = kontrola_bulls_cows(tajne_herni_cislo,
                                                zadane_uziv_cislo)
    bull_text, cow_text = vypis_bulls_cows(bull_pocet, cow_pocet)
    while True:
        if bull_pocet != DELKA_CISLA:
            print(f"{ROZDELENI_TEXTU}\n>>> {zadane_uziv_cislo}\n"
                  f"{bull_pocet} {bull_text}, {cow_pocet} {cow_text}")
            zadane_uziv_cislo = uzivatel_cislo()
            bull_pocet, cow_pocet = kontrola_bulls_cows(tajne_herni_cislo,
                                                        zadane_uziv_cislo)
            bull_text, cow_text = vypis_bulls_cows(bull_pocet, cow_pocet)
            pocet_pokusu += 1
        else:
            konec = time.time()
            odhady_text = "quesse" if pocet_pokusu == 1 else "quesses"
            print(f"{ROZDELENI_TEXTU}\n>>> {zadane_uziv_cislo}\n"
                  f"Correct, you've quessed the right number\n"
                  f"in {pocet_pokusu} {odhady_text}!\n{ROZDELENI_TEXTU}\n"
                  f"That's amazing!\n"
                  f"Your game took {round(konec - start, 1)}"
                  " seconds.")
            break
    return pocet_pokusu


def hra_spusteni() -> None:
    """Spuštění hry - po dohrání dotaz zda hrát znovu,
    nebo ukončit.
    """
    seznam_pokusu = []
    pocet_pokusu = herni_smycka()
    seznam_pokusu.append(pocet_pokusu)
    while True:
        play_again = (input("Do you want to play again? Press 'y' "
                            "to continue, or 'n' to quit: ").lower().strip())
        if play_again == "y":
            pocet_pokusu = herni_smycka()
            seznam_pokusu.append(pocet_pokusu)
            continue
        if play_again == "n":
            print("Ending the game - number of quesses per game",
                  seznam_pokusu)
            break
        else:
            print("You must enter n/y")


if __name__ == "__main__":
    hra_spusteni()
