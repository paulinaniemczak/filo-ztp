# Praca z drzewami filogenetycznymi

Program wczytuje drzewo zapisane w formacie Newick oraz przekazane jako argument, parsuje, pozwala zmienić nazwę liścia i wyświetla lub zapisuje drzewo.

## Wymagania

- Python 3
- Biopython (`pip install biopython`)

## Uruchomienie

Drzewo podane jako argument:

```bash
python reader.py -t "((a,c),b);" -w
```

Drzewo wczytane z pliku `in.txt`:

```bash
python reader.py -f in.txt -b
```

## Opcje parsowania:
Istnieją dwie opcje, z których należy wybrać jedną:

-w – własny parser, który odczytuje zapis Newick i tworzy strukturę drzewa w postaci zagnieżdżonych list.

-b – parser z biblioteki Biopython (Phylo), który tworzy obiekt drzewa

## Wyświetlanie i zapis drzewa

Domyślnie drzewo jest wyświetlane w terminalu w postaci tekstowej (ASCII), z wykorzystaniem biblioteki Biopython (`Phylo.draw_ascii()`).

Aby zapisać drzewo do pliku, należy użyć opcji `--output`. Drzewo jest zapisywane w formacie Newick.

Przykład:

```bash
python reader.py -t "((a,c),b);" -b --output out
```

W powyższym przykładzie drzewo zostanie zapisane do pliku `out` w formacie Newick.

## Zmiana nazwy liścia:

```bash
python reader.py -t "((a,c),b);" -w -o a -n z
```