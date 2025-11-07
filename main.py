
meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "STALKEAR": "Investigar a vida de alguém online",
    "CUIUDO": "Uma pessoa que não tem muitas frescuras bestas",
    "VDD": "abreviação da palavra verdade",
    "BISCOITAR": "postar algo apenas para chamar a atenção",
    "HATER":" pessoa que está constantemente criticando os outros",
    "VLW": "abreviação da palavra valeu",
}


print("Olá! Bem-vindo ao Dicionário das Palavras Modernas!")
print("Digite 5 palavras modernas (todas em MAIÚSCULAS) para descobrir seus significados.")
print("-" * 60)


for i in range(5):
    print("Digite a palavra " + str(i + 1))
    word = input().strip().upper()
    
    if word in meme_dict:
        print(word + " significa: " + meme_dict[word])
    else:
        print("Desculpe, não conheço a palavra '" + word + "'.")
        print("Tente outra palavra ou atualize o dicionário com novos termos.")

