
def simple_maze_solver():
	x = get_pos_x()
	y = get_pos_y()

	(treasureX, treasureY) = measure()

	directions = [North, West, South, East]
	# Follow the left wall
	direction = 0
	while (x, y) != (treasureX, treasureY):
		# Turn left
		direction = (direction + 1) % 4
		# While we can't move forward, turn right
		while not can_move(directions[direction]):
			direction = (direction - 1) % 4
		move(directions[direction])
		(x, y) = (get_pos_x(), get_pos_y())

	harvest()