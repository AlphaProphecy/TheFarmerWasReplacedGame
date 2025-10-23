from Constants import directionMoves, directionIndex, oppositeDirections, positiveAxis, axisIndex, negativeAxis

def stepPos(position, direction, worldSize):
	move(direction)
	dx, dy = directionMoves[direction]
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