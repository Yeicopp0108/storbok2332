import random
import time

def girar_ruleta():
    # Definimos los 8 segmentos con animales diferentes
    ruleta = [
        "León", "Elefante", "Pingüino", "Canguro", 
        "Panda", "Águila", "Tiburón", "Lobo"
    ]
    
    print("🎡 ¡Girando la ruleta de animales! 🎡")
    print("-" * 35)
    
    # Simulación visual simple
    for i in range(3):
        print("... girando ...")
        time.sleep(0.5)
    
    # Selección aleatoria (el "clic" donde se detiene la flecha)
    ganador = random.choice(ruleta)
    
    print("-" * 35)
    print(f"✨ ¡La ruleta se detuvo en: {ganador.upper()}! ✨")

# Ejecutar el programa
if __name__ == "__main__":
    girar_ruleta()