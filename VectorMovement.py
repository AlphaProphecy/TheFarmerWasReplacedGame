from Constants import directionVectors, directionIndex, oppositeDirections, positiveAxis, axisIndex, negativeAxis, directions

def stepPos(position, direction, worldSize):
	move(direction)
	dx, dy = directionVectors[direction]
	return  ((position[0] + dx) % worldSize, (position[1] + dy) % worldSize)

def linearMoveTo(axis, startPosition, endPosition, worldSize):
	pIndex = axisIndex[axis]
	if endPosition[pIndex] - startPosition[pIndex] < worldSize / 2:
		direction = positiveAxis[axis]
	else:
		direction = negativeAxis[axis]
	position = startPosition
	while position != endPosition:
		position = stepPos(position, direction, worldSize)
	return position

def moveTo(targetPosition, currentPosition, worldSize):
	currentPosition = linearMoveTo("x", currentPosition, (targetPosition[0], currentPosition[1]), worldSize)
	return linearMoveTo("y", currentPosition, targetPosition, worldSize)

def positionInBounds(position, worldSize):
	return 0 <= position[0] < worldSize and 0 <= position[1] < worldSize

def moveNorth(pos):
	return (pos[0], pos[1] + 1)

def moveSouth(pos):
	return (pos[0], pos[1] - 1)

def moveEast(pos):
	return (pos[0] + 1, pos[1])

def moveWest(pos):
	return (pos[0] - 1, pos[1])

def moveNone(pos):
	return pos

directionMoves = {
	North: moveNorth,
	South: moveSouth,
	East: moveEast,
	West: moveWest,
	None: moveNone
}

def moveNorthWrap(pos, worldSize=get_world_size()):
	return (pos[0], (pos[1] + 1) % worldSize)

def moveSouthWrap(pos, worldSize=get_world_size()):
	return (pos[0], (pos[1] - 1) % worldSize)

def moveEastWrap(pos, worldSize=get_world_size()):
	return ((pos[0] + 1) % worldSize, pos[1])

def moveWestWrap(pos, worldSize=get_world_size()):
	return ((pos[0] - 1) % worldSize, pos[1])

directionMovesWrap = {
	North: moveNorthWrap,
	South: moveSouthWrap,
	East: moveEastWrap,
	West: moveWestWrap
}

def distanceSquared(start, end):
	return (abs(start[0] - end[0]) ** 2) + (abs(start[1] - end[1]) ** 2)

def getBestDirection(position, goal, options=directions):
	bestDirection = None
	bestDistance = None

	for direction in options:
		newPosition = directionMoves[direction](position)
		newDistance = distanceSquared(newPosition, goal)

		if bestDistance == None or newDistance < bestDistance:
			bestDistance = newDistance
			bestDirection = direction
	return bestDirection