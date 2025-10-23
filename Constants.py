directions = [North, West, South, East]

oppositeDirections = {
	North: South,
	South: North,
	East: West,
	West: East,
	None: None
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

directionMoves = {
	North: (0, 1),
	South: (0, -1),
	East: (1, 0),
	West: (-1, 0)
}