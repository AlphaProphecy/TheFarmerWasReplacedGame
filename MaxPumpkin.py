from Plants import plantPumpkin

state = {
	"worldSize": get_world_size(),
	"currentEntity": None,
	"x": 0,
	"y": 0,
	"deadPumpkinFound": False,
	"currentEntityType": None,
	"waterThreshold": 0.8,
	"waterAmountThreshold": 30
}

clear()
change_hat(Hats.Wizard_Hat)

def processColumn(state):
	firstLoop = True
	while True:
		if firstLoop:
			plantPumpkin(state)
		else:
			if get_entity_type() == Entities.Dead_Pumpkin:
				state["deadPumpkinFound"] = True
				plantPumpkin(state)

		if state["y"] == state["worldSize"] - 1:
			if not firstLoop and not state["deadPumpkinFound"]:
				return True
			firstLoop = False
			state["deadPumpkinFound"] = False

		state["y"] = (state["y"] + 1) % state["worldSize"]
		move(North)

def mainLoop(state):
	while True:
		subDrones = []
		while state["x"] < state["worldSize"] - 1:
			def runColumn():
				return processColumn(state)
			subDrones.append(spawn_drone(runColumn))
			move(East)
			state["x"] = (state["x"] + 1) % state["worldSize"]
		processColumn(state)
		for drone in subDrones:
			wait_for(drone)
		harvest()
		move(East)
		move(North)
		state["x"] = (state["x"] + 1) % state["worldSize"]
		state["y"] = (state["y"] + 1) % state["worldSize"]

mainLoop(state)