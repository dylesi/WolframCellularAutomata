import pygame

class Automata:
    def __init__(self, screen):
        self.wolframIndex = 0
        self.screen = screen
        self.automataAmountX = 600
        self.automataAmountY = 400
        self.padding = 0
        self.automataSideLength = 2
        self.automataRect = (self.automataSideLength, self.automataSideLength)
        self.arrayWidth = (self.automataSideLength * self.automataAmountX) + (self.padding * self.automataAmountX)
        self.arrayHeight = (self.automataSideLength * self.automataAmountY) + (self.padding * self.automataAmountY)

        self.automataArray = self.createAutomataArray()
        self.automataPosY = 0



    def drawAutomataArray(self, wolframNum):

        self.screen.fill((0,0,0))
        oldArray = self.automataArray
        self.rules = self.ruleSet(wolframNum)

        for i in range(self.automataAmountY):
            for j in range(self.automataAmountX):
                automataPosX = j * (self.automataSideLength + self.padding) + 10
                automataPosY = i * (self.automataSideLength + self.padding) + 10
                if oldArray[j] == 1:
                    rect = pygame.Rect(automataPosX,  automataPosY, self.automataSideLength, self.automataSideLength)
                    pygame.draw.rect(self.screen, (255, 255, 255), rect)



   
            newArray = [oldArray[0]]
            for x in range(1, self.automataAmountX- 1):

                leftNeighbour = oldArray[x - 1]
                currentCellState = oldArray[x]
                rightNeighbour = oldArray[x + 1]


                newCellState = self.calcNewState(leftNeighbour,currentCellState,rightNeighbour)
                newArray.append(newCellState)
            newArray.append(oldArray[-1]) 
            oldArray = newArray


    def ruleSet(self, number:int):
        if 0 <= number <= 255:
            binaryString = f"{number:08b}"
            print(binaryString)
            testval = [int(bit) for bit in reversed(binaryString)]
            print(testval)
            return testval
        else:
            print("Invalid Value")

    def createAutomataArray(self):

        returnArray = [0] * self.automataAmountX
        returnArray[self.automataAmountX // 2] = 1
        return returnArray


    def calcNewState(self, left:int, state:int, right:int):

        ruleValue = (left << 2) | (state << 1) | right

        return self.rules[ruleValue]
        
        
