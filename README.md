# Solutions for [The Farmer Was Replaced](https://store.steampowered.com/app/2060160) programming game

- [Solutions for The Farmer Was Replaced programming game](#markdown-header-solutions-for-the-farmer-was-replaced-programming-game)
  - [Programs](#markdown-header-programs)
    - [MaxSortedCactus.py](#markdown-header-maxsortedcactuspy)
    - [AutoMax.py](#markdown-header-automaxpy)
    - [MaxPumpkinV2.py](#markdown-header-maxpumpkinv2py)
    - [MultiFarm.py](#markdown-header-multifarmpy)
    - [MaxPower.py](#markdown-header-maxpowerpy)

## Programs
### [MaxSortedCactus.py](MaxSortedCactus.py)

Generates a max size grid of cactus plants, then sorts in both directions using insertion sort.
The parent drone will dispatch sub-drones to handle each column, initially planting the cactus, then sorting them. It will handle the last column itself.
Once the parent drone has finished sorting its column, it will await all sub-drones to finish,
Then it will dispatch new sub-drones to sort each row index for that column. Again, it will handle the last row itself.
Finally, once all sorting is complete, the parent drone will harvest the entire field at once.

### [AutoMax.py](AutoMax.py)

Generates a max size maze then solves it using a recursive algorithm, each split spawns a new drone to explore that path.
If a drone hits a dead end it will remove itself. If there are not enough drones left, there is a timer that will force the drone to remove itself, if it has not made progress.
Preventing deadlocks when there are not enough drones to explore all paths.

### [MaxPumpkinV2.py](MaxPumpkinV2.py)

Generates a max size grid of pumpkin plants, continuing passes to remove dead-pumpkins until a "mega pumpkin" is formed.
All pumpkins are healthy and merged into one large pumpkin, giving a harvesting bonus.
Will spawn as many drones as possible, with each drone responsible for planting and merging a single column.
Once the initial drone has finished planting and merging its column, it will await other drones to finish before harvesting the entire field at once.

### [MultiFarm.py](MultiFarm.py)
Generates a rotating farm of the multiple crop types, maximizing the yield of each crop by planting them in optimal conditions.
Can be configured by editing processMap to change the order of crops and the ratios of each crop type.
Will spawn as many drones as possible, drones will harvest/replanting a full column, then move to the next column

### [MaxPower.py](MaxPower.py)
TODO: Will maximize harvesting of sunflowers for power generation.
