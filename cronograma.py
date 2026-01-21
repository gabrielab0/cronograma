# Cronograma semanal de Inglês B2 -> C1 #  

# Segunda-feira Leitura + vocabulário: #
#Artigo (BBC / The Guardian) 20 min #
# anotar collocations + linking words 15m #
# resumir o texto em 5-6 linhas em inglês 10m #

# Terça-feira Escrita (opinião) #
# escrever texto curto (120-150 palavras) 20m #
# revisar (tempo verbal, conectores, clareza) 15m #
# (Tema: atualidades,trabalho, tecnologia) #

# Quarta-feira Listening + fala #
# TED Talk/entrevista 20m #
# explicar o tema em voz alta (2-3min) 15m #     
# repetir usando vocabulário mais formal 10m #

# Quinta-feira Gramática de precisão #
# 1 tópico avançado (conditionals,inversion) 20m #
# transformar frases B2 -> C1 15m # 
# criar 5 frases próprias 10m # 

# Sexta-feira Escrita formal #
# e-mail, crítica, relatório curto 30m #
# revisar estrutura, tom, vocabulário 15m # 

# Sábado Fluência + revisão #
# prática de fala (monólogo ou com parceiro) 30m #  
# revisar pontos fracos da semana 15m #

# Domingo Input leve #  
# Filme, série ou documentário (sem legenda PT) #
# anotar novas palavras/expressões #

cronograma = {
    "Segunda-feira": [      
        "Leitura + vocabulário:",
        "Artigo (BBC / The Guardian) 20 min",
        "Anotar collocations + linking words 15m",
        "Resumir o texto em 5-6 linhas em inglês 10m"
    ],      

    "Terça-feira": [
        "Escrita (opinião)",    
        "Escrever texto curto (120-150 palavras) 20m",
        "Revisar (tempo verbal, conectores, clareza) 15m",  
        "(Tema: atualidades, trabalho, tecnologia)"
    ],

    "Quarta-feira": [
        "Listening + fala",     
        "TED Talk/entrevista 20m",
        "Explicar o tema em voz alta (2-3min) 15m",                                         
        "Repetir usando vocabulário mais formal 10m"
    ],
    "Quinta-feira": [
        "Gramática de precisão",     
        "1 tópico avançado (conditionals, inversion) 20m",
        "Transformar frases B2 -> C1 15m",  
        "Criar 5 frases próprias 10m"
    ],
    "Sexta-feira": [
        "Escrita formal",     
        "E-mail, crítica, relatório curto 30m",
        "Revisar estrutura, tom, vocabulário 15m"
    ],
    "Sábado": [
        "Fluência + revisão",     
        "Prática de fala (monólogo ou com parceiro) 30m",
        "Revisar pontos fracos da semana 15m"
    ],
    "Domingo": [
        "Input leve",     
        "Filme, série ou documentário (sem legenda PT)",
        "Anotar novas palavras/expressões"
    ]
}

def exibir_cronograma():
    """Função para exibir o cronograma semanal de estudo de Inglês B2 -> C1"""
    print("=" * 50)
    print("CRONOGRAMA SEMANAL DE INGLÊS B2 -> C1")
    print("=" * 50)
    
    for dia, atividades in cronograma.items():
        print(f"\n{dia}:")
        for atividade in atividades:
            print(f" - {atividade}")
    
    print("\nBoa sorte nos seus estudos!")

def consultar_dia():
    """Função para o usuário consultar o cronograma de um dia específico"""
    
    # Mapeamento de variações do nome dos dias
    mapa_dias = {
        "segunda": "Segunda-feira",
        "seg": "Segunda-feira",
        "segunda-feira": "Segunda-feira",
        "terça": "Terça-feira",
        "ter": "Terça-feira",
        "terça-feira": "Terça-feira",
        "quarta": "Quarta-feira",
        "qua": "Quarta-feira",
        "quarta-feira": "Quarta-feira",
        "quinta": "Quinta-feira",
        "qui": "Quinta-feira",
        "quinta-feira": "Quinta-feira",
        "sexta": "Sexta-feira",
        "sex": "Sexta-feira",
        "sexta-feira": "Sexta-feira",
        "sábado": "Sábado",
        "sabado": "Sábado",
        "sab": "Sábado",
        "domingo": "Domingo",
        "dom": "Domingo"
    }
    
    while True:
        print("=" * 50)
        print("CONSULTADOR DE CRONOGRAMA")
        print("=" * 50)
        print("\nDias disponíveis:")
        for i, dia in enumerate(cronograma.keys(), 1):
            print(f"{i}. {dia}")
        
        dia_input = input("\nDigite o dia da semana (ou número) ou 'sair' para encerrar: ").strip().lower()
        
        # Opção de saída
        if dia_input in ['sair', 'exit', 'quit', '0']:
            print("\n👋 Até logo! Continue estudando!")
            break
        
        dia_encontrado = None
        
        # Verifica se é um número
        if dia_input.isdigit():
            dias_lista = list(cronograma.keys())
            if 1 <= int(dia_input) <= len(dias_lista):
                dia_encontrado = dias_lista[int(dia_input) - 1]
            else:
                print("❌ Número inválido! Digite um número entre 1 e 7.")
                input("\nPressione ENTER para continuar...")
                continue
        elif dia_input in mapa_dias:
            # Se encontrar no mapeamento exato
            dia_encontrado = mapa_dias[dia_input]
        else:
            print("❌ Dia não encontrado! Por favor, digite um dia válido.")
            input("\nPressione ENTER para continuar...")
            continue
        
        if dia_encontrado:
            print(f"\n{'='*50}")
            print(f"📅 {dia_encontrado.upper()}")
            print(f"{'='*50}")
            for atividade in cronograma[dia_encontrado]:
                print(f"✓ {atividade}")
            print(f"{'='*50}\n")
            input("Pressione ENTER para continuar...")


# Executar o programa
if __name__ == "__main__":
    consultar_dia() 



