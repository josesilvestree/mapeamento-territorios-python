# This is the Python script for your project

def eh_territorio(arg):

    # Verificar se arg é um tuplo
    if not isinstance (arg, tuple):
        return False

    # Verificar se arg contém pelo menos 1 caminho vertical e 1 caminho horizontal
    if len(arg) < 1 or len(arg[0]) < 1:
        return False
    
    # Verificar se todos os elementos de arg são tuplos e têm o mesmo número de elementos
    num_colunas = len(arg[0])
    for linha in arg:
        if not isinstance(linha, tuple) or len(linha) != num_colunas:
            return False

        for elemento in linha:
            if not isinstance(elemento, int) or (elemento != 0 and elemento != 1):
                return False

    return True


def obtem_ultima_intersecao(t):
    
    # Obter o número de caminhos verticais (Cv) e caminhos horizontais (Ch)
     Cv = len(t)
     Ch = len(t[0])
     
     # Obter a interseção do extremo superior direito
     intersecao = (chr(ord('A') + Cv - 1), Ch)
     
     return intersecao


def eh_intersecao(arg):
   
    # Verificar se arg é um tuplo com dois elementos
    if not isinstance(arg, tuple) or len(arg) != 2:
        return False

    # Verificar se o primeiro elemento é uma cadeia de caracteres (caminho vertical) composta por letras maiúsculas
    if not isinstance(arg[0], str) or not arg[0].isalpha() or not arg[0].isupper():
        return False

    # Verificar se o segundo elemento é um número inteiro (caminho horizontal) no intervalo válido
    if not isinstance(arg[1], int) or arg[1] < 1 or arg[1] > 99:
        return False

    # Se todas as verificações passarem, retornar True
    return True


def eh_intersecao_valida(t,i):

    # Verificar se o território é válido
    if not eh_territorio(t):
        return False

    # Verificar se a interseção é válida
    if not eh_intersecao(i):
        return False

    # Obter o número de caminhos verticais (Cv) e caminhos horizontais (Ch) no território
    Cv = len(t)
    Ch = len(t[0])

    # Obter os valores do caminho vertical e horizontal da interseção
    caminho_vertical, caminho_horizontal = i

    # Verificar se o caminho vertical é uma letra válida (dentro dos limites do território)
    if caminho_vertical < 'A' or caminho_vertical > chr(ord('A') + Cv - 1):
        return False

    # Verificar se o caminho horizontal é um número válido (dentro dos limites do território)
    if caminho_horizontal < 1 or caminho_horizontal > Ch:
        return False

    return True


def eh_intersecao_livre(t, i):
   
    # Verificar se a interseção é válida no território
    if not eh_intersecao_valida(t, i):
        return False

    # Obter os índices da interseção
    caminho_vertical, caminho_horizontal = i

    # Obter o valor do território na posição da interseção
    valor = t[ord(caminho_vertical) - ord('A')][caminho_horizontal - 1]

    # Se o valor for 0, a interseção está livre (não ocupada por montanhas)
    return valor == 0


def obtem_intersecoes_adjacentes(t,i):
   
    # Verificar se a interseção é válida no território
    if not eh_intersecao_valida(t,i):
        return ()

    # Obter os índices da interseção
    caminho_vertical, caminho_horizontal = i

    # Obter os índices dos caminhos vizinhos
    caminhos_vizinhos = []
    if caminho_horizontal > 1:
        caminhos_vizinhos.append((caminho_vertical, caminho_horizontal - 1))
    if ord(caminho_vertical) > ord('A'):
        caminhos_vizinhos.append((chr(ord(caminho_vertical) - 1), caminho_horizontal))
    if ord(caminho_vertical) < ord('Z'):
        caminhos_vizinhos.append((chr(ord(caminho_vertical) + 1), caminho_horizontal))
    if caminho_horizontal < len(t[0]):
        caminhos_vizinhos.append((caminho_vertical, caminho_horizontal + 1))

    # Filtrar as interseções válidas
    intersecoes_validas = [i for i in caminhos_vizinhos if eh_intersecao_valida(t, i)]

    return tuple(intersecoes_validas)

def ordena_intersecoes(tup):
    
    # Define uma função chave_de_classificacao que recebe um tuplo e retorna um tuplo de (segundo elemento, primeiro elemento).
    def chave_de_classificacao(tuplo):
        return (tuplo[1], tuplo[0])

    # Usa a função sorted para ordenar a lista de tuplos 'tup' com base na chave de classificação definida.
    ordenada_tupla = tuple(sorted(tup, key=chave_de_classificacao))

    # Retorna a lista de tuplas ordenada como um tuplo.
    return ordenada_tupla


def territorio_para_str(t):
    
    # Verificar se os argumentos são válidos
    if not eh_territorio(t):
        raise ValueError('territorio_para_str: argumento invalido')

    Cv = len(t)
    Ch = len(t[0])
    
    # Gere a primeira linha com as letras dos caminhos verticais
    representacao = '   ' + ' '.join([chr(ord('A') + i) for i in range(Cv)])
    representacao += '\n'

    # Gere o restante do território
    for h in range(Ch, 0, -1):
        if h >= 10:
            representacao += str(h) + ' '
        else:
            representacao += ' ' + str(h) + ' '
        for v in range(Cv):
            representacao += '.' if t[v][h - 1] == 0 else 'X'
            representacao += ' '
        if h >= 10:
            representacao += str(h) + '\n'
        else:
            representacao += ' ' + str(h) + '\n'
    

    # Gere a última linha com as letras dos caminhos verticais
    representacao += '   ' + ' '.join([chr(ord('A') + i) for i in range(Cv)])

    return representacao


def obtem_cadeia(t,i):
  
    # Verificar se os argumentos são válidos
    if not eh_territorio(t) or not eh_intersecao_valida(t, i):
        raise ValueError('obtem_cadeia: argumentos invalidos')

    # Inicializar uma lista para armazenar as interseções da cadeia
    cadeia = [i]

    def busca_cadeia(intersecao):
        vizinhos = obtem_intersecoes_adjacentes(t, intersecao)
        for vizinho in vizinhos:
            if vizinho not in cadeia and eh_intersecao_livre(t, vizinho) == eh_intersecao_livre(t,i):
                cadeia.append(vizinho)
                busca_cadeia(vizinho)

    busca_cadeia(i)

    return ordena_intersecoes(cadeia)


def obtem_vale(t, i):
    
    # Verificar se os argumentos são válidos
    if not eh_territorio(t) or not eh_intersecao_valida(t, i) or t[ord(i[0]) - ord('A')][i[1] - 1] != 1:
        raise ValueError('obtem_vale: argumentos invalidos')
    
    # Inicializar uma lista para armazenar as interseções do vale
    vale = ()
    cadeia = (obtem_cadeia(t,i))

    for montanha in cadeia:
        for intersecao in obtem_intersecoes_adjacentes(t, montanha):
            if intersecao not in vale and eh_intersecao_livre(t,intersecao):
                vale += (intersecao,)

    return ordena_intersecoes(vale)


def verifica_conexao(t, i1, i2):
    
    # Verificar se os argumentos são válidos
    if not eh_territorio(t) or not eh_intersecao_valida(t, i1) or not eh_intersecao_valida(t, i2):
        raise ValueError('verifica_conexao: argumentos invalidos')

    def busca_conexao(intersecao_atual, intersecao_destino):
        # Inicializar uma pilha para DFS
        stack = [intersecao_atual]
        visitados = set()

        while stack:
            intersecao = stack.pop()
            
            if intersecao == intersecao_destino:
                return True 
            
            if intersecao not in visitados:
                visitados.add(intersecao)
                vizinhos = obtem_intersecoes_adjacentes(t, intersecao)
                for vizinho in vizinhos:
                    if not eh_intersecao_livre(t, vizinho) or vizinho == intersecao_destino:
                        stack.append(vizinho)

        return False 

    return busca_conexao(i1, i2) or busca_conexao(i2, i1)


def calcula_numero_montanhas(t):
   
    # Verificar se o argumento é válido
    if not eh_territorio(t):
        raise ValueError('calcula_numero_montanhas: argumento invalido')

    # Inicializar a contagem de montanhas
    numero_montanhas = 0

    # Percorrer o território e contar as interseções com montanhas
    for linha in t:
        for valor in linha:
            if valor == 1:
                numero_montanhas += 1

    return numero_montanhas


def calcula_numero_cadeias_montanhas(t):
   
    # Verificar se o argumento é um território válido
    if not eh_territorio(t):
        raise ValueError('calcula_numero_cadeias_montanhas: argumento invalido')

    def busca_cadeia_montanha(intersecao):
        cadeia = set()
        stack = [intersecao]

        while stack:
            i = stack.pop()
            if i in cadeia:
                continue
            cadeia.add(i)
            vizinhos = obtem_intersecoes_adjacentes(t, i)
            for vizinho in vizinhos:
                if not eh_intersecao_livre(t, vizinho):
                    stack.append(vizinho)

        return cadeia

    montanhas = set()
    numero_cadeias = 0

    for linha in range(len(t)):
        for coluna in range(len(t[0])):
            if t[linha][coluna] == 1:
                intersecao = (chr(ord('A') + linha), coluna + 1)
                if intersecao not in montanhas:
                    cadeia = busca_cadeia_montanha(intersecao)
                    montanhas.update(cadeia)
                    numero_cadeias += 1

    return numero_cadeias


def calcula_tamanho_vales(t):
   
    # Verificar se o argumento é válido
    if not eh_territorio(t):
        raise ValueError('calcula_tamanho_vales: argumento invalido')

    intersecoes_visitadas = ()
    lista_vales = ()

    for linha in range(len(t)):
        for coluna in range(len(t[0])):
            intersecao = (chr(ord('A') + linha), coluna + 1)
            if intersecao not in intersecoes_visitadas and not eh_intersecao_livre(t, intersecao):
                for vale in obtem_vale(t,intersecao):
                    if vale not in lista_vales:
                        lista_vales += (vale,)
                                  
    return len(lista_vales)

