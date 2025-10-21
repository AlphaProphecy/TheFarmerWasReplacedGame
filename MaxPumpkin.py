from plants import tryPlantPumpkin

state = {
	"worldSize": get_world_size(),
	"currentEntity": None,
	"x": 0,
	"y": 0,
	"deadPumpkinFound": False,
	"currentEntityType": None,
}

clear()
change_hat(Hats.Wizard_Hat)


while True:
	state['currentEntityType'] = get_entity_type()