miniSize = 5
dirs = (East, North, West, South)
dirsInVectors = {East: (1, 0), North: (0, 1), West: (-1, 0), South: (0, -1)}
need = 0

def MoveCoord(delta, dirs):
	if delta == 0:
		return
	dir = dirs[delta > 0]
	for i in range(abs(delta)):
		move(dir)
		
def MoveX(deltaX):
	MoveCoord(deltaX, (West, East))
	
def MoveY(deltaY):
	MoveCoord(deltaY, (South, North))
	
def GoDroneToPoint(drone, point):
	MoveX(point[0] - drone[0])
	MoveY(point[1] - drone[1])

def UseSubstance():
	substance = miniSize * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)

def GetAllDirs():
	allDirs = list(dirs)
	for dir in dirs:
		if not can_move(dir):
			allDirs.remove(dir)
	return allDirs

def GetFullMap():
	map = {}
	plant(Entities.Bush)
	UseSubstance()
	index = 0
	while len(map) < miniSize * miniSize:
		pos = (get_pos_x(), get_pos_y())
		if pos not in map:
			map[pos] = GetAllDirs()
		index = (index +3) % 4
		while not can_move(dirs[index]):
			index = (index + 1) % 4
		move(dirs[index])
	return map

def FindWay(map):
	gold = measure()
	pos = (get_pos_x(), get_pos_y())
	queue = [(pos, [])]
	visited = {pos}
	while queue:
		currentPos, path = queue.pop(0)
		possibleDirs = map[currentPos]
		for dir in possibleDirs:
			dx, dy = dirsInVectors[dir]
			testPos = (currentPos[0] + dx, currentPos[1] + dy)
			if testPos not in visited:
				visited.add(testPos)
				newPath = path[:]
				newPath.append(dir)
				if testPos == gold:
					return newPath
				queue.append((testPos, newPath))
	return None
	
def GoToWay(way, map):
	for dir in way:
		possibleDirs = GetAllDirs()
		drone = (get_pos_x(), get_pos_y())
		if possibleDirs != map[drone]:
			map[drone] = possibleDirs
		move(dir)

def ReUseMaze():
	steps = miniSize // 2
	center = (get_pos_x() + steps, get_pos_y() + steps)
	while num_items(Items.Gold) < need:
		drone = (get_pos_x() , get_pos_y())
		GoDroneToPoint(drone, center)
		map = GetFullMap()
		count = 0
		while True:
			way = FindWay(map)
			if way:
				GoToWay(way, map)
			if count == 300 or num_items(Items.Gold) >= need:
				break
			UseSubstance()
			count += 1
		harvest()

def GetMiniSize(drones, size):
	dronesOnSize = drones**0.5
	if dronesOnSize // 1 < dronesOnSize :
		dronesOnSize = (dronesOnSize + 1) // 1
	mini = size // dronesOnSize
	if mini > 5:
		return 5
	return mini

def CloneDrones(dronesCount, size):
	clear()
	while num_drones() < dronesCount:
		spawn_drone(ReUseMaze)
		left = size - get_pos_x() - miniSize
		if left < miniSize:
			for i in range(miniSize):
				move(North)
			for i in range(left):
				move(East)
		for i in range(miniSize):
			move(East)

def Main(needCount):
	global miniSize
	global need
	need = needCount
	dronesCount = max_drones()
	size = get_world_size()
	miniSize = GetMiniSize(dronesCount, size)
	CloneDrones(dronesCount, size)
	ReUseMaze()
		
Main(100000000)
