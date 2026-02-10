# Criando uma lista 
mistureba = ['Brasil', 'INOVISÃO', 5, 1e-3,3.45454,'joelho',['lista', 'dentro', 'da', 'outra',['Mais fundo !!!', 1, 2, 3]],'sou_o_ultimo']
print('Lista:', mistureba)

# Pegando elementos da lista que contém tudo
print('Primeiro:',mistureba[0]) # Primeiro elemento da lista de fora (a numeração começa em zero no python)
print('Segundo:', mistureba[1]) # Segundo elemento 
print('Último:', mistureba[-1]) # Último elemento (usando negativo começamos do último)
print('Penúltimo:',mistureba[-2]) # Penúltimo elemento (que é uma lista também)
# Pegando o quarto elemento e já usando uma variação da função print com "f" para mostrar
# um número do tipo ponto flutuante usando 4 casas decimais
print(f'Quarto: {mistureba[3]:>0.4f}')

# Pegando elementos das listas internas (que estão dentro da "maior")
print(mistureba[6][1])  # Vai mostrar a palavra "dentro"
print(mistureba[6][4]) # Vai mostrar a lista mais interna
print(mistureba[6][4][0])  # Vai mostrar o primeiro elemento da lista mais interna
# Uma string também é uma lista em python (por isso dá para pegar cada letra facilmente)
print(mistureba[6][4][0][3])  # Vai mostrar a letra 's'


# Numpy fatiamentos Arrays

print("Pega o segundo e o quarto elemento", mistureba[1:4])
print("Pega do segundo ao terceiro da lista interna", mistureba[1:3])


# Criando uma lista de lista (matriz) para facilitar a demostração
# é uma matriz com 4 linhas e 5 colunas 

a = [[1, 2, 3, 4, 5], [10, 20, 30, 40, 50],[100, 200, 300, 400, 500],[1000, 2000, 3000, 4000, 5000]]
print(a)


# Aqui vou transforma a lista da lista em um array numpy 
# Numpy é uma biblioteca muito importante pois é otimizada para se trabalhar 
# Com matrizes. A maneira de se trabalhar com numpy array é parecida com 
# Listas, mas existe alguma diferenças importantes

import numpy as np
a  = np.assaray(a) # Agora avariavel passa a ser um array numpy
print("Matriz Completa")
print(a)

print('Terceira linha: ')
print(a[2])


''''
Usamos os ":" para criar um fatiamento. É preciso treinar e fazer vários
exemplos para acostumar com uso de indices que ficam e depois do ":"
 (Pricipalmente pelo fato dos indices em python começarem)
 em (ZERO E NAO em UM). alem disso, enquanto o primeiro indice acabba não coincidindo com 
 os ordinais o segundo coindice. Isoo causa confusão no inicio
'''

print("Segunda e terceira linha:")
print(a[1:3])
print('Da segunda linha até a última')
print(a[1:])
print("primeira linha ate a terceira linha")
print(a[:3])
print("Da primeira ate a antipenultima")
print(a[:-2])
print("Segunda coluna (mostra a coluna deitada quando so tem uma")
print(a[:,2])
print("Da segunda ate a penultima linha da segunda a pnúltima coluna: ")
print(a[1:-1,1:-1])


print('----------------')
print("tipo: ", type(a))  # Mostra a variavel "a" é um array numpy n-dimensional (ndarray)
print("Dimenssões: ", a.ndim) # Mostra que o array tem duas dimenssoes
print("Forma:", a.shape) # Mostra que uma dimensão tem 4 (linhas) e a outra 5 (colunas) elementos

print("---------------------------------")


""" Algebra em Python  Uma das vantagens em linguagens como python é poder realizar operações com vetores, matrizes, etc... 
de uma meneira mais proxima de como fazemos em algebra  """ 

# Criando dois vetores (como arrays numpy)

x = np.array ([10, 50, 10])
y = np.array([2 , 5, 2])

print('Soma de vetores: ', x + y)
print('multiplicacao por escalar: ', 3 * y)
print('expressao aritimetica:', 2 * x + 3 * y)
print('Expressao envolvendo potencia e divisao', (x + y**2)/2) # Ponto na frente do numero é para indicar que agora eles são numeros do tipo ponto flutuante

print('produto escalar entre x e y: ', x@y)
print('Raiz quadrada de 9:', 9**(1/2))
print('magnitude do vetor y usando função pronta: ', np.linalg.norm(y))


# Gerando um array 3-dimensional (tipo um cubo) com numeros leatorios variando de 0 a 1:

cubo_A = np.random.random(3,3,3)
print('\nCubo de números aleatorios entre 0 e 1')
print(cubo_A)

# Convertendo os valores do cubo para o intervalo -5 a 5
Cubo_C=(cubo_A*100)
print("\nCubo de números reais entre 0 e 100, mostra  arredondando em 2 casas")
print(np.round(cubo_C,2))

tamanho=np.prod(Cubo_C.shape)
#Soma todos os elementos do cubo
soma=np.sum(Cubo_C)
print('\nSoma de todos os elementos do cubo:', np.round(soma,4)) # Arredonda em 4 casas
print("Total de elementos do cubo: ", tamanho)
print(f'media dos numeros do cubo: ({soma/tamanho}): > 0.3f')

'''Uma coisa bacana no Numpy é o comando reshape.
vou criar um vetor com 9 posições contendo números de 1 a 9 (note que
estou somando 1 pois o np.arange começa em zero).
'''
print('\nSo mais uma coisa bacana: reshape')
x = np.arange(9)+1
print('Era um vetor')
print(x)
x = x,reshape(3,3)
print('Virou uma matriz !!!')
print(x)

'''As expressoes algebricas podem ser usadas  indepente da quantidade de dimensoes do array !!'''

print('E posso continuar usando em expressoes algabricas \n como se fossem apenas com um unico numero')
print(x**2+1)


# Imagens com Numpy arrays 

'''O codigo abaixo mostra como no colab podemos usar a linguagem bash do terminal e manipular arquivos e também como manipular 
imagem usando numpy e mostra-la usando matplotlis'''


# Vai baixar um banco de imagens de vestimentas, colocar na pasta data e descompactar 
# As imagens estao organizadas por tipo (camisa, vestido, etc )

!curl  -L -o FashionMNIST_custom_testset.zip  
!mddir data 
!mv Fash*.zip ./data/
!unzip Fash*.zip

#  Bibliotecas utilizadas para carregar e mostrar imagens 
from PIL import Image 
import matplotlib.pyplot as plt 

# Carregar uma imagem do disco
# Usei um array no luga de assarray para poder alterar o conteudo da matriz depois
img np.array(Image.open(''))
 

 # Mostrando algumas informaçoes da imagem
print('-----------------')

print('Tipo', type(img)) #  é um array numpy ndimensional (ndarray)
print('Dimenssoes: ', img.ndim) # 3 dimensoes pois é uma imagem colorida
                                # Vermelho, verde e Azul)
                                # Mostra a altura da imagem (236), largura(186)
                                # e o numero de canais (3)
print('forma', img.shape)

print('------------------------')

# Vendo a imagem como uma matriz
print(img)

# Mostrando a imagem como estamos acustomados
imgplot = plt.imshow(img)
plt.show()


print('----------------------')

banda = ['Iron', 'Metalica', 'Sepultura', 'Angra']
paises = ['UK', 'USA', 'Brasil']

# O enumerate gera um indice para os elementos da lista (bandas)
# Assim não precisa inicializar ou incrementar um variavel

for i, banda in enumerate(bandas):
    print('Indice: ', i, 'Banda', banda)

print('<>'*40) # Multiplicar um numero por String gera copias da string

# O zip permite voce fazer um for passando por mais de uma lista ao mesmo tempo 

for banda,pais in zip(bandas,paises):
    print(banda+'('+pais+')')

# Cris uma função com junto o nome da banda com pais 
def junta(a,b):
    return(a+'('+b+')')

print('\n -- [Sem Lambda: ]'+'-'*50)

# O map permite aplicar uma função em todos os elementos de uma lista 
print(list(map(junta, banda,paises)))

print('\n--[com Labda:] '+ '-'*50)


# A função lambda permite criar a a função "na hora", sem precisar dar nome para ela.
print(list(map(lambda a,b:a+'('+b+')',bandas,paises)))

# Outro exemplo com labda 
# Vai elevar 
      

