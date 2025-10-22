from Soil import makeSoil
from Actions import tryWater

def plantCarrot(state):
	makeSoil(state)
	plant(Entities.Carrot)
	tryWater(state)
	return Entities.Carrot

def plantTree(state):
	if (state["x"] + state["y"]) % 2:
		plant(Entities.Tree)
		tryWater(state)
		return Entities.Tree
	else:
		plant(Entities.Bush)
		return Entities.Bush

def tryPlantPumpkin(state):
	makeSoil(state)
	if state["currentEntity"] != Entities.Pumpkin:
		plant(Entities.Pumpkin)
	tryWater(state)
	return Entities.Pumpkin

def plantSunflower(state):
	makeSoil(state)
	if state["currentEntity"] == Entities.Sunflower:
		return Entities.Sunflower
	plant(Entities.Sunflower)
	state["sunflowers"][(state["x"], state["y"])] = None
	tryWater(state)
	return Entities.Sunflower

def plantCactus(state):
	makeSoil(state)
	plant(Entities.Cactus)
	return Entities.Cactus
