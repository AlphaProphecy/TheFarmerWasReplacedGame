directions = [North, West, South, East]

oppositeDirections = {
	North: South,
	South: North,
	East: West,
	West: East,
	None: None
}

availableMovesPrevDirection = {
	North: [North, East, West],
	South: [South, East, West],
	East: [East, North, South],
	West: [West, North, South],
	None: directions
}

directionAxis = {
	North: "y",
	South: "y",
	East: "x",
	West: "x"
}

positiveAxis = {
	"y": North,
	"x": East
}

negativeAxis = {
	"y": South,
	"x": West
}

axisIndex = {
	"x": 0,
	"y": 1
}

directionIndex = {
	North: 1,
	South: 1,
	East: 0,
	West: 0
}

directionVectors = {
	North: (0, 1),
	South: (0, -1),
	East: (1, 0),
	West: (-1, 0)
}