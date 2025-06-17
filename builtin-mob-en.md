## Built-in Functions Documentation (Mob)

This document describes functions available to mob type objects.

- [target](#target)
- [oblivion](#oblivion)
- [owner](#owner)
- [items](#items)

---

### `target`
Provides two functionalities to get or set the target of the called object (self).

#### `target()`
- **Description**:  
  Returns the current target of the mob object.  
- **Parameters**:  
  None  
- **Return Value**:  
  `fb.game.life` or `nil`  
- **Example**:
  ```lua
  local t = mob:target()
  if t then
      mob:message("Target ID: " .. t:id())
  end
  ```

#### `target(target:fb.game.life)`
- **Description**:  
  Sets the target of the mob object.  
- **Parameters**:  
  - `target:fb.game.life` (target object to set)  
- **Return Value**:  
  None  
- **Example**:
  ```lua
  mob:target(other_life)
  ```
---

### `oblivion`
Provides two functionalities to get or set the target excluded from the called object (self).

#### `oblivion()`
- **Description**:  
  Returns the target excluded from the mob object.  
- **Parameters**:  
  None  
- **Return Value**:  
  `fb.game.life` or `nil`  
- **Example**:
  ```lua
  local o = mob:oblivion()
  if o then
      mob:message("Excluded target ID: " .. o:id())
  end
  ```

#### `oblivion(oblivion:fb.game.life)`
- **Description**:  
  Sets the target to exclude from the mob object.  
- **Parameters**:  
  - `oblivion:fb.game.life` (target to exclude)  
- **Return Value**:  
  None  
- **Example**:
  ```lua
  mob:oblivion(other_life)
  ```
---

### `owner`
Queries the owner of the mob object.

#### `owner()`
- **Description**:  
  Returns the owner of the mob object.  
- **Parameters**:  
  None  
- **Return Value**:  
  `fb.game.character` or `nil`  
- **Example**:
  ```lua
  local owner = mob:owner()
  if owner then
      mob:message("Owner: " .. owner:name())
  end
  ```
---

### `items`
Queries the list of items the mob object has.

#### `items()`
- **Description**:  
  Returns the mob object's items as an array.  
- **Parameters**:  
  None  
- **Return Value**:  
  `table` (list of fb.game.item objects)  
- **Example**:
  ```lua
  local inv = mob:items()
  for i, item in ipairs(inv) do
      mob:message("Item[" .. i .. "]: " .. item:name())
  end
  ``` 