# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"

        if successorGameState.isWin():
            return float("inf")
        if successorGameState.isLose():
            return float("-inf")

        score = 0
        pacmanPos = newPos

        foodList = newFood.asList()
        if len(foodList) > 0:
            distancesToFood = [manhattanDistance(pacmanPos, food) for food in foodList]
            minFoodDistance = min(distancesToFood)
            score += 1.0 / (minFoodDistance + 1)

        for ghostState in newGhostStates:
            ghostPos = ghostState.getPosition()
            distToGhost = manhattanDistance(pacmanPos, ghostPos)

            if ghostState.scaredTimer == 0:

                if distToGhost <= 1:
                    score -= 100
                else:
                    score -= 2.0 / (distToGhost + 1)
            else:

                score += 2.0 / (distToGhost + 1)

        if action == Directions.STOP:
            score -= 5

        #return score

        return successorGameState.getScore()+score

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"

        def minimax(state:GameState, agentIndex, depth):

            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)

            numAgents = state.getNumAgents()


            if agentIndex == 0:
                bestValue = float("-inf")
                for action in state.getLegalActions(agentIndex):
                    successor = state.generateSuccessor(agentIndex, action)
                    value = minimax(successor, 1, depth)
                    bestValue = max(bestValue, value)
                return bestValue


            else:
                bestValue = float("inf")
                nextAgent = agentIndex + 1


                if nextAgent == numAgents:
                    nextAgent = 0
                    nextDepth = depth + 1
                else:
                    nextDepth = depth

                for action in state.getLegalActions(agentIndex):
                    successor = state.generateSuccessor(agentIndex, action)
                    value = minimax(successor, nextAgent, nextDepth)
                    bestValue = min(bestValue, value)
                return bestValue


        bestScore = float("-inf")
        bestAction = None

        for action in gameState.getLegalActions(0):
            successor = gameState.generateSuccessor(0, action)
            value = minimax(successor, 1, 0)

            if value > bestScore:
                bestScore = value
                bestAction = action

        return bestAction
        #util.raiseNotDefined()

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        "*** YOUR CODE HERE ***"
        alpha = float("-inf")
        beta = float("inf")

        value, action = self.maximize(gameState, alpha, beta, 0, 0)
        return action


    def alphabeta_pruning(self, state:GameState, alpha, beta, agentIndex, depth):

        if depth == self.depth or state.isWin() or state.isLose():
            return self.evaluationFunction(state)

        if agentIndex == 0:
            value, _ = self.maximize(state, alpha, beta, agentIndex, depth)
            return value
        else:
            value, _ = self.minimize(state, alpha, beta, agentIndex, depth)
            return value

    def maximize(self, state:GameState, alpha, beta, agentIndex, depth):

        bestValue = float("-inf")
        bestAction = None

        legalMoves = state.getLegalActions(agentIndex)
        numAgents = state.getNumAgents()

        for action in legalMoves:
            successor = state.generateSuccessor(agentIndex, action)

            nextAgent = agentIndex + 1
            nextDepth = depth
            if nextAgent == numAgents:
                nextAgent = 0
                nextDepth = depth + 1

            value = self.alphabeta_pruning(successor, alpha, beta, nextAgent, nextDepth)

            if value > bestValue:
                bestValue = value
                bestAction = action

            if bestValue > beta:
                return bestValue, bestAction

            alpha = max(alpha, bestValue)

        return bestValue, bestAction


    def minimize(self, state:GameState, alpha, beta, agentIndex, depth):
        bestValue = float("inf")
        bestAction = None

        legalMoves = state.getLegalActions(agentIndex)
        numAgents = state.getNumAgents()

        for action in legalMoves:
            successor = state.generateSuccessor(agentIndex, action)

            nextAgent = agentIndex + 1
            nextDepth = depth

            if nextAgent == numAgents:
                nextAgent = 0
                nextDepth = depth + 1

            value = self.alphabeta_pruning(successor, alpha, beta, nextAgent, nextDepth)

            if value < bestValue:
                bestValue = value
                bestAction = action

            if bestValue < alpha:
                return bestValue, bestAction

            beta = min(beta, bestValue)

        return bestValue, bestAction
        #util.raiseNotDefined()

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        util.raiseNotDefined()

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    "*** YOUR CODE HERE ***"
    util.raiseNotDefined()

# Abbreviation
better = betterEvaluationFunction
