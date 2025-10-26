from Actions import *
from Soil import *
from Plants import *

state = {
	"size": get_world_size(),
	"state": 0,
	"waterThreshold": 0.8,
	"waterAmountThreshold": 100,
	"powerThreshold": 15,
	"sunflowerPetalThreshold": 13,
	"fertilizerThreshold": 20,
	"sunflowers": {},
	"firstLoop": True,
	"infectedMap": {},
	"weirdSubstanceThreshold": 1000,
	"x": 0,
	"y": 0,
	"pumpkinSize": 0,
	"pumpkinState": 0,
	"foundDeadPumpkin": False,
}
tileTime = 650

processMap = {
	#0: plantCarrot,
	0: plantWood,
	1: plantWood,
	2: plantSunflower,
	3: plantWood,
	#3: makeGrassland,
}

processMod = len(processMap)

clear()
change_hat(Hats.Wizard_Hat)

def getMaxOrNonePwr(state):
	max = 0
	for i in state["sunflowers"]:
		c = state["sunflowers"][i]
		if c == None:
			return None
		if c > max:
			max = c
	return max

def maybeSetPwr(state, x, y, pwr):
	state["sunflowers"][(x, y)] = pwr

def maybeRemove(state, x, y):
	quick_print(x, y, get_pos_x(), get_pos_y(), state)
	state["sunflowers"].pop((x, y))

def belowPowerThreshold(state):
	return num_items(Items.Power) <= state["powerThreshold"]

def tryHarvest(state):
	if not can_harvest():
		return False
	if get_entity_type() != Entities.Sunflower:
		if num_items(Items.Weird_Substance) > state["weirdSubstanceThreshold"]:
			cureInfected(state)
		harvest()
		return True
	pwr = measure()
	if pwr != None and (pwr > state["sunflowerPetalThreshold"] or belowPowerThreshold(state)):
		cureInfected(state)
		harvest()
		return True
	return False

def toggleInfected(x, y):
	global state
	if (x, y) in state["infectedMap"]:
		state["infectedMap"].pop((x, y))
	else:
		state["infectedMap"][(x, y)] = None

def curryToggleInfected(x, y):
	def toggle():
		toggleInfected(x, y)
	return toggle


def createToggleInfectedAndNeighbors(state, x, y):
	actions = [curryToggleInfected(x, y)]
	limit = state["size"] - 1
	if x > 0:
		actions.append(curryToggleInfected(x - 1, y))
	if x < limit:
		actions.append(curryToggleInfected(x + 1, y))
	if y > 0:
		actions.append(curryToggleInfected(x, y - 1))
	if y < limit:
		actions.append(curryToggleInfected(x, y + 1))
	return actions

def cureInfected(state):
	if not (num_items(Items.Weird_Substance) > 0 and (state["x"], state["y"]) in state["infectedMap"]):
		return
	use_item(Items.Weird_Substance)
	actions = createToggleInfectedAndNeighbors(state, state["x"], state["y"])
	for toggleInfected in actions:
		toggleInfected()
	return

def tryFertilize(state, process):
	actions = createToggleInfectedAndNeighbors(state, state["x"], state["y"])
	while num_items(Items.Fertilizer) > state["fertilizerThreshold"] and (get_entity_type() != Entities.Sunflower or belowPowerThreshold(state)) and get_entity_type() != Entities.Bush:
		use_item(Items.Fertilizer)
		for action in actions:
			action()
		if tryHarvest(state):
			process(state)
			break

def farm(state):
	vTime = get_tick_count()
	while True:
		inPumpkinArea = (state["x"] + 1 <= state["pumpkinSize"] and state["y"] + 1 <= state["pumpkinSize"])
		if inPumpkinArea:
			if get_entity_type() == Entities.Dead_Pumpkin:
				state["foundDeadPumpkin"] = True
			tryPlantPumpkin(state)
		else:
			tryHarvest(state)
			mod = state["state"] % processMod
			process = processMap[mod]
			process(state)
			#tryFertilize(state, process)

		if state["y"] + 1 == state["size"]:
			if state["x"] + 1 == state["size"]:
				state["firstLoop"] = False
			# minTime = tileTime * state["size"]
			# while(get_tick_count() - vTime < minTime):
			# 	pass
			# vTime = get_tick_count()
			# move(East)
			# state["x"] = (state["x"] + 1) % state["size"]

		move(North)
		state["y"] = (state["y"] + 1) % state["size"]

		if state["x"] == 0 and state["y"] == 0:
			if (not state["foundDeadPumpkin"]) and state["pumpkinState"] == 1:
				harvest()
				state["pumpkinState"] = 0
			else:
				state["foundDeadPumpkin"] = False
		if state["x"] + 1 == state["pumpkinSize"] and state["y"] + 1 == state["pumpkinSize"] and state["pumpkinState"] == 0:
			state["pumpkinState"] = 1

		state["state"] += 1

def spawnFarm():
	#cWidthTime = get_tick_count()
	while True:
		def wrapFarm():
			farm(state)
		if spawn_drone(wrapFarm) == None:
			break
		state["x"] = (state["x"] + 1) % state["size"]
		# if state["x"] == 0:
		# 	# while get_tick_count() - cWidthTime < widthTime:
		# 	# 	pass
		# 	cWidthTime = get_tick_count()

		move(East)
	farm(state)

spawnFarm()