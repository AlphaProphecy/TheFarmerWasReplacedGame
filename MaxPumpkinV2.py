from Plants import plantPumpkin, plantWaitPumpkin

state = {
	"worldSize": get_world_size(),
	"x": 0,
	"y": 0,
	"waterThreshold": 0.8,
	"waterAmountThreshold": 30,
	"unknownMap": {},
	"waitThreshold": 5,
}

clear()
change_hat(Hats.Wizard_Hat)

def processColumn(state):
	loop = 0
	while True:
		if loop == 0:
			plantPumpkin(state)
			state["unknownMap"][(state["x"], state["y"])] = True
		else:
			if get_entity_type() == Entities.Pumpkin:
				if (state["x"], state["y"]) in state["unknownMap"]:
					state["unknownMap"].pop((state["x"], state["y"]))
			else:
				if loop > 1 and len(state["unknownMap"]) < state["waitThreshold"]:
					plantWaitPumpkin(state)
					if (state["x"], state["y"]) in state["unknownMap"]:
						state["unknownMap"].pop((state["x"], state["y"]))
				else:
					plantPumpkin(state)
					state["unknownMap"][(state["x"], state["y"])] = True


		if loop > 1 and len(state["unknownMap"]) == 0:
			return True

		if state["y"] == state["worldSize"] - 1:
			loop += 1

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