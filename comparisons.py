'''
This file will contain code for performing your comparisons. It should perform (or have a setting that lets us perform) ***ALL*** your comparisons when run. 
We recommend adding the ability to run a subset of the comparisons for testing purposes (as illustrated below). 
'''
import problems as prb
import algorithms as alg
import demo as dem
import numpy as np
import csv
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
print("Press 0 in keyboard for to run all comparisons AND create csv for all result tables")
print("Press 1 in keyboard for to run all comparisons")
print("Press 2 in keyboard for Grid Size, Q-Learning vs Approximate Q-Learning")
print("Press 3 in keyboard for Feature Weights, Approximate Q-Learning")
print("Press 4 in keyboard for Environmental Randomness, Q-Learning vs Approximate Q-Learning")
print("Press 5 in keyboard for Training Budget Comparison, Q-Learning vs Approximate Q-Learning")


print("Please enter your answer:")
choice= int(input())

# def __init__(self, movementrandomness, rows=10, columns=10,seed=0, maxSteps=100,disturbancestrength=2):

def gridsizecomp(algorithm, movementrandomness, rows =5, columns =5, episodes=500):
    cumulativeRewardDrone = 0
    cumulativeRewardBoat = 0
    cumulativeRewardRover = 0

    for i in range(5):
      Drone = prb.Drone(movementrandomness, rows, columns,seed=i,maxSteps =100, disturbancestrength=2)
      Boat = prb.Boat(movementrandomness, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
      Rover = prb.Rover(movementrandomness, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
      if algorithm == dem.demoQlearning:
         alpha = .1
      else:
         alpha = 0.001
      demo = algorithm(Drone,episodes,.99,alpha,.9,.995,1, 0,0)
      droneReward = Drone.totalReward
      cumulativeRewardDrone = cumulativeRewardDrone + droneReward
      demo = algorithm(Boat,episodes,.99,alpha,.9,.995,1, 0,0)
      boatReward = Boat.totalReward
      cumulativeRewardBoat = cumulativeRewardBoat + boatReward
      demo = algorithm(Rover,episodes,.99,alpha,.9,.995,1, 0,0)
      roverReward = Rover.totalReward
      cumulativeRewardRover = cumulativeRewardRover + roverReward
    cumulativeRewardDrone = cumulativeRewardDrone/5
    cumulativeRewardBoat = cumulativeRewardBoat/5
    cumulativeRewardRover = cumulativeRewardRover/5
    print("Drone Reward " , algorithm.__name__,cumulativeRewardDrone)
    print("Boat Reward " ,  algorithm.__name__, cumulativeRewardBoat)
    print("Rover Reward " ,  algorithm.__name__,cumulativeRewardRover)

    gridsizetitle = str(rows) + "x" +str(columns)
    comparisontablegrid = [gridsizetitle,movementrandomness,cumulativeRewardDrone, cumulativeRewardBoat, cumulativeRewardRover]
    print(comparisontablegrid)
    return comparisontablegrid

def featureWeights(movementrandomness, rows =5,columns =5):
    droneAllWeights = np.zeros(10)#10 features numpy array initiated
    boatAllWeights = np.zeros(10)
    roverAllWeights = np.zeros(10)

    for i in range(5):
      Drone = prb.Drone(movementrandomness, rows, columns,seed=i,maxSteps =100, disturbancestrength=2)
      Boat = prb.Boat(movementrandomness, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
      Rover = prb.Rover(movementrandomness, rows, columns,seed=i, maxSteps =100, disturbancestrength=2)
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
    comparisontablefeatures = [["Drone",*droneAllWeights], ["Boat",*boatAllWeights], ["Rover",*roverAllWeights]]
    print(comparisontablefeatures)
    return comparisontablefeatures

def createcsv(results, headers, filename):
   with open(filename,"w",newline="") as file:
      writer = csv.writer(file)
      writer.writerow(headers)
      writer.writerows(results)
   


if choice == 0 or choice == 1:
    print("Running all comparisons:")
    print("Grid Size Comparison")

if choice == 0 or choice == 1 or choice ==2:
    print("Grid Size Comparison") 
    qlearning = dem.demoQlearning
    approxqlearning = dem.demoApproxQlearning
    allresults = []
    allqresults = []
    allaqresults = []
    qresults= gridsizecomp(qlearning,.2,5,5)
    allqresults.append(qresults)
    qresults =gridsizecomp(qlearning,.2,10,10)
    allqresults.append(qresults)
    qresults=gridsizecomp(qlearning,.2,20,20)
    allqresults.append(qresults)
    qresults=gridsizecomp(qlearning,.2,40,40)
    allqresults.append(qresults)

    aqresults=gridsizecomp(approxqlearning,.2,5,5)
    allaqresults.append(aqresults)
    aqresults=gridsizecomp(approxqlearning,.2,10,10)
    allaqresults.append(aqresults)
    aqresults=gridsizecomp(approxqlearning,.2,20,20)
    allaqresults.append(aqresults)
    aqresults=gridsizecomp(approxqlearning,.2,40,40)
    allaqresults.append(aqresults)

    allresults.append(allqresults)
    allresults.append(allaqresults)
    print(allresults)

if choice == 0 or choice == 1 or choice == 4:
  print("Randomness Comparison")  
  randomnesstable = []
  randomnessq = []
  randomnessaq = []
  randomnessaqfeatures = []
  qlearning = dem.demoQlearning
  approxqlearning = dem.demoApproxQlearning
  randomness = gridsizecomp(qlearning,0,10,10)
  randomnessq.append(randomness)
  randomness = gridsizecomp(qlearning,.2,10,10)
  randomnessq.append(randomness)
  randomness= gridsizecomp(qlearning,.5,10,10)
  randomnessq.append(randomness)

  randomness = gridsizecomp(approxqlearning,0,10,10)
  randomnessaq.append(randomness)
  randomness = gridsizecomp(approxqlearning,.2,10,10)
  randomnessaq.append(randomness)
  randomness = gridsizecomp(approxqlearning,.5,10,10)
  randomnessaq.append(randomness)

  randomness = featureWeights(.0,10,10)
  randomnessaqfeatures.append(randomness)
  randomness = featureWeights(.2,10,10)
  randomnessaqfeatures.append(randomness)
  randomness = featureWeights(.5,10,10)
  randomnessaqfeatures.append(randomness)

  randomnesstable.append(randomnessq)
  randomnesstable.append(randomnessaq)
  randomnesstable.append(randomnessaqfeatures)

  print(randomnesstable)

if choice == 0 or choice == 1 or choice ==3:
  print("Approximate Q-Learning Feature Weights")  
  weightResults = featureWeights(.2,10,10)
if choice ==5:
   
   headersbudg = ["Episodes","Grid Size","Randomness","Drone","Boat","Rover"]

if choice == 0 or choice == 1 or choice ==5:
    print("Budget Training Comparison") 
    qlearning = dem.demoQlearning
    approxqlearning = dem.demoApproxQlearning
    budgallresults = []
    budgallqresults = []
    budgallaqresults = []
    for ep in [10,50,100,200,500,5000]:
      budgqresults= gridsizecomp(qlearning,0,10,10,ep)
      budgallqresults.append([ep,*budgqresults])

    for ep in [10,50,100,200,500,5000]:
      budgqresults= gridsizecomp(qlearning,0,40,40,ep)
      budgallqresults.append([ep,*budgqresults])


    for ep in [10,50,100,200,500,5000]:
      budgaqresults= gridsizecomp(approxqlearning,0,10,10,ep)
      budgallaqresults.append([ep,*budgaqresults])

    for ep in [10,50,100,200,500,5000]:
      budgaqresults= gridsizecomp(approxqlearning,0,40,40,ep)
      budgallaqresults.append([ep,*budgaqresults])

    budgallresults.append(budgallqresults)
    budgallresults.append(budgallaqresults)


    print(budgallresults)
    #delete
if choice ==7:
    print("Budget Training Comparison") 
    approxqlearning = dem.demoApproxQlearning
    budgallresults = []
    budgallaqresults = []

    for ep in [10,50,100,200,500,5000]:
      budgaqresults= gridsizecomp(approxqlearning,0,40,40,ep)
      budgallaqresults.append([ep,*budgaqresults])

    budgallresults.append(budgallaqresults)


    print(budgallresults)
if choice ==2:
   headers = ["Grid Size","Randomness","Drone","Boat","Rover"]
   createcsv(allqresults,headers, "GridSizeQL.csv")
   createcsv(allaqresults,headers, "GridSizeAQL.csv")

if choice == 3:
   headersfeatrues = ["Vehicle","1. Bias","2. Goal Distance","3. Reaches","4. Nearest edge","5. Speed","6. Alignment with goal","7. Speed × closeness to goal","8. Speed × alignment","9. Speed × proximity to edge","10. Already visited"]
   
   createcsv(weightResults,headersfeatrues, "FeatureWeights.csv")


if choice == 4:
   headers = ["Grid Size","Randomness","Drone","Boat","Rover"]   
   headersfeatrues = ["Vehicle","1. Bias","2. Goal Distance","3. Reaches","4. Nearest edge","5. Speed","6. Alignment with goal","7. Speed × closeness to goal","8. Speed × alignment","9. Speed × proximity to edge","10. Already visited"]
   
   featuresrand0 = randomnessaqfeatures[0]
   featuresrand02 = randomnessaqfeatures[1]
   featuresrand05 =randomnessaqfeatures[2]

   createcsv(randomnessq,headers, "RandomnessQL.csv")
   createcsv(randomnessaq,headers, "RandomnessAQL.csv")
   createcsv(featuresrand0,headersfeatrues, "RandomnessFeaturesAQL0.csv")
   createcsv(featuresrand02,headersfeatrues, "RandomnessFeaturesAQL1.csv")
   createcsv(featuresrand05,headersfeatrues, "RandomnessFeaturesAQL2.csv")
   
if choice ==5:
   createcsv(budgallqresults,headersbudg,"BudgetCapComparisonQL.csv")
   createcsv(budgallaqresults,headersbudg,"BudgetCapComparisonAQL.csv")
   #delete
if choice ==7:
   headersbudg = ["Episodes","Grid Size","Randomness","Drone","Boat","Rover"]
   createcsv(budgallaqresults,headersbudg,"BudgetCapComparisonAQLdelete40x40.csv")
if choice  == 0:
   headers = ["Grid Size","Randomness","Drone","Boat","Rover"]
   createcsv(allqresults,headers, "GridSizeQL.csv")

   createcsv(allaqresults,headers, "GridSizeAQL.csv")

   headersfeatrues = ["Vehicle","1. Bias","2. Goal Distance","3. Reaches","4. Nearest edge","5. Speed","6. Alignment with goal","7. Speed × closeness to goal","8. Speed × alignment","9. Speed × proximity to edge","10. Already visited"]
   
   createcsv(weightResults,headersfeatrues, "FeatureWeights.csv")

   featuresrand0 = randomnessaqfeatures[0]
   featuresrand02 = randomnessaqfeatures[1]
   featuresrand05 =randomnessaqfeatures[2]

   createcsv(randomnessq,headers, "RandomnessQL.csv")
   createcsv(randomnessaq,headers, "RandomnessAQL.csv")
   createcsv(featuresrand0,headersfeatrues, "RandomnessFeaturesAQL0.csv")
   createcsv(featuresrand02,headersfeatrues, "RandomnessFeaturesAQL1.csv")
   createcsv(featuresrand05,headersfeatrues, "RandomnessFeaturesAQL2.csv")

   headersbudg = ["Episodes","Grid Size","Randomness","Drone","Boat","Rover"]

   createcsv(budgallqresults,headersbudg,"BudgetCapComparisonQL.csv")
   createcsv(budgallaqresults,headersbudg,"BudgetCapComparisonAQL.csv")


#capped learning comparison
