import random

racas = ["Humano", "Elfo", "Anão", "Meio-Orc", "Gnomo"]
classes = ["Guerreiro(a)", "Mago", "Ladino", "Clérigo", "Bárbaro"]

nomes_inicio = ["Zil", "Gro", "Bel", "Tor", "Fim"]
nomes_fim = ["garr", "dorn", "fast", "wick", "bul"]

print("--- BEM VINDO Á FORJA DE HERÓIS ---")
print("Estamos criando um novo aventureiro")

raca_heroi = random.choice(racas)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nomes_inicio)}{random.choice(nomes_fim)}"

ficha_final = {
    "nome": nome_heroi,
    "raça": raca_heroi,
    "classe": classe_heroi,
    "força": random.randint(3, 18),
    "inteligência": random.randint(3, 18),
    "destreza": random.randint(3, 18),
    "carisma" : random.randint(3, 18)
}
print("\n--- FICHA PRONTA! ---")
print(f"Nome: {ficha_final['Nome']}")
print(f"Raça: {ficha_final['Classe']}")
print("---Status---")
print(f"Força: {ficha_final['Força']}")
print(f"Inteligência: {ficha_final['Inteligência']}")
print(f"Destreza: {ficha_final['Destreza']}")
print(f"Carisma: {ficha_final['Carisma']}")
