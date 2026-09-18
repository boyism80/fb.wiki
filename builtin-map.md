## Built-in Functions Documentation (Map)

This document describes functions available to map type objects.

- [model](#model)
- [id](#id)
- [width](#width)
- [height](#height)
- [area](#area)
- [objects](#objects)
- [nears](#nears)
- [movable](#movable)
- [door](#door)
- [doors](#doors)
- [contains](#contains)
- [belows](#belows)
- [tile](#tile)
- [at](#at)
- [block](#block)
- [bulk_update](#bulk_update)
- [instance](#instance)
- [slot](#slot)
- [clone](#clone)
- [destroy](#destroy)
- [set_timer](#set_timer)
- [cancel_timer](#cancel_timer)
- [timer](#timer)
- [spawn_mob](#spawn_mob)
- [mkitem](#mkitem)

---

### model
#### `model()`

- **Description**:  
  Returns the map model (`fb.model.map`) that this map is based on.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.model.map`: Map model object
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = current_map:model()
  me:message("Map: " .. map_model:name())
  ```

---

### id
#### `id()`

- **Description**:  
  Returns the runtime map id. For a normal map this is the model id; for an instance map it is the allocated runtime id (not the source model id).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Runtime map id
- **Example**:  
  ```lua
  local map = me:map()
  local runtime_id = map:id()
  local model_id = map:model().id
  ```

---

### width
#### `width()`

- **Description**:  
  Returns the width of the map in tiles.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Map width
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_width = current_map:width()
  me:message("Map width: " .. map_width)
  ```

---

### height
#### `height()`

- **Description**:  
  Returns the height of the map in tiles.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Map height
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_height = current_map:height()
  me:message("Map height: " .. map_height)
  ```

---

### area
#### `area()`

- **Description**:  
  Returns the width and height of the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number, number`: Width and height of the map
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local w, h = me:map():area()
  me:message("Map size: " .. w .. "x" .. h)
  ```

---

### objects
#### `objects([type:OBJECT_TYPE])`

- **Description**:  
  Returns a table containing all objects on the map, optionally filtered by type.
- **Parameters**:  
  - `[type:OBJECT_TYPE]`: Optional. The type of objects to return (e.g., `OBJECT_TYPE.MOB`, `OBJECT_TYPE.ITEM`). If omitted, all objects are returned.
- **Return Value**:  
  - `table`: A table of `fb.game.object` instances.
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  -- Get all mobs on the current map
  local mobs = me:map():objects(OBJECT_TYPE.MOB)
  me:message("Found " .. #mobs .. " mobs on the map.")

  -- Get all items on the map
  local items = me:map():objects(OBJECT_TYPE.ITEM)
  for _, item in ipairs(items) do
    me:message("Found item: " .. item:name())
  end
  ```

---

### nears
#### `nears(position:table[, type:OBJECT_TYPE])`

- **Description**:  
  Returns objects near the specified position on the map.
- **Parameters**:  
  - `position:table`: Position table with {x, y} coordinates
  - `[type:OBJECT_TYPE]`: Optional. The type of objects to return (e.g., `OBJECT_TYPE.CHARACTER`, `OBJECT_TYPE.MOB`). If omitted, all objects are returned.
- **Return Value**:  
  - `table`: Table containing nearby objects
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local position = {10, 20}
  local nearby_objects = map:nears(position)  -- Get all nearby objects
  for i, obj in ipairs(nearby_objects) do
      me:message("Found object: " .. obj:name())
  end
  
  -- Get only characters near position
  local nearby_chars = map:nears(position, OBJECT_TYPE.CHARACTER)
  ```

---

### movable
#### `movable(object:fb.game.object, position)`

- **Description**:  
  Checks if the specified object can move to the given position on the map.
- **Parameters**:  
  - `object:fb.game.object`: Object to check movement for
  - `position`: Target position (table {x, y}, x/y coordinates, or object reference)
- **Return Value**:  
  - `boolean`: True if movement is possible, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if current_map:movable(me, {150, 200}) then
      me:message("Can move to that position")
  else
      me:message("Cannot move there")
  end
  ```

---

### door
#### `door(position)`

- **Description**:  
  Gets the door at the specified position.
- **Parameters**:  
  - `position`: Position to check (table {x, y} or x, y coordinates)
- **Return Value**:  
  - `fb.game.door|nil`: Door object or nil if none exists
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local door = current_map:door({100, 100})
  if door then
      me:message("Found a door")
  end
  ```

---

### doors
#### `doors()`

- **Description**:  
  Returns a table containing all doors on the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table containing all doors
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  for _, door in pairs(current_map:doors()) do
      me:message("Door found on map")
  end
  ```

---

### contains
#### `contains(object:fb.game.object)`

- **Description**:  
  Checks if the specified object is on this map.
- **Parameters**:  
  - `object:fb.game.object`: Object to check
- **Return Value**:  
  - `boolean`: True if object is on this map, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if current_map:contains(target) then
      me:message("Target is on this map")
  end
  ```

---

### belows
#### `belows(position)`

- **Description**:  
  Returns objects that are below/under the specified position.
- **Parameters**:  
  - `position`: Position to check (table {x, y} or x, y coordinates)
- **Return Value**:  
  - `table`: Table containing objects below the position
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local below_objects = current_map:belows({100, 100})
  for _, obj in pairs(below_objects) do
      me:message("Object below: " .. obj:name())
  end
  ```

---

### tile
Provides functionality to get or set tile information at a specified position.

#### `tile(position)`
- **Description**:  
  Returns detailed tile information at the specified position.
- **Parameters**:  
  - `position`: Position to check (table {x, y} or x, y coordinates)
- **Return Value**:  
  - `number, number, boolean`: Tile ID, object ID, and blocked status
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local tile_id, object_id, is_blocked = current_map:tile({100, 100})
  me:message("Tile ID: " .. tile_id .. ", Object: " .. object_id .. ", Blocked: " .. tostring(is_blocked))
  ```

#### `tile(position, tile_id:number, object_id:number, blocked:boolean)`
- **Description**:  
  Sets the tile information at the specified position and updates nearby characters.
- **Parameters**:  
  - `position`: Position to set (table {x, y} or x, y coordinates)
  - `tile_id:number`: Tile ID to set
  - `object_id:number`: Object ID to set
  - `blocked:boolean`: Whether the tile is blocked
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  current_map:tile({100, 100}, 10, 0, false)  -- Set tile, no object, not blocked
  ```

---

### at
#### `at(x:number, y:number[, object_type:OBJECT_TYPE])`

- **Description**:  
  Returns the first object at the specified position of the given type.
- **Parameters**:  
  - `x:number`: X coordinate
  - `y:number`: Y coordinate
  - `[object_type:OBJECT_TYPE]`: Object type filter (default: OBJECT_TYPE.UNKNOWN)
- **Return Value**:  
  - `fb.game.object|nil`: Object at the position or nil if none found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local obj = map:at(10, 20)  -- Get any object at position (10, 20)
  if obj then
      me:message("Found object: " .. obj:name())
  end
  
  -- Get only character at specific position
  local character = map:at(15, 25, OBJECT_TYPE.CHARACTER)
  if character then
      me:message("Character found: " .. character:name())
  end
  ```

---

### block
Provides functionality to query or set the blocked state of a tile position.

#### `block(x:number, y:number)`
- **Description**:  
  Returns whether the tile at the specified position is currently blocked.
- **Parameters**:  
  - `x:number`: X coordinate of the tile
  - `y:number`: Y coordinate of the tile
- **Return Value**:  
  - `boolean`: true if the tile is blocked, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map = me:map()
  if map:block(10, 20) then
      me:message("해당 위치는 막혀있습니다")
  end
  ```

#### `block(x:number, y:number, option:boolean)`
- **Description**:  
  Sets the blocked state of the tile at the specified position. Returns true if the operation succeeded, false otherwise.
- **Parameters**:  
  - `x:number`: X coordinate of the tile
  - `y:number`: Y coordinate of the tile
  - `option:boolean`: true to block the tile, false to unblock
- **Return Value**:  
  - `boolean`: true if the operation succeeded, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map = me:map()
  map:block(10, 20, true)   -- block the tile
  map:block(10, 20, false)  -- unblock the tile
  ```

---

### bulk_update
#### `bulk_update(oids:table)`

- **Description**:  
  Performs a bulk update operation for objects specified by their object IDs. This operation notifies clients about changes to multiple objects at once for efficiency.
- **Parameters**:  
  - `oids:table`: Table (array) of object IDs to update
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local oids = {}
  for _, obj in pairs(map:objects()) do
      table.insert(oids, obj:oid())
  end
  map:bulk_update(oids)
  ```

---

### instance
Provides an instance-map check and a fixed-slot ensure API.

#### `instance()`
- **Description**:  
  Returns whether this map is a runtime instance (`instance_map`) rather than the static source map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: `true` for an instance map, `false` for a source map
- **Example**:  
  ```lua
  local map = me:map()
  if map:instance() then
      me:message("You are on an instance map (slot " .. map:slot() .. ")")
  end
  ```

#### `instance(slot:number)`
- **Description**:  
  Ensures a runtime instance for the given slot (`slot >= 1`) of this map's source, creating it if needed. When called on an instance map, resolves via the source map first. Closing instances are treated as missing and may be recreated. Yields until the ensure finishes.
- **Parameters**:  
  - `slot:number`: Instance slot number (`1` or higher)
- **Return Value**:  
  - `fb.game.map|nil`: Live instance map, or nil on failure
- **Example**:  
  ```lua
  local source = name2map("낙랑의방")
  local inst = source:instance(5)  -- model API; or maps[id]:instance(5)
  if inst ~= nil then
      me:map(inst, 6, 6)
  end
  ```

---

### slot
#### `slot()`

- **Description**:  
  Returns the instance slot of this map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: `0` on a source map; the slot index on an instance map
- **Example**:  
  ```lua
  local map = me:map()
  me:message("slot=" .. map:slot())
  ```

---

### clone
#### `clone()`

- **Description**:  
  Allocates the next free slot for this map's source and creates a new instance (tiles, NPCs, rezens, and `ON_MAP_INIT_{model.id}`). When called on an instance map, clones from the source map, not from the instance's current state. Yields until creation finishes.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.game.map|nil`: New instance map, or nil on failure
- **Example**:  
  ```lua
  local map = me:map()
  local inst = map:clone()
  if inst ~= nil then
      me:map(inst)
  end
  ```

---

### destroy
#### `destroy()`

- **Description**:  
  Destroys an instance map: marks it closing, evacuates characters to the source map, clears non-character objects and rezens, and unregisters the instance. No-op (returns `false`) on a source map. Yields until destroy finishes. Instance maps also auto-destroy after the last character leaves once the instance has been occupied.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: `true` if destroy ran for an instance map, otherwise `false`
- **Example**:  
  ```lua
  local map = me:map()
  if map:instance() then
      map:destroy()
  end
  ```

---

### set_timer
#### `set_timer(interval_ms:number, path:string, func:string[, option:table])`

- **Description**:  
  Starts a Lua script timer on this map's thread. Re-setting the same `name` replaces the previous timer. Distinct from the client UI timer (`map:timer`). Yields until the timer is registered.
- **Parameters**:  
  - `interval_ms:number`: Interval in milliseconds
  - `path:string`: Script path (for example `'scripts/lib/foo.lua'`)
  - `func:string`: Exported function name to call
  - `[option:table]`: `{ name = string, repeat = boolean, once = boolean }`. `once = true` runs once. Default `repeat` is `true`.
- **Return Value**:  
  - `number|nil`: Timer id, or `nil` on failure
- **Example**:  
  ```lua
  local id = map:set_timer(1000, 'scripts/lib/foo.lua', 'on_tick', { name = 'foo' })
  ```

---

### cancel_timer
#### `cancel_timer(name:string|number)`

- **Description**:  
  Cancels a script timer on this map by name or by id returned from `set_timer`. Yields until cancel completes.
- **Parameters**:  
  - `name:string|number`: Timer name or id
- **Return Value**:  
  - `boolean`: `true` if a timer was cancelled
- **Example**:  
  ```lua
  map:cancel_timer('foo')
  ```

---

### timer
#### `timer(seconds:number, type:TIMER_TYPE)`

- **Description**:  
  Sets or clears the client timer UI for **all characters currently on this map**.
- **Parameters**:  
  - `seconds:number`: Timer value in seconds. Unused when `type` is `TIMER_TYPE.OFF`.
  - `type:TIMER_TYPE`: `INCREASE`, `DECREASE`, or `OFF`
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:map():timer(60, TIMER_TYPE.DECREASE)
  me:map():timer(0, TIMER_TYPE.OFF)
  ```

---

### spawn_mob
#### `spawn_mob(mob:string|number|fb.model.mob, position:table|number, [y:number][, direction:DIRECTION][, notify:boolean])`

- **Description**:  
  Spawns a mob on this map. Position may be `{x, y}` or two numbers. Yields until the spawn finishes.
- **Parameters**:  
  - `mob:string|number|fb.model.mob`: Mob name, model id, or model
  - Position as `{x, y}` or `x, y`
  - `[direction:DIRECTION]`: Facing direction (default: `DIRECTION.BOTTOM`)
  - `[notify:boolean]`: Whether nearby clients are notified (default: `true`)
- **Return Value**:  
  - `fb.game.mob|nil`: Spawned mob, or `nil` on failure
- **Example**:  
  ```lua
  local mob = map:spawn_mob('다람쥐', {10, 12})
  ```

---

### mkitem
#### `mkitem(name:string, position:table|number, [y:number])`

- **Description**:  
  Creates an item on this map at the given tile. Position may be `{x, y}` or two numbers. Yields until the item is placed.
- **Parameters**:  
  - `name:string`: Item name
  - Position as `{x, y}` or `x, y`
- **Return Value**:  
  - `fb.game.item|nil`: Created item, or `nil` on failure
- **Example**:  
  ```lua
  local item = map:mkitem('도토리', 10, 12)
  ```