## Built-in Functions Documentation (Map)

This document describes functions available to map type objects.

- [model](#model)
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

---

### model
#### `model()`

- **Description**:  
  Returns the model (`fb.model.map`) object that the map object is based on.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.model.map` — Map model object
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local model = map_obj:model()
  me:message("Map name: " .. model:name())
  ```

---

### width
#### `width()`

- **Description**:  
  Returns the width of the map (in block units).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number` — Width
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  me:message("Width: " .. map_obj:width())
  ```

---

### height
#### `height()`

- **Description**:  
  Returns the height of the map (in block units).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number` — Height
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  me:message("Height: " .. map_obj:height())
  ```

---

### area
#### `area()`

- **Description**:  
  Returns both the width and height of the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number, number` — Width, Height
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local w, h = map_obj:area()
  me:message("Area: " .. w .. "x" .. h)
  ```

---

### objects
#### `objects()`

- **Description**:  
  Returns a list of all objects (`fb.game.object`) existing on the map as an array.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table` — List of `fb.game.object` objects
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local objs = map_obj:objects()
  me:message("Object count: " .. #objs)
  ```

---

### movable
#### `movable(obj:userdata, position:table)`
#### `movable(obj:userdata, x:number, y:number)`
#### `movable(obj:userdata[, step:number])`

- **Description**:  
  Returns whether the specified position or the position in front of the object (at `step` distance) is movable.
- **Parameters**:  
  1. `obj:userdata` — Object to check movability for
  2. `position:table` — `{x, y}` coordinates  
     or  
     `x:number`, `y:number` — Coordinates  
     or  
     `step:number` — Front distance (optional, default `1`)  
- **Return Value**:  
  - `boolean` — `true` if movable, `false` otherwise
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local ch = name2ch("운영자")

  -- Check with table coordinates
  me:message("Movable: " .. tostring(map_obj:movable(ch, {50, 50})))

  -- Check with numeric coordinates
  me:message("Movable: " .. tostring(map_obj:movable(ch, 50, 50)))

  -- Check character's front position
  me:message("Front movable: " .. tostring(map_obj:movable(ch, 2)))
  ```

---

### door
#### `door(ch:userdata)`

- **Description**:  
  Returns a `Door` object around the specified character.
- **Parameters**:  
  - `ch:userdata` — Character object (use `name2ch("운영자")`)
- **Return Value**:  
  - `fb.game.door` — Door object  
  - `nil` — If none exists
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local ch = name2ch("운영자")
  local door_obj = map_obj:door(ch)
  if door_obj then me:message("Door found") end
  ```

---

### doors
#### `doors()`

- **Description**:  
  Returns all `Door` objects existing on the map as an array.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table` — List of `fb.game.door` objects
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local all_doors = map_obj:doors()
  me:message("Total doors: " .. #all_doors)
  ```

---

### contains
#### `contains(obj:userdata)`

- **Description**:  
  Returns whether the specified object (`fb.game.object`) exists on this map.
- **Parameters**:  
  - `obj:userdata` — Object (such as `name2ch("운영자")`)
- **Return Value**:  
  - `boolean` — `true` if exists, `false` otherwise
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local ch = name2ch("운영자")
  me:message("Contains: " .. tostring(map_obj:contains(ch)))
  ```

---

### belows
#### `belows(x:number, y:number[, type:number])`

- **Description**:  
  Returns objects located at the specified coordinates.
- **Parameters**:  
  - `x:number` — X coordinate
  - `y:number` — Y coordinate
  - `type:number` — Object type filter (optional)
- **Return Value**:  
  - `table` — List of objects at the position
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local objects_below = map_obj:belows(100, 100)
  me:message("Objects at (100,100): " .. #objects_below)
  ```

---

### tile
#### `tile(x:number, y:number)`

- **Description**:  
  Returns the tile information at the specified coordinates.
- **Parameters**:  
  - `x:number` — X coordinate
  - `y:number` — Y coordinate
- **Return Value**:  
  - `number` — Tile type value
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local tile_type = map_obj:tile(100, 100)
  me:message("Tile type: " .. tile_type)
  ```

---

### at
#### `at(x:number, y:number, type:number)`

- **Description**:  
  Returns the first object of the specified type at the given coordinates.
- **Parameters**:  
  - `x:number` — X coordinate
  - `y:number` — Y coordinate
  - `type:number` — Object type (OBJECT_TYPE enum)
- **Return Value**:  
  - `object` — Object if found, `nil` otherwise
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local npc_at_pos = map_obj:at(100, 100, OBJECT_TYPE.NPC)
  if npc_at_pos then
      me:message("NPC found at position")
  end
  ```

---

### nears
#### `nears(x:number, y:number[, type:number, range:number])`

- **Description**:  
  Returns objects near the specified coordinates.
- **Parameters**:  
  - `x:number` — X coordinate
  - `y:number` — Y coordinate
  - `type:number` — Object type filter (optional)
  - `range:number` — Search range (optional, default varies)
- **Return Value**:  
  - `table` — List of nearby objects
- **Example**:  
  ```lua
  local map_obj = --[[fb.game.map object]]
  local nearby_chars = map_obj:nears(100, 100, OBJECT_TYPE.CHARACTER, 5)
  me:message("Nearby characters: " .. #nearby_chars)
  ``` 