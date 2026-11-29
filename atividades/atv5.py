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
def inserir_aresta(grafo, origem, destino, peso=1, nao_direcionado=False):
    if peso < 0:
        print("O peso não pode ser negativo")
        return

    inserir_vertice(grafo, origem)
    inserir_vertice(grafo, destino)

    if destino not in [v for v, p in grafo[origem]]:
        grafo[origem].append((destino, peso))

    if nao_direcionado == True:
        if origem not in [v for v, p in grafo[destino]]:
            grafo[destino].append((origem, peso))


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



def Dijkstra(grafo, origem, destino):
    if len(grafo) == 0:
        print("Grafo vazio!")
        return None

    if origem not in grafo or destino not in grafo:
        print("Vértice inexistente!")
        return None

    processados = []

    distancia = {}
    anterior = {}

    for vertice in grafo:
        distancia[vertice] = float('inf')
        anterior[vertice] = None

    distancia[origem] = 0

    while len(processados) < len(grafo):
        menor_valor = float('inf')
        vertice_atual = None

        for vertice in grafo:
            if vertice not in processados:
                if distancia[vertice] < menor_valor:
                    menor_valor = distancia[vertice]
                    vertice_atual = vertice

        if menor_valor == float('inf'):
            break

        if vertice_atual == destino:
            break

        vizinhos = grafo[vertice_atual]

        for vizinho, peso in vizinhos:

            nova_distancia = distancia[vertice_atual] + peso

            if nova_distancia < distancia[vizinho]:
                distancia[vizinho] = nova_distancia
                anterior[vizinho] = vertice_atual

        processados.append(vertice_atual)

    if distancia[destino] == float('inf'):
        return None

    caminho = []
    atual = destino

    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]

    caminho.reverse()

    return caminho, distancia[destino]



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
        print("6 - Algoritmo de Dijkstra")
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
                peso = int(input("Peso: "))
                inserir_aresta(grafo, origem, destino, peso, nao_direcionado)

            case "4":
                vertice = input("Vértice para remover: ")
                remover_vertice(grafo, vertice)

            case "5":
                origem = input("Origem: ")
                destino = input("Destino: ")
                remover_aresta(grafo, origem, destino, nao_direcionado)

            case "6":
                origem = input("Origem: ")
                destino = input("Destino: ")

                resultado = Dijkstra(grafo, origem, destino)

                if resultado is not None:
                    caminho, distancia = resultado

                    print(f"Menor caminho: {caminho}")
                    print(f"Distancia total: {distancia}")
                else:
                    print("Não foi possivl encontrar um caminho")

            case "0":
                print("Encerrando....")
                break

