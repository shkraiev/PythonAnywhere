import math

def analiza_liczb():
    dane = input("Podaj ciąg liczb całkowitych oddzielonych spacją: ")

    if not dane.strip():
        print("Nie wprowadzono żadnych danych.")
        return

    try:
        liczby = [int(x) for x in dane.split()]
    except ValueError:
        print("Błąd: wszystkie wartości muszą być liczbami całkowitymi.")
        return

    liczba_wartosci = len(liczby)
    suma = sum(liczby)
    srednia = suma / liczba_wartosci
    dodatnie = len([x for x in liczby if x > 0])
    ujemne = len([x for x in liczby if x < 0])
    zera = len([x for x in liczby if x == 0])
    maks = max(liczby)
    min_ = min(liczby)

    odwrocone = liczby[::-1]

    wariancja = sum((x - srednia) ** 2 for x in liczby) / liczba_wartosci
    odchylenie = math.sqrt(wariancja)

    print(f"Liczba wszystkich wartości: {liczba_wartosci}")
    print(f"Suma: {suma}")
    print(f"Średnia: {srednia:.2f}")
    print(f"Wariancja: {wariancja:.2f}")
    print(f"Odchylenie standardowe: {odchylenie:.2f}")
    print(f"Liczba dodatnich: {dodatnie}")
    print(f"Liczba ujemnych: {ujemne}")
    print(f"Liczba zer: {zera}")
    print(f"Największa wartość: {maks}")
    print(f"Najmniejsza wartość: {min_}")
    print(f"Liczby w odwrotnej kolejności: {' '.join(map(str, odwrocone))}")

    with open("wyniki.txt", "w", encoding="utf-8") as plik:
        plik.write(f"Liczby: {' '.join(map(str, liczby))}\n")
        plik.write(f"Liczba wszystkich wartości: {liczba_wartosci}\n")
        plik.write(f"Suma: {suma}\n")
        plik.write(f"Średnia: {srednia:.2f}\n")
        plik.write(f"Wariancja: {wariancja:.2f}\n")
        plik.write(f"Odchylenie standardowe: {odchylenie:.2f}\n")
        plik.write(f"Liczba dodatnich: {dodatnie}\n")
        plik.write(f"Liczba ujemnych: {ujemne}\n")
        plik.write(f"Liczba zer: {zera}\n")
        plik.write(f"Największa wartość: {maks}\n")
        plik.write(f"Najmniejsza wartość: {min_}\n")
        plik.write(f"Liczby w odwrotnej kolejności: {' '.join(map(str, odwrocone))}\n")

    print("\nWyniki zapisano do pliku 'wyniki.txt'.")

while True:
    analiza_liczb()
    ponownie = input("\nCzy chcesz uruchomić program ponownie? (t/n): ").strip().lower()
    if ponownie != 't':
        print("Koniec programu.")
        break
