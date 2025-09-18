#programa9
#alejandra diaz
descripciones=["taladro","pinzas","clavos","tornillos","broca","grapa","martillo","serrucho","cinta metrica",
               "destornillador",]
cantidades=[10, 20, 600, 1, 7, 98, 14, 78, 5, 3]
precios=[600, 100, 20, 70, 190, 30, 67, 75, 800, 1000]
for i in range(0,10):
    print(cantidades[i], descripciones[i], "$" + str(precios[i]))
    print("fin del programa")