def makeSoil(state):
	if state["currentGroundType"] != Grounds.Soil:
		till()
		state["currentGroundType"] = Grounds.Soil

def makeGrassland(state):
	if state["currentGroundType"] != Grounds.Grassland:
		till()
		state["currentGroundType"] = Grounds.Grassland