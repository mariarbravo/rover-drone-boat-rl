import problems as prb
import algorithms as alg

'''
This file will contain the code needed to run a demonstration of your project. 

For the progress report, it should contain code that shows a brief demonstration of random agents attempting to solve each problem. 

For the final report, it should contain code that shows a brief demonstration of each algorithm attempting to solve each problem. 

In both cases, to make sure we can grade these all in time, please ensure that each demonstration is just long enough to show some
meaningful behavior. If your problem is chess playing, for example, you might show 5 moves from each player, where one player uses one 
algorithm and one player uses another. If your problem is snake, you might show game long enough for the player to eat two apples or die
(whichever comes first).
'''
#  def __init__(self, problem, epsilon = 0, alpha = 0, gamma = 0, epsdecay = 0, alpdecay = 0):

#demoGame = prb.SimulationDrone(prb.Drone(),alg.RandomAgent())
#demoGame = prb.SimulationBoat(prb.Boat(),alg.RandomAgent())
#demoGame = prb.SimulationRover(prb.Rover(),alg.RandomAgent())

def demoQlearning(vehicle, episodes,epsilon, alpha, gamma, epsdecay, alpdecay, showtrain,showfinal):
  agent = alg.QLearning(vehicle, epsilon, alpha, gamma, epsdecay, alpdecay)
  agent.train(vehicle, episodes,showtrain,.00000000000000001,.00000000000001)
  #reset the world(train already does that after each episode but after it is done trainig nothing does it for it so the last gane is over and the state is the terminal condition already)
  vehicle.reset()
  agent.epsilon =0
  agent.alpha =0 
  agent.episode(vehicle, showfinal," FINAL - Q-LEARNING",.01,2)
  #be able to access information about the demo implementation
  return agent

def demoApproxQlearning(vehicle, episodes,epsilon, alpha, gamma, epsdecay, alpdecay, showtrain,showfinal):
  agent = alg.ApproxQLearning(vehicle,10, epsilon, alpha, gamma, epsdecay, alpdecay)
  agent.train(vehicle, episodes,showtrain,.00000000000000001,.00000000000001)
  #reset the world(train already does that after each episode but after it is done trainig nothing does it for it so the last gane is over and the state is the terminal condition already)
  vehicle.reset()
  agent.epsilon =0
  agent.alpha = 0 
  agent.episode(vehicle, showfinal," FINAL - APPROX Q-LEARNING",.01,2)
  return agent

if __name__=="__main__":
  demo = demoQlearning(prb.Drone(.2),1,.99,.1,.9,.995,1, 1,1)
  demo = demoQlearning(prb.Drone(.2),500,.99,.1,.9,.995,1,0,1)
  demo = demoApproxQlearning(prb.Drone(.2),1,.99,.001,.9,.995,1, 1 ,1)
  demo = demoApproxQlearning(prb.Drone(.2),500,.99,.001,.9,.995,1,0,1)

  demo = demoQlearning(prb.Boat(.2),1,.99,.1,.9,.995,1, 1,1)
  demo = demoQlearning(prb.Boat(.2),500,.99,.1,.9,.995,1,0,1)
  demo = demoApproxQlearning(prb.Boat(.2),1,.99,.001,.9,.995,1, 1 ,1)
  demo = demoApproxQlearning(prb.Boat(.2),500,.99,.001,.9,.995,1,0,1)

  demo = demoQlearning(prb.Rover(.2),1,.99,.1,.9,.995,1, 1,1)
  demo = demoQlearning(prb.Rover(.2),500,.99,.1,.9,.995,1,0,1)
  demo = demoApproxQlearning(prb.Rover(.2),1,.99,.001,.9,.995,1, 1 ,1)
  demo = demoApproxQlearning(prb.Rover(.2),500,.99,.001,.9,.995,1,0,1)