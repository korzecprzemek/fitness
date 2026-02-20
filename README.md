# Fitness CLI - tracker do treningów

## Funkcje
- Dodawanie ćwiczeń z terminala
- Notatki do serii (np. superseria, dropset)
- automatyczna data
- zapis do jednego CSV
- działa w pyenv virtualenv

## Wymagania
- Python 3.12+
- pandas

## Instalacja
```bash
git clone git@github.com:pkorzec/fitness-tracker.git
cd fitness-tracker

# utwórz env
pyenv install 3.12.1
pyenv virtualenv 3.12.1 fitness_env
pyenv local fitness_env
# albo tradycyjnie
pip -m venv fitness_env

pip install pandas
```

## Uruchamianie
Polecam zrobić sobie alias - tu zakładamy alias - `fitness`
```bash
fitness leg curl 30 3 12
fitness cable push downs 20 1 8 --note superseria 
```

## W planach:
- Szybki dostęp do najlepszego treningu
- Podgląd dzisiejszego treningu
- Wykresy postępu