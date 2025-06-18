# Built-in Functions Documentation (Character)

This document describes functions available to character type objects.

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

### look
Provides functionality to get or set the character's appearance ID.

#### `look()`
- **Description**:  
  Returns the character's current appearance ID.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`:  Current appearance ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:look(tonumber(value))
  ```

#### `look(value:number)`
- **Description**:  
  Sets the character's appearance to the specified ID.
- **Parameters**:  
  - `value:number`:  Appearance ID to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:look(me:look() + 1)
  ```

---

### color
Provides functionality to get or set the character's color.

#### `color()`
- **Description**:  
  Returns the character's current color value.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current color value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:color(tonumber(value))
  ```

#### `color(value:number)`
- **Description**:  
  Sets the character's color to the specified value.
- **Parameters**:  
  - `value:number`: Color value to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:color(tonumber(value))
  ```

---

### sex
Provides functionality to get or set the character's gender.

#### `sex()`
- **Description**:  
  Returns the character's current gender.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Gender value (SEX_MAN = 0, SEX_WOMAN = 1)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:sex() == SEX_MAN then
      me:sex(SEX_WOMAN)
  else
      me:sex(SEX_MAN)
  end
  ```

#### `sex(value:number)`
- **Description**:  
  Sets the character's gender to the specified value.
- **Parameters**:  
  - `value:number`: Gender value (SEX_MAN = 0, SEX_WOMAN = 1)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:sex() == SEX_MAN then
      me:sex(SEX_WOMAN)
  else
      me:sex(SEX_MAN)
  end
  ```

---

### money
Provides functionality to get or set the character's money.

#### `money()`
- **Description**:  
  Returns the character's current money amount.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current money amount
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local money = me:money()
  if money < price then
      me:dialog(npc, '돈이 모자랍니다.')
      return true
  end
  ```

#### `money(value:number)`
- **Description**:  
  Sets the character's money to the specified amount.
- **Parameters**:  
  - `value:number`: Money amount to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:money(me:money() + tonumber(money))
  ```

---

### exp
Provides functionality to get or set the character's experience points.

#### `exp()`
- **Description**:  
  Returns the character's current experience points.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current experience points
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local exp = table.unpack(args)
  exp = tonumber(exp)
  me:exp(exp)
  ```

#### `exp(value:number)`
- **Description**:  
  Sets the character's experience points to the specified amount.
- **Parameters**:  
  - `value:number`: Experience points to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local exp = table.unpack(args)
  exp = tonumber(exp)
  me:exp(exp)
  ```

---

### item
Provides multiple ways to access items in the character's inventory.

#### `item(index:number)`
- **Description**:  
  Returns the item at the specified inventory slot index.
- **Parameters**:  
  - `index:number`: Inventory slot index (0-based)
- **Return Value**:  
  - `fb.game.item|nil`: Item object or nil if slot is empty
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item = me:item(0)
  if item then
      me:message("First slot item: " .. item:model():name())
  end
  ```

#### `item(name:string)`
- **Description**:  
  Finds and returns the first item with the specified name.
- **Parameters**:  
  - `name:string`: Item name to search for
- **Return Value**:  
  - `fb.game.item|nil`: Item object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item = me:item("도토리")
  if item then
      me:message("Found acorn")
  end
  ```

#### `item(model:fb.model.item)`
- **Description**:  
  Finds and returns the first item matching the specified model.
- **Parameters**:  
  - `model:fb.model.item`: Item model to search for
- **Return Value**:  
  - `fb.game.item|nil`: Item object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item = me:item("도토리")
  if item then
      me:rmitem("도토리", 1)
  end
  ```

---

### items
#### `items()`

- **Description**:  
  Returns a table containing all non-empty items in the character's inventory.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table with slot indices as keys and item objects as values
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  for slot, item in pairs(me:items()) do
      me:message("Slot " .. slot .. ": " .. item:model():name())
  end
  ```

---

### equipments
#### `equipments()`

- **Description**:  
  Returns a table containing all equipped items.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table with equipment parts as keys and equipment objects as values
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  for parts, equipment in pairs(me:equipments()) do
      local model = equipment:model()
      me:message("Equipped: " .. model:name())
  end
  ```

---

### dropitem
#### `dropitem(index:number, drop_all:boolean)`

- **Description**:  
  Drops an item from the specified inventory slot.
- **Parameters**:  
  - `index:number`: Inventory slot index (1-based)
  - `drop_all:boolean`: If true, drops entire stack; if false, drops one item
- **Return Value**:  
  - `fb.game.item|nil`: Dropped item object or nil if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local dropped = me:dropitem(1, false)  -- Drop one item from slot 1
  ```

---

### mkitem
#### `mkitem(name:string, count:number, store:boolean)`

- **Description**:  
  Creates an item and adds it to the character's inventory.
- **Parameters**:  
  - `name:string`: Name of the item to create
  - `count:number`: Number of items to create (default: 1)
  - `store:boolean`: Whether to store in inventory (default: true)
- **Return Value**:  
  - `fb.game.item|nil`: Created item object or nil if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:mkitem(name, tonumber(count))
  ```

---

### rmitem
#### `rmitem(target, count:number, delete_type:number)`

- **Description**:  
  Removes items from the character's inventory.
- **Parameters**:  
  - `target`: Can be item object, model object, slot index, or item name
  - `count:number`: Number of items to remove (default: 1)
  - `delete_type:number`: Deletion type (default: REMOVED)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:rmitem(item"���丮", 1, ITEM_DELETE_TYPE_REDUCE)
  ```

---

### deposited_money
Provides functionality to get or set deposited money (bank money).

#### `deposited_money()`
- **Description**:  
  Returns the character's deposited money amount.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current deposited money amount
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local deposited = me:deposited_money()
  me:message("Deposited money: " .. deposited)
  ```

#### `deposited_money(value:number)`
- **Description**:  
  Sets the character's deposited money to the specified amount.
- **Parameters**:  
  - `value:number`: Deposited money amount to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:deposited_money(me:deposited_money() + 10000)
  ```

---

### stored_item
Provides functionality to access stored items.

#### `stored_item()`
- **Description**:  
  Returns a table containing all stored items.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table with indices as keys and stored item objects as values
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  for i, stored_item in pairs(me:stored_item()) do
      me:message("Stored item: " .. stored_item:model():name())
  end
  ```

#### `stored_item(index:number)`
- **Description**:  
  Returns the stored item at the specified index.
- **Parameters**:  
  - `index:number`: Index of the stored item
- **Return Value**:  
  - `fb.game.item|nil`: Stored item object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local stored = me:stored_item(0)
  if stored then
      me:message("First stored item: " .. stored:model():name())
  end
  ```

---

### store_item
#### `store_item(item:fb.game.item, count:number)`

- **Description**:  
  Stores an item from inventory to storage.
- **Parameters**:  
  - `item:fb.game.item`: Item object to store
  - `count:number`: Number of items to store (default: 1)
- **Return Value**:  
  - `boolean`: True if successful, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item = me:item("도토리")
  if item and me:store_item(item, 5) then
      me:message("Stored 5 acorns")
  end
  ```

---

### retrieve_item
#### `retrieve_item(item:fb.game.item, count:number)`

- **Description**:  
  Retrieves a stored item back to inventory.
- **Parameters**:  
  - `item:fb.game.item`: Stored item object to retrieve
  - `count:number`: Number of items to retrieve (default: 1)
- **Return Value**:  
  - `fb.game.item|nil`: Retrieved item object or nil if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local stored = me:stored_item(0)
  if stored then
      local retrieved = me:retrieve_item(stored, 1)
      if retrieved then
          me:message("Retrieved item")
      end
  end
  ```

---

### weapon
Provides functionality to get or set the character's equipped weapon.

#### `weapon()`
- **Description**:  
  Returns the character's currently equipped weapon.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.game.weapon|nil`: Equipped weapon object or nil if none
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local weapon = me:weapon()
  if weapon ~= nil and weapon:model():name() == message then
      me:message(string.format('%s 푸른 빛으로 빛납니다.', name_with(message, '은', '는')))
      me:weapon_damage(damage)
      return true
  end
  ```

#### `weapon(weapon:fb.game.weapon)`
- **Description**:  
  Equips the specified weapon.
- **Parameters**:  
  - `weapon:fb.game.weapon`: Weapon object to equip
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local weapon = me:item("목검")
  if weapon then
      me:weapon(weapon)
  end
  ```

---

### title
Provides functionality to get or set the character's title.

#### `title()`
- **Description**:  
  Returns the character's current title.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Current title
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local title = you:title()
  if title == nil then
      title = ''
  else
      title = string.format('%s\n', title)
  end
  ```

#### `title(value:string)`
- **Description**:  
  Sets the character's title to the specified string.
- **Parameters**:  
  - `value:string`: Title to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:title(value)
  ```

---

### gain
#### `gain(...items:fb.game.item)`

- **Description**:  
  Adds multiple items to the character's inventory at once.
- **Parameters**:  
  - `...items:fb.game.item`: Variable number of item objects to add
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local items = map:belows(x, y, OBJECT_TYPE_ITEM)
  me:gain(table.unpack(items))
  ```

---

### weapon_damage
Provides functionality to get or set the character's weapon damage.

#### `weapon_damage()`
- **Description**:  
  Returns the character's current weapon damage.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current weapon damage
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:weapon_damage(damage)
  ```

#### `weapon_damage(value:number)`
- **Description**:  
  Sets the character's weapon damage to the specified value.
- **Parameters**:  
  - `value:number`: Weapon damage to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:weapon_damage(damage)
  ```

---

### armor_color
Provides functionality to get or set the character's armor color.

#### `armor_color()`
- **Description**:  
  Returns the character's current armor color.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number|nil`: Current armor color or nil if not set
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:armor_color(tonumber(value))
  ```

#### `armor_color(value:number|nil)`
- **Description**:  
  Sets the character's armor color to the specified value.
- **Parameters**:  
  - `value:number|nil`: Armor color to set (nil to remove color)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:armor_color(10)  -- Set to black color for north team
  ```

---

### detect
Provides functionality to get or set the character's detect ability.

#### `detect()`
- **Description**:  
  Returns whether the character has detect ability enabled.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: True if detect is enabled, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:detect() then
      me:message("Detect is enabled")
  end
  ```

#### `detect(value:boolean)`
- **Description**:  
  Sets the character's detect ability.
- **Parameters**:  
  - `value:boolean`: True to enable detect, false to disable
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:detect(true)  -- Enable detect
  ```

---

### base_hp
Provides functionality to get or set the character's base HP.

#### `base_hp()`
- **Description**:  
  Returns the character's base HP (without equipment bonuses).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base HP value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local value = table.unpack(args)
  me:base_hp(tonumber(value))
  me:hp(me:maxhp())
  ```

#### `base_hp(value:number)`
- **Description**:  
  Sets the character's base HP to the specified value.
- **Parameters**:  
  - `value:number`: Base HP to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local value = table.unpack(args)
  me:base_hp(tonumber(value))
  me:hp(me:maxhp())
  if me:state() == STATE_GHOST then
      me:state(STATE_NORMAL)
  end
  ```

---

### base_mp
Provides functionality to get or set the character's base MP.

#### `base_mp()`
- **Description**:  
  Returns the character's base MP (without equipment bonuses).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base MP value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local base_mp = me:base_mp()
  me:message("Base MP: " .. base_mp)
  ```

#### `base_mp(value:number)`
- **Description**:  
  Sets the character's base MP to the specified value.
- **Parameters**:  
  - `value:number`: Base MP to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:base_mp(500)
  ```

---

### base_str
Provides functionality to get or set the character's base strength.

#### `base_str()`
- **Description**:  
  Returns the character's base strength (without equipment bonuses).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base strength value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local base_str = me:base_str()
  me:message("Base strength: " .. base_str)
  ```

#### `base_str(value:number)`
- **Description**:  
  Sets the character's base strength to the specified value.
- **Parameters**:  
  - `value:number`: Base strength to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local value = table.unpack(args)
  me:base_str(tonumber(value))
  ```

---

### base_dex
Provides functionality to get or set the character's base dexterity.

#### `base_dex()`
- **Description**:  
  Returns the character's base dexterity (without equipment bonuses).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base dexterity value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local base_dex = me:base_dex()
  me:message("Base dexterity: " .. base_dex)
  ```

#### `base_dex(value:number)`
- **Description**:  
  Sets the character's base dexterity to the specified value.
- **Parameters**:  
  - `value:number`: Base dexterity to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local value = table.unpack(args)
  me:base_dex(tonumber(value))
  ```

---

### base_int
Provides functionality to get or set the character's base intelligence.

#### `base_int()`
- **Description**:  
  Returns the character's base intelligence (without equipment bonuses).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base intelligence value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local base_int = me:base_int()
  me:message("Base intelligence: " .. base_int)
  ```

#### `base_int(value:number)`
- **Description**:  
  Sets the character's base intelligence to the specified value.
- **Parameters**:  
  - `value:number`: Base intelligence to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local value = table.unpack(args)
  me:base_int(tonumber(value))
  ```

---

### base_dam
Provides functionality to get or set the character's base damage.

#### `base_dam()`
- **Description**:  
  Returns the character's base damage (without equipment bonuses).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base damage value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local base_dam = me:base_dam()
  me:message("Base damage: " .. base_dam)
  ```

#### `base_dam(value:number)`
- **Description**:  
  Sets the character's base damage to the specified value.
- **Parameters**:  
  - `value:number`: Base damage to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:base_dam(20)
  ```

---

### base_hit
Provides functionality to get or set the character's base hit rate.

#### `base_hit()`
- **Description**:  
  Returns the character's base hit rate (without equipment bonuses).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base hit rate value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local base_hit = me:base_hit()
  me:message("Base hit rate: " .. base_hit)
  ```

#### `base_hit(value:number)`
- **Description**:  
  Sets the character's base hit rate to the specified value.
- **Parameters**:  
  - `value:number`: Base hit rate to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:base_hit(80)
  ```

---

### nation
Provides functionality to get or set the character's nation.

#### `nation()`
- **Description**:  
  Returns the character's current nation.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Nation value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local nation = me:nation()
  me:message("Your nation: " .. nation)
  ```

#### `nation(value:number)`
- **Description**:  
  Sets the character's nation to the specified value.
- **Parameters**:  
  - `value:number`: Nation value to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:nation(1)
  ```

---

### birthday
Provides functionality to get or set the character's birthday.

#### `birthday()`
- **Description**:  
  Returns the character's birthday. Returns `nil` if no birthday is set.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number|nil`: Birthday value or nil if not set
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local birthday = me:birthday()
  if birthday then
      me:message("Your birthday: " .. birthday)
  end
  ```

#### `birthday(value:number)`
- **Description**:  
  Sets the character's birthday to the specified value.
- **Parameters**:  
  - `value:number`: Birthday value to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:birthday(20241225)
  ```

---

### active
#### `active(item:fb.game.item)`

- **Description**:  
  Activates (uses) the specified item from the character's inventory.
- **Parameters**:  
  - `item:fb.game.item`: Item object to activate
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local potion = me:item("도토리")
  if potion then
      me:active(potion)
  end
  ```

---

### state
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

### assert_state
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

### disguise
When called on an object (self) without arguments or when not given a non-nil value, returns the disguised model ID if the character is disguised, otherwise returns `nil`. When `value:number` is passed, disguises the character as that model ID.

#### `disguise()`
- **Description**:  
  When called without arguments or when not given a non-nil value, returns the disguised model ID if the character is disguised, otherwise returns `nil`
- **Parameters**: None
- **Return Value**: `number` or `nil`
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  me:disguise(tonumber(value))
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
  -- This is a real usage example from game scripts
  local look = name2mob('다람쥐'):look()
  me:disguise(look)
  ```

---

### class
When called on an object (self) without arguments, returns the character's class (`CLASS`). When `value:CLASS` is passed, sets the character's class to that value.

#### `class()`
- **Description**:  
  When called without arguments, returns the character's class (`CLASS`)
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  if me:class() ~= CLASS_NONE then
      me:dialog(npc, '이미 직업이 있지 않느냐? 한번 선택한 직업은 바꿀 수 없느니라.')
      return
  end
  ```

#### `class(value:CLASS)`
- **Description**:  
  When `value:CLASS` is passed, sets the character's class to that value
- **Parameters**:
  - **`value:CLASS`**: Class to set (`CLASS_WARRIOR(1)`, `CLASS_MAGE(3)`, etc.)
- **Return Value**: None
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  local class, promotion = name2class(name)
  if class ~= nil then
      me:class(class)
      me:promotion(promotion)
  end
  ```

---

### promotion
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

### level
When called on an object (self) without arguments, returns the character's current level. When `value:number` is passed, sets the character's level to that value (0~255 range).

#### `level()`
- **Description**:  
  When called without arguments, returns the character's current level
- **Parameters**: None
- **Return Value**: `number`
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  if me:level() < 5 then
      me:dialog(npc, '아직 너의 정성이 부족하니 다음에 이 곳에 올 때에는 보다 큰 각오를 갖고 나를 찾아오도록 하여라.')
  end
  ```

#### `level(value:number)`
- **Description**:  
  When `value:number` is passed, sets the character's level to that value (0~255 range)
- **Parameters**:
  - **`value:number`**: Level to set (0~255)
- **Return Value**: None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local level = table.unpack(args)
  me:level(tonumber(level))
  ```

---

### title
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

### mkspell
#### `mkspell(name:string)`

- **Description**:  
  Adds a spell to the character's spell list by name. Returns the slot index where the spell was added, or 0 if failed.
- **Parameters**:  
  - `name:string`: Name of the spell to add
- **Return Value**:  
  - `number`: Slot index (1-based) where spell was added, or 0 if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:mkspell(name)
  ```

---

### rmspell
Provides functionality to remove spells from the character's spell list.

#### `rmspell()`
- **Description**:  
  Removes all spells from the character's spell list.
- **Parameters**:  
  - None
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:rmspell()
  ```

#### `rmspell(slot:number)`
- **Description**:  
  Removes the spell at the specified slot index.
- **Parameters**:  
  - `slot:number`: Slot index of the spell to remove
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:rmspell(slot)
  ```

#### `rmspell(name:string)`
- **Description**:  
  Removes the spell with the specified name.
- **Parameters**:  
  - `name:string`: Name of the spell to remove
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:rmspell(learned_spells[selected+1])
  ```

---
