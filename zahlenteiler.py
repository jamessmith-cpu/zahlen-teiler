Zahl_input = input("Geben sie eine positive ganze Zahl ein: ")

try:
    zahl_int = int(Zahl_input)
except ValueError:
    print("Ungültige Eingabe. Bitte geben Sie eine ganze Zahl ein.")
    exit()

ergebnis_liste = []

def dividenden(zahl):
    for i in range(2, zahl + 1):
        if zahl % i == 0:
            ergebnis_liste.append(i)
            
dividenden(zahl_int)
hoechster_divident = max(ergebnis_liste)
print(ergebnis_liste)
print(f"Der höchste teiler ihrer Zahl ist: {hoechster_divident}")