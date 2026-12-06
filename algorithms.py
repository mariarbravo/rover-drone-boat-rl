'''
This file will contain implementations of each algorithm/agent type.
'''
import random
import numpy as np

#added again for testing before the q learning or appql agents are done
class RandomAgent:
  def __str__(self):
    return "Random Agent"
  def getMove(self, problem):
    moves = problem.getLegalMoves()
    return moves[random.randrange(len(moves))]

#note, q learning algorithm is inspired on the textbook about Reinforcment Learning from the BARTO AND SUTTON Section 6.5 page 131 in my edition  
class QLearning:
  def __str__(self):
    return "Q-Learning Agent"
  
  def __init__(self, problem, epsilon = 0, alpha = 0, gamma = 0, epsdecay = 0, alpdecay = 0):
    self.alpha = alpha
    self.epsilon = epsilon
    self.gamma = gamma
    self.epsdecay = epsdecay
    self.alpdecay = alpdecay
    #initialize q values table Q(s,a) with 0s, satisfying the terminal state requirement 
    self.actions = problem.getLegalMoves()
    #state, 18 actions
    self.qtable = np.zeros((problem.getRows()*problem.getColumns(),len(self.actions)))

  
  # Q learning needs the followig variables:
  ''' a action -> actual move to take
      s state -> state that vehicle is before moving
      s' sprime -> next state after moving
      r reward -> reward gotten for move
      alpha
      gamma
      epsilon 

  '''

  def getMove(self, problem):
    #use epsilon here for this 
    #explore
    if random.random() < self.epsilon:
      return self.actions[random.randrange(len(self.actions))]
    #do the smart thing
    else:
      #get the highest score action for the state
      state = problem.getIndex()
      qvaluesforstate = self.qtable[state]
      highestqval = np.max(qvaluesforstate)
      #checks to see if there are other things numbers with the max tq value to use random tie breaker if it is the case
      maxindices = np.flatnonzero(highestqval == qvaluesforstate)
      return self.actions[random.choice(maxindices)]
    
       
       
   #Q(S,A) = Q(S,A)+alpha [R+γmaxa Q(Sprime,a) − Q(S,A)]
  def calculateQVal(self, R, SP, A, S, qsa, q):
    maxa = np.max(q[SP])
    return qsa + self.alpha * (R + self.gamma * maxa - qsa)

  def decayEpsilon(self):
    self.epsilon = self.epsilon * self.epsdecay


  def decayAlpha(self):
    self.alpha = self.alpha * self.alpdecay

#algorithm for every episode
#act randomly ε of the time
  def episode(self, problem, show =0,title ="default",steptime =0.00001,showtime =0.001):
    #initialize s
    state = problem.start
    while not problem.gameOver():
      #epsion greedy policy
      move = self.getMove(problem)
      problem.actuallyMove(move)
      if show == 1:
        problem.showWorld(title,steptime,showtime)
      #the possible actions are an angle and a speed but for q learning i need one int, so index will be used as the action number
      action = self.actions.index(move)
      #observe reward
      rewardForAction = problem.getReward()
      #observe s prime (next state), location after move
      sprime = problem.getIndex()
      #Q(S,A) = Q(S,A)+alpha [sR+γmaxa Q(Sprime,a) − Q(S,A)]
      qsa = self.qtable[state,action]
      self.qtable[state,action] = self.calculateQVal(rewardForAction, sprime, action, state, qsa, self.qtable)
      #S= SPRIME
      state = sprime

      
  def train(self, problem, numberofep= 0,show =0, steptime =0.0000001,showtime = 0.000001):
    for ep in range(numberofep):
      #reset the world before the next run
      problem.reset()
      self.episode(problem,show, " TRAINING", steptime, showtime)
      self.decayAlpha()
      self.decayEpsilon()

#features:
#1.
#2.
#3.
#4.
#5.
class ApproxQLearning:
  def __str__(self):
    return "Approximate Q-Learning Agent"
  def __init__(self, problem, numfeatures, epsilon = 0, alpha = 0, gamma = 0, epsdecay = 0, alpdecay = 0):
    self.alpha = alpha
    self.epsilon = epsilon
    self.gamma = gamma
    self.epsdecay = epsdecay
    self.alpdecay = alpdecay
   # self.features  = features gotten from problemm when i do that
    #initialize q values table Q(s,a) with 0s, satisfying the terminal state requirement 
    self.actions = problem.getLegalMoves()
    #add weights list
    self.weights = np.zeros(numfeatures)

  def getMove(self, problem):
    #use epsilon here for this 
    #explore
    if random.random() < self.epsilon:
      return self.actions[random.randrange(len(self.actions))]
    #do the smart thing
    else:
      #get the highest score action for the state
      state = problem.getIndex()
      qvaluesforstate = self.calculateALLQvals(problem,state)
      highestqval = np.max(qvaluesforstate)
      #checks to see if there are other things numbers with the max tq value to use random tie breaker if it is the case
      maxindices = np.flatnonzero(highestqval == qvaluesforstate)
      return self.actions[random.choice(maxindices)]
    
  #temporary table 
  def calculateQval (self, xsa):
    qval = np.dot(self.weights,xsa)
    return qval


  def calculateWeights(self, R, SP, S, qsa, maxa, xsa):
    #call xsa feature function when made
    self.weights =  self.weights + self.alpha * ((R + self.gamma * maxa - qsa) )* xsa
    return self.weights

  #calculate q values for all of the features temporarily, call once per action/state
  def calculateALLQvals(self,problem, state):
    qvals = []
    for action in self.actions:
      xsa = problem.getFeatures(state,action)
      qval = self.calculateQval(xsa)
      qvals.append(qval)

    return np.array(qvals)
  

  def decayEpsilon(self):
    self.epsilon = self.epsilon * self.epsdecay


  def decayAlpha(self):
    self.alpha = self.alpha * self.alpdecay

#algorithm for every episode
#act randomly ε of the time
  def episode(self, problem, show =0,title ="default",steptime =0.00001,showtime =0.001):
    #initialize s
    state = problem.start
    while not problem.gameOver():
      #epsion greedy policy
      move = self.getMove(problem)
      #calculate xsa
      xsa = problem.getFeatures(state,move)
      qsa = self.calculateQval(xsa)
      #calculate max state
      problem.actuallyMove(move)
      if show == 1:
        problem.showWorld(title,steptime,showtime)
      #the possible actions are an angle and a speed but for q learning i need one int, so index will be used as the action number
      #observe reward
      rewardForAction = problem.getReward()
      #observe s prime (next state), location after move
      sprime = problem.getIndex()
      #there is no more rewards once the game is over 
      if  problem.gameOver():
        maxa = 0
      else:
        maxa = np.max(self.calculateALLQvals(problem, sprime))
      self.weights = self.calculateWeights(rewardForAction, sprime, state, qsa,maxa, xsa)
      #S= SPRIME
      state = sprime
     

  def train(self, problem, numberofep= 0,show =0, steptime =0.0000001,showtime = 0.000001):
    for ep in range(numberofep):
      #reset the world before the next run
      problem.reset()
      self.episode(problem,show, " TRAINING", steptime, showtime)
      self.decayAlpha()
      self.decayEpsilon()
