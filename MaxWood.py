from Plants import plantWood
from Actions import tryWater

state = {
	"worldSize": get_world_size(),
	"x": 0,
	"y": 0,
	"waterThreshold": 1,
	"waterAmountThreshold": 30,
}

clear()
change_hat(Hats.Wizard_Hat)

def plantColumn(state):
	if (state["x"] + state["y"]) % 2 == 0:
		move(North)
	while True:
		if can_harvest():
			harvest()
		tryWater(state)
		plant(Entities.Tree)
		use_item(Items.Fertilizer)
		use_item(Items.Weird_Substance)



def spawnDrones(state):
	while get_pos_x() < get_world_size() - 1:
		def runDrone():
			plantColumn(state)
		spawn_drone(runDrone)
		move(East)
		state["x"] = (state["x"] + 1) % state["worldSize"]
	plantColumn(state)

spawnDrones(state)