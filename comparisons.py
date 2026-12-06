'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run. 
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below). 
'''
import problems as prb
import algorithms as alg
import demo as dem
import numpy as np

'''compsToRun = [0]

if 0 in compsToRun: 
  winsZero=0
  winsOne=0
  draws=0
   
  for i in range(100):
    compGame = prb.Game(prb.TicTacToe(),alg.RandomAgent(),alg.RandomAgent(),False)
    outcome  = compGame.playGame()
    if outcome == 0:
      winsZero+=1
    if outcome == 1:
      winsOne+=1
    if outcome == -1:
      draws+=1  
      
  print(f"P0 Wins: {winsZero}\nP1 Wins: {winsOne}\nDraws: {draws}")  
  
'''
print("Select which comparisons to run")
print("Press 0 in keyboard for all")
print("Press 1 in keyboard for Grid Size, Q-Learning vs Approximate Q-Learning")
print("Press 2 in keyboard for Feature Weights, Approximate Q-Learning")
print("Press 3 in keyboard for Environmental Randomness, Q-Learning vs Approximate Q-Learning")
print("Press 4 to download a pdf with all the comparisons")

print("Please enter your answer:")
choice= int(input())

# def __init__(self, movementrandomness, rows=10, columns=10,seed=0, maxSteps=100,disturbancestrength=2):

def gridsizecomp(algorithm, rows =5, columns =5):
    cumulativeRewardDrone = 0
    cumulativeRewardBoat = 0
    cumulativeRewardRover = 0

    for i in range(5):
      Drone = prb.Drone(.2, rows, columns,seed=i,maxSteps =100, disturbancestrength=2)
      Boat = prb.Boat(.2, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
      Rover = prb.Rover(.2, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
      demo = algorithm(Drone,500,.99,.001,.9,.995,1, 0,0)
      droneReward = Drone.totalReward
      cumulativeRewardDrone = cumulativeRewardDrone + droneReward
      demo = algorithm(Boat,500,.99,.001,.9,.995,1, 0,0)
      boatReward = Boat.totalReward
      cumulativeRewardBoat = cumulativeRewardBoat + boatReward
      demo = algorithm(Rover,500,.99,.001,.9,.995,1, 0,0)
      roverReward = Rover.totalReward
      cumulativeRewardRover = cumulativeRewardRover + roverReward
    cumulativeRewardDrone = cumulativeRewardDrone/5
    cumulativeRewardBoat = cumulativeRewardBoat/5
    cumulativeRewardRover = cumulativeRewardRover/5
    print("Drone Reward " , algorithm.__name__,cumulativeRewardDrone)
    print("Boat Reward " ,  algorithm.__name__, cumulativeRewardBoat)
    print("Rover Reward " ,  algorithm.__name__,cumulativeRewardRover)

    gridsizetitle = str(rows) + "x" +str(columns)
    comparisontable = [gridsizetitle,cumulativeRewardDrone, cumulativeRewardBoat, cumulativeRewardRover]
    print(comparisontable)
    return comparisontable

def featureWeights(rows =5,columns =5):
    droneAllWeights = np.zeros(10)#10 features numpy array initiated
    boatAllWeights = np.zeros(10)
    roverAllWeights = np.zeros(10)

    for i in range(5):
      Drone = prb.Drone(.2, rows, columns,seed=i,maxSteps =100, disturbancestrength=2)
      Boat = prb.Boat(.2, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
      Rover = prb.Rover(.2, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
      approxqagent=dem.demoApproxQlearning
      demo = approxqagent(Drone,500,.99,.001,.9,.995,1, 0,0)
      droneWeights = demo.weights
      droneAllWeights  = droneAllWeights + droneWeights
      demo = approxqagent(Boat,500,.99,.001,.9,.995,1, 0,0)
      boatWeights = demo.weights
      boatAllWeights = boatAllWeights + boatWeights
      demo = approxqagent(Rover,500,.99,.001,.9,.995,1, 0,0)
      roverWeights = demo.weights
      roverAllWeights = roverAllWeights + roverWeights
    droneAllWeights = droneAllWeights/5
    boatAllWeights = boatAllWeights/5
    roverAllWeights = roverAllWeights/5
    print("Drone Reward " ,"Approximate Q-Learning ",droneAllWeights)
    print("Boat Reward " ,  "Approximate Q-Learning ", boatAllWeights)
    print("Rover Reward " , "Approximate Q-Learning ",roverAllWeights)

    gridsizetitle = str(rows) + "x" +str(columns)
    comparisontable = [gridsizetitle,droneAllWeights, boatAllWeights, roverAllWeights]
    print(comparisontable)
    return comparisontable

if choice == 0:
    print("Running all comparisons:")
    print("Grid Size Comparison")

if choice == 1:
    print("Grid Size Comparison")
    qlearning = dem.demoQlearning
    approxqlearning = dem.demoApproxQlearning
    allresults = []
    allqresults = []
    allaqresults = []
    qresults= gridsizecomp(qlearning,5,5)
    allqresults.append(qresults)
    qresults =gridsizecomp(qlearning,10,10)
    allqresults.append(qresults)
    qresults=gridsizecomp(qlearning,20,20)
    allqresults.append(qresults)
    aqresults=gridsizecomp(approxqlearning,5,5)
    allaqresults.append(aqresults)
    aqresults=gridsizecomp(approxqlearning,10,10)
    allaqresults.append(aqresults)
    aqresults=gridsizecomp(approxqlearning,20,20)
    allaqresults.append(aqresults)

    allresults.append(allqresults)
    allresults.append(allaqresults)
    print(allresults)

if choice ==2:
  featureWeights(10,10)

