## Built-in Functions Documentation (Model)

This document describes functions available to various model type objects.

- [fb.model.spell](#fb-model-spell)
  - [type](#fb-model-spell-type)
  - [name](#fb-model-spell-name)
  - [message](#fb-model-spell-message)
- [fb.model.map](#fb-model-map)
  - [id](#fb-model-map-id)
  - [name](#fb-model-map-name)
  - [root](#fb-model-map-root)
  - [cardinal](#fb-model-map-cardinal)
  - [revive](#fb-model-map-revive)
  - [option](#fb-model-map-option)
- [fb.model.object](#fb-model-object)
  - [name](#fb-model-object-name)
  - [look](#fb-model-object-look)
  - [color](#fb-model-object-color)
- [fb.model.mob](#fb-model-mob)
  - [speed](#fb-model-mob-speed)
  - [size](#fb-model-mob-size)
  - [damage](#fb-model-mob-damage)
  - [drop](#fb-model-mob-drop)
- [fb.model.npc](#fb-model-npc)
  - [sell](#fb-model-npc-sell)
  - [sell_price](#fb-model-npc-sell_price)
  - [buy](#fb-model-npc-buy)
  - [buy_price](#fb-model-npc-buy_price)
  - [interaction](#fb-model-npc-interaction)
- [fb.model.life](#fb-model-life)
  - [hp](#fb-model-life-hp)
  - [mp](#fb-model-life-mp)
- [fb.model.item](#fb-model-item)
  - [make](#fb-model-item-make)
  - [attr](#fb-model-item-attr)
  - [capacity](#fb-model-item-capacity)
  - [durability](#fb-model-item-durability)
  - [price](#fb-model-item-price)
  - [repair_price](#fb-model-item-repair_price)
  - [rename_price](#fb-model-item-rename_price)
  - [storage_fee](#fb-model-item-storage_fee)
- [fb.model.weapon](#fb-model-weapon)
  - [damage_small](#fb-model-weapon-damage_small)
  - [damage_large](#fb-model-weapon-damage_large)
  - [sound](#fb-model-weapon-sound)
  - [type](#fb-model-weapon-type)
- [fb.model.equipment](#fb-model-equipment)
  - [dress](#fb-model-equipment-dress)
- [fb.model.achievement](#fb-model-achievement)
  - [id](#fb-model-achievement-id)
  - [look](#fb-model-achievement-look)
  - [color](#fb-model-achievement-color)
  - [text](#fb-model-achievement-text)
- [fb.model.quest](#fb-model-quest)
  - [step](#fb-model-quest-step)
  - [progress](#fb-model-quest-progress)
  - [reward](#fb-model-quest-reward)
## fb.model.spell
<a id="fb-model-spell-type"></a>
### type
#### `type()`

- **Description**:  
  Returns the type of the spell.
- **Parameters**:  
  - None
- **Return Value**:  
  - `SPELL_TYPE`: Spell category (e.g., `SPELL_TYPE.INPUT`, `SPELL_TYPE.TARGET`)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local spell_model = name2spell("비영사천문")
  local spell_type = spell_model:type()
  me:message("Spell type: " .. spell_type)
  ```

---

<a id="fb-model-spell-name"></a>
### name
#### `name()`

- **Description**:  
  Returns the name of the spell.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Spell name
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local spell_model = name2spell("비영사천문")
  local spell_name = spell_model:name()
  me:message("Spell name: " .. spell_name)
  ```

---

<a id="fb-model-spell-message"></a>
### message
#### `message()`

- **Description**:  
  Returns the message associated with the spell.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Spell message
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local spell_model = name2spell("비영사천문")
  local spell_message = spell_model:message()
  me:message("Spell message: " .. spell_message)
  ```

## fb.model.map
<a id="fb-model-map-id"></a>
### id
#### `id()`

- **Description**:  
  Returns the unique ID of the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Map ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = me:map():model()
  local map_id = map_model:id()
  me:message("Map ID: " .. map_id)
  ```

---

<a id="fb-model-map-name"></a>
### name
#### `name()`

- **Description**:  
  Returns the name of the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Map name
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = me:map():model()
  local map_name = map_model:name()
  me:message("Map name: " .. map_name)
  ```

---

<a id="fb-model-map-root"></a>
### root
#### `root()`

- **Description**:  
  Returns the root map model of this map. The root map represents the parent or main map reference.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.model.map|nil`: Root map model or nil if no root map is set
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = me:map():model()
  local root_map = map_model:root()
  if root_map then
      me:message("Root map: " .. root_map:name())
  end
  ```

---

<a id="fb-model-map-cardinal"></a>
### cardinal
#### `cardinal(direction:CARDINAL_DIRECTION)`

- **Description**:  
  Returns the map connection information for a given cardinal direction. The result contains the target map and position/boundary information.
- **Parameters**:  
  - `direction:CARDINAL_DIRECTION`: Cardinal direction (NORTH, SOUTH, EAST, WEST)
- **Return Value**:  
  - `table|nil`: Table with format `{[1]=map_model, [2]=x, [3]=y, [4]=right, [5]=bottom}` or nil if no connection in that direction
    - `[1]`: Target map model (fb.model.map)
    - `[2]`: X coordinate
    - `[3]`: Y coordinate  
    - `[4]`: Right boundary
    - `[5]`: Bottom boundary
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = me:map():model()
  local north_info = map_model:cardinal(CARDINAL_DIRECTION.NORTH)
  if north_info then
      me:message("North map: " .. north_info[1]:name())
      me:message("Position: " .. north_info[2] .. ", " .. north_info[3])
  end
  ```

---

<a id="fb-model-map-revive"></a>
### revive
#### `revive()`

- **Description**:  
  Returns the revive map information for this map. Maps directions to map models where players will revive.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table|nil`: Table mapping direction values to map models `{[direction]=map_model, ...}` or nil if no revive maps configured
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = me:map():model()
  local revive_maps = map_model:revive()
  if revive_maps then
      for direction, map in pairs(revive_maps) do
          me:message("Revive direction " .. direction .. ": " .. map:name())
      end
  end
  ```

---

<a id="fb-model-map-option"></a>
### option
#### `option()`

- **Description**:  
  Returns the option flags for the map.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Map option flags
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = me:map():model()
  local option = map_model:option()
  local pk_enabled = (option & MAP_OPTION.ENABLE_PK) == MAP_OPTION.ENABLE_PK
  me:message("PK enabled: " .. tostring(pk_enabled))
  ```

## fb.model.object
<a id="fb-model-object-name"></a>
### name
#### `name()`

- **Description**:  
  Returns the name of the object.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Object name
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local obj_model = me:model()
  local obj_name = obj_model:name()
  me:message("Object name: " .. obj_name)
  ```

---

<a id="fb-model-object-look"></a>
### look
#### `look()`

- **Description**:  
  Returns the look/appearance ID of the object.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Look ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local obj_model = me:model()
  local look_id = obj_model:look()
  me:message("Object look: " .. look_id)
  ```

---

<a id="fb-model-object-color"></a>
### color
#### `color()`

- **Description**:  
  Returns the color value of the object.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Color value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local obj_model = me:model()
  local color_val = obj_model:color()
  me:message("Object color: " .. color_val)
  ```

## fb.model.mob
<a id="fb-model-mob-speed"></a>
### speed
#### `speed()`

- **Description**:  
  Returns the movement speed of the mob.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Movement speed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mob_model = name2mob("다람쥐")
  local mob_speed = mob_model:speed()
  me:message("Mob speed: " .. mob_speed)
  ```

---

<a id="fb-model-mob-size"></a>
### size
#### `size()`

- **Description**:  
  Returns the size of the mob.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Mob size
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mob_model = name2mob("다람쥐")
  local mob_size = mob_model:size()
  me:message("Mob size: " .. mob_size)
  ```

---

<a id="fb-model-mob-damage"></a>
### damage
#### `damage()`

- **Description**:  
  Returns the damage range of the mob.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number, number`: Minimum and maximum damage
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mob_model = name2mob("다람쥐")
  local min_dmg, max_dmg = mob_model:damage()
  me:message("Mob damage: " .. min_dmg .. "-" .. max_dmg)
  ```

---

<a id="fb-model-mob-drop"></a>
### drop
#### `drop()`

- **Description**:  
  Returns the drop table for the mob.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Drop information table
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mob_model = name2mob("다람쥐")
  local drop_table = mob_model:drop()
  for _, drop_item in pairs(drop_table) do
      me:message("Drops: " .. drop_item.name)
  end
  ```

## fb.model.npc
<a id="fb-model-npc-sell"></a>
### sell
#### `sell()`

- **Description**:  
  Returns the list of items that the NPC sells.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table of sellable items
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local npc_model = name2npc("낙랑")
  for _, sell_item in pairs(npc_model:sell()) do
      me:message("NPC sells: " .. sell_item.name)
  end
  ```

---

<a id="fb-model-npc-sell_price"></a>
### sell_price
#### `sell_price(item_name:string)`

- **Description**:  
  Returns the selling price of a specific item.
- **Parameters**:  
  - `item_name:string`: Name of the item
- **Return Value**:  
  - `number|nil`: Selling price or nil if not sold
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local npc_model = name2npc("낙랑")
  local price = npc_model:sell_price("도토리")
  if price then
      me:message("Sell price: " .. price)
  end
  ```

---

<a id="fb-model-npc-buy"></a>
### buy
#### `buy()`

- **Description**:  
  Returns the list of items that the NPC buys.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table of buyable items
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local npc_model = name2npc("낙랑")
  for _, buy_item in pairs(npc_model:buy()) do
      me:message("NPC buys: " .. buy_item.name)
  end
  ```

---

<a id="fb-model-npc-buy_price"></a>
### buy_price
#### `buy_price(item_name:string)`

- **Description**:  
  Returns the buying price of a specific item.
- **Parameters**:  
  - `item_name:string`: Name of the item
- **Return Value**:  
  - `number|nil`: Buying price or nil if not bought
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local npc_model = name2npc("낙랑")
  local price = npc_model:buy_price("도토리")
  if price then
      me:message("Buy price: " .. price)
  end
  ```

---

<a id="fb-model-npc-interaction"></a>
### interaction
#### `interaction()`

- **Description**:  
  Returns the NPC's interaction type. This determines what type of interaction the NPC supports (dialog, buy/sell, storage, etc.).
- **Parameters**:
  - None
- **Return Value**:
  - `number`: NPC interaction type value (NPC_INTERACTION enum)
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  local npc_model = name2npc("낙랑")
  local interaction_type = npc_model:interaction()
  me:message("NPC interaction type: " .. interaction_type)
  ```

---

## fb.model.life
<a id="fb-model-life-hp"></a>
### hp
#### `hp()`

- **Description**:  
  Returns the base HP of the life model.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base HP value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local life_model = me:model()
  local base_hp = life_model:hp()
  me:message("Base HP: " .. base_hp)
  ```

---

<a id="fb-model-life-mp"></a>
### mp
#### `mp()`

- **Description**:  
  Returns the base MP of the life model.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base MP value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local life_model = me:model()
  local base_mp = life_model:mp()
  me:message("Base MP: " .. base_mp)
  ```

## fb.model.item
<a id="fb-model-item-make"></a>
### make
#### `make()`

- **Description**:  
  Returns the crafting requirements for the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Crafting requirements table
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("목검")
  local make_info = item_model:make()
  for _, requirement in pairs(make_info) do
      me:message("Requires: " .. requirement.name .. " x" .. requirement.count)
  end
  ```

---

<a id="fb-model-item-attr"></a>
### attr
#### `attr(attribute:number)`

- **Description**:  
  Checks if the item has a specific attribute.
- **Parameters**:  
  - `attribute:number`: Attribute flag to check
- **Return Value**:  
  - `boolean`: True if item has the attribute, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("목검")
  if item_model:attr(ITEM_ATTRIBUTE.WEAPON) then
      me:message("This is a weapon")
  end
  ```

---

<a id="fb-model-item-capacity"></a>
### capacity
#### `capacity()`

- **Description**:  
  Returns the capacity/stack size of the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Item capacity
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("도토리")
  local capacity = item_model:capacity()
  me:message("Item capacity: " .. capacity)
  ```

---

<a id="fb-model-item-durability"></a>
### durability
#### `durability()`

- **Description**:  
  Returns the maximum durability of the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Maximum durability
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("목검")
  local max_durability = item_model:durability()
  me:message("Max durability: " .. max_durability)
  ```

---

<a id="fb-model-item-price"></a>
### price
#### `price()`

- **Description**:  
  Returns the base price of the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Item price
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("도토리")
  local item_price = item_model:price()
  me:message("Item price: " .. item_price)
  ```

---

<a id="fb-model-item-repair_price"></a>
### repair_price
#### `repair_price()`

- **Description**:  
  Returns the repair cost of the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Repair price
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("목검")
  local repair_cost = item_model:repair_price()
  me:message("Repair cost: " .. repair_cost)
  ```

---

<a id="fb-model-item-rename_price"></a>
### rename_price
#### `rename_price()`

- **Description**:  
  Returns the cost to rename the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Rename price
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("목검")
  local rename_cost = item_model:rename_price()
  me:message("Rename cost: " .. rename_cost)
  ```

---

<a id="fb-model-item-storage_fee"></a>
### storage_fee
#### `storage_fee()`

- **Description**:  
  Returns the storage fee for the item.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Storage fee
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("목검")
  local storage_fee = item_model:storage_fee()
  me:message("Storage fee: " .. storage_fee)
  ```

## fb.model.weapon
<a id="fb-model-weapon-damage_small"></a>
### damage_small
#### `damage_small()`

- **Description**:  
  Returns the damage against small targets.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number, number`: Minimum and maximum damage against small targets
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local weapon_model = name2item("목검")
  local min_dmg, max_dmg = weapon_model:damage_small()
  me:message("Small damage: " .. min_dmg .. "-" .. max_dmg)
  ```

---

<a id="fb-model-weapon-damage_large"></a>
### damage_large
#### `damage_large()`

- **Description**:  
  Returns the damage against large targets.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number, number`: Minimum and maximum damage against large targets
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local weapon_model = name2item("목검")
  local min_dmg, max_dmg = weapon_model:damage_large()
  me:message("Large damage: " .. min_dmg .. "-" .. max_dmg)
  ```

---

<a id="fb-model-weapon-sound"></a>
### sound
#### `sound()`

- **Description**:  
  Returns the sound effect ID for the weapon.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Sound effect ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local weapon_model = me:weapon():model()
  local weapon_sound = weapon_model:sound()
  me:sound(weapon_sound)
  ```

---

<a id="fb-model-weapon-type"></a>
### type
#### `type()`

- **Description**:  
  Returns the weapon type.
- **Parameters**:  
  - None
- **Return Value**:  
  - `WEAPON_TYPE`: Weapon category (e.g., `WEAPON_TYPE.NORMAL`, `WEAPON_TYPE.BOW`)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local weapon_model = me:weapon():model()
  local weapon_type = weapon_model:type()
  local is_bow = (weapon_type == WEAPON_TYPE.BOW)
  me:message("Is bow: " .. tostring(is_bow))
  ```

---

## fb.model.equipment
<a id="fb-model-equipment-dress"></a>
### dress
#### `dress()`

- **Description**:  
  Returns the dress/appearance value of the equipment. This value represents how the equipment appears visually when worn.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Dress/appearance ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local equip_model = name2item("가죽갑옷")
  if equip_model then
      local dress_id = equip_model:dress()
      me:message("Equipment dress ID: " .. dress_id)
  end
  ```

---

## fb.model.achievement
<a id="fb-model-achievement-id"></a>
### id
#### `id()`

- **Description**:  
  Returns the unique ID of the achievement.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Achievement ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local achievement_model = me:achievement('첫번째업적'):model()
  local achievement_id = achievement_model:id()
  me:message("Achievement ID: " .. achievement_id)
  ```

---

<a id="fb-model-achievement-look"></a>
### look
#### `look()`

- **Description**:  
  Returns the look/appearance ID of the achievement.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Look ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local achievement_model = me:achievement('첫번째업적'):model()
  local look_id = achievement_model:look()
  me:message("Achievement look: " .. look_id)
  ```

---

<a id="fb-model-achievement-color"></a>
### color
#### `color()`

- **Description**:  
  Returns the color value of the achievement.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Color value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local achievement_model = me:achievement('첫번째업적'):model()
  local color_val = achievement_model:color()
  me:message("Achievement color: " .. color_val)
  ```

---

<a id="fb-model-achievement-text"></a>
### text
#### `text()`

- **Description**:  
  Returns the description text of the achievement.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Achievement description
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local achievement_model = me:achievement('첫번째업적'):model()
  local achievement_text = achievement_model:text()
  me:message("Achievement: " .. achievement_text)
  ```

## fb.model.quest
<a id="fb-model-quest-step"></a>
### step
#### `step()`

- **Description**:  
  Returns the total number of steps in the quest.
- **Parameters**:  
  - None
- **Return Value**:  
  - `integer`: Total number of steps
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local model = quest:model()
      local total_steps = model:step()
      me:message("Total steps: " .. total_steps)
  end
  ```

---

<a id="fb-model-quest-progress"></a>
### progress
#### `progress()`

- **Description**:  
  Returns the target progress value for the current step.
- **Parameters**:  
  - None
- **Return Value**:  
  - `integer`: Target progress value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local model = quest:model()
      local target_progress = model:progress()
      me:message("Target progress: " .. target_progress)
  end
  ```

---

<a id="fb-model-quest-reward"></a>
### reward
#### `reward()`

- **Description**:  
  Returns the reward information for the quest.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Reward information
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local model = quest:model()
      local reward = model:reward()
      me:message("Reward: " .. reward)
  end
  ``` 
