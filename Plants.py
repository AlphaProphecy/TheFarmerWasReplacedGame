from Soil import makeSoil, makeGrassland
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
		makeGrassland(state)
		return Entities.Grass

def plantWood(state):
	tryWater(state)
	if (state["x"] + state["y"]) % 2:
		plant(Entities.Tree)
		tryWater(state)
		return Entities.Tree
	else:
		plant(Entities.Bush)
		return Entities.Bush

def tryPlantPumpkin(state):
	makeSoil(state)
	if get_entity_type() != Entities.Pumpkin:
		plant(Entities.Pumpkin)
	tryWater(state)
	return Entities.Pumpkin

def plantPumpkin(state):
	makeSoil(state)
	plant(Entities.Pumpkin)
	tryWater(state)
	return Entities.Pumpkin

def plantWaitPumpkin(state):
	while can_harvest() != True:
		tryWater(state)
		while plant(Entities.Pumpkin) != True:
			if get_entity_type() != None:
				break
	return Entities.Pumpkin

def plantSunflower(state):
	makeSoil(state)
	if get_entity_type() == Entities.Sunflower:
		return Entities.Sunflower
	plant(Entities.Sunflower)
	tryWater(state)
	return Entities.Sunflower

def plantCactus(state):
	makeSoil(state)
	plant(Entities.Cactus)
	return Entities.Cactus