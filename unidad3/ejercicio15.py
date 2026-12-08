import random
nombres = ["ana","luis","martha","pablo"]
elegidos = random.sample(nombres, 2)
mezclados = nombres.copy()
random.shuffle(mezclados)
assert len(set(elegidos)) == 2
assert sorted(mezclados) == sorted(nombres)
print(len(elegidos), "seleccionados")
print(len(mezclados), "nombres conservados")
print("nombres seleccionados:",",".join(elegidos))
print("nombres mezclados:",",".join(mezclados))