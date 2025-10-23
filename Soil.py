def makeSoil(state):
	if get_ground_type() != Grounds.Soil:
		till()

def makeGrassland(state):
	if get_ground_type() != Grounds.Grassland:
		if get_pos_x() % 2 == 0:
			plant(Entities.Carrot)
			return
		till()