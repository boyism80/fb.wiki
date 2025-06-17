# Built-in Functions Documentation (Character)

This document describes the functions available for character type objects.

## Table of Contents
- [Basic Information Functions](#basic-info-functions)
  - [look](#look)
  - [color](#color)
  - [sex](#sex)
  - [birthday](#birthday)
  - [active](#active)
  - [title](#title)
- [Stats Functions](#stat-functions)
  - [level](#level)
  - [exp](#exp)
  - [base_hp](#base_hp)
  - [base_mp](#base_mp)
  - [base_str](#base_str)
  - [base_dex](#base_dex)
  - [base_int](#base_int)
  - [base_dam](#base_dam)
  - [base_hit](#base_hit)
- [Item Functions](#item-functions)
  - [item](#item)
  - [items](#items)
  - [equipments](#equipments)
  - [dropitem](#dropitem)
  - [mkitem](#mkitem)
  - [rmitem](#rmitem)
  - [weapon](#weapon)
  - [weapon_damage](#weapon_damage)
  - [armor_color](#armor_color)
- [State and Appearance Functions](#state-functions)
  - [state](#state)
  - [assert_state](#assert_state)
  - [disguise](#disguise)
  - [super_hide](#super_hide)
- [Class and Promotion Functions](#class-functions)
  - [class](#class)
  - [promotion](#promotion)
- [Storage Functions](#storage-functions)
  - [deposited_money](#deposited_money)
  - [stored_item](#stored_item)
  - [store_item](#store_item)
  - [retrieve_item](#retrieve_item)
- [Group and Clan Functions](#group-clan-functions)
  - [group](#group)
  - [create_group](#create_group)
  - [clan](#clan)
  - [create_clan](#create_clan)
  - [destroy_clan](#destroy_clan)
- [Achievement Functions](#achievement-functions)
  - [achievements](#achievements)
  - [achievement](#achievement)
  - [push_achievement](#push_achievement)
  - [erase_achievement](#erase_achievement)
- [Communication Functions](#communication-functions)
  - [whisper](#whisper)
  - [send_mail](#send_mail)
  - [dialog](#dialog)
  - [list](#list)
  - [input](#input)
  - [menu](#menu)
- [Game System Functions](#system-functions)
  - [nation](#nation)
  - [gain](#gain)
  - [detect](#detect)
  - [world](#world)
  - [script](#script)
  - [ad](#ad)
  - [web](#web)
  - [slot](#slot)
- [Mob Functions](#mob-functions)
  - [spawn_mob](#spawn_mob)
  - [spawned_mobs](#spawned_mobs)
  - [creature](#creature)
  - [teleport](#teleport)
  - [summon](#summon)
- [Spell Functions](#spell-functions)
  - [mkspell](#mkspell)
  - [rmspell](#rmspell)

---

### `look`
When called on an object (self) without arguments, returns the character's current appearance ID. When `value:number` is passed, changes the character's appearance to that ID.

#### `look()`
- **Description**:  
  When called without arguments, returns the character's current appearance ID
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Get and display current appearance ID
  local current_look = me:look()
  me:message("Current look ID: " .. current_look)
  ```

#### `look(value:number)`
- **Description**:  
  When `value:number` is passed, changes the character's appearance to that ID
- **Parameters**:
  - **`value:number`**: Appearance ID to set
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Change appearance to ID 45
  me:look(45)
  me:message("Changed look to 45")
  ```

---

### `color`
When called on an object (self) without arguments, returns the character's color value. When `value:number` is passed, sets the character's color to that value.

#### `color()`
- **Description**:  
  When called without arguments, returns the character's color value
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current color value
  local current_color = me:color()
  me:message("Current color: " .. current_color)
  ```

#### `color(value:number)`
- **Description**:  
  When `value:number` is passed, sets the character's color to that value
- **Parameters**:
  - **`value:number`**: Color value to set (0~255 range)
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Change color to 128
  me:color(128)
  me:message("Changed color to 128")
  ```

---

### `sex`
When called on an object (self) without arguments, returns the character's gender as `SEX_MAN` (male) or `SEX_WOMAN` (female). When `SEX_MAN` or `SEX_WOMAN` is passed to `value`, sets the character's gender to that value.

#### `sex()`
- **Description**:  
  When called without arguments, returns the character's gender as `SEX_MAN` (male) or `SEX_WOMAN` (female)
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current gender
  local current_sex = me:sex()
  me:message("Current sex: " .. current_sex)  -- 0 or 1
  ```

#### `sex(value:SEX_MAN|SEX_WOMAN)`
- **Description**:  
  When `SEX_MAN` or `SEX_WOMAN` is passed to `value`, sets the character's gender to that value
- **Parameters**:
  - **`value:SEX_MAN|SEX_WOMAN`**: Gender to set
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Change gender to female
  me:sex(SEX_WOMAN)
  me:message("Changed sex to WOMAN")
  ```

---

### `money`
When called on an object (self) without arguments, returns the money the character possesses. When `value:number` is passed, sets the character's money to that value.

#### `money()`
- **Description**:  
  When called without arguments, returns the money the character possesses
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current money
  local current_money = me:money()
  me:message("Current money: " .. current_money)
  ```

#### `money(value:number)`
- **Description**:  
  When `value:number` is passed, sets the character's money to that value
- **Parameters**:
  - **`value:number`**: Money to set (unsigned 32-bit integer)
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Set money to 10000
  me:money(10000)
  me:message("Set money to 10000")
  ```

---

### `exp`
When called on an object (self) without arguments, returns the character's current experience. When `value:number` is passed, sets the character's experience to that value.

#### `exp()`
- **Description**:  
  When called without arguments, returns the character's current experience
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current experience
  local current_exp = me:exp()
  me:message("Current exp: " .. current_exp)
  ```

#### `exp(value:number)`
- **Description**:  
  When `value:number` is passed, sets the character's experience to that value
- **Parameters**:
  - **`value:number`**: Experience to set (unsigned 32-bit integer)
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Set experience to 5000
  me:exp(5000)
  me:message("Set exp to 5000")
  ```

---

### `item`

This function has two different functionalities:
1. Getting items from inventory
2. Selecting items through dialog

#### `item(target)`

- **Description**:  
  When `target` is passed as an integer (ID), string (name), or item model object (`fb.game.item` or `fb.model.item`), returns the corresponding item from inventory. Returns `nil` if the item is not found.
- **Parameters**:  
  - **`target`**:  
    - **`index:number`**: Inventory slot number (1-based)  
    - **`name:string`**: Item name  
    - **`item_obj:fb.game.item|fb.model.item`**: Item model object  
- **Return Value**:  
  - **`item_obj`** or `nil`
- **Example**:
  ```lua
  -- Get item with ID=100 from inventory
  local itm = me:item(100)
  if itm ~= nil then
    me:message("Got item: " .. itm:name())
  else
    me:message("Item not found")
  end
  ```

#### `item(target, message:string, options:table)`

- **Description**:  
  NPC/Monster (`object_obj`) dialog mode.  
  - Pass object model object to `target`  
  - `message`: Message to display in dialog  
  - `options`: Table in format `{ {item_model_or_name, count}, ... }`  
  After calling, returns the user selection result (index), or `nil` if not selected or cancelled.
- **Parameters**:  
  - **`target:fb.game.object|fb.model.object`**: NPC/Monster model object  
  - **`message:string`**: Message to display in dialog  
  - **`options:table`**: `{ {item_model_or_name, count}, ... }`  
- **Return Value**:  
  - **`number`**: User selection index (1-based) or `nil`
- **Example**:
  ```lua
  local options = { {"도토리", 1}, {"토끼고기", 2} }
  local choice = me:item(npc_obj, "Which potion do you want?", options)
  if choice ~= nil then
    me:message("Selected item index: " .. choice)
  else
    me:message("Cancelled.")
  end
  ```

---

### `items`
#### `items()`

- **Description**:  
  Returns all items in the character's inventory as a table. Index starts from 1, and if there's no item in a slot, there's no entry for that slot.

- **Parameters**: None

- **Return Value**:  
  - **`table`**: In format `{ [index] = item_obj, ... }`

- **Example**:  
  ```lua
  local inv = me:items()
  for idx, it in pairs(inv) do
      me:message("Slot " .. idx .. " has item: " .. it:name())
  end
  ```

---

### `equipments`
#### `equipments()`

- **Description**:  
  Returns all equipment currently equipped by the character as a table. Index uses `EQUIPMENT_PARTS` enum values. If nothing is equipped in a part, that part is not included.

- **Parameters**: None

- **Return Value**:  
  - **`table`**: `{ [part] = item_obj, ... }`. `part` is `EQUIPMENT_PARTS` enum (`WEAPON`, `ARMOR`, etc.)

- **Example**:  
  ```lua
  local eqs = me:equipments()
  for part, it in pairs(eqs) do
      me:message("Part " .. part .. " equipped with: " .. it:name())
  end
  ```

---

### `dropitem`
#### `dropitem(index:number, [drop_all:boolean])`

- **Description**:  
  Drops an item from inventory slot `index` (1-based).  
  - If `drop_all` is `true`, drops all items in that slot.  
  - If omitted or `false`, drops only one item.

- **Parameters**:  
  - **`index:number`**: Slot number to drop from (1-based)  
  - **`drop_all:boolean`**: Whether to drop the entire stack

- **Return Value**:  
  - **`item_obj`**: Dropped item object  
  - **`nil`** if no item exists

- **Example**:  
  ```lua
  -- Drop one item from slot 2
  local dropped = me:dropitem(2)
  if dropped == nil then
      me:message("Nothing dropped from slot 2")
  else
      me:message("Dropped item: " .. dropped:name())
  end

  -- Drop all items from slot 3
  local dropped_all = me:dropitem(3, true)
  if dropped_all == nil then
      me:message("Nothing dropped from slot 3")
  else
      me:message("Dropped all items from slot 3")
  end
  ```

---

### `mkitem`
#### `mkitem(name:string, [count:number], [store:boolean])`

- **Description**:  
  Creates `count` amount of item model `name:string` at the current position.  
  - If `store` is `true` (default), puts the created item in inventory.  
  - If `store` is `false`, the item is not put in inventory but created at the current position coordinates.

- **Parameters**:  
  - **`name:string`**: Item model name to create  
  - **`count:number`**: Number to create  
  - **`store:boolean`**: Whether to store in inventory

- **Return Value**:  
  - **`item_obj`**: Created item object  
  - **`nil`** if creation failed

- **Example**:  
  ```lua
  -- Create 5 도토리 in inventory
  local new_it = me:mkitem("도토리", 5)
  if new_it == nil then
      me:message("Failed to create 도토리")
  else
      me:message("Created 도토리 x5: " .. new_it:name())
  end

  -- Create 3 토끼고기 at current position without storing in inventory
  local temp_it = me:mkitem("토끼고기", 3, false)
  if temp_it == nil then
      me:message("Failed to create 토끼고기")
  else
      me:message("Created 토끼고기 x3 at position")
  end
  ```

---

### `rmitem`
#### `rmitem(item_ref|model_ref|string|index:number, [count:number], [delete_type:ITEM_DELETE_TYPE])`

- **Description**:  
  Removes (destroys) items from inventory.  
  1. **`item_ref:fb.game.item`**: When item object is passed, removes that object.  
  2. **`model_ref:fb.model.item`**: When model object is passed, removes items of that model.  
  3. **`string`**: When item name is passed, removes items with that model name.  
  4. **`index:number`**: When slot number (1-based) is passed, removes item from that slot.  

  If `count` is specified, removes that many items.  
  If `delete_type` is specified, determines removal method like `ITEM_DELETE_TYPE_REMOVED`, `DROP`, `EAT`, etc.

- **Parameters**:  
  - **`item_ref:fb.game.item`**, **`model_ref:fb.model.item`**, **`name:string`**, **`index:number`**: Item identifier to remove  
  - **`count:number`**: Number to remove  
  - **`delete_type:ITEM_DELETE_TYPE`**: Removal method

- **Return Value**:  
  - None (always `nil`, internal exceptions ignored)

- **Example**:  
  ```lua
  -- Remove one item from slot 4
  me:rmitem(4)

  -- Remove 2 "목도" items
  me:rmitem("목도", 2)

  -- Remove specific item object
  local inv = me:items()
  local it_obj = inv[1]
  if it_obj ~= nil then
      me:rmitem(it_obj, 1, ITEM_DELETE_TYPE_DESTROY)
      me:message("Destroyed item: " .. it_obj:name())
  end
  ```

---

### `weapon`
When called on an object (self) without arguments, returns the equipped weapon object. When `weapon_obj:fb.game.weapon` is passed, equips that weapon.

#### `weapon()`
- **Description**:  
  When called without arguments, returns the equipped weapon object
- **Parameters**: None
- **Return Value**: `weapon_obj`
- **Example**:
  ```lua
  -- Getter example
  local w = me:weapon()
  if w == nil then
      me:message("No weapon equipped")
  else
      me:message("Equipped weapon: " .. w:name())
  end
  ```

#### `weapon(weapon_obj:fb.game.weapon)`
- **Description**:  
  When `weapon_obj:fb.game.weapon` is passed, equips that weapon
- **Parameters**:
  - **`weapon_obj:fb.game.weapon`**: Weapon object to equip
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example
  local inv = me:items()
  if inv[1] ~= nil then
      me:weapon(inv[1])
      me:message("Equipped new weapon")
  end
  ```

---

### `weapon_damage`
When called on an object (self) without arguments, returns the character's weapon damage. When `value:number` is passed, sets the character's weapon damage to that value.

#### `weapon_damage()`
- **Description**:  
  When called without arguments, returns the character's weapon damage
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example
  local wd = me:weapon_damage()
  me:message("Weapon damage: " .. wd)
  ```

#### `weapon_damage(value:number)`
- **Description**:  
  When `value:number` is passed, sets the character's weapon damage to that value
- **Parameters**:
  - **`value:number`**: Weapon damage to set
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example
  me:weapon_damage(150)
  me:message("Set weapon damage to 150")
  ```

---

### `state`
When called on an object (self) without arguments, returns the character's current state (`STATE`). When `value:STATE` is passed, sets the character's state to that value.

#### `state()`
- **Description**:  
  When called without arguments, returns the character's current state (`STATE`)
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current state
  local st = me:state()
  me:message("Current state: " .. st)
  ```

#### `state(value:STATE)`
- **Description**:  
  When `value:STATE` is passed, sets the character's state to that value
- **Parameters**:
  - **`value:STATE`**: State to set (e.g., `STATE_NORMAL(0)`, `STATE_GHOST(1)`, `STATE_TRANSLUCENCY`, etc.)
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Change state to translucency
  me:state(STATE_TRANSLUCENCY)
  me:message("Changed state to TRANSLUCENCY")
  ```

---

### `assert_state`
#### `assert_state(states...)`

- **Description**:  
  Checks multiple `STATE` values passed as arguments to verify if the character satisfies all those states. Returns an exception message as a string if not satisfied.

- **Parameters**:  
  - **`states...`**: Multiple `STATE` values (`STATE_GHOST`, `STATE_RIDING`, etc.)

- **Return Value**:  
  - **`string`**: Exception message if conditions fail  
  - `nil` if conditions are satisfied

- **Example**:  
  ```lua
  local error = me:assert_state(STATE_GHOST, STATE_RIDING)
  if error ~= nil then
      me:message(error)
      return false
  end
  ```

---

### `disguise`
When called on an object (self) without arguments or when not given a non-nil value, returns the disguised model ID if the character is disguised, otherwise returns `nil`. When `value:number` is passed, disguises the character as that model ID.

#### `disguise()`
- **Description**:  
  When called without arguments or when not given a non-nil value, returns the disguised model ID if the character is disguised, otherwise returns `nil`
- **Parameters**: None
- **Return Value**: `number` or `nil`
- **Example**:
  ```lua
  -- Getter example: Check current disguise state
  local dv = me:disguise()
  if dv == nil then
      me:message("Not disguised")
  else
      me:message("Disguised as model ID: " .. dv)
  end
  ```

#### `disguise(value:number|nil)`
- **Description**:  
  When `value:number` is passed, disguises the character as that model ID. When `nil` is passed, removes disguise.
- **Parameters**:
  - **`value:number`**: Disguise model ID to set
  - **`value:nil`**: Remove disguise
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Disguise as model ID 102
  me:disguise(102)
  me:message("Disguised as model 102")
  
  -- Remove disguise
  me:disguise(nil)
  me:message("Disguise removed")
  ```

---

### `class`
When called on an object (self) without arguments, returns the character's class (`CLASS`). When `value:CLASS` is passed, sets the character's class to that value.

#### `class()`
- **Description**:  
  When called without arguments, returns the character's class (`CLASS`)
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current class
  local cls = me:class()
  me:message("Current class: " .. cls)
  ```

#### `class(value:CLASS)`
- **Description**:  
  When `value:CLASS` is passed, sets the character's class to that value
- **Parameters**:
  - **`value:CLASS`**: Class to set (`CLASS_WARRIOR(1)`, `CLASS_MAGE(3)`, etc.)
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Change class to mage
  me:class(CLASS_MAGE)
  me:message("Changed class to MAGE")
  ```

---

### `promotion`
When called on an object (self) without arguments, returns the character's current promotion (job advancement) state value. When `value:number` is passed, changes the character's promotion state to that value.

#### `promotion()`
- **Description**:  
  When called without arguments, returns the character's current promotion (job advancement) state value
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current promotion state
  local promo = me:promotion()
  me:message("Current promotion: " .. promo)
  ```

#### `promotion(value:number)`
- **Description**:  
  When `value:number` is passed, changes the character's promotion state to that value
- **Parameters**:
  - **`value:number`**: Promotion state to set
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Change promotion state to 2
  me:promotion(2)
  me:message("Changed promotion to 2")
  ```

---

### `level`
When called on an object (self) without arguments, returns the character's current level. When `value:number` is passed, sets the character's level to that value (0~255 range).

#### `level()`
- **Description**:  
  When called without arguments, returns the character's current level
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current level
  local lv = me:level()
  me:message("Current level: " .. lv)
  ```

#### `level(value:number)`
- **Description**:  
  When `value:number` is passed, sets the character's level to that value (0~255 range)
- **Parameters**:
  - **`value:number`**: Level to set (0~255)
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Set level to 50
  me:level(50)
  me:message("Set level to 50")
  ```

---

### `title`
Gets or sets the character's title.

#### `title()`
- **Description**:  
  Returns the character's current title string
- **Parameters**: None
- **Return Value**: `string` (current title)
- **Example**:
  ```lua
  -- Get title
  local t = me:title()
  me:message("Current Title: " .. (t or "None"))
  ```

#### `title(value:string)`
- **Description**:  
  Sets the character's title to `value`
- **Parameters**:  
  - **`value:string`**: Title to set
- **Return Value**: None
- **Example**:
  ```lua
  -- Set title
  me:title("Champion")
  me:message("Set Title to Champion")
  ```

---

### `deposited_money`
When called on an object (self) without arguments, returns the money the character has deposited in the bank. When `value:number` is passed, sets the deposited money to that value.

#### `deposited_money()`
- **Description**:  
  When called without arguments, returns the money the character has deposited in the bank
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- Getter example: Display current deposited money
  local dep = me:deposited_money()
  me:message("Deposited money: " .. dep)
  ```

#### `deposited_money(value:number)`
- **Description**:  
  When `value:number` is passed, sets the deposited money to that value
- **Parameters**:
  - **`value:number`**: Deposited money to set
- **Return Value**: None
- **Example**:
  ```lua
  -- Setter example: Change deposited money to 20000
  me:deposited_money(20000)
  me:message("Set deposited money to 20000")
  ```

---

### `stored_item`
Provides four modes for querying items stored in the bank.

#### `stored_item()`
- **Description**:  
  When called without arguments, returns all items stored in the bank as an array
- **Parameters**: None
- **Return Value**: `table` in format `{ [1]=item1, [2]=item2, … }`
- **Example**:
  ```lua
  -- Get all stored items from bank
  local items = me:stored_item()
  for i, it in ipairs(items) do
    me:message("Stored item #" .. i .. ": " .. it:name())
  end
  ```

#### `stored_item(index:number)`
- **Description**:  
  Returns the item at 0-based index from stored items, or `nil` if not found
- **Parameters**: `index:number` - 0-based index
- **Return Value**: `item_obj` or `nil`
- **Example**:
  ```lua
  -- Query item at index 0
  local itm0 = me:stored_item(0)
  if itm0 ~= nil then
    me:message("Stored item at index 0: " .. itm0:name())
  else
    me:message("No item at index 0")
  end
  ```

#### `stored_item(name:string)`
- **Description**:  
  Returns the stored item with the specified name, or `nil` if not found
- **Parameters**: `name:string` - Item name
- **Return Value**: `item_obj` or `nil`

#### `stored_item(item_obj:fb.game.item)`
- **Description**:  
  Returns the stored item matching the given item object's model, or `nil` if not found
- **Parameters**: `item_obj:fb.game.item` - Item object to search for
- **Return Value**: `item_obj` or `nil`

---

### `store_item`
#### `store_item(item_obj:fb.game.item, [count:number])`
- **Description**:  
  Stores an item from inventory to the bank
- **Parameters**:
  - **`item_obj:fb.game.item`**: Inventory item object to store
  - **`count:number`**: Number of items to store
- **Return Value**: `boolean` - Success status
- **Example**:
  ```lua
  -- Store first inventory item to bank (1 item)
  local inv = me:items()
  local it = inv[1]
  if it ~= nil then
      local ok = me:store_item(it, 1)
      if ok then
          me:message("Stored 1 item to bank")
      else
          me:message("Failed to store item")
      end
  end
  ```

---

### `retrieve_item`
#### `retrieve_item(item_obj:fb.game.item, [count:number])`
- **Description**:  
  Retrieves an item from bank storage to inventory
- **Parameters**:
  - **`item_obj:fb.game.item`**: Bank storage item object
  - **`count:number`**: Number of items to retrieve
- **Return Value**: `item_obj` - New item object, or `nil` if failed
- **Example**:
  ```lua
  -- Retrieve first stored item from bank
  local stored = me:stored_item()
  local sit = stored[1]
  if sit ~= nil then
      local ret = me:retrieve_item(sit, 1)
      if ret ~= nil then
          me:message("Retrieved item: " .. ret:name())
      else
          me:message("Failed to retrieve item")
      end
  end
  ```

---

### `group`
#### `group(name:string)`
- **Description**:  
  Creates a group, invites, or expels a user based on current group status
- **Parameters**: `name:string` - Target user name
- **Return Value**: `boolean` - Success status
- **Example**:
  ```lua
  local success = me:group("PlayerName")
  if success then
      me:message("Group operation successful")
  else
      me:message("Group operation failed")
  end
  ```

---

### `create_group`
#### `create_group(name:string)`
- **Description**:  
  Creates a new group with the specified user or invites/expels from existing group
- **Parameters**: `name:string` - User name
- **Return Value**: `boolean` - Success status

---

### `clan`
#### `clan()`
- **Description**:  
  Returns the clan object the character currently belongs to
- **Parameters**: None
- **Return Value**: `fb.game.clan` or `nil` if not in a clan
- **Example**:
  ```lua
  -- Check if in a clan
  local my_clan = me:clan()
  if my_clan == nil then
      me:message("You are not in a clan")
  else
      me:message("Your clan: " .. my_clan:name())
  end
  ```

---

### `create_clan`
#### `create_clan(name:string)`
- **Description**:  
  Creates a new clan or invites/expels users from existing clan
- **Parameters**: `name:string` - Clan name or user name to invite/expel
- **Return Value**: `string` (error message) or `nil` (success)
- **Example**:
  ```lua
  -- Create new clan when not in one
  local error = me:create_clan("Iron_Legion")
  if error ~= nil then
      me:dialog(npc, error)
  else
      me:dialog(npc, "Clan created: Iron_Legion")
  end
  ```

---

### `destroy_clan`
#### `destroy_clan()`
- **Description**:  
  Disbands the clan the character belongs to
- **Parameters**: None
- **Return Value**: `string` (error message) or `nil` (success)
- **Example**:
  ```lua
  local error = me:destroy_clan()
  if error ~= nil then
      me:message(error)
  else
      me:message("Clan successfully disbanded")
  end
  ```

---

### `achievements`
#### `achievements()`
- **Description**:  
  Returns the character's achievement objects as a table
- **Parameters**: None
- **Return Value**: `table` in format `{ [1]=achievement1, [2]=achievement2, … }`
- **Example**:
  ```lua
  local trs = me:achievements()
  for i, t in ipairs(trs) do
      me:message("Achievement[" .. i .. "] ID: " .. t:id())
  end
  ```

---

### `achievement`
#### `achievement(index:number)`
- **Description**:  
  Returns the achievement object at the specified index (1-based)
- **Parameters**: `index:number` - 1-based index
- **Return Value**: `achievement_obj` or `nil`
- **Example**:
  ```lua
  local t1 = me:achievement(1)
  if t1 == nil then
      me:message("No achievement at index 1")
  else
      me:message("Achievement 1 ID: " .. t1:id())
  end
  ```

---

### `push_achievement`
#### `push_achievement(achievement_id_or_obj, [text:string])`
- **Description**:  
  Adds a new achievement to the character's achievement list
- **Parameters**:
  - **`achievement_id:number`** or **`achievement_obj:fb.game.achievement`**: Achievement to add
  - **`text:string`**: Achievement description text
- **Return Value**: `achievement_obj` - New achievement object, or `nil` if failed
- **Example**:
  ```lua
  -- Add achievement by ID
  local new_tr = me:push_achievement(5, "Found secret route")
  if new_tr ~= nil then
      me:message("Pushed achievement ID 5")
  end
  ```

---

### `erase_achievement`
#### `erase_achievement(index:number)`
- **Description**:  
  Deletes the achievement at the specified index (1-based)
- **Parameters**: `index:number` - 1-based index
- **Return Value**: `boolean` - Success status
- **Example**:
  ```lua
  local ok = me:erase_achievement(2)
  if ok then
      me:message("Erased achievement 2")
  else
      me:message("Failed to erase achievement 2")
  end
  ```

---

### `whisper`
#### `whisper(to:string, message:string)`
- **Description**:  
  Sends a whisper message to the target character
- **Parameters**:
  - **`to:string`**: Target character name
  - **`message:string`**: Message to send
- **Return Value**: `nil` or exception message (string)
- **Example**:
  ```lua
  me:whisper("다람쥐", "Hello there!")
  ```

---

### `send_mail`
#### `send_mail(target:string, title:string, content:string[, items:table])`
- **Description**:  
  Sends mail to the specified target
- **Parameters**:
  - **`target:string`**: Recipient character name
  - **`title:string`**: Mail title
  - **`content:string`**: Mail content
  - **`items:table`**: (Optional) Items to attach
- **Return Value**: None
- **Example**:
  ```lua
  me:send_mail("운영자", "테스트", "안녕하세요")
  ```

---

### `nation`
#### `nation(value:NATION)`
- **Description**:  
  Sets or returns the character's nation
- **Parameters**: `value:NATION` - Nation to set
- **Return Value**: `number` (current nation) when getting, none when setting
- **Example**:
  ```lua
  -- Getter example
  local nt = me:nation()
  me:message("Current nation: " .. nt)

  -- Setter example: Change to BUYEO
  me:nation(NATION_BUYEO)
  me:message("Changed nation to BUYEO")
  ```

---

### `gain`
#### `gain(item1:fb.game.item, item2:fb.game.item, ...)`
- **Description**:  
  Adds one or more item objects to inventory
- **Parameters**: `item1:fb.game.item, item2:fb.game.item, ...` - Item objects to add
- **Return Value**: None
- **Example**:
  ```lua
  local inv = me:items()
  if inv[1] ~= nil and inv[2] ~= nil then
      me:gain(inv[1], inv[2])
      me:message("Gained items from provided objects")
  end
  ```

---

### `detect`
#### `detect(value:boolean)`
- **Description**:  
  Gets or sets the character's invisibility detection ability
- **Parameters**: `value:boolean` - Enable/disable detection
- **Return Value**: `boolean` when getting, none when setting
- **Example**:
  ```lua
  -- Getter example
  local d = me:detect()
  me:message("Detect on? " .. tostring(d))

  -- Setter example
  me:detect(true)
  me:message("Enabled detect")
  ```

---

### `spawn_mob`
Provides three modes for spawning monsters around the character or at specified locations.

#### `spawn_mob(name:string)`
- **Description**:  
  Spawns a monster at the character's current position
- **Parameters**: `name:string` - Monster model name to spawn
- **Return Value**: `mob_obj` or `nil`
- **Example**:
  ```lua
  -- Spawn '다람쥐' at character position
  local m1 = me:spawn_mob("다람쥐")
  if m1 ~= nil then
      me:message("Spawned squirrel at my position")
  end
  ```

#### `spawn_mob(name:string, pos_table:table)`
- **Description**:  
  Spawns a monster at specified coordinates
- **Parameters**:
  - **`name:string`**: Monster model name
  - **`pos_table:table`**: `{ x:number, y:number }` format table
- **Return Value**: `mob_obj` or `nil`
- **Example**:
  ```lua
  -- Spawn '토끼' at coordinates {100,150}
  local m2 = me:spawn_mob("토끼", {100, 150})
  if m2 ~= nil then
      me:message("Spawned rabbit at (100,150)")
  end
  ```

#### `spawn_mob(name:string, x:number, y:number, owned:boolean)`
- **Description**:  
  Spawns a monster at specified coordinates with ownership setting
- **Parameters**:
  - **`name:string`**: Monster model name
  - **`x:number`**, **`y:number`**: Coordinates
  - **`owned:boolean`**: Ownership setting (`true` if character owns)
- **Return Value**: `mob_obj` or `nil`
- **Example**:
  ```lua
  -- Spawn '토끼' at (100,150) without ownership
  local m3 = me:spawn_mob("토끼", 100, 150, false)
  if m3 ~= nil then
      me:message("Spawned rabbit at (100,150) without ownership")
  end
  ```

---

### `spawned_mobs`
#### `spawned_mobs()`
- **Description**:  
  Returns all monster objects spawned by the character as a table
- **Parameters**: None
- **Return Value**: `table` in format `{ [1]=mob1, [2]=mob2, … }`
- **Example**:
  ```lua
  local mobs = me:spawned_mobs()
  for i, mb in ipairs(mobs) do
      me:message("Spawned mob[" .. i .. "]: " .. mb:name())
  end
  ```

---

### `mkspell`
#### `mkspell(name:string)`
- **Description**:  
  Adds a spell to the character's spell list
- **Parameters**: `name:string` - Spell name to add
- **Return Value**: `number` - Added slot index (1-based), or `0` if failed
- **Example**:
  ```lua
  local slot = me:mkspell("비영사천문")
  if slot == 0 then
      me:message("Failed to add spell")
  else
      me:message("Added spell at slot: " .. slot)
  end
  ```

---

### `rmspell`
Provides three functions for removing spells from the character's spell list.

#### `rmspell()`
- **Description**:  
  Removes all spells known by the character
- **Parameters**: None
- **Return Value**: None
- **Example**:
  ```lua
  -- Remove all spells
  me:rmspell()
  me:message("Removed all spells")
  ```

#### `rmspell(slot:number)`
- **Description**:  
  Removes the spell in the specified slot
- **Parameters**: `slot:number` - Slot index to remove (1-based)
- **Return Value**: None
- **Example**:
  ```lua
  -- Remove spell in first slot
  me:rmspell(1)
  me:message("Removed spell in slot 1")
  ```

#### `rmspell(name:string)`
- **Description**:  
  Removes the spell with the specified name
- **Parameters**: `name:string` - Name of spell to remove
- **Return Value**: None
- **Example**:
  ```lua
  -- Remove spell named "비영사천문"
  me:rmspell("비영사천문")
  me:message("Removed spell '비영사천문'")
  ```

--- 