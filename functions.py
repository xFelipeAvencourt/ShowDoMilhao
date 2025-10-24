import random
import os
###############################################
# CONSTANTES
##############################################

PULAR = "PULAR"
CARTAS = "CARTAS"
CHATBOT = "CHATBOT"

Auxilios = {
    "Pular": 2,
    "Cartas": True,
    "ChatBot": True
}

##################################################################
# FUNÇÕES
##################################################################

def Carregar_Perguntas(arquivo):
    '''
    CARREGUE AS PERGUNTAS DE UM ARQUIVO "Perguntas.txt"

    O FORMATO DO ARQUIVO DEVE SER:

    Nível: <nível da pergunta>
    Pergunta: <texto da pergunta>
    <Opção A>
    <Opção B>
    <Opção C>
    <Opção D>
    <Opção E>
    Resposta: <letra da resposta correta>
    -------------------------------
    (Repita o bloco acima para cada pergunta)

    OBS: Se a leitura nao ocorrer corretamente mesmo na formatação correta,
    tente verificar o numero de '-' no arquivo.

    '''    
    perguntas = []

    try:
        with open(arquivo, 'r', encoding='utf-8') as file:
            conteudo = file.read().strip()
            blocos = conteudo.split('-------------------------------')
            for bloco in blocos:
                linhas = bloco.strip().split('\n')
                if len(linhas) >= 8:
                    pergunta = {
                        'Nivel': linhas[0].split(': ')[1],
                        'Pergunta': linhas[1].split(': ')[1],
                        'Opcoes': {
                            'A': linhas[2],
                            'B': linhas[3],
                            'C': linhas[4],
                            'D': linhas[5],
                            'E': linhas[6]
                        },
                        'Resposta': linhas[7].split(': ')[1]
                    }
                    perguntas.append(pergunta)
    except FileNotFoundError:
        print(f"Arquivo {arquivo} não encontrado.")
    except Exception as e:
        print(f"Erro ao carregar perguntas: {e}")
    return perguntas

def Fazer_Pergunta(pergunta):
    '''
    A partir do dicionário de perguntas, exiba a pergunta e as opções de resposta.
    Exiba também os auxílios disponíveis e a opção de parar o jogo.
    '''
    print(f"❓ {pergunta['Pergunta']}\n")
    for opcao, texto in pergunta['Opcoes'].items():
        print(f"{opcao}: {texto}")
    
    print()
    if Auxilios["Pular"]:
        print(f"🦘 Você pode pular {Auxilios['Pular']} perguntas. 'PULAR'")
    if Auxilios["Cartas"]:
        print("♦️  Você pode usar uma carta para eliminar opções. 'CARTAS'")
    if Auxilios["ChatBot"]:
        print("🤖 Você pode consultar o ChatBot para obter ajuda. 'CHATBOT'")

    print("\nSe desejar, digite 'PARAR' para encerrar o jogo.")

def Verificar_Resposta(pergunta):

    '''
    Verifique a resposta do usuário e retorne:
    - "PULAR" Pular a pergunta
    - "CARTAS" Eliminar algumas opções de resposta
    - "CHATBOT" Consultar o ChatBot para obter ajuda
    - "HELP" Tentar usar um auxílio indisponível
    - "CORRETA" Resposta correta
    - "ERRADA" Resposta incorreta
    - "PARAR" Encerrar o jogo
    '''

    resposta = input("\nDigite a letra da sua resposta: ").strip().upper()

    if resposta == PULAR or resposta == "PULO":
        if Auxilios["Pular"] > 0:
            Auxilios["Pular"] -= 1
            return "PULAR"
        else:
            return "HELP"

    elif resposta == CARTAS or resposta == "CARTA":
        if Auxilios["Cartas"]:
            Auxilios["Cartas"] = False
            return "CARTAS"
        else:
            return "HELP"

    elif resposta == CHATBOT or resposta == "BOT":
        if Auxilios["ChatBot"]:
            Auxilios["ChatBot"] = False
            return "CHATBOT"
        else:
            return "HELP"

    elif resposta == pergunta['Resposta']:
        return "CORRETA"
    elif resposta == "PARAR" or resposta == "ENCERRAR":
        return "PARAR"
    else:
        return "ERRADA"

def Eliminar_Opcoes(pergunta):

    '''
    Sorteia um numero entre 1 e o número total de opções menos 1 (resposta correta)
    Eliminando esse número de opções incorretas do dicionário de opções da pergunta.
    modificando o dicionário original.
    '''

    n_eliminar = random.randint(1, len(pergunta['Opcoes']) - 1)

    for _ in range(n_eliminar):
        opcao = random.choice(list(pergunta['Opcoes'].keys()))
        if opcao != pergunta['Resposta']:
            del pergunta['Opcoes'][opcao]

def Iniciar():
    '''
    Exiba as instruções iniciais do jogo.
    '''
    os.system("clear")
    print(f"🦘 Para utilizar o pulo, digite: {PULAR}")
    print(f"♦️  Para utilizar a carta, digite: {CARTAS}")
    print(f"🤖 Para consultar o ChatBot, digite: {CHATBOT}")
    print("Você também pode digitar 'PARAR' para encerrar o jogo a qualquer momento.")
    print("Iniciando o jogo de perguntas e respostas, certifique de responder corretamente!")
    print("Boa sorte!")
    input("Pressione Enter para continuar...")

def Encerrar_Jogo(pontuacao):
    '''
    Exiba a pontuação final do jogador e uma mensagem de encerramento.
    '''
    print(f"Jogo encerrado. Sua pontuação final é: {pontuacao}")