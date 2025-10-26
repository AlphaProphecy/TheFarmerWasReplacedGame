from GenMaxMaze import generate_max_maze, generate_new_max_maze

directions = [North, West, South, East]
oppositeDirections = {
	North: South,
	South: North,
	East: West,
	West: East,
	None: None
}

attemptLimit = 100
hardAttemptLimit = 500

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

def dfs_spawn(solutionCount=0, currentDirection=None, nodes=None, solution=None, solutionNodes=None, origin=None, originalGoal=None):
	x = get_pos_x()
	y = get_pos_y()
	position = (x, y)
	if origin == None:
		origin = position

	treasure = measure()

	if treasure == None:
		return None

	(treasureX, treasureY) = treasure

	goal = (treasureX, treasureY)

	if solution == None:
		solution = []
	if solutionNodes == None:
		solutionNodes = [createNode(position, None, 0)]
	if nodes == None:
		nodes = {position: solutionNodes[0]}

	currentNode = nodes[position]

	while position != goal:

		if currentDirection != None:
			(pathCost, finalDirection, endPosition) = traverseTillNextJunction(currentNode, currentDirection, origin)
			currentNode["neighbours"][currentDirection] = pathCost
			if not (endPosition in nodes):
				nodes[endPosition] = createNode(endPosition, finalDirection, currentNode["pathCost"] + pathCost)

			solutionNodes.append(nodes[endPosition])
			position = endPosition
			if position == goal:
				break

		currentNode = nodes[position]

		availableDirections = []
		for direction in currentNode["neighbours"]:
			if currentNode["neighbours"][direction] == None:
				availableDirections.append(direction)

		if len(availableDirections) == 0:
			return None

		currentDirection = availableDirections.pop()
		for direction in availableDirections:
			def sub_func():
				dfs_spawn(solutionCount, direction, nodes, solution, solutionNodes, origin, originalGoal)
			attempts = 0
			while (spawn_drone(sub_func) == None and attemptLimit < hardAttemptLimit and (originalGoal == goal or attempts < attemptLimit)):
				treasure = measure()
				if treasure != goal: # Goal has changed, abort
					return None
				attempts += 1

		treasure = measure()
		if treasure == None:
			return None
		elif treasure != goal:
			solution = []
			solutionNodes = [createNode(position, None, 0)]
			nodes = {position: solutionNodes[0]}
			origin = position

	quick_print("solution count", solutionCount)
	if solutionCount > 300:
		harvest()
		def new():
			generate_new_max_maze()
			dfs_spawn()
	else:
		def new():
			generate_max_maze()
			dfs_spawn(solutionCount + 1)

	while (spawn_drone(new) == None):
		pass





