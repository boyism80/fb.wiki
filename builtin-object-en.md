## Built-in Functions Documentation (Object)

This document describes functions available to object type objects. Since npc, item, mob, and character all inherit from object type, any object can use these functions.

- [__eq](#__eq)
- [__tostring](#__tostring)  
- [model](#model)
- [id](#id)
- [name](#name)
- [sound](#sound)
- [position](#position)
- [front_position](#front_position)
- [direction](#direction)
- [chat](#chat)
- [buff](#buff)
- [unbuff](#unbuff)
- [isbuff](#isbuff)
- [buffs](#buffs)
- [effect](#effect)
- [map](#map)
- [mkitem](#mkitem)
- [sight_in](#sight_in)
- [nears](#nears)
- [front](#front)
- [is](#is)
- [thread](#thread)
- [ptr](#ptr)
- [near](#near)
- [hidden](#hidden)

---
## Object functions

### `__eq`
#### `__eq(other:object)`

- **Description**:  
  Compares if two objects are identical. Compares the sequence values of objects.
- **Parameters**:
  - **`other:object`** : Another object to compare
- **Return Value**:
  Boolean (true or false)
- **Example**:
  ```lua
  local other = name2ch("다른캐릭터")
  if me == other then
      me:message("Same object")
  end
  ```

---
### `__tostring`
#### `__tostring()`

- **Description**:  
  Called when converting object to string. Returns the object's name.
- **Parameters**: None
- **Return Value**:
  String (object's name)
- **Example**:
  ```lua
  local str = tostring(me)  -- Same as me:name()
  me:message("Object string: " .. str)
  ```

---
### `model`
#### `model()`

- **Description**:  
  Returns the base model object of the called object (self).
- **Return Value**:
  Model object
- **Example**:
  ```lua
  local model_obj = me:model()
  me:message("Model obtained: " .. tostring(model_obj))
  ```

---
### `id`
#### `id()`

- **Description**:  
  Returns the unique identifier (sequence) of the called object (self) as an integer.
- **Return Value**:
  Integer
- **Example**:
  ```lua
  local obj_id = me:id()
  me:message("Object ID: " .. obj_id)
  ```

---
### `name`
#### `name()`

- **Description**:  
  Returns the name of the called object (self) as a string.
- **Return Value**:
  String
- **Example**:
  ```lua
  local obj_name = me:name()
  me:message("Object Name: " .. obj_name)
  ```

---
### `sound`
#### `sound(sound_id:number)`

- **Description**:  
  The called object (self) plays a sound effect corresponding to the specified sound_id.
- **Parameters**:
  - **`sound_id:number`** : Sound effect enumeration value (SOUND enum)
- **Return Value**:
  None
- **Example**:
  ```lua
  me:sound(5)
  ```

---
### `position`
#### `position()`
#### `position(pos_table:{x, y})`
#### `position(x:number, y:number)`

- **Description**:  
  Gets or sets the coordinates of the called object (self).
- **Parameters**:
  - **`pos_table:{x, y}`** : Coordinate {x, y} table
    or
  - **`x:number`** : X coordinate
  - **`y:number`** : Y coordinate
- **Return Value**:
  getter: x, y (number, number)  
  setter: None
- **Example**:
  ```lua
  -- Get current position
  local pos_x, pos_y = me:position()
  me:message("Current pos: " .. pos_x .. "," .. pos_y)

  -- Set position with table
  me:position({150, 200})

  -- Set position with individual coordinates
  me:position(100, 120)
  ```

---
### `front_position`
#### `front_position([step]:number)`

- **Description**:  
  Returns the front position of the called object (self).
- **Parameters**:
  - **`step:number`** : Default 1, calculates position step distance away in current facing direction
- **Return Value**:
  x, y (number, number)
- **Example**:
  ```lua
  local fx, fy = me:front_position()
  me:message("Front pos: " .. fx .. "," .. fy)

  local fx2, fy2 = me:front_position(2)
  me:message("Two steps ahead: " .. fx2 .. "," .. fy2)
  ```

---
### `direction`
#### `direction([dir]:number)`

- **Description**:  
  Gets or sets the direction of the called object (self).
- **Parameters**:
  - **`dir:number`** : DIRECTION enum value (optional)
- **Return Value**:
  getter: direction (integer); setter: None
- **Example**:
  ```lua
  local dir_val = me:direction()
  me:message("Current dir: " .. dir_val)

  me:direction(2)
  ```

---
### `chat`
#### `chat(message:string, [type]:number, [decorate]:boolean)`

- **Description**:  
  The called object (self) performs chat. Does not chat if ITEM type.
- **Parameters**:
  - **`message:string`** : String to output
  - **`type:number`** : CHAT_TYPE enum value (optional, default: CHAT_TYPE.NORMAL)
  - **`decorate:boolean`** : Whether to apply decoration effects (optional, default: true)
- **Return Value**:
  None
- **Example**:
  ```lua
  me:chat("Hello, world!")
  me:chat("Hi there!", CHAT_TYPE.WHISPER, false)
  ```

---
### `buff`
#### `buff(spell_or_name:spell|string, seconds:number, [caster]:object)`

- **Description**:  
  Applies a buff to the called object (self).
- **Parameters**:
  - **`spell_or_name:spell|string`** : Buff name ("무장" or "보호") or fb.model.spell userdata
  - **`seconds:number`** : Duration in seconds
  - **`caster:object`** : Caster object (optional)
- **Return Value**:
  Buff object or nil
- **Example**:
  ```lua
  -- Apply buff by name
  local buff_obj = me:buff("무장", 60, me)
  if buff_obj == nil then
      me:message("Failed to apply buff.")
  else
      me:message("Buff applied.")
  end

  -- Apply buff with spell object
  local spell = spell2model("보호")
  local buff_obj = me:buff(spell, 30)
  if buff_obj then
      me:message("Protection buff applied.")
  end
  ```

---
### `unbuff`
#### `unbuff(name_or_buff_or_spell:string|buff|spell)`

- **Description**:  
  Removes a buff from the called object (self).
- **Parameters**:
  - **`name_or_buff_or_spell:string|buff|spell`** : Buff name ("무장" or "보호"), buff object, or fb.model.spell userdata
- **Return Value**:
  Boolean (true or false)
- **Example**:
  ```lua
  local removed = me:unbuff("무장")
  if removed then
      me:message("Buff removed.")
  else
      me:message("No such buff.")
  end
  ```

---
### `isbuff`
#### `isbuff(name_or_buff_or_spell1:string|buff|spell, [name_or_buff_or_spell2,...]:string|buff|spell)`

- **Description**:  
  Checks if the called object (self) has specific buffs.
- **Parameters**:
  - **`name_or_buff_or_spell1:string|buff|spell`** : First buff to check
  - **`name_or_buff_or_spell2,...:string|buff|spell`** : Additional buffs to check (optional)
- **Return Value**:
  Boolean
- **Example**:
  ```lua
  if me:isbuff("무장", "보호") then
      me:message("Has buff.")
  else
      me:message("No buff.")
  end
  ```

---
### `buffs`
#### `buffs()`

- **Description**:  
  Returns all buff objects that the called object (self) has.
- **Return Value**:
  Table of buff objects
- **Example**:
  ```lua
  local all_buffs = me:buffs()
  for i = 1, #all_buffs do
      me:message("Buff: " .. tostring(all_buffs[i]))
  end
  ```

---
### `effect`
#### `effect(effect_id:number)`

- **Description**:  
  Creates a visual effect on the called object (self).
- **Parameters**:
  - **`effect_id:number`** : Effect ID
- **Return Value**:
  None
- **Example**:
  ```lua
  me:effect(10)
  ```

---
### `map`
#### `map([map_ref]:map|map_model|number|string, [pos_table]:{x, y}, [x, y]:number, number)`

- **Description**:  
  Provides map movement and query functionality for the called object (self).
- **Parameters**:
  - **`map_ref:map|map_model|number|string`** : Map reference (fb.game.map, fb.model.map, ID, name)
  - **`pos_table:{x, y}`** : Coordinate {x, y} table (optional)
  - **`x, y:number, number`** : Individual X, Y coordinates (optional)
- **Return Value**:
  getter: Map object or nil; setter: Boolean
- **Example**:
  ```lua
  local current_map = me:map()
  if current_map == nil then
      me:message("No map.")
  else
      me:message("On map: " .. tostring(current_map))
  end

  local success = me:map("국내성")
  me:message("Move to map: " .. tostring(success))

  local success2 = me:map("부여성", {100, 150})
  me:message("Move to Buyeo: " .. tostring(success2))

  local some_map = name2map("국내성")
  local success3 = me:map(some_map, 200, 250)
  me:message("Move: " .. tostring(success3))
  ```

---
### `mkitem`
#### `mkitem(name:string)`

- **Description**:  
  Creates an item at the location of the called object (self).
- **Parameters**:
  - **`name:string`** : Item name (one of "도토리", "토끼고기", "목도", "목검")
- **Return Value**:
  Item object or nil
- **Example**:
  ```lua
  local new_item = me:mkitem("도토리")
  if new_item == nil then
      me:message("Failed to create item.")
  else
      me:message("Item created: " .. tostring(new_item))
  end
  ```

---
### `sight_in`
#### `sight_in([filter]:number)`

- **Description**:  
  Returns a list of objects within the sight range of the called object (self).
- **Parameters**:
  - **`filter:number`** : OBJECT_TYPE enum value (optional, default: OBJECT_TYPE.UNKNOWN)
- **Return Value**:
  Table of objects
- **Example**:
  ```lua
  local nearby = me:sight_in(OBJECT_TYPE.CHARACTER)
  for i = 1, #nearby do
      me:message("Sight object: " .. tostring(nearby[i]))
  end
  ```

---
### `nears`
#### `nears([filter]:number, [points_table]:{{x, y}, ...}, [width, height]:number, number, [all]:boolean)`

- **Description**:  
  Returns a list of objects in the nearby area of the called object (self).
- **Parameters**:
  - **`filter:number`** : OBJECT_TYPE enum value (optional, default: OBJECT_TYPE.UNKNOWN)
  - **`points_table:{{x, y}, ...}`** : Table of specific coordinates (optional)
  - **`width, height:number, number`** : Rectangle range width/height (optional)
  - **`all:boolean`** : Whether to remove duplicates (optional, default: true)
- **Return Value**:
  Table of objects
- **Example**:
  ```lua
  local list1 = me:nears(OBJECT_TYPE.MONSTER)
  for i = 1, #list1 do
      me:message("Near monster: " .. tostring(list1[i]))
  end

  local pts = { {100, 100}, {200, 200} }
  local list2 = me:nears(OBJECT_TYPE.CHARACTER, pts, true)
  for i = 1, #list2 do
      me:message("Near at points: " .. tostring(list2[i]))
  end

  local list3 = me:nears(OBJECT_TYPE.CHARACTER, 50, 50, false)
  for i = 1, #list3 do
      me:message("Range search: " .. tostring(list3[i]))
  end
  ```

---
### `front`
#### `front(filter:number)`

- **Description**:  
  Returns the first object encountered in front of the called object (self).
- **Parameters**:
  - **`filter:number`** : OBJECT_TYPE enum value
- **Return Value**:
  Object or nil
- **Example**:
  ```lua
  local fobj = me:front(OBJECT_TYPE.NPC)
  if fobj == nil then
      me:message("No front NPC.")
  else
      me:message("Front NPC: " .. tostring(fobj))
  end
  ```

---
### `is`
#### `is(type:number)`

- **Description**:  
  Checks if the called object (self) is of a specific type.
- **Parameters**:
  - **`type:number`** : OBJECT_TYPE enum value
- **Return Value**:
  Boolean
- **Example**:
  ```lua
  if me:is(OBJECT_TYPE.ITEM) then
      me:message("This is an item.")
  else
      me:message("Not an item.")
  end
  ```

---
### `thread`
#### `thread()`

- **Description**:  
  Returns the thread object associated with the called object (self).
- **Return Value**:
  Thread object or nil
- **Example**:
  ```lua
  local thread_obj = me:thread()
  if thread_obj then
      me:message("Thread: " .. tostring(thread_obj))
  end
  ```

---
### `ptr`
#### `ptr()`

- **Description**:  
  Returns the pointer address of the called object (self) as a string.
- **Return Value**:
  String (pointer address)
- **Example**:
  ```lua
  local ptr_str = me:ptr()
  me:message("Pointer: " .. ptr_str)
  ```

---
### `near`
#### `near(other:object)`

- **Description**:  
  Checks if the called object (self) is near another object.
- **Parameters**:
  - **`other:object`** : Other object to check distance with
- **Return Value**:
  Boolean
- **Example**:
  ```lua
  local target = name2ch("타겟")
  if me:near(target) then
      me:message("Near target.")
  else
      me:message("Far from target.")
  end
  ```

---
### `hidden`
#### `hidden([value]:boolean)`

- **Description**:  
  Gets or sets the hidden state of the called object (self).
- **Parameters**:
  - **`value:boolean`** : Hidden state to set (optional)
- **Return Value**:
  getter: Boolean; setter: None
- **Example**:
  ```lua
  -- Get hidden state
  local is_hidden = me:hidden()
  me:message("Hidden: " .. tostring(is_hidden))

  -- Set hidden state
  me:hidden(true)  -- Hide object
  me:hidden(false) -- Show object
  ``` 