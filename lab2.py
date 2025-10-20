dane = input("Podaj liczby ( oddzielone spacja ): ")

if not dane.strip():
    print("Nie wprowadzono żadnych danych.")
else:
    liczby = [int(x) for x in dane.split()]

    liczba_wartosci = len(liczby)
    suma = sum(liczby)
    srednia = suma / liczba_wartosci
    dodatnie = len([x for x in liczby if x > 0])
    ujemne = len([x for x in liczby if x < 0])
    zera = len([x for x in liczby if x == 0])
    maks = max(liczby)
    min_ = min(liczby)

    print(f"Liczb wprowadzonych:  {liczba_wartosci}")
    print(f"Suma: {suma}")
    print(f"Średnia: {srednia:.2f}")
    print(f"Dodatnie: {dodatnie}")
    print(f"Ujemne: {ujemne}")
    print(f"Zera: {zera}")
    print(f"Największa: {maks}")
    print(f"Najmniejsza: {min_}")
