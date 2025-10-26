from Plants import plantSunflower

state = {
	"waterThreshold": 0.8,
	"waterAmountThreshold": 30,
}

clear()
change_hat(Hats.Wizard_Hat)

def plantColumn(state):
	while True:
		if can_harvest():
			harvest()
		plantSunflower(state)
		move(North)

def spawnDrones(state):
	while get_pos_x() < get_world_size() - 1:
		def runDrone():
			plantColumn(state)
		spawn_drone(runDrone)
		move(East)
	plantColumn(state)

spawnDrones(state)
