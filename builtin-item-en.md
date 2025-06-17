## Built-in Functions Documentation (Item)

This document describes functions available to game item (`fb.game.item`) type objects.

- [model](#model)
- [count](#count)
- [durability](#durability)
- [rename](#rename)

---

### model
#### `model()`

- **Description**:  
  Returns the model (`fb.model.item`) object that the game item object is based on.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.model.item` — Item model object
- **Example**:  
  ```lua
  local item_obj = --[[ fb.game.item object ]]
  local model = item_obj:model()
  me:message("Item model name: " .. model:name())
  ```

---

### count
#### `count()`

- **Description**:  
  Returns the quantity of the item object.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number` — Item quantity
- **Example**:  
  ```lua
  local item_obj = --[[ fb.game.item object ]]
  me:message("Count: " .. item_obj:count())
  ```

---

### durability
#### `durability()`

- **Description**:  
  Returns the current durability of the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number` — Durability value  
  - `nil` — If no durability information exists
- **Example**:  
  ```lua
  local item_obj = --[[ fb.game.item object ]]
  local d = item_obj:durability()
  me:message("Durability: " .. (d or "none"))
  ```

#### `durability(value:number)`

- **Description**:  
  Sets the item's durability to `value`.
- **Parameters**:  
  - `value:number` — Durability to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  local item_obj = --[[ fb.game.item object ]]
  item_obj:durability(50)
  me:message("Durability set to 50")
  ```

---

### rename
#### `rename()`

- **Description**:  
  Returns the custom name set on a weapon object.  
  Returns `false` if the item is not a weapon, `nil` if no name is set.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string` — Custom name  
  - `boolean` (`false`) — When not a weapon object  
  - `nil` — When no name is set
- **Example**:  
  ```lua
  local item_obj = --[[ fb.game.item object ]]
  local name = item_obj:rename()
  if name then
      me:message("Custom name: " .. name)
  else
      me:message("No custom name or not a weapon")
  end
  ```

#### `rename(name:string|nil)`

- **Description**:  
  Sets or resets the custom name of a weapon object.  
  If `name` is a string, sets it as the custom name; if `nil`, resets the custom name.
- **Parameters**:  
  - `name:string|nil` — Custom name to set or `nil` (to reset)
- **Return Value**:  
  - `boolean` (`false`) — When not a weapon object
  - None — On success
- **Example**:  
  ```lua
  local item_obj = --[[ fb.game.item object ]]
  -- Set name
  item_obj:rename("Legendary Sword")
  me:message("Renamed item")
  
  -- Reset name
  item_obj:rename(nil)
  me:message("Reset custom name")
  ``` 