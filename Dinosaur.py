from Constants import axisIndex, negativeAxis, positiveAxis, directions, availableMovesPrevDirection, oppositeDirections, directionVectors
from VectorMovement import directionMoves, getBestDirection, positionInBounds
from ArrayFunctions import copyDictionary, copyList

def stepPos(position, direction, worldSize):
	dx, dy = directionVectors[direction]
	return  ((position[0] + dx) % worldSize, (position[1] + dy) % worldSize)

set_world_size(10)
state = {
	"worldSize": get_world_size(),
	"position": (0, 0),
}

def getAvailableMoves(position, tailPiecesMap, directions=directions):
	moves = []
	for direction in directions:
		newPosition = directionMoves[direction](position)
		if positionInBounds(newPosition, state["worldSize"]) and newPosition not in tailPiecesMap:
			moves.append(direction)
	return moves

def getAvailableMovesFromNode(node, tailPiecesMap):
	moves = []
	for direction in node["neighbours"]:
		if direction == None:
			moves.append(direction)

	return getAvailableMoves(node["position"], tailPiecesMap, moves)


def createNode(position, availableMoves, cost, parentDirection, tailPieces, tailPiecesMap):
	neighbours = {}

	for dir in availableMoves:
		if dir == oppositeDirections[parentDirection]:
			neighbours[dir] = cost
		else:
			neighbours[dir] = None

	return {
		"position": position,
		"cost": cost,
		"parent": oppositeDirections[parentDirection],
		"neighbours": neighbours,
		"tailPieces": copyList(tailPieces),
		"tailPiecesMap": copyDictionary(tailPiecesMap)
	}

#
def dfsPathFind(startPosition, goalPosition, currentDirection, tailPieces, tailPiecesMap):
	solution = []
	nodes = {}
	position = startPosition
	quick_print("Starting DFS from", startPosition, "to", goalPosition)
	while position != goalPosition:
		newPosition = position not in nodes
		solutionLength = len(solution)
		if newPosition:
			availableDirections = getAvailableMoves(position, tailPiecesMap, availableMovesPrevDirection[currentDirection])
		else:
			availableDirections = getAvailableMovesFromNode(nodes[position], tailPiecesMap)

		if newPosition:
			nodes[position] = createNode(position, availableDirections, solutionLength, currentDirection, tailPieces, tailPiecesMap)
		else:
			if nodes[position]["cost"] > solutionLength:
				nodes[position]["cost"] = solutionLength
				nodes[position]["parent"] = oppositeDirections[currentDirection]
				nodes[position]["tailPieces"] = tailPieces
				nodes[position]["tailPiecesMap"] = tailPiecesMap

		if len(availableDirections) == 0:
			quick_print("No available moves from", position, solution, "current direction:", currentDirection)
			# Backtrack
			if len(solution) == 0:
				quick_print("No path found")
				return None
			# Penalize this direction so we dont try it again probably a better way to do this?
			retDir = oppositeDirections[solution.pop()]

			position = directionMoves[retDir](position)
			nodes[position]["neighbours"][oppositeDirections[retDir]] = 999
			currentDirection = None
			if not retDir == None:
				tailPieces = nodes[position]["tailPieces"]
				tailPiecesMap = nodes[position]["tailPiecesMap"]
			continue

		currentDirection = getBestDirection(position, goalPosition, availableDirections)
		nodes[position]["neighbours"][currentDirection] = solutionLength + 1
		if currentDirection == None:
			quick_print("No path found")
			return None

		solution.append(currentDirection)
		tailPieces.append(position)
		tailPiecesMap[position] = True
		tailEnd = tailPieces.pop(0)
		tailPiecesMap.pop(tailEnd)
		position = directionMoves[currentDirection](position)

		#quick_print("At position:", position, "chosen direction:", currentDirection, "available:", availableDirections)
	return solution

def solveDino(state):
	change_hat(Hats.Dinosaur_Hat)
	tailPieces = []
	tailPiecesMap = {}
	applesEaten = 1
	currentDirection = None
	while True:
		canMove = False
		for direction in directions:
			if can_move(direction):
				canMove = True
				break
		# If we cant move we must have filled the screen with our tail
		if not canMove:
			change_hat(Hats.Wizard_Hat)
			quick_print("Completed the game!")
			return

		nextApplePosition = measure()
		if nextApplePosition == None:
			quick_print("No apple found, something is wrong!")
			return
		path = dfsPathFind(state["position"], nextApplePosition, currentDirection, copyList(tailPieces), copyDictionary(tailPiecesMap))

		if path == None:
			quick_print("No path to apple found, something is wrong!")
			return
		quick_print("Path to apple at", nextApplePosition, "found:", path)
		while len(path) > 0:
			nextMove = path.pop(0)
			if (not move(nextMove)):
				quick_print("Failed to move in direction:", nextMove)
				return
			tailPieces.append(state["position"])
			tailPiecesMap[state["position"]] = True

			if len(tailPieces) > applesEaten:
				tailEnd = tailPieces.pop(0)
				tailPiecesMap.pop(tailEnd)

			state["position"] = stepPos(state["position"], nextMove, state["worldSize"])
			currentDirection = nextMove
		applesEaten += 1

clear()
solveDino(state)

t = 1