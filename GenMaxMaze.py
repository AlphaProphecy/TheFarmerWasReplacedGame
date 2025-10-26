def generate_new_max_maze():
	plant(Entities.Bush)
	generate_max_maze()

def generate_max_maze():
	use_item(Items.Weird_Substance, getSubstanceNeededForMaxMaze())

def getSubstanceNeededForMaxMaze():
	return get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)