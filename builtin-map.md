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
  Returns both the width and height of the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number, number`: Width and height
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local width, height = current_map:area()
  me:message("Map size: " .. width .. "x" .. height)
  ```

---

### objects
#### `objects()`

- **Description**:  
  Returns a table containing all objects currently on the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table containing all map objects
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  for _, obj in pairs(current_map:objects()) do
      me:message("Object on map: " .. obj:name())
  end
  ```

---

### nears
#### `nears(position:table, object_type:number)`

- **Description**:  
  Returns objects near the specified position on the map.
- **Parameters**:  
  - `position:table`: Position table with {x, y} coordinates
  - `object_type:number`: Object type filter (OBJECT_TYPE enum, default: UNKNOWN)
- **Return Value**:  
  - `table`: Table containing nearby objects
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local nears = current_map:nears({100, 100}, OBJECT_TYPE_CHARACTER)
  for _, obj in pairs(nears) do
      me:message("Nearby character: " .. obj:name())
  end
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
#### `tile(position)`

- **Description**:  
  Returns the tile information at the specified position.
- **Parameters**:  
  - `position`: Position to check (table {x, y} or x, y coordinates)
- **Return Value**:  
  - `number`: Tile type/ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local tile_type = current_map:tile({100, 100})
  me:message("Tile type: " .. tile_type)
  ```

---

### at
#### `at(position, object_type:number)`

- **Description**:  
  Returns objects at the specified position of the given type.
- **Parameters**:  
  - `position`: Position to check (table {x, y} or x, y coordinates)
  - `object_type:number`: Object type filter (OBJECT_TYPE enum, optional)
- **Return Value**:  
  - `table`: Table containing objects at the position
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local objects_at_pos = current_map:at({100, 100}, OBJECT_TYPE_ITEM)
  for _, obj in pairs(objects_at_pos) do
      me:message("Item at position: " .. obj:name())
  end
  ``` 
