from time import sleep
import random

# Variáveis globais 
gameOver = False
playerBoats = []
CPUBoats = []


# Função para printar a matriz escolhida
def print_matrix(matrix):
    for i in range(len(matrix)):
        print(matrix[i])


# Criador de matrizes
def matrix_create():
    empty =[] 

    for i in range(10):
        row = []
        for j in range(10):
            row.append('~')          
        empty.append(row)
        
    return empty


def random_coords():
    x = random.randint(0,9)
    y = random.randint(0,9)

    return x,y


# Checa se o valor digitado é um numero ou não
def get_int(coord):
    acceptable = False

    while not acceptable:
        value = input(f' Pick an {coord} coordinate between 1 and 10: ')

        try:
            value = int(value)
            if value < 11 and value > 0:
                acceptable = True
            else:
                print('not between 1 and 10')
    
        except ValueError as e:
            print(f"That's not a number silly, you can try again though, as a treat")

    return value


# Define as posições dos barcos
def boats_picker(matrix):
    global playerBoats
    global CPUBoats

    for i in range(5):
        if matrix == playerMatrixCoords:
            coords = []
            print(f'{i+1}ª embarcação:')
            x = get_int('line')
            y = get_int('colummn')

            coords.append(x) 
            coords.append(y)

            playerBoats.append(coords)
            matrix[x][y] = 1
            
        if matrix == CPUMatrixCoords:
            coords = []
            x,y = random_coords()

            coords.append(x) 
            coords.append(y)

            CPUBoats.append(coords)
            matrix[x][y] = 1


def shooting(matrix):
    global playerBoats
    global CPUBoats
    hit = False
    sleep(1.5)

    if matrix == playerMatrixInput: # Player atirando
        print('Fire at will cap!')

        x = get_int('line')
        y = get_int('colummn')

        shotFired = [10-y,x-1]

        print('=' * 50)
        for i in range(len(CPUBoats)):
            if shotFired == CPUBoats[i]:
                sunkShip = shotFired
                hit = True
            
        if hit == True:            
            CPUMatrixInput[sunkShip[0]][sunkShip[1]] = 'X'
            CPUBoats.remove(sunkShip)
            print(f"We sank one of their ships cap'n!")
        else: 
            print("Argh! A miss!")
            CPUMatrixInput[shotFired[0]][shotFired[1]] = 'O'

    else: # Cpu atirando
        print('take cover!')
        sleep(1.5)
        
        x,y = random_coords()
        shotFired = [x,y]

        print('=' * 50)
        for i in range(len(playerBoats)):
            if shotFired == playerBoats[i]:
                sunkShip = shotFired
                print(f'Those land-lubbers!\nDavy Jones CPU sank one of our ships captain!')
                hit = True

        if hit == True:
            playerMatrixInput[sunkShip[0]][sunkShip[1]] = 'X'
            playerBoats.remove(sunkShip)

        else: 
            print("Fortunately Davy Jones CPU missed!")
            playerMatrixInput[shotFired[0]][shotFired[1]] = 'O'
            
    print('=' * 50)
    sleep(1.5)
    


# Checa se o jogo pode acabar
def gameState(user):
    global gameOver

    if CPUBoats == []:
        print('ya sank all of their ships matey! We live to fight another day!')
        print('=' * 50)
        gameOver = True

    elif playerBoats == []:
        print('it was a valiant effort my captain, i salute!')
        print('=' * 50)
        gameOver = True

    else:
        if user == playerMatrixInput:
            newUser = CPUMatrixInput            
        else:
            newUser = playerMatrixInput
        return newUser
 

# Criação de todas as matrizes necessárias
playerMatrixCoords = matrix_create()
CPUMatrixCoords = matrix_create()

playerMatrixInput = matrix_create()
CPUMatrixInput = matrix_create()

currentUser = playerMatrixInput

print('\nAhoy captain! We are under attack!\nWhere do we position our ships?\n')
boats_picker(playerMatrixCoords)
boats_picker(CPUMatrixCoords)

while gameOver == False:
    print('CPU Board:')
    print_matrix(CPUMatrixInput)
    print(f'\n{len(CPUBoats)} Enemy ships remaining')
    print('-'*50)
    
    print('Player Board:',)
    print_matrix(playerMatrixInput)
    print(f'\n{len(playerBoats)} Friendly ships remaining')
    print('-'*50)
    
    shooting(currentUser)
    currentUser = gameState(currentUser)

print('=' * 50)
print('Obrigado por jogar!\nFeito por:\nAndré Esteves\nFernando Aschwanden\nGustavo Jansen')
print('=' * 50)
