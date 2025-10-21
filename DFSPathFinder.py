
directions = [North, West, South, East]
oppositeDirections = {
	North: South,
	South: North,
	East: West,
	West: East,
	None: None
}

def moveNorth(pos):
	return (pos[0], pos[1] + 1)

def moveSouth(pos):
	return (pos[0], pos[1] - 1)

def moveEast(pos):
	return (pos[0] + 1, pos[1])

def moveWest(pos):
	return (pos[0] - 1, pos[1])

directionMoves = {
	North: moveNorth,
	South: moveSouth,
	East: moveEast,
	West: moveWest
}

def distance(start, end):
	return abs(start[0] - end[0]) + abs(start[1] - end[1])

def getBestDirection(position, goal, options=directions):
	bestDirection = None
	bestDistance = None
	for direction in options:
		newPosition = directionMoves[direction](position)
		newDistance = distance(newPosition, goal)
		if bestDistance == None or newDistance < bestDistance:
			bestDistance = newDistance
			bestDirection = direction
	return bestDirection


def createNode(position, currentDirection, pathCost):
	neighbours = {}
	oppositeDirection = oppositeDirections[currentDirection]
	for dir in directions:
		if dir == oppositeDirection:
			neighbours[dir] = pathCost
			continue
		if can_move(dir):
			neighbours[dir] = None
	return {
		"position": position,
		"neighbours": neighbours,
		"pathCost": pathCost,
		"parentDirection": oppositeDirection
	}

def getAvaiableMoves():
	moves = []
	for direction in directions:
		if can_move(direction):
			moves.append(direction)
	return moves

def traverseTillNextJunction(node, direction, origin):
	pathCost = 1
	move(direction)
	availableMoves = getAvaiableMoves()
	while len(availableMoves) == 2 and origin != (get_pos_x(), get_pos_y()):
		for dir in availableMoves:
			if dir != oppositeDirections[direction]:
				direction = dir
				break
		move(direction)
		pathCost += 1
		availableMoves = getAvaiableMoves()
	return (pathCost, direction, (get_pos_x(), get_pos_y()))

def dfs_pathfinder():
	x = get_pos_x()
	y = get_pos_y()
	position = (x, y)
	origin = position

	(treasureX, treasureY) = measure()
	goal = (treasureX, treasureY)

	solution = []
	solutionNodes = [createNode(position, None, 0)]
	nodes = {position: solutionNodes[0]}

	while position != goal:
		#quick_print(nodes)
		#quick_print(position, get_pos_x(), get_pos_y())
		currentNode = nodes[position]
		availableDirections = []
		for direction in currentNode["neighbours"]:
			if currentNode["neighbours"][direction] == None:
				availableDirections.append(direction)

		if len(availableDirections) == 0:
			# Backtrack
			if len(solution) == 0 or len(solutionNodes) == 0:
				quick_print("No path found")
				break
			solution.pop()
			lastNode = solutionNodes.pop()
			(_p, _d, position) = traverseTillNextJunction(currentNode, lastNode["parentDirection"], origin)
			continue

		currentDirection = getBestDirection(position, goal, availableDirections)
		if currentDirection == None:
			quick_print("No path found")
			break
		solution.append(currentDirection)

		(pathCost, finalDirection, endPosition) = traverseTillNextJunction(currentNode, currentDirection, origin)
		#quick_print(endPosition)
		currentNode["neighbours"][currentDirection] = pathCost
		if not (endPosition in nodes):
			nodes[endPosition] = createNode(endPosition, finalDirection, currentNode["pathCost"] + pathCost)
		solutionNodes.append(nodes[endPosition])
		position = endPosition
	harvest()
	#quick_print("Path found")
	#quick_print("")
	return solution




