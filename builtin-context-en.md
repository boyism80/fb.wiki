## Built-in Functions Documentation (Context)

This document describes functions that can be used globally in scripts.

- [seed](#seed)
- [sleep](#sleep)
- [name2mob](#name2mob)
- [name2spell](#name2spell)
- [name2npc](#name2npc)
- [name2map](#name2map)
- [name2ch](#name2ch)
- [name2item](#name2item)
- [pursuit_sell](#pursuit_sell)
- [pursuit_sell_price](#pursuit_sell_price)
- [pursuit_sell_name](#pursuit_sell_name)
- [pursuit_buy](#pursuit_buy)
- [timer](#timer)
- [weather](#weather)
- [bright](#bright)
- [name_with](#name_with)
- [assert_korean](#assert_korean)
- [cp949](#cp949)
- [debug](#debug)
- [name2class](#name2class)
- [class2name](#class2name)
- [save](#save)
- [mknpc](#mknpc)
- [maps](#maps)
- [shutdown](#shutdown)
- [broadcast](#broadcast)
- [assert_alive](#assert_alive)

---
### `seed`
#### `seed()`

- **Description**:  
  Generates and returns a random seed.
- **Return Value**:
  Integer
- **Example**:
  ```lua
  local rand_seed = seed()
  me:message("Random seed: " .. rand_seed)
  ```

---
### `sleep`
#### `sleep(ms:number)`

- **Description**:  
  Waits asynchronously for the specified number of milliseconds.
- **Parameters**:
  - **`ms:number`** : Time to wait in milliseconds
- **Return Value**:
  None
- **Example**:
  ```lua
  me:message("Start sleeping...")
  sleep(1000)
  me:message("Awake after 1 second")
  ```

---
### `name2mob`
#### `name2mob(name:string)`

- **Description**:  
  Returns the monster object corresponding to the given monster name string.
- **Parameters**:
  - **`name:string`** : Monster name ("다람쥐" or "토끼")
- **Return Value**:
  Monster object or nil
- **Example**:
  ```lua
  local mob_obj = name2mob("토끼")
  if mob_obj == nil then
      me:message("No such mob.")
  else
      me:message("Mob found: " .. tostring(mob_obj))
  end
  ```

---
### `name2spell`
#### `name2spell(name:string)`

- **Description**:  
  Returns the spell object corresponding to the given spell name string.
- **Parameters**:
  - **`name:string`** : Spell name ("비영사천문" or "누리의기원")
- **Return Value**:
  Spell object or nil
- **Example**:
  ```lua
  local spell_obj = name2spell("비영사천문")
  if spell_obj == nil then
      me:message("No such spell.")
  else
      me:message("Spell found: " .. tostring(spell_obj))
  end
  ```

---
### `name2npc`
#### `name2npc(name:string)`

- **Description**:  
  Returns the NPC object corresponding to the given NPC name string.
- **Parameters**:
  - **`name:string`** : NPC name ("낙랑")
- **Return Value**:
  NPC object or nil
- **Example**:
  ```lua
  local npc_obj = name2npc("낙랑")
  if npc_obj == nil then
      me:message("No such NPC.")
  else
      me:message("NPC found: " .. tostring(npc_obj))
  end
  ```

---
### `name2map`
#### `name2map(name:string)`

- **Description**:  
  Returns the map object corresponding to the given map name string.
- **Parameters**:
  - **`name:string`** : Map name ("국내성" or "부여성")
- **Return Value**:
  Map object or nil
- **Example**:
  ```lua
  local map_obj = name2map("국내성")
  if map_obj == nil then
      me:message("No such map.")
  else
      me:message("Map found: " .. tostring(map_obj))
  end
  ```

---
### `name2ch`
#### `name2ch(name:string)`

- **Description**:  
  Returns the character object corresponding to the given character name string.
- **Parameters**:
  - **`name:string`** : Character name ("운영자")
- **Return Value**:
  Character object or nil
- **Example**:
  ```lua
  local ch_obj = name2ch("운영자")
  if ch_obj == nil then
      me:message("No such character.")
  else
      me:message("Character found: " .. tostring(ch_obj))
  end
  ```

---
### `name2item`
#### `name2item(name:string)`

- **Description**:  
  Returns the item object corresponding to the given item name string.
- **Parameters**:
  - **`name:string`** : Item name ("도토리", "토끼고기", "목도", "목검")
- **Return Value**:
  Item object or nil
- **Example**:
  ```lua
  local item_obj = name2item("도토리")
  if item_obj == nil then
      me:message("No such item.")
  else
      me:message("Item found: " .. tostring(item_obj))
  end
  ```

---
### `pursuit_sell`
#### `pursuit_sell(pursuit:number)`

- **Description**:  
  Returns the sell list for a specific pursuit group as a table.
- **Parameters**:
  - **`pursuit:number`** : Pursuit group ID
- **Return Value**:
  Table (each entry: {item object, price})
- **Example**:
  ```lua
  local sell_list = pursuit_sell(1)
  for i = 1, #sell_list do
      local entry = sell_list[i]
      local item_obj = entry[1]
      local price = entry[2]
      me:message("Item: " .. tostring(item_obj) .. ", Price: " .. price)
  end
  ```

---
### `pursuit_sell_price`
#### `pursuit_sell_price(pursuit:number, item_name:string)`

- **Description**:  
  Returns the sell price of a specific item in a pursuit group.
- **Parameters**:
  - **`pursuit:number`** : Pursuit group ID
  - **`item_name:string`** : Item name
- **Return Value**:
  Number (price) or nil
- **Example**:
  ```lua
  local price = pursuit_sell_price(1, "도토리")
  if price then
      me:message("Price: " .. price)
  else
      me:message("Item not found in pursuit.")
  end
  ```

---
### `pursuit_sell_name`
#### `pursuit_sell_name(pursuit:number)`

- **Description**:  
  Returns the name of a specific pursuit group.
- **Parameters**:
  - **`pursuit:number`** : Pursuit group ID
- **Return Value**:
  String (pursuit name) or nil
- **Example**:
  ```lua
  local name = pursuit_sell_name(1)
  if name then
      me:message("Pursuit name: " .. name)
  else
      me:message("No such pursuit.")
  end
  ```

---
### `pursuit_buy`
#### `pursuit_buy(pursuit:number)`

- **Description**:  
  Returns the buy list for a specific pursuit group as a table.
- **Parameters**:
  - **`pursuit:number`** : Pursuit group ID
- **Return Value**:
  Table (each entry: {item object, price})
- **Example**:
  ```lua
  local buy_list = pursuit_buy(1)
  for i = 1, #buy_list do
      local entry = buy_list[i]
      local item_obj = entry[1]
      local price = entry[2]
      me:message("Buy item: " .. tostring(item_obj) .. ", Price: " .. price)
  end
  ```

---
### `timer`
#### `timer()`

- **Description**:  
  Returns the current game timer value.
- **Return Value**:
  Number (timer value)
- **Example**:
  ```lua
  local current_timer = timer()
  me:message("Current timer: " .. current_timer)
  ```

---
### `weather`
#### `weather([value]:number)`

- **Description**:  
  Gets or sets the current weather state.
- **Parameters**:
  - **`value:number`** : Weather state to set (optional)
- **Return Value**:
  getter: Number (weather state); setter: None
- **Example**:
  ```lua
  -- Get weather
  local current_weather = weather()
  me:message("Weather: " .. current_weather)

  -- Set weather
  weather(2)  -- Change weather
  ```

---
### `bright`
#### `bright([value]:number)`

- **Description**:  
  Gets or sets the current brightness level.
- **Parameters**:
  - **`value:number`** : Brightness level to set (optional)
- **Return Value**:
  getter: Number (brightness level); setter: None
- **Example**:
  ```lua
  -- Get brightness
  local current_bright = bright()
  me:message("Brightness: " .. current_bright)

  -- Set brightness
  bright(5)  -- Change brightness
  ```

---
### `name_with`
#### `name_with(pattern:string)`

- **Description**:  
  Returns characters whose names contain the specified pattern.
- **Parameters**:
  - **`pattern:string`** : Name pattern to search for
- **Return Value**:
  Table of character objects
- **Example**:
  ```lua
  local chars = name_with("운영")
  for i = 1, #chars do
      me:message("Found: " .. tostring(chars[i]))
  end
  ```

---
### `assert_korean`
#### `assert_korean(text:string)`

- **Description**:  
  Checks if the given text contains Korean characters.
- **Parameters**:
  - **`text:string`** : Text to check
- **Return Value**:
  Boolean
- **Example**:
  ```lua
  if assert_korean("한글테스트") then
      me:message("Contains Korean")
  else
      me:message("No Korean characters")
  end
  ```

---
### `cp949`
#### `cp949(text:string)`

- **Description**:  
  Converts text to CP949 encoding.
- **Parameters**:
  - **`text:string`** : Text to convert
- **Return Value**:
  String (CP949 encoded text)
- **Example**:
  ```lua
  local encoded = cp949("한글")
  me:message("Encoded: " .. encoded)
  ```

---
### `debug`
#### `debug(message:string)`

- **Description**:  
  Outputs a debug message.
- **Parameters**:
  - **`message:string`** : Debug message to output
- **Return Value**:
  None
- **Example**:
  ```lua
  debug("This is a debug message")
  ```

---
### `name2class`
#### `name2class(name:string)`

- **Description**:  
  Returns the class ID corresponding to the given class name.
- **Parameters**:
  - **`name:string`** : Class name
- **Return Value**:
  Number (class ID) or nil
- **Example**:
  ```lua
  local class_id = name2class("전사")
  if class_id then
      me:message("Class ID: " .. class_id)
  else
      me:message("No such class.")
  end
  ```

---
### `class2name`
#### `class2name(class_id:number)`

- **Description**:  
  Returns the class name corresponding to the given class ID.
- **Parameters**:
  - **`class_id:number`** : Class ID
- **Return Value**:
  String (class name) or nil
- **Example**:
  ```lua
  local class_name = class2name(1)
  if class_name then
      me:message("Class name: " .. class_name)
  else
      me:message("No such class ID.")
  end
  ```

---
### `save`
#### `save()`

- **Description**:  
  Saves the current game state.
- **Return Value**:
  None
- **Example**:
  ```lua
  save()
  me:message("Game saved.")
  ```

---
### `mknpc`
#### `mknpc(npc_name:string, map_name:string, x:number, y:number)`

- **Description**:  
  Creates an NPC at the specified location.
- **Parameters**:
  - **`npc_name:string`** : NPC name to create
  - **`map_name:string`** : Map name where to create
  - **`x:number`** : X coordinate
  - **`y:number`** : Y coordinate
- **Return Value**:
  NPC object or nil
- **Example**:
  ```lua
  local new_npc = mknpc("상인", "국내성", 100, 100)
  if new_npc then
      me:message("NPC created: " .. tostring(new_npc))
  else
      me:message("Failed to create NPC.")
  end
  ```

---
### `maps`
#### `maps()`

- **Description**:  
  Returns a list of all available maps.
- **Return Value**:
  Table of map objects
- **Example**:
  ```lua
  local all_maps = maps()
  for i = 1, #all_maps do
      me:message("Map: " .. tostring(all_maps[i]))
  end
  ```

---
### `shutdown`
#### `shutdown()`

- **Description**:  
  Shuts down the server.
- **Return Value**:
  None
- **Example**:
  ```lua
  me:message("Server shutting down...")
  shutdown()
  ```

---
### `broadcast`
#### `broadcast(message:string)`

- **Description**:  
  Broadcasts a message to all connected players.
- **Parameters**:
  - **`message:string`** : Message to broadcast
- **Return Value**:
  None
- **Example**:
  ```lua
  broadcast("Server maintenance in 5 minutes!")
  ```

---
### `assert_alive`
#### `assert_alive(life:life)`

- **Description**:  
  Checks if the given life object is alive (HP > 0).
- **Parameters**:
  - **`life:life`** : Life object to check
- **Return Value**:
  Boolean
- **Example**:
  ```lua
  if assert_alive(me) then
      me:message("I am alive!")
  else
      me:message("I am dead.")
  end
  ``` 