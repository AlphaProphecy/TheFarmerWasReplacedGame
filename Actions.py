def tryFertailize(state):
	if num_items(Items.Fertilizer) < 1:
		return

def tryWater(state):
	if num_items(Items.Water) < state["waterAmountThreshold"]:
		return
	if get_water() < state["waterThreshold"]:
		use_item(Items.Water)