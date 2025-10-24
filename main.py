import functions
import random
import os


###############################################
# CONSTANTES
##############################################


pontuacao = [1000, 2000, 3000, 4000, 5000, 10000, 20000, 30000, 40000, 50000, 100000, 200000, 300000, 400000, 500000, 1000000]

##################################################


def main():

    random.seed()

    functions.Iniciar()


    perguntas = functions.Carregar_Perguntas("Perguntas.txt")
    n_perguntas = len(perguntas)
    
    print(n_perguntas)
    
    i = 0
    resposta = ""
    atualizar = True

    # Loop principal do jogo
    while resposta != "PARAR" and resposta != "ERRADA" and i < n_perguntas:

        if atualizar:
            pergunta = random.choice(perguntas)
            perguntas.remove(pergunta)
            atualizar = False
            bot = False
            os.system("clear")

        print(f"Pergunta valendo {pontuacao[i]} pontos:\n")
        functions.Fazer_Pergunta(pergunta)
        if bot:
            print(f"\n🤖 O ChatBot sugere a resposta: {pergunta['Resposta']}")

            
        resposta = functions.Verificar_Resposta(pergunta)
        # retorna "PULAR", "CARTAS", "CHATBOT", "HELP",
        # "CORRETA", "ERRADA" ou "PARAR"

        match resposta:
            case "PULAR":
                atualizar = True
            case "CARTAS":
                functions.Eliminar_Opcoes(pergunta)
                os.system("clear")
            case "CHATBOT":
                os.system("clear")
                bot = True
            case "HELP":
                os.system("clear")
                print("❗❗ Você não pode usar esse auxílio agora. Por favor, responda a pergunta.\n")
                input("Pressione Enter para continuar...")
                os.system("clear")
            case "CORRETA":
                os.system("clear")
                print(f"🎊🎊 Resposta correta! 🎊🎊")
                input("Pressione Enter para continuar...")
                i += 1 # Avançar na lista de pontuação
                atualizar = True
            case "ERRADA":
                os.system("clear")
                print(f"❌❌ Resposta incorreta. ❌❌\n\nResposta correta: {pergunta['Resposta']}.")
                functions.Encerrar_Jogo(pontuacao[i-1] if i > 0 else 0)
            case "PARAR":
                functions.Encerrar_Jogo(pontuacao[i-1] if i > 0 else 0)

    if i == n_perguntas and resposta == "CORRETA":
        os.system("clear")
        print("🎊🎊🎊🎊🎊🎊🎊\n🎊Parabéns!🎊\
              \n🎊🎊🎊🎊🎊🎊🎊\nVocê respondeu todas as perguntas!")
        functions.Encerrar_Jogo(pontuacao[i-1])

main()
