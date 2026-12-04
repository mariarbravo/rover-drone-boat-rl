'''
This file will contain implementations of each algorithm/agent type.
'''
import random
#added again for testing before the q learning or appql agents are done
class RandomAgent:
  def __str__(self):
    return "Random Agent"
  def getMove(self, problem):
    moves = problem.getLegalMoves()
    return moves[random.randrange(len(moves))]
  
class QLearning:
  def __str__(self):
    return "Q-Learning Agent"
  
  def __init__(self, epsilon = 0, alpha = 0, gamma = 0, epsdecay = 0, alpdecay = 0):
    self.alpha = alpha
    self.epsilon = epsilon
    self.gamma = gamma
    self.epsdecay = epsdecay
    self.alpdecay = alpdecay

  
  # Q learning needs the followig variables:
  ''' a action -> actual move to take
      s state -> state that vehicle is before moving
      s' sprime -> next state after moving
      r reward -> reward gotten for move
      alpha
      gamma
      epsilon ?

  '''
  def getMove(self, problem):
    actions = problem.getLegalMoves()
    #use epsilon here for this 
#return moves[random.randrange(len(moves))]
  
  def calculateQVal(self, problem):
    actions = problem.getLegalMoves()
    state = problem.currentIndex
    # location after moving
    # sprime = problem.currentIndex
    # reward = problem.rewar

  #def decayEpsilon(self):

#def decayAlpha(self):

  

''' LATER ON PART
class ApproxQLearning:
  def __str__(self):
    return "Approximate Q-Learning Agent"
  def getMove(self, problem):
    moves = problem.getLegalMoves()
    return moves[random.randrange(len(moves))]
    '''