# Depth-First Search
def dfs(grafo, vertice):    
    visitados = []
    pilha = []
    
    if len(grafo) == 0:
        return "Grafo vazio! Não foi possível realizar busca."

    # PASSO 1
    pilha.append(vertice)

    # PASSO 3
    while len(pilha) > 0:
        print(f"visitados: {visitados}\npilha: {pilha}")

        # PASSO 3.A
        removido = pilha.pop(-1)
        print(f"removido: {removido}")

        # PASSO 3.B
        visitados.append(removido)

        # PASSO 3.C
        for vizinho in grafo[removido]:
            # PASSO 3.D.II
            if vizinho not in visitados and vizinho not in pilha:
                # PASSO 3.D.III
                pilha.append(vizinho)

        

    # PASSO 4
    return visitados


# Detecção de ciclos
def detectar_ciclos(grafo, vertice):
    
    if len(grafo) == 0:
            print("Grafo vazio!")
            return None
    
    pilha = []
    # PASSO 1
    pilha.append(
        {
            'vertice': vertice,
            'pai': None
        }
    )
    
    # PASSO 2
    visitados = []
    ciclos = []
    
    # PASSO 3
    while len(pilha) > 0:
        # PASSO 3.a
        removido = pilha.pop(-1)
        vertice_atual = removido['vertice']
        pai_atual = removido['pai']
        
        # PASSO 3.b
        visitados.append(vertice_atual)
        
        # PASSO 3.c
        vizinhos = grafo[vertice_atual]
        
        # PASSO 3.d
        for vizinho in vizinhos:
            
            na_pilha = [item['vertice'] for item in pilha]
            # PASSO 3.d.ii
            if vizinho not in na_pilha and vizinho not in visitados:
                pilha.append(
                    {
                        'vertice': vizinho,
                        'pai': vertice_atual
                    }
                )
            else:
                if vizinho != pai_atual:
                    if pai_atual is not None: # detecta se o primeiro vértice já possui um laço
                        ciclo = f"{vizinho}->{pai_atual}->{vertice_atual}"
                    else:
                        ciclo = f"{vizinho}->{vertice_atual}"
                    ciclos.append(ciclo)
    
    # PASSO 4
    return ciclos

# ---------------------------------------------------------------------------------

# Breadth-First Search
def bfs(grafo, vertice):    
    visitados = []
    fila = []
    
    if len(grafo) == 0:
        return "Grafo vazio! Não foi possível realizar busca."

    # PASSO 1
    fila.append(vertice)

    # PASSO 3
    while len(fila) > 0:
        print(f"visitados: {visitados}\nfila: {fila}")

        # PASSO 3.B
        visitados.append(fila[0])

        # PASSO 3.C
        for vizinho in grafo[fila[0]]:
            # PASSO 3.D.II
            if vizinho not in visitados and vizinho not in fila:
                # PASSO 3.D.III
                fila.append(vizinho)

        removido = fila.pop(0)
        # print(f"removido: {removido}")

    # PASSO 4
    return visitados


# BFS Menor Caminho
def menor_caminho(grafo, origem, destino):    
    
    if len(grafo) == 0:
        print("Grafo vazio!")
        return None
    
    fila = []
    fila.append(
        {
            'vertice': origem,
            'caminho': [origem]
        }
    )

    visitados = []

    # PASSO 3
    while len(fila) > 0:
        removido = fila.pop(0)
        vertice_atual = removido['vertice']
        caminho_atual = removido['caminho']
        
        
        # PASSO 3.b
        if vertice_atual == destino:
            return caminho_atual

        # PASSO 3.c
        if vertice_atual not in visitados:
            visitados.append(vertice_atual)

        # PASSO 3.d
        vizinhos = grafo[vertice_atual]

        # PASSO 3.e
        na_fila = [item['vertice'] for item in fila] # pega todos os vértices que estão na fila
        for vizinho in vizinhos:

            if vizinho not in visitados and vizinho not in na_fila:
                fila.append(
                    {
                        'vertice': vizinho,
                        'caminho': caminho_atual + [vizinho] 
                    }
                )

    # PASSO 4
    return None

# ---------------------------------------------------------------------------------

# CRIAR GRAFO
def criar_grafo():
    grafo = {}

    return grafo


# INSERIR VÉRTICE
def inserir_vertice(grafo, vertice):
    if vertice in grafo:
        return
    else:
        grafo[vertice] = []


# INSERIR ARESTA
def inserir_aresta(grafo, origem, destino, nao_direcionado=False):
    inserir_vertice(grafo, origem)
    inserir_vertice(grafo, destino)

    if destino in grafo[origem]:
        pass
    else:
        grafo[origem].append(destino)

    if nao_direcionado == True:
        if origem in grafo[destino]:
            pass
        else:
            grafo[destino].append(origem)

# EXIBIR GRAFO
def exibir_grafo(grafo):
    for vertice in grafo:
        print(vertice, "->", grafo[vertice])


# REMOVER ARESTA
def remover_aresta(grafo, origem, destino, nao_direcionado=False):
    if origem in grafo:
        if destino in grafo[origem]:
            grafo[origem].remove(destino)

    if nao_direcionado == True:
        if destino in grafo:
            if origem in grafo[destino]:
                grafo[destino].remove(origem)


# REMOVER VÉRTICE
def remover_vertice(grafo, vertice):
    if vertice in grafo:

        for outro in grafo:
            if vertice in grafo[outro]:
                grafo[outro].remove(vertice)

        del grafo[vertice]



def buscas():
    grafo = criar_grafo()

    tipo = input("Grafo é não direcionado? (s/n): ").lower()

    if tipo == "s":
        nao_direcionado = True
    else:
        nao_direcionado = False

    while True:
        print("\n========== MENU ==========")
        print("1 - Mostrar grafo")
        print("2 - Inserir vertice")
        print("3 - Inserir Aresta")
        print("4 - Remover vertice")
        print("5 - Remover aresta")
        print("6 - Breadth Search")
        print("7 - Menor caminho entre 2 vértices")
        print("8 - Depth Search")
        print("9 - Detectar ciclos")
        print("0 - Adeus")
        print("==========================")

        op = input("Escolha uma opção: ")

        match op:
            
            case "1":
                exibir_grafo(grafo)

            case "2":
                vertice = input("Digite o vértice: ")
                inserir_vertice(grafo, vertice)

            case "3":
                origem = input("Origem: ")
                destino = input("Destino: ")
                inserir_aresta(grafo, origem, destino, nao_direcionado)

            case "4":
                vertice = input("Vértice para remover: ")
                remover_vertice(grafo, vertice, nao_direcionado)

            case "5":
                origem = input("Origem: ")
                destino = input("Destino: ")
                remover_aresta(grafo, origem, destino, nao_direcionado)

            case "6":
                vertice = input("Digite o vértice que deseja iniciar: ")
                print(bfs(grafo, vertice))
            
            case "7":
                origem = input("Origem: ")
                destino = input("Destino: ")

                caminho = menor_caminho(grafo, origem, destino)
                if caminho:
                    print(f"Menor caminho: {caminho}")
                else:
                    print(f"Não foi possível realizar a busca entre 2 caminhos.")

            case "8":
                vertice = input("Digite o vértice que deseja iniciar: ")
                print(dfs(grafo, vertice))
                
            case "9":
                vertice = input("Digite o vértice que deseja iniciar: ")
                ciclos = detectar_ciclos(grafo, vertice)
                if ciclos == None:
                    print("Nenhum ciclo detectado.")
                else:
                    print("Ciclos detectados:")
                    for ciclo in ciclos:
                        print(ciclo)

            case "0":
                print("Encerrando....")
                break

