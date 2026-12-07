'''
This file will contain your the code for your problems. 
'''

import numpy as np
import matplotlib.pyplot as plt
import cv2

class Vehicle:
    #create a world for any kind of vehicle when an instance of the class is created so all the other functions can work and not crash if called without having to manually create the world first
    #implemented professor's recommendation of adding randomness to the movement 
    #when movement randomness is 0 the environmnent is deterministic but if it is not it becomes stochastic
    def __init__(self, movementrandomness, rows=10, columns=10,seed=0, maxSteps=100,disturbancestrength=2):
        self.rows = rows
        self.columns = columns
        self.seed = seed
        self.maxSteps =maxSteps
        self.disturbancestrength = disturbancestrength
        self.movementrandomness = movementrandomness
        #create the hex grid calling the function
        self.centers = makeHexGrid(rows,columns)
        #random number generator is created once, and there is a seed to be able to create different maps later on when wanting to test
        self.randomNum = np.random.default_rng(seed)
        self.start,self.goal = pickStartAndGoal(self.centers,rows,columns,self.randomNum)
        self.buildSpecificEnvironment()
        self.reset()

    #defined here for parent class vehicle so it does not crash, each diffrent kind of vehicle has its own environment
    def buildSpecificEnvironment(self):
        self.environment = None


    #take the vehicle back to the start
    def reset(self):
        #number of hex that the vehicle starts in
        self.currentIndex = self.start
        #position of the hex that the vehicle starts in 
        self.currentLocation = self.centers[self.start]
        #amount of moves yet
        self.steps = 0
        #which hexes have been visited 
        self.path = [self.start]
        self.reward = 0
        self.totalReward = 0

    #there are only 3 different speeds and 1 moves 1 unit per step and 2 moves 2 units per step and so on
    speed=[1,2,3]
    #angles work the same as in math; 0 points east and the direction goes counterclockwise
    angles=[0, 60, 120, 180, 240, 300] 
    directions=["E","NE","NW","W","SW","SE"]
    color = "black"
    background = "grey"
    type = "No type"
    
    #calculates intended movement
    def intendedMove(self,speed, angle):
        #radians are needed for np to calculate x and y components with sin and cos functions
        radians = np.radians(angle)
        #change of location in x ( sqrt3 circumradii per step, that is 1 unit to INTEND TO move from one hex center to another)
        dx = np.sqrt(3) * speed * np.cos(radians)
        #change of location in y
        dy = np.sqrt(3) * speed * np.sin(radians)
        #returns how far the vehivle wants to move, but still no movement performed
        return np.array([dx,dy])
    
    #add disturbance (in the parent class there is no disturbance but each child will add their own type of distrubance to the terrain)
    def disturbance(self, intended):
        return np.array([0.0,0.0])

    #called by algorithms.py, will return all the possible movements 
    def getLegalMoves(self):
        moves =[]
        for s in self.speed:
            for a in self.angles:
                moves.append((s,a))
        return moves
    
    #check if the agent ran out of moves and lost or if it won
    def gameOver(self):
        if self.steps >= self.maxSteps or self.gotToGoal() == True:
            return True
        else:
            return False


    #check if the agent won by getting to the goal 
    def gotToGoal(self):
        return self.currentIndex == self.goal

    #move the vehicle through the grid taking into account disturbance and the intended move
    def actuallyMove(self, moveChosen):
        speed, angle = moveChosen
        intended = self.intendedMove(speed, angle)
        actualMove = intended + self.disturbance(intended) 
        movedPosition = self.currentLocation + actualMove
        self.currentIndex = int(findClosestHexCenter(movedPosition, self.centers))
        #look for the exact center of the hex for the index to start the next move from there 
        self.currentLocation = self.centers[self.currentIndex]
        #remember what hexes it has already been in
        self.path.append(self.currentIndex)
        #increment the number of moves the agent has performed
        self.steps= self.steps +1
        #addn the reward everytime move function is called
        self.giveReward()

    #FUNCTION IS NOW CALLED IN THE WHILE LOOP FOR SIMULATIONS TO SHOW THE ACTIONS MADE BY AGENT NOT ONLY THE END STATE
    def showWorld(self, title="Default",steptime =.0000001, showtime=0):
        #delete the prevous drawing
        plt.cla()
        x = self.centers[:,0]
        y = self.centers[:,1]
        #scatter plot with all of the centers in the hex grid
        plt.scatter(x ,y, color=self.background)
        #make the start and the goal visible
        plt.scatter(self.centers[self.start][0], self.centers[self.start][1], color = "red")
        plt.scatter(self.centers[self.goal][0], self.centers[self.goal][1], color = "gold")
        #show the vehicle moving
        path = self.centers[self.path]
        pathx=path[:,0]
        pathy=path[:,1]
        plt.plot(pathx,pathy,color=self.color)
        #add the total reward at the end
        plt.title(self.type + " Total Reward: " + str(self.totalReward) + title)
        if self.gotToGoal():
            plt.pause(showtime) #pause for custom time to make sure that viewer can see what was the terminal state
        else:
            plt.pause(steptime)# pause for custom time per movement to allow viewer to see what action was taken

    #each step costs -1
    #getting to the goal gives 100
    def giveReward(self):
        if self.gotToGoal() == True:
            self.reward =  100
        else:
            self.reward = - 1
        self.totalReward = self.totalReward + self.reward

        #getter method for rows attribute to use in algorithms.py to calculate the number of states
    def getRows(self):
        return self.rows

    #getter method for columns attribute
    def getColumns(self):
        return self.columns
    # getter method for reward for algorithms.py
    def getReward(self):
        return self.reward
    def getIndex(self):
        return self.currentIndex
    #feature related functions
    '''Decided functions:
    1. Bias
    2. Distance to goal
    3. Reaches goal
    4. Distance to nearest edge
    5. Speed
    6. Alignment with goal
    7. Speed × closeness to goal
    8. Speed × alignment
    9. Speed × proximity to edge
    10. Already visited
    '''

    def getFeatures(self, state, action):
    #1
        bias =  1


    #2  
        speed, angle =  action 
        intended = self.intendedMove(speed,angle)
        estimatepos = self.centers[state] + intended
        potentialnextstep = int(findClosestHexCenter(estimatepos, self.centers))
        distanceToGoal = np.linalg.norm(self.centers[self.goal]-self.centers[potentialnextstep])
        #normalize distances
        maxdistgoal = np.max(np.linalg.norm(self.centers-self.centers[self.goal], axis = 1))
        distanceToGoal = distanceToGoal/maxdistgoal

    #3
        if potentialnextstep == self.goal:
            reaches =1
        else:
            reaches =0

    #4
        #find row and colum for the indexes
        # index% cols tells us what colum we are on example 6 (0,1,2,3,4)(5, 6,.....) 6%5 = 1 col 1
        # index // cols tells us rows, how many completed rows before specific index example index 5//3 = 1 (0,1,2 )(3,4,5)
        col = potentialnextstep % self.columns
        row = potentialnextstep // self.columns
        #edges row 0, col 0, last row, last column
        distanceEdge = min(row, col, self.rows-1 - row,  self.columns-1 - col)
        #normalize
        #the most far away you can be from edge is the center
        maxdistanceEdge = (min(self.rows,self.columns)-1) //2
        if maxdistanceEdge >0:
            distanceEdge = distanceEdge/maxdistanceEdge



    #5
        speedy = speed/3

    #6 
    #using cosine similarity formula cos-sim(A,B)=A·B‖A‖‖B‖
        goalDirection = self.centers[self.goal]-self.centers[state]
        alignment = np.dot(goalDirection, intended)/(np.linalg.norm(goalDirection) * np.linalg.norm(intended))

    #7
        speedandclose = (1-distanceToGoal) * speedy

    #8
        speedalign = speedy * alignment

    #9
        speededge = speedy * (1-distanceEdge)

    #10
        if potentialnextstep in self.path:
            visited = 1
        else: 
            visited =0

        return np.array([bias,distanceToGoal,reaches,distanceEdge,speedy,alignment,speedandclose,speedalign,speededge,visited])

#types of vehicles


class Rover(Vehicle):
    #colors for plotting, each vehicle is different because it is prettier that way
    color = "black"
    background = "tan"
    type = "Rover"
    

    def buildSpecificEnvironment(self):
        self.environment = makeScalarField(self.rows, self.columns, self.randomNum,1)
    #add terrain disturbance (hills)
    #the rover has a scalar field so it cannot just be added so the environment will be transformed into a slow down for the intended move, in this case 60% because it is close to 2/3 and in the worst case scenario where the height is 1 if the drover chooses max speed 3 it will still move 1
    def disturbance(self, intended):
        #make the randomness 1/2 that way 
        randomvar = (self.randomNum.random() * 2 - 1) * self.movementrandomness/2  + 1 #linear rescaling again for pos and neg
        #max -60% but depends on the scalar disturbance (0-1) * intended 
        #i did not add the mutliplier to the formula beacuse I want it to be able to at least move one
        calulateSlowDownFromSlope= -.60 * self.environment[self.currentIndex] * intended *(randomvar)
        return calulateSlowDownFromSlope

class Drone(Vehicle):
    color = "black"
    background = "skyblue"
    type ="Drone"


    def buildSpecificEnvironment(self):
        self.environment = makeVectorField(self.rows, self.columns, self.randomNum, 5)
    #add air disturbance(vector forces acting on the drone)
    #the disturbance function is used to send the conditions to actuallyMove() function so it can add it to the intended move and get the actual move that will happen
    def disturbance(self,intended):
        randomvar = (self.randomNum.random() * 2 - 1) * self.movementrandomness  + 1 #linear rescaling again for pos and neg
        #disturbcance will be increased as professor suggested, in some cases the snap back would cause the disturbane to not affect anything
        return self.environment[self.currentIndex] * self.disturbancestrength * randomvar
    

class Boat(Vehicle):
    color = "navy"
    background ="teal"
    type = "Boat"

    def buildSpecificEnvironment(self):
        #boat has 2 forces working agaisnt it
        water = makeVectorField(self.rows, self.columns, self.randomNum,9)
        wind = makeVectorField(self.rows, self.columns, self.randomNum,9)

        self.environment = combineFields(water, wind)
    #add air disturbance and water disturbance with the combined field of vectors
    def disturbance(self,intended):
        randomvar = (self.randomNum.random() * 2 - 1) * self.movementrandomness  + 1 #linear rescaling again for pos and neg
        #now disturbance can be increased and can be used for comparisons.py
        return self.environment[self.currentIndex] * self.disturbancestrength*randomvar

        
    #this creates a hex grid for the simulation and takes as input how many rows are needed and how many columns
def makeHexGrid(rows, cols):
    size = 1
    centers = []
    for row in range(rows):
        for col in range(cols):
            #the with of a hex is sqrt3 * size circumradius, then it gets shifted every other row by half
            x = np.sqrt(3) * (col + 0.5 *(row%2))
            #the distance between vertical hexs centers is 1.5 circumradi
            y=1.5*row
            centers.append([x,y])

    return np.array(centers)

#the movement will not be continous, it will be discrete so we need the vehicle to snap back to the closest center
def findClosestHexCenter(position, centers):
    distances = np.linalg.norm(centers - position, axis = 1)
    return np.argmin(distances)


def blurFunction(field,blur):
  #the terrain gets smooth through a gaussian blur so that the terrain is more cohessive and actually is an average of the terrain around it
    smooth = cv2.GaussianBlur(field,(blur,blur),0)
    return smooth
    
#makes it so the highest point is 1 and the lowest is 0 so each grid has the same scale
def normalizeFunction(smooth):
    return (smooth - smooth.min())/(smooth.max()-smooth.min())


#keeping the blur the same for all iterations but this can be changed later on BUT IT HAS TO BE AN ODD NUMBER BECAUSE THE BLUR NEEDS A CENTER
def makeField(rows, cols, randomNum):
    #creates a 2d array with cols as columns and rows as rows filled with random numbers from 0 to 1 
    noise = randomNum.random((rows,cols)).astype(np.float32)
    return noise

#this function is for the rover, the scalar field determines the height of the terrain
def makeScalarField(rows, cols, randomNum, blur=5):
    #creates a 2d array with cols as columns and rows as rows filled with random numbers from 0 to 1 
    noise = makeField(rows,cols,randomNum)
    #the terrain gets smooth through a gaussian blur so that the terrain is more cohessive and actually is an average of the terrain around it
    smooth = blurFunction(noise, blur)
    #makes it so the highest point is 1 and the lowest is 0 so each grid has the same scale
    smooth = normalizeFunction(smooth)
    #turns the table into a list in the same order as makeHexGrid() function
    return smooth.flatten()

def makeVectorField(rows, cols, randomNum, blur=5):
    xcomponentspos = makeField(rows,cols,randomNum)
    ycomponentspos = makeField(rows,cols,randomNum)
    #deleted the convert to angle stuff to implement professor's recommendation of using x and y components instead of angles
    #the makescalar function only has positive values from 0-1 so that means only north and east 
    #did this so that there can be negative values as well
    xcomponents = xcomponentspos * randomNum.choice([-1,1],size=(rows , cols))
    ycomponents = ycomponentspos *  randomNum.choice([-1,1],size=(rows , cols))
    x = blurFunction(xcomponents, blur)
    y = blurFunction(ycomponents, blur)
    #normalize function does from 0-1 but we need negatives
    # linearly rescale [0,1] = 1 range [-1, 1] = 2 range y=2/1 + b  y to be -1 when it is originally 0  -1= 0*2 +b b = -1
    x= normalizeFunction(x) *2-1
    y = normalizeFunction(y) *2-1
    x= x.flatten()
    y = y.flatten()
    #return 2d stack with columns so 1st column is the xs and 2nd is the ys
    return np.stack([x,y], axis= 1)


#the boat faces both water and air conditions so both the fields get combined
def combineFields(fieldWater,fieldWind):
    #the wind has a weight of .5 because it moves the boat less than water does
    finalField = fieldWater + (fieldWind * 0.5)

    return finalField
    
#this function picks the end goal and the start point for all the vehicles
def pickStartAndGoal(centers,rows,cols, randomNum):
    #the distance has to be at least third of the length of the either the column or row depending on which is longer to keep the difficulty somewhat similar amongst simulations
    minDistance = max(rows,cols)/3
    #pick a random start 
    start = randomNum.choice(len(centers))
    #get the distance between the start all the other hexes
    distances = np.linalg.norm(centers- centers[start], axis =1)/np.sqrt(3)
    #get all the hexes that are far enough in a list 
    possibleGoals = np.where(distances >= minDistance)[0]
    #get the goal randomly
    goal = randomNum.choice(possibleGoals)
    return int(start), int(goal)

#MODIFIED SIMULATION FUNCTIONS TO DO PROFESSOR'S ADVICE
#SHOW WHAT THE AGENT IS DOING
#simulations for demo to call of each kind of vehicle
def SimulationDrone(drone, agent):
    while not drone.gameOver():
        agentMove = agent.getMove(drone)
        drone.actuallyMove(agentMove)
        drone.showWorld()
    
def SimulationBoat(boat, agent):
    while not boat.gameOver():
        agentMove = agent.getMove(boat)
        boat.actuallyMove(agentMove)
        boat.showWorld()

def SimulationRover(rover, agent):
    while not rover.gameOver():
        agentMove = agent.getMove(rover)
        rover.actuallyMove(agentMove)
        rover.showWorld()
