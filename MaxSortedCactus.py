from Plants import plantCactus
from Constants import directions, oppositeDirections, directionAxis, directionIndex
from VectorMovement import moveTo, stepPos

state = {
	"worldSize": get_world_size(),
	"position": (0, 0),
	"index": 0,
}

def plantColumn(state):
	for i in range(state["worldSize"]):
		plantCactus(state)
		state["position"] = stepPos(state["position"], North, state["worldSize"])

def insertionSortDirection(direction, state):
	oppositeDirection = oppositeDirections[direction]
	for i in range(1, state["worldSize"]):
		state["position"] = stepPos(state["position"], direction, state["worldSize"])
		while measure(oppositeDirection) > measure() and state["position"][directionIndex[direction]] > 0:
			swap(oppositeDirection)
			state["position"] = stepPos(state["position"], oppositeDirection, state["worldSize"])

		## Move back to the right position
		if directionAxis[direction] == "x":
			targetPosition = (i, state["position"][1])
		else:
			targetPosition = (state["position"][0], i)
		state["position"] = moveTo(targetPosition, state["position"], state["worldSize"])
	return state

def droneLoop(direction, index, state, planted):
	state["index"] = index
	if not planted:
		plantColumn(state)
	state = insertionSortDirection(direction, state)

def mainLoop(state):
	while True:
		subDrones = []
		while state["position"][0] < state["worldSize"] - 1:
			def runDrone():
				droneLoop(North, state["position"][0], state, False)
			subDrones.append(spawn_drone(runDrone))
			state["position"] = stepPos(state["position"], East, state["worldSize"])
		droneLoop(North, state["position"][0], state, False)

		state["position"] = moveTo((0, 0), state["position"], state["worldSize"])

		for drone in subDrones:
			wait_for(drone)

		while state["position"][1] < state["worldSize"] - 1:
			def runDrone():
				droneLoop(East, state["position"][1], state, True)
			subDrones.append(spawn_drone(runDrone))
			state["position"] = stepPos(state["position"], North, state["worldSize"])
		droneLoop(East, state["position"][1], state, True)

		state["position"] = moveTo((0, 0), state["position"], state["worldSize"])
		for drone in subDrones:
			wait_for(drone)

		harvest()

clear()
change_hat(Hats.Wizard_Hat)

mainLoop(state)
