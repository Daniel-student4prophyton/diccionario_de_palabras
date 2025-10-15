meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "LORE": "El transfondo de algo o algunas veces de una cualidad de alguien explicada con ejemplos",
            "I'M COOKED": "Cuando estas apunto de pasarla mal y lo sabes",
            "POV": "Un ejemplo de algo(tambien las siglas de 'point of view' en ingles)",
            "XD": "Forma de expresar risa ante una situacion"
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print(meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("eso no se encuentra en mi diccionario;",meme_dict.keys())
    
