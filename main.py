import json
import random
import os

FILE_NAME = 'flashcards.json'

def load_data():
    if not os.path.exists(FILE_NAME):
        default_data = [
            {"pregunta": "¿Cuál es la capital de Francia?", "respuesta": "Paris", "aciertos": 0, "intentos": 0},
            {"pregunta": "¿Qué lenguaje de programación estamos usando?", "respuesta": "Python", "aciertos": 0, "intentos": 0},
            {"pregunta": "¿Qué significa HTML?", "respuesta": "HyperText Markup Language", "aciertos": 0, "intentos": 0}
        ]
        save_data(default_data)
        return default_data
    
    with open(FILE_NAME, 'r', encoding='utf-8') as file:
        return json.load(file)

def save_data(data):
    with open(FILE_NAME, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def main():
    flashcards = load_data()
    
    if not flashcards:
        print("El archivo está vacío o no contiene flashcards.")
        return

    print("=== Sistema de Flashcards ===")
    print("Escribe 'salir' en cualquier momento para terminar.\n")

    while True:
        card = random.choice(flashcards)
        print(f"Pregunta: {card['pregunta']}")
        
        accion = input("Presiona Enter para ver la respuesta (o escribe 'salir'): ").strip().lower()
        if accion == 'salir':
            break
            
        print(f"Respuesta: {card['respuesta']}")
        
        resultado = input("¿Acertaste? (s/n/salir): ").strip().lower()
        
        if resultado == 'salir':
            break
            
        card['intentos'] += 1
        if resultado == 's':
            card['aciertos'] += 1
            print("¡Bien hecho!")
        elif resultado == 'n':
            print("No te preocupes, la próxima vez lo harás mejor.")
        else:
            print("Entrada no válida, no se guardó el progreso de esta tarjeta.")
            continue
            
        save_data(flashcards)
        print(f"Estadísticas de la tarjeta -> Aciertos: {card['aciertos']} / Intentos: {card['intentos']}\n")
        print("-" * 30)

if __name__ == "__main__":
    main()
