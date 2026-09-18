## Built-in Functions Documentation (Character)

This document describes functions available to character type objects.

- [Basic Information Functions](#basic-information-functions)
  - [uid](#basic-information-functions-uid)
  - [hair](#basic-information-functions-hair)
  - [face](#basic-information-functions-face)
  - [ridable_id](#basic-information-functions-ridable_id)
  - [color](#basic-information-functions-color)
  - [client_version](#basic-information-functions-client_version)
  - [ui_mode](#basic-information-functions-ui_mode)
  - [gender](#basic-information-functions-gender)
  - [money](#basic-information-functions-money)
  - [birthday](#basic-information-functions-birthday)
  - [active](#basic-information-functions-active)
  - [title](#basic-information-functions-title)
- [Stats Functions](#stats-functions)
  - [level](#stats-functions-level)
  - [exp](#stats-functions-exp)
  - [base_hp](#stats-functions-base_hp)
  - [base_mp](#stats-functions-base_mp)
  - [base_str](#stats-functions-base_str)
  - [base_dex](#stats-functions-base_dex)
  - [base_int](#stats-functions-base_int)
  - [base_dam](#stats-functions-base_dam)
  - [base_hit](#stats-functions-base_hit)
  - [base_speed](#stats-functions-base_speed)
- [Item Functions](#item-functions)
  - [item](#item-functions-item)
  - [items](#item-functions-items)
  - [has_items](#item-functions-has_items)
  - [equipments](#item-functions-equipments)
  - [equipment_off](#item-functions-equipment_off)
  - [dropitem](#item-functions-dropitem)
  - [mkitem](#item-functions-mkitem)
  - [rmitem](#item-functions-rmitem)
  - [exchange](#item-functions-exchange)
  - [weapon](#item-functions-weapon)
  - [weapon_damage](#item-functions-weapon_damage)
  - [armor_color](#item-functions-armor_color)
  - [weapon_color](#item-functions-weapon_color)
  - [shield_color](#item-functions-shield_color)
- [State and Appearance Functions](#state-and-appearance-functions)
  - [state](#state-and-appearance-functions-state)
  - [assert](#state-and-appearance-functions-assert)
  - [mimic](#state-and-appearance-functions-mimic)
  - [super_hide](#state-and-appearance-functions-super_hide)
  - [divine_beast](#state-and-appearance-functions-divine_beast)
  - [role](#state-and-appearance-functions-role)
- [Class and Promotion Functions](#class-and-promotion-functions)
  - [class](#class-and-promotion-functions-class)
  - [promotion](#class-and-promotion-functions-promotion)
- [Storage Functions](#storage-functions)
  - [deposited_money](#storage-functions-deposited_money)
  - [stored_item](#storage-functions-stored_item)
  - [store_item](#storage-functions-store_item)
  - [retrieve_item](#storage-functions-retrieve_item)
  - [storage_entries](#storage-functions-storage_entries)
  - [receive_storage_reward](#storage-functions-receive_storage_reward)
- [Group and Clan Functions](#group-and-clan-functions)
  - [group](#group-and-clan-functions-group)
  - [create_group](#group-and-clan-functions-create_group)
  - [clan](#group-and-clan-functions-clan)
  - [create_clan](#group-and-clan-functions-create_clan)
  - [destroy_clan](#group-and-clan-functions-destroy_clan)
- [Matchmaking Functions](#matchmaking-functions)
  - [matchmaker](#matchmaking-functions-matchmaker)
- [Achievement Functions](#achievement-functions)
  - [achievements](#achievement-functions-achievements)
  - [achievement](#achievement-functions-achievement)
  - [push_achievement](#achievement-functions-push_achievement)
  - [erase_achievement](#achievement-functions-erase_achievement)
- [Communication Functions](#communication-functions)
  - [whisper](#communication-functions-whisper)
  - [send_mail](#communication-functions-send_mail)
  - [send_system_mail](#communication-functions-send_system_mail)
- [Dialog Functions](#dialog-functions)
  - [dialog](#dialog-functions-dialog)
  - [list](#dialog-functions-list)
  - [input](#dialog-functions-input)
  - [menu](#dialog-functions-menu)
  - [item](#dialog-functions-item)
  - [slot](#dialog-functions-slot)
  - [pursuit](#dialog-functions-pursuit)
  - [buy](#dialog-functions-buy)
  - [spell](#dialog-functions-spell)
  - [email](#dialog-functions-email)
- [Game System Functions](#game-system-functions)
  - [nation](#game-system-functions-nation)
  - [option](#game-system-functions-option)
  - [gain](#game-system-functions-gain)
  - [detect](#game-system-functions-detect)
  - [world](#game-system-functions-world)
  - [world_map](#game-system-functions-world_map)
  - [ad](#game-system-functions-ad)
  - [web](#game-system-functions-web)
  - [reward](#game-system-functions-reward)
  - [save](#game-system-functions-save)
  - [save_return_point](#game-system-functions-save_return_point)
  - [return_point](#game-system-functions-return_point)
  - [transfer_home](#game-system-functions-transfer_home)
  - [transfer_to](#game-system-functions-transfer_to)
  - [collection](#game-system-functions-collection)
  - [collection_unlock_all](#game-system-functions-collection_unlock_all)
- [Mob Functions](#mob-functions)
  - [spawn_mob](#mob-functions-spawn_mob)
  - [spawned_mobs](#mob-functions-spawned_mobs)
  - [teleport](#mob-functions-teleport)
  - [rezen_force](#mob-functions-rezen_force)
- [Spell Functions](#spell-functions)
  - [mkspell](#spell-functions-mkspell)
  - [rmspell](#spell-functions-rmspell)
- [Client Protocol Functions](#client-protocol-functions)
  - [ui](#client-protocol-functions-ui)
  - [freeze](#client-protocol-functions-freeze)
  - [friends_sync](#client-protocol-functions-friends_sync)
  - [item_throw_confirm](#client-protocol-functions-item_throw_confirm)
  - [timer](#client-protocol-functions-timer)
  - [holyday_screen](#client-protocol-functions-holyday_screen)
  - [popup_message](#client-protocol-functions-popup_message)
  - [popup_input](#client-protocol-functions-popup_input)
  - [notice](#client-protocol-functions-notice)
  - [browser](#client-protocol-functions-browser)
  - [group_portrait](#client-protocol-functions-group_portrait)
  - [web_map_markers](#client-protocol-functions-web_map_markers)
  - [web_map](#client-protocol-functions-web_map)
  - [move_confirm_noscroll](#client-protocol-functions-move_confirm_noscroll)
  - [c2s_relay](#client-protocol-functions-c2s_relay)
  - [user_info](#client-protocol-functions-user_info)
- [Marriage Functions](#marriage-functions)
  - [marriage](#marriage-functions-marriage)
  - [marry](#marriage-functions-marry)
  - [divorce](#marriage-functions-divorce)
- [Quest Functions](#quest-functions)
  - [quest](#quest-functions-quest)
  - [start_quest](#quest-functions-start_quest)
  - [remove_quest](#quest-functions-remove_quest)
- [Marketplace Functions](#marketplace-functions)
  - [marketplace_list](#marketplace-functions-marketplace_list)
  - [marketplace_cancel](#marketplace-functions-marketplace_cancel)
  - [marketplace_purchase](#marketplace-functions-marketplace_purchase)
  - [marketplace_search](#marketplace-functions-marketplace_search)
  - [marketplace_get_listings](#marketplace-functions-marketplace_get_listings)
  - [marketplace_pending_listings](#marketplace-functions-marketplace_pending_listings)
## Basic Information Functions
<a id="basic-information-functions-uid"></a>
### uid
#### `uid()`

- **Description**:  
  Returns the character's unique user ID. This ID is persistent and identifies the user account.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: User ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local user_id = me:uid()
  me:message("Your user ID: " .. user_id)
  ```

---

<a id="basic-information-functions-hair"></a>
### hair
Provides functionality to get or set the character's hair look id.

#### `hair()`
- **Description**:  
  Returns the character's current hair look id.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Hair look id
- **Example**:  
  ```lua
  local hair = me:hair()
  ```

#### `hair(value:number)`
- **Description**:  
  Sets the character's hair look id.
- **Parameters**:  
  - `value:number`: Hair look id to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:hair(me:hair() + 1)
  ```

---

<a id="basic-information-functions-face"></a>
### face
Provides functionality to get or set the character's face id.

- **Client**: 6.51. Stored on the server for all versions; the face field is only sent on 6.51 appearance packets.

#### `face()`
- **Description**:  
  Returns the character's current face id.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Face id
- **Example**:  
  ```lua
  local face = me:face()
  ```

#### `face(value:number)`
- **Description**:  
  Sets the character's face id.
- **Parameters**:  
  - `value:number`: Face id to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:face(1)
  ```

---

<a id="basic-information-functions-ridable_id"></a>
### ridable_id
Provides functionality to get or set the character's mount (ridable) look id.

#### `ridable_id()`
- **Description**:  
  Returns the current mount look id.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Mount look id
- **Example**:  
  ```lua
  local ridable = me:ridable_id()
  ```

#### `ridable_id(value:number)`
- **Description**:  
  Sets the mount look id.
- **Parameters**:  
  - `value:number`: Mount look id to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:ridable_id(1)
  ```

---

<a id="basic-information-functions-color"></a>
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

<a id="basic-information-functions-client_version"></a>
### client_version
#### `client_version()`

- **Description**:  
  Returns the connected client's packed protocol version (for example `550`, `565`, `651`).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Client version
- **Example**:  
  ```lua
  if me:client_version() >= 651 then
      me:message("6.51 client")
  end
  ```

---

<a id="basic-information-functions-ui_mode"></a>
### ui_mode
#### `ui_mode()`

- **Description**:  
  Returns the 6.51 UI mode flag from the client (`g_ui_mode_new`). `0` is the legacy UI; a non-zero value is the new UI. Independent of `client_version()`.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: UI mode byte
- **Example**:  
  ```lua
  if me:ui_mode() ~= 0 then
      me:message("new UI")
  end
  ```

---

<a id="basic-information-functions-gender"></a>
### gender
Provides functionality to get or set the character's gender.

#### `gender()`
- **Description**:  
  Returns the character's current gender.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Gender value (GENDER.MAN = 0, GENDER.WOMAN = 1)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:gender() == GENDER.MAN then
      me:gender(GENDER.WOMAN)
  else
      me:gender(GENDER.MAN)
  end
  ```

#### `gender(value:number)`
- **Description**:  
  Sets the character's gender to the specified value.
- **Parameters**:  
  - `value:number`: Gender value (GENDER.MAN = 0, GENDER.WOMAN = 1)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:gender() == GENDER.MAN then
      me:gender(GENDER.WOMAN)
  else
      me:gender(GENDER.MAN)
  end
  ```

---

<a id="basic-information-functions-money"></a>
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

<a id="basic-information-functions-birthday"></a>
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

<a id="basic-information-functions-active"></a>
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

<a id="basic-information-functions-title"></a>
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


## Stats Functions
<a id="stats-functions-level"></a>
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

<a id="stats-functions-exp"></a>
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

<a id="stats-functions-base_hp"></a>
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
  if me:state() == STATE.GHOST then
      me:state(STATE.NORMAL)
  end
  ```

---

<a id="stats-functions-base_mp"></a>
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

<a id="stats-functions-base_str"></a>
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

<a id="stats-functions-base_dex"></a>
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

<a id="stats-functions-base_int"></a>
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

<a id="stats-functions-base_dam"></a>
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

<a id="stats-functions-base_hit"></a>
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

<a id="stats-functions-base_speed"></a>
### base_speed
Provides functionality to get or set the character's base walk speed.
Walk speed follows the same `stat` pattern as other attributes: effective value is `clamp(base_speed + buff_speed, 0, 5)`.
Only **base** is persisted (`user.speed`). Buffs use `buff_speed` / effective `speed` from [builtin-life](builtin-life#speed).
C++ access is always via `ch->stat.base_speed()` / `ch->stat.speed()` (no `character::speed` bridge).

#### `base_speed()`
- **Description**:  
  Returns the character's base walk speed (without buffs).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Base walk speed (0-5)
- **Example**:  
  ```lua
  local base = me:base_speed()
  me:message("Base walk speed: " .. base)
  ```

#### `base_speed(value:number)`
- **Description**:  
  Sets the character's base walk speed (`ch->stat.base_speed`), clamped to 0-5, and pushes `update_internal`.
  Does not clear `buff_speed`; effective speed remains `clamp(base + buff, 0, 5)`.
  When `OPTION.LOCK_WALK_SPEED` is enabled, the client ignores the walk_speed trailer.
- **Parameters**:  
  - `value:number`: Base walk speed to set (0-5)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:base_speed(3)
  me:message(string.format("기본 이속(base_speed)을 %d로 설정했습니다. (effective=%d)",
      me:base_speed(), me:speed()))
  ```


## Item Functions
<a id="item-functions-item"></a>
### item
Provides functionality to access items from the character's inventory by name or slot index.

#### `item(name:string)`
- **Description**:  
  Returns the first item with the specified name from the character's inventory.
- **Parameters**:  
  - `name:string`: Name of the item to find
- **Return Value**:  
  - `fb.game.item|nil`: Item object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local potion = me:item("도토리")
  if potion then
      me:active(potion)
  end
  ```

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
  local item = me:item(0)  -- Get item from first slot
  if item then
      me:message("First slot item: " .. item:model():name())
  end
  ```

#### `item(model:fb.model.item)`
- **Description**:  
  Returns the first item matching the specified item model from the character's inventory.
- **Parameters**:  
  - `model:fb.model.item`: Item model to search for
- **Return Value**:  
  - `fb.game.item|nil`: Item object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local model = name2item("도토리")
  if model then
      local item = me:item(model)
      if item then
          me:active(item)
      end
  end
  ```

---

<a id="item-functions-items"></a>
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

<a id="item-functions-has_items"></a>
### has_items
#### `has_items(name:string, count:number)`

- **Description**:  
  Checks whether the character has the required items in their inventory. Supports single item check or multiple items via a table.
- **Parameters**:  
  - `name:string`: Item name to check
  - `count:number`: Required count
- **Return Value**:  
  - `boolean`: true if the character has all required items, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:has_items("도토리", 5) then
      me:message("도토리가 5개 이상 있습니다")
  end
  ```

#### `has_items(requirements:table)`

- **Description**:  
  Checks whether the character has multiple required items at once. The table maps item names to required counts.
- **Parameters**:  
  - `requirements:table`: Table mapping item name (string) to required count (number)
- **Return Value**:  
  - `boolean`: true if all required items are present, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:has_items({["도토리"] = 3, ["목도"] = 1}) then
      me:message("모든 재료가 있습니다")
  end
  ```

---

<a id="item-functions-equipments"></a>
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

<a id="item-functions-equipment_off"></a>
### equipment_off
#### `equipment_off(parts:EQUIPMENT_PARTS)`

- **Description**:  
  Removes the equipped item from the specified equipment slot and returns it to the inventory.
- **Parameters**:  
  - `parts:EQUIPMENT_PARTS`: Equipment slot to unequip (e.g., EQUIPMENT_PARTS.WEAPON, EQUIPMENT_PARTS.ARMOR)
- **Return Value**:  
  - `fb.game.item|nil`: The unequipped item object or nil if no item was equipped in that slot
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item = me:equipment_off(EQUIPMENT_PARTS.WEAPON)
  if item then
      me:message("장비 해제: " .. item:model():name())
  end
  ```

---

<a id="item-functions-dropitem"></a>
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

<a id="item-functions-mkitem"></a>
### mkitem
Provides functionality to create items and add them to the character's inventory.

#### `mkitem(name:string, count:number, store:boolean[, expire_seconds:number])`
- **Description**:  
  Creates a single item and adds it to the character's inventory. When `expire_seconds` is greater than 0, the item expires after that many seconds from the current server time.
- **Parameters**:  
  - `name:string`: Name of the item to create
  - `count:number`: Number of items to create (default: 1)
  - `store:boolean`: Whether to store in inventory (default: true)
  - `[expire_seconds:number]`: Optional lifetime in seconds (default: 0, no expiration)
- **Return Value**:  
  - `fb.game.item|nil`: Created item object or nil if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:mkitem(name, tonumber(count))
  me:mkitem("도토리", 1, true, 3600)
  ```

#### `mkitem(items:table, store:boolean[, expire_seconds:number])`
- **Description**:  
  Creates multiple items from a name-to-count table and adds them to the character's inventory. Fails if the character cannot hold all items.
- **Parameters**:  
  - `items:table`: Table mapping item name (`string`) to count (`number`)
  - `store:boolean`: Whether to store in inventory (must be true for this overload)
  - `[expire_seconds:number]`: Optional lifetime in seconds applied to all created items (default: 0)
- **Return Value**:  
  - `table|nil`: 1-based array of created item objects, or nil if creation failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local created = me:mkitem({ ["도토리"] = 5, ["토끼고기"] = 2 }, true)
  ```

---

<a id="item-functions-rmitem"></a>
### rmitem
Provides functionality to remove items from the character's inventory using different target types.

#### `rmitem(target[, count:number][, delete_type:ITEM_DELETE_TYPE])`

- **Description**:  
  Removes items from the character's inventory.
- **Parameters**:  
  - `target`: Can be item object, model object, slot index, or item name
  - `[count:number]`: Number of items to remove (default: 1)
  - `[delete_type:ITEM_DELETE_TYPE]`: Deletion type (ITEM_DELETE_TYPE.REMOVED, ITEM_DELETE_TYPE.REDUCE, default: ITEM_DELETE_TYPE.REMOVED)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:rmitem(4)  -- Remove item from slot 4
  me:rmitem("목도", 2)  -- Remove 2 "목도" items
  me:rmitem(0, 3, ITEM_DELETE_TYPE.REDUCE)  -- Remove 3 items from slot 0 with reduce type
  ```

---

<a id="item-functions-exchange"></a>
### exchange
#### `exchange(cost:table|nil, reward:table|nil)`

- **Description**:  
  Atomically exchanges items, money, and experience between cost and reward tables. Validates that the character has sufficient resources before applying any changes. Returns true on success, false on failure (e.g., insufficient items or full inventory).
- **Parameters**:  
  - `cost:table|nil`: Table with optional fields `item` (name→count map), `money` (number), `exp` (number) to remove
  - `reward:table|nil`: Table with optional fields `item` (name→count map), `money` (number), `exp` (number) to give
- **Return Value**:  
  - `boolean`: true on success, false if insufficient resources or other failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success = me:exchange(
      { item = { ["도토리"] = 5 }, money = 100 },
      { item = { ["목도"] = 1 }, exp = 500 }
  )
  if success then
      me:message("교환 성공!")
  else
      me:message("재료가 부족합니다.")
  end
  ```

---

<a id="item-functions-weapon"></a>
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

<a id="item-functions-weapon_damage"></a>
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

<a id="item-functions-armor_color"></a>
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

<a id="item-functions-weapon_color"></a>
### weapon_color
Provides functionality to get or set the character's weapon color override.

#### `weapon_color()`
- **Description**:  
  Returns the character's current weapon color override value.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number|nil`: Current weapon color or nil if not set
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local wc = me:weapon_color()
  if wc then
      me:message("Weapon color: " .. wc)
  end
  ```

#### `weapon_color(value:number|nil)`
- **Description**:  
  Sets the character's weapon color override. Pass nil to clear.
- **Parameters**:  
  - `value:number|nil`: Weapon color value to set, or nil to clear
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:weapon_color(5)
  ```

---

<a id="item-functions-shield_color"></a>
### shield_color
Provides functionality to get or set the character's shield color override.

#### `shield_color()`
- **Description**:  
  Returns the character's current shield color override value.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number|nil`: Current shield color or nil if not set
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local sc = me:shield_color()
  if sc then
      me:message("Shield color: " .. sc)
  end
  ```

#### `shield_color(value:number|nil)`
- **Description**:  
  Sets the character's shield color override. Pass nil to clear.
- **Parameters**:  
  - `value:number|nil`: Shield color value to set, or nil to clear
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:shield_color(3)
  ```

## State and Appearance Functions
<a id="state-and-appearance-functions-state"></a>
### state
Provides functionality to get or set the character's state.

#### `state()`
- **Description**:  
  Returns the character's current state.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current state value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local current_state = me:state()
  me:message("Current state: " .. current_state)
  ```

#### `state(value:STATE)`
- **Description**:  
  Sets the character's state to the specified value.
- **Parameters**:  
  - `value:STATE`: State to set (STATE.NORMAL, STATE.GHOST, STATE.TRANSLUCENCY, STATE.RIDING, STATE.DISGUISE, STATE.HALF_CLOACK, STATE.CLOACK)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:state(STATE.TRANSLUCENCY)
  me:message("Changed state to translucency")
  ```

---

<a id="state-and-appearance-functions-assert"></a>
### assert
Validates the character's state against allowed states. Supports both table and individual argument formats in a single unified function.

#### `assert()`
- **Description**:  
  When called without parameters, always returns true (success).
- **Parameters**: None
- **Return Value**: `boolean`: Always returns true
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success = me:assert()  -- Always returns true
  ```

#### `assert(states:table)`
- **Description**:  
  Validates the character's state against a table of allowed states. Throws an exception if the character's current state is not in the allowed states list.
- **Parameters**:  
  - `states:table`: Table of allowed STATE values (e.g., {STATE.NORMAL, STATE.GHOST})
- **Return Value**:  
  - `nil`: Success when states are validated
  - `string`: Error message if validation fails
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local error = me:assert({STATE.NORMAL, STATE.GHOST})
  if error then
      me:message("State validation failed: " .. error)
      return
  end
  ```

#### `assert(state1, state2, ...)`
- **Description**:  
  Alternative syntax that validates the character's state against multiple states passed as individual arguments. Functionally identical to the table version.
- **Parameters**:  
  - `state1, state2, ...`: Multiple individual STATE values (STATE.GHOST, STATE.RIDING, etc.)
- **Return Value**:  
  - `nil`: Success when states are validated
  - `string`: Error message if validation fails
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local error = me:assert(STATE.NORMAL, STATE.GHOST)
  if error then
      me:message("State validation failed: " .. error)
      return
  end
  ```

**Note**: This function intelligently detects whether the first parameter is a table or individual states and processes accordingly, providing maximum flexibility for different coding styles.

---

<a id="state-and-appearance-functions-mimic"></a>
### mimic
Returns or sets the character's mimic (disguise) state as a table of appearance overrides. When called without arguments, returns the current mimic table or nil if not set. When called with a table, applies the mimic.

#### `mimic()`
- **Description**:  
  Returns the current mimic state as a table with optional fields for `disguise`, `hair`, `hair_color`, `gender`, `state`, `weapon`, `weapon_color`, `armor`, `armor_color`, `shield`, `shield_color`. Returns nil if not mimicking.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table|nil`: Mimic state table or nil if not set
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local m = me:mimic()
  if m then
      me:message("Mimicking with hair: " .. tostring(m.hair))
  end
  ```

#### `mimic(value:table|nil)`
- **Description**:  
  Sets the character's mimic state. Pass a table with any combination of appearance fields to apply a disguise. Pass nil to clear the mimic.
- **Parameters**:  
  - `value:table|nil`: Mimic table with optional fields (`disguise`, `hair`, `hair_color`, `gender`, `state`, `weapon`, `weapon_color`, `armor`, `armor_color`, `shield`, `shield_color`), or nil to clear
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local look = name2mob("다람쥐"):look()
  me:mimic({ disguise = look })
  -- Clear mimic
  me:mimic(nil)
  ```

---

<a id="state-and-appearance-functions-super_hide"></a>
### super_hide
Provides functionality to get or set the character's super hide state.

#### `super_hide()`
- **Description**:  
  Returns the character's current super hide state.
- **Parameters**: None
- **Return Value**: `boolean`: Current super hide state
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  local is_hidden = me:super_hide()
  if is_hidden then
      me:message("You are super hidden")
  end
  ```

#### `super_hide(value:boolean)`
- **Description**:  
  Sets the character's super hide state to the specified value.
- **Parameters**:
  - `value:boolean`: Super hide state to set (true to hide, false to show)
- **Return Value**: None
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  me:super_hide(true)  -- Enable super hide
  me:super_hide(false) -- Disable super hide
  ```

---

<a id="state-and-appearance-functions-divine_beast"></a>
### divine_beast
Provides functionality to get or set the character's four-symbol beast.

#### `divine_beast()`
- **Description**:  
  Returns the character's current `DIVINE_BEAST`.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: `DIVINE_BEAST` enum value
- **Example**:  
  ```lua
  local beast = me:divine_beast()
  ```

#### `divine_beast(value:DIVINE_BEAST)`
- **Description**:  
  Sets the character's four-symbol beast.
- **Parameters**:  
  - `value:DIVINE_BEAST`: Beast to assign
- **Return Value**:  
  - `boolean`: `true` if the value was applied
- **Example**:  
  ```lua
  me:divine_beast(DIVINE_BEAST.AZURE_DRAGON)
  ```

---

<a id="state-and-appearance-functions-role"></a>
### role
Provides functionality to get or set the character's role/admin level.

#### `role()`
- **Description**:  
  Returns the character's current role/admin level.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current role level
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  local role_level = me:role()
  me:message("Your role level: " .. role_level)
  ```

#### `role(value:number)`
- **Description**:  
  Sets the character's role/admin level to the specified value.
- **Parameters**:  
  - `value:number`: Role level to set
- **Return Value**:  
  - None
- **Example**:
  ```lua
  -- This is a real usage example from game scripts
  me:role(10)  -- Set role level to 10
  ```

## Class and Promotion Functions
<a id="class-and-promotion-functions-class"></a>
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
  if me:class() ~= CLASS.NONE then
      me:dialog(npc, '이미 직업이 있지 않느냐? 한번 선택한 직업은 바꿀 수 없느니라.')
      return
  end
  ```

#### `class(value:CLASS)`
- **Description**:  
  When `value:CLASS` is passed, sets the character's class to that value
- **Parameters**:
  - **`value:CLASS`**: Class to set (`CLASS.WARRIOR(1)`, `CLASS.MAGE(3)`, etc.)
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

<a id="class-and-promotion-functions-promotion"></a>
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


## Storage Functions
<a id="storage-functions-deposited_money"></a>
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

<a id="storage-functions-stored_item"></a>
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

<a id="storage-functions-store_item"></a>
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

<a id="storage-functions-retrieve_item"></a>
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

<a id="storage-functions-storage_entries"></a>
### storage_entries
#### `storage_entries()`

- **Description**:  
  Returns a table of all storage box entries available to the character. Excludes entries with no rewards, already received, or expired entries.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table of storage box entries with entry details
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local entries = me:storage_entries()
  for _, entry in pairs(entries) do
      me:message("Entry ID: " .. entry.id)
  end
  ```

---

<a id="storage-functions-receive_storage_reward"></a>
### receive_storage_reward
#### `receive_storage_reward(entry_id:number)`

- **Description**:  
  Receives a reward from a storage box entry by entry ID. Returns true if successful, false otherwise.
- **Parameters**:  
  - `entry_id:number`: The storage entry ID to receive reward from
- **Return Value**:  
  - `boolean`: True if reward was received successfully, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local entries = me:storage_entries()
  if #entries > 0 then
      local success = me:receive_storage_reward(entries[1].id)
      if success then
          me:message("Reward received")
      else
          me:message("Failed to receive reward")
      end
  end
  ```

## Group and Clan Functions
<a id="group-and-clan-functions-group"></a>
### group
Provides functionality to get the character's group or execute a function with group access.

#### `group()`
- **Description**:  
  Returns the character's current group object, or nil if not in a group.
- **Parameters**: None
- **Return Value**: `fb.game.group|nil`: Group object or nil if not in a group
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local group = me:group()
  if group then
      me:message("You are in group: " .. group:master())
  else
      me:message("You are not in a group")
  end
  ```

#### `group(func:function)`
- **Description**:  
  Executes the provided function with the character and group as parameters. The group object is locked during function execution, but becomes invalid if yield functions are used inside the callback.
- **Parameters**:  
  - `func:function`: Function to execute with (character, group) parameters
- **Return Value**: Varies based on function return
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:group(function(ch, group)
      if group then
          me:message("Group master: " .. group:master())
          local members = group:members()
          me:message("Group has " .. #members .. " members")
      end
  end)
  ```

## ⚠️ **CRITICAL WARNING: Thread Safety for group()**

**The group object has inherent thread safety limitations that can cause race conditions.**

### **Lock Scope Rules**

#### **1. Direct Object Access: `me:group()`**
- **Lock scope**: Valid until the next yield function is called
- **Safe usage**: Only when no yield functions are used after getting the object
- **Unsafe after**: Any yield function call (`me:sleep()`, `me:input()`, `me:menu()`, `me:popup_input()`, etc.)

```lua
-- ✅ SAFE: No yield functions used
local group = me:group()
if group then
    local master = group:master()  -- Safe: no yield occurred
    me:message("Group master: " .. master)
end

-- ❌ DANGEROUS: yield function breaks the lock
local group = me:group()  -- Lock acquired
me:sleep(1000)           -- yield occurs - lock RELEASED!
local master = group:master()  -- UNSAFE! Lock is gone, may crash
```

#### **2. Function Callback Access: `me:group(function)`**
- **Lock scope**: Valid only during function execution
- **Safe usage**: Only when no yield functions are used inside the callback
- **Data copying**: Never copy group data outside the function scope

```lua
-- ✅ SAFE: No yield inside function
me:group(function(ch, group)
    if group then
        local master = group:master()  -- Safe: within function scope
        me:message("Group master: " .. master)
    end
    -- Lock released when function ends
end)

-- ❌ DANGEROUS: yield inside function
me:group(function(ch, group)
    if group then
        me:sleep(1000)  -- yield occurs - lock RELEASED!
        local master = group:master()  -- UNSAFE! Lock is gone
    end
end)

-- ❌ DANGEROUS: copying data outside function scope
local copied_group = nil
me:group(function(ch, group)
    copied_group = group  -- NEVER do this!
end)
-- copied_group is now invalid - lock was released
```

### **Common yield-causing functions**
- `me:sleep()`, `me:input()`, `me:menu()`, `me:prompt()`, `me:popup_input()`
- Any function that waits for user input or time delays

---

<a id="group-and-clan-functions-create_group"></a>
### create_group
#### `create_group(name:string)`

- **Description**:  
  Creates a new group with the specified name. The character becomes the group leader.
- **Parameters**:  
  - `name:string`: Name of the group to create
- **Return Value**:  
  - `boolean`: true if group creation succeeded, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success = me:create_group("MyGroup")
  if success then
      me:message("Group created successfully")
  else
      me:message("Failed to create group")
  end
  ```

---

<a id="group-and-clan-functions-clan"></a>
### clan
Provides functionality to get the character's clan or execute a function with clan access.

#### `clan()`
- **Description**:  
  Returns the character's current clan object, or nil if not in a clan.
- **Parameters**: None
- **Return Value**: `fb.game.clan|nil`: Clan object or nil if not in a clan
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      me:message("You are in clan: " .. clan:name())
  else
      me:message("You are not in a clan")
  end
  ```

#### `clan(func:function)`
- **Description**:  
  Executes the provided function with the character and clan as parameters. The clan object is locked during function execution, but becomes invalid if yield functions are used inside the callback.
- **Parameters**:  
  - `func:function`: Function to execute with (character, clan) parameters
- **Return Value**: Varies based on function return
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:clan(function(ch, clan)
      if clan then
          me:message("Clan name: " .. clan:name())
          local members = clan:members()
          me:message("Clan has " .. #members .. " members")
      end
  end)
  ```

## ⚠️ **CRITICAL WARNING: Thread Safety for clan()**

**The clan object has inherent thread safety limitations that can cause race conditions.**

### **Lock Scope Rules**

#### **1. Direct Object Access: `me:clan()`**
- **Lock scope**: Valid until the next yield function is called
- **Safe usage**: Only when no yield functions are used after getting the object
- **Unsafe after**: Any yield function call (`me:sleep()`, `me:input()`, `me:menu()`, `me:popup_input()`, etc.)

```lua
-- ✅ SAFE: No yield functions used
local clan = me:clan()
if clan then
    local name = clan:name()  -- Safe: no yield occurred
    me:message("Clan name: " .. name)
end

-- ❌ DANGEROUS: yield function breaks the lock
local clan = me:clan()   -- Lock acquired
me:sleep(1000)          -- yield occurs - lock RELEASED!
local name = clan:name()  -- UNSAFE! Lock is gone, may crash
```

#### **2. Function Callback Access: `me:clan(function)`**
- **Lock scope**: Valid only during function execution
- **Safe usage**: Only when no yield functions are used inside the callback
- **Data copying**: Never copy clan data outside the function scope

```lua
-- ✅ SAFE: No yield inside function
me:clan(function(ch, clan)
    if clan then
        local name = clan:name()  -- Safe: within function scope
        me:message("Clan name: " .. name)
    end
    -- Lock released when function ends
end)

-- ❌ DANGEROUS: yield inside function
me:clan(function(ch, clan)
    if clan then
        me:sleep(1000)  -- yield occurs - lock RELEASED!
        local name = clan:name()  -- UNSAFE! Lock is gone
    end
end)

-- ❌ DANGEROUS: copying data outside function scope
local copied_clan = nil
me:clan(function(ch, clan)
    copied_clan = clan  -- NEVER do this!
end)
-- copied_clan is now invalid - lock was released
```

### **Common yield-causing functions**
- `me:sleep()`, `me:input()`, `me:menu()`, `me:prompt()`, `me:popup_input()`
- Any function that waits for user input or time delays

---

<a id="group-and-clan-functions-create_clan"></a>
### create_clan
#### `create_clan(name:string)`

- **Description**:  
  Creates a new clan with the specified name. The character becomes the clan leader.
- **Parameters**:  
  - `name:string`: Name of the clan to create
- **Return Value**:  
  - `nil|string`: nil on success, error message string on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local result = me:create_clan("MyClan")
  if result then
      me:message("Failed to create clan: " .. result)
  else
      me:message("Clan created successfully")
  end
  ```

---

<a id="group-and-clan-functions-destroy_clan"></a>
### destroy_clan
#### `destroy_clan()`

- **Description**:  
  Destroys the character's current clan. Only the clan leader can destroy the clan.
- **Parameters**: None
- **Return Value**:  
  - `nil|string`: nil on success, error message string on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local result = me:destroy_clan()
  if result then
      me:message("Failed to destroy clan: " .. result)
  else
      me:message("Clan destroyed successfully")
  end
  ```


## Matchmaking Functions
<a id="matchmaking-functions-matchmaker"></a>
### matchmaker
#### `matchmaker()`

- **Description**:  
  Returns the matchmaker helper object for this character (`fb.game.matchmaker`).  
  Use it to read ratings, check enrollment state, and call register / unregister / confirm / decline.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.game.matchmaker`: Matchmaker object bound to this character
- **See Also**:  
  - [Matchmaker object API](builtin-matchmaker)
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local mu = mm:mu(MATCH_TYPE.SOME_QUEUE)
  local sigma = mm:sigma(MATCH_TYPE.SOME_QUEUE)

  local error = mm:register(MATCH_TYPE.SOME_QUEUE)
  if error then
      me:message(error, MESSAGE_TYPE.STATE)
  end

  error = mm:confirm()
  if error then
      me:message(error, MESSAGE_TYPE.STATE)
  end
  ```

## Achievement Functions
<a id="achievement-functions-achievements"></a>
### achievements
#### `achievements()`

- **Description**:  
  Returns a table containing all achievements that the character has earned.
- **Parameters**: None
- **Return Value**:  
  - `table`: Table with indices as keys and achievement objects as values
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local achievements = me:achievements()
  for i, achievement in pairs(achievements) do
      me:message("Achievement: " .. achievement:name())
  end
  ```

---

<a id="achievement-functions-achievement"></a>
### achievement
#### `achievement(id:number)`

- **Description**:  
  Returns the achievement with the specified ID if the character has earned it.
- **Parameters**:  
  - `id:number`: Achievement ID to retrieve
- **Return Value**:  
  - `fb.game.achievement|nil`: Achievement object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local achievement = me:achievement(1001)
  if achievement then
      me:message("You have achievement: " .. achievement:name())
  else
      me:message("You don't have this achievement")
  end
  ```

---

<a id="achievement-functions-push_achievement"></a>
### push_achievement
Provides functionality to grant achievements to the character.

#### `push_achievement(id:number[, text:string][, icon:number][, color:number])`
- **Description**:  
  Grants an achievement to the character with optional custom text, icon, and color.
- **Parameters**:  
  - `id:number`: Achievement ID to grant
  - `[text:string]`: Optional custom text for the achievement
  - `[icon:number]`: Optional custom icon ID
  - `[color:number]`: Optional custom color
- **Return Value**:  
  - `fb.game.achievement|nil`: Achievement object if newly granted, nil if already possessed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local achievement = me:push_achievement(1)  -- Grant achievement with ID 1
  if achievement then
      me:message("New achievement unlocked!")
  end
  me:push_achievement(2, "Custom achievement text")  -- Grant with custom text
  ```

---

<a id="achievement-functions-erase_achievement"></a>
### erase_achievement
#### `erase_achievement(id:number)`

- **Description**:  
  Removes the achievement with the specified ID from the character.
- **Parameters**:  
  - `id:number`: Achievement ID to remove
- **Return Value**:  
  - `boolean`: true if achievement was removed, false if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success = me:erase_achievement(1001)
  if success then
      me:message("Achievement removed")
  else
      me:message("Achievement not found")
  end
  ```


## Communication Functions
<a id="communication-functions-whisper"></a>
### whisper
#### `whisper(to:string, message:string)`

- **Description**:  
  Sends a whisper message to another character. This is an async operation that may fail if the target is not found.
- **Parameters**:  
  - `to:string`: Name of the target character
  - `message:string`: Message to send
- **Return Value**:  
  - `nil|string`: nil on success, error message string on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local result = me:whisper("운영자", "Hello!")
  if result then
      me:message("Failed to send whisper: " .. result)
  else
      me:message("Whisper sent successfully")
  end
  ```

---

<a id="communication-functions-send_mail"></a>
### send_mail
#### `send_mail(to:string[, title:string][, contents:string])`

- **Description**:  
  Sends a mail to another character with optional title and contents.
- **Parameters**:  
  - `to:string`: Name of the recipient character
  - `[title:string]`: Mail title (default: "mail title")
  - `[contents:string]`: Mail contents (default: "mail contents")
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:send_mail("운영자")  -- Send with default title and contents
  me:send_mail("운영자", "중요한 메일")  -- Send with custom title
  me:send_mail("운영자", "중요한 메일", "이것은 메일 내용입니다")  -- Send with custom title and contents
  ```

---

<a id="communication-functions-send_system_mail"></a>
### send_system_mail
#### `send_system_mail(title:string, contents:string[, expire_date:string])`

- **Description**:  
  Sends a system mail to the character with the specified title and contents. Optionally specify an expiration date. The mail is sent asynchronously via the internal mail service.
- **Parameters**:  
  - `title:string`: Mail title
  - `contents:string`: Mail body contents
  - `[expire_date:string]`: Optional expiration date string
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:send_system_mail("이벤트 보상", "이벤트 참가 보상입니다. 아이템을 확인하세요.")
  ```

## Dialog Functions
<a id="dialog-functions-dialog"></a>
### dialog
#### `dialog(obj:fb.game.object|fb.model.object|nil, message:string|nil, [options:table])`

- **Description**:  
  Shows a text dialog (S2C `0x30`) with optional navigation buttons.  
  - `message` string → subtype **0** (text on wire).  
  - `message` `nil` → subtype **1** (buttons only; no text field).
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object|nil`: Object or model to show dialog from (`nil` allowed)
  - `message:string|nil`: Dialog message, or `nil` to omit text on the wire
  - `[options:table]`: Optional settings (all default `false` if omitted or `{}`)
    - `prev:boolean`: Enable previous button
    - `next:boolean`: Enable next button
    - `immediate:boolean`: Send and return immediately without waiting
- **Return Value**: `DIALOG_RESULT` (`PREV` / `NEXT` / `QUIT`), or nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local response = me:dialog(npc, "Welcome to our shop!", { prev = true, next = true })
  if response == DIALOG_RESULT.QUIT then
      return
  end
  if response == DIALOG_RESULT.NEXT then
      me:message("User pressed NEXT")
  elseif response == DIALOG_RESULT.PREV then
      me:message("User pressed PREV")
  end

  -- Buttons only (no message body)
  local act = me:dialog(npc, nil, { prev = true, next = true })

  -- Notify without waiting (e.g. while another character's menu is pending)
  me:dialog(npc, "상대방에게 의사를 묻고 있습니다.", { immediate = true })
  ```

---

<a id="dialog-functions-list"></a>
### list
#### `list(obj:fb.game.object|fb.model.object|table, message:string|nil, items:table, [options:table])`

- **Description**:  
  Shows a list dialog (S2C `0x30`) with multiple selectable items. The look target may be an object/model or a character appearance table.  
  - `message` string → subtype **2**.  
  - `message` `nil` → subtype **3** (list only; no header text).
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object|table`: Object/model, or appearance preset table with keys: `gender`, `state`, `hair`, `hair_color`, `weapon`, `weapon_color`, `armor`, `armor_color`, `shield`, `shield_color`
  - `message:string|nil`: Dialog message, or `nil` to omit text on the wire
  - `items:table`: Array of strings representing list items
  - `[options:table]`: Optional settings
    - `prev:boolean`: Enable previous button (default: `false`)
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**:  
  - Wait mode: `index` (1-based selection when `button == DIALOG_RESULT.NEXT`, else `nil`) and `button` (`DIALOG_RESULT.PREV` / `NEXT` / `QUIT`)
  - Immediate mode: no return values
- **Example**:  
  ```lua
  local index, button = me:list(npc, '이 모습을 선택하겠느냐?', {
      '선택', '이전 모습으로', '다음 모습으로', '수술 포기'
  }, { prev = false })
  if button == DIALOG_RESULT.QUIT then
      return
  end
  me:message("You selected option: " .. index)

  -- List without header text; PREV enabled
  local i, btn = me:list(npc, nil, {'항목1', '항목2'}, { prev = true })
  if btn == DIALOG_RESULT.QUIT then
      return
  end
  if btn == DIALOG_RESULT.PREV then
      return
  end

  -- Appearance preview as look target
  local index2, button2 = me:list({ hair = 3, gender = 0 }, '미리보기', { '선택', '취소' })
  ```

---

<a id="dialog-functions-input"></a>
### input
#### `input(obj:fb.game.object|fb.model.object, message:string|nil, [options:table])`

- **Description**:  
  Shows an input dialog. Behavior depends on options:  
  - **Without** `top`/`bottom` (S2C `0x2F`): plain input (TOP/Select/QUIT family).  
    - `ext` omitted/`nil` → subtype **2** (no ext blob).  
    - `ext` string (including `""`) → subtype **3** (with ext blob).  
  - **With both** `top` and `bottom` (S2C `0x30` input_ext): PREV enable via `prev`.  
    - `message` string + `password=false` → subtype **4**.  
    - `message` `nil` + `password=false` → subtype **5** (plain, no header).  
    - `message` string + `password=true` → subtype **7** (masked).  
    - `message` `nil` + `password=true` → subtype **8** (masked, no header).  
  - If only one of `top`/`bottom` is set, raises an error.
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Object or model to show dialog from
  - `message:string|nil`: Main dialog message (`nil` omits text on `0x30` path)
  - `[options:table]`: Optional settings
    - `ext:string`: Echo blob for `0x2F` input (`nil`/absent = no-ext subtype)
    - `pursuit:number`: Pursuit id for `0x2F` input (default: `0xFFFF`)
    - `top:string`: Caption before the input field (requires `bottom`)
    - `bottom:string`: Caption after the input field (requires `top`)
    - `maxlen:number`: Maximum input length (default: `255`, `0x30` form only)
    - `prev:boolean`: Enable previous button (default: `false`, `0x30` form only)
    - `password:boolean`: Mask input as password (`0x30` form only, default: `false`)
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**: User input string; on `0x2F` TOP → `(nil, DIALOG_RESULT.TOP)`; on `0x30` cancel/prev may return action/`DIALOG_RESULT`; nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local name = me:input(npc, "이름을 입력하세요.")
  if name then
      me:message("You entered: " .. name)
  end

  -- 0x2F with empty ext blob (subtype 3)
  local text = me:input(npc, "입력", { ext = "" })

  local title = me:input(npc, "문파 칭호 입력", {
      top = "문파 칭호는",
      bottom = "입니다.",
      maxlen = 12,
      prev = true
  })

  -- Password (masked) with message
  local pw = me:input(npc, "비밀번호를 입력하세요.", {
      top = "비밀번호",
      bottom = "",
      maxlen = 12,
      password = true,
      prev = true
  })

  -- Password without header text
  local pw2 = me:input(npc, nil, {
      top = "top",
      bottom = "bottom",
      maxlen = 12,
      password = true
  })
  ```

---

<a id="dialog-functions-menu"></a>
### menu
#### `menu(obj:fb.game.object|fb.model.object, message:string, items:table, [options:table])`

- **Description**:  
  Shows a menu dialog (S2C `0x2F`) with selectable options.  
  - `ext` omitted/`nil` → subtype **0** (no ext blob).  
  - `ext` string (including `""`) → subtype **1** (with ext blob).  
  TOP is always shown (no enable flag).
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Object or model to show dialog from
  - `message:string`: Dialog message to display
  - `items:table`: Array of strings representing menu options
  - `[options:table]`: Optional settings
    - `ext:string`: Echo blob (`nil`/absent = no-ext subtype)
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**: Selected option index (1-based); TOP → `(nil, DIALOG_RESULT.TOP)`; nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local items = {"Start Quest", "Check Progress", "Abandon Quest"}
  local choice, button = me:menu(npc, "Quest Management", items)
  if button == DIALOG_RESULT.QUIT then
      return
  end
  if button == DIALOG_RESULT.TOP then
      return
  end
  if choice == 1 then
      me:message("Starting new quest...")
  elseif choice == 2 then
      me:message("Checking quest progress...")
  end

  -- With empty ext (subtype 1)
  local choice2 = me:menu(npc, "메뉴", items, { ext = "" })
  ```

---

<a id="dialog-functions-item"></a>
### item
#### `item(obj:fb.game.object|fb.model.object, message:string, items:table, [options:table])`

- **Description**:  
  Shows an item selection dialog with a list of items and their prices or counts (`0x2F` subtype **4**, TOP family).  
  (Also used as inventory lookup overloads when the second argument is a number, string, or item model — see Item Functions.)
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Object or model to show dialog from
  - `message:string`: Dialog message to display
  - `items:table`: Array of item tables, each containing `{item_model_or_name, price_or_count}`
  - `[options:table]`: Optional settings
    - `immediate:boolean`: Send and return immediately (default: `false`)
    - `pursuit:number`: Pursuit id sent to the client (default: `0xFFFF`)
- **Return Value**: Selected item name string; TOP → `(nil, DIALOG_RESULT.TOP)`; nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local shop_items = {
      {"도토리", 100},
      {name2item("목검"), 500},
      {"가죽갑옷", 1000}
  }
  local selected, button = me:item(npc, "상점에 오신 것을 환영합니다!", shop_items)
  if button == DIALOG_RESULT.QUIT then
      return
  end
  if button == DIALOG_RESULT.TOP then
      return
  end
  me:message("Selected item: " .. selected)
  ```

---

<a id="dialog-functions-slot"></a>
### slot
#### `slot(obj:fb.game.object|fb.model.object, message:string, slots:table, [options:table])`

- **Description**:  
  Shows a slot dialog for selecting inventory slots (`0x2F` subtype **5**, TOP family).
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Object or model to show dialog from
  - `message:string`: Dialog message to display
  - `slots:table`: Array of slot indices to display
  - `[options:table]`: Optional settings
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**: Selected slot index; TOP → `(nil, DIALOG_RESULT.TOP)`; nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local available_slots = {1, 2, 3, 4, 5}
  local choice, button = me:slot(npc, "Select an inventory slot:", available_slots)
  if button == DIALOG_RESULT.QUIT then
      return
  end
  if button == DIALOG_RESULT.TOP then
      return
  end
  me:message("You selected slot: " .. choice)
  ```

---

<a id="dialog-functions-pursuit"></a>
### pursuit
#### `pursuit(obj:fb.game.object|fb.model.object, message:string, options:table, [opts:table])`

- **Description**:  
  Shows a pursuit-family dialog (`0x2F`). Argument shape selects the subtype:  
  - **Array of strings** → subtype **6** (option list).  
  - **Array of `{label, value}` pairs** → subtype **10** (dual-field UI; order preserved). Do **not** use a `{ [label] = value }` map (hash order is undefined).  
  TOP is always shown (no enable flag). Prefer this over `list` for systemic NPC menus that need TOP back-navigation.
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Object or model to show dialog from
  - `message:string`: Dialog message
  - `options:table`: Either `{"opt1", "opt2", ...}` or `{ {"HP", "100"}, {"MP", "50"}, ... }`
  - `[opts:table]`: Optional settings
    - `pursuit:number`: Pursuit id (default: `0xFFFF`)
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**:  
  - Subtype 6: selected option **name** string  
  - Subtype 10: selected **label** string  
  - TOP: `(nil, DIALOG_RESULT.TOP)`  
  - Nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local OPT = { search = '검색', register = '등록', cancel = '취소' }
  local name, button = me:pursuit(npc, "선택하세요", {
      OPT.search, OPT.register, OPT.cancel,
  })
  if button == DIALOG_RESULT.QUIT then
      return
  end
  if button == DIALOG_RESULT.TOP then
      return
  end
  if name == OPT.search then
      me:message("search")
  end

  -- Dual-field (ordered pairs → subtype 10)
  local label, btn = me:pursuit(npc, "정보", {
      { "HP", "100" },
      { "MP", "50" },
  })
  ```

---

<a id="dialog-functions-buy"></a>
### buy
#### `buy(obj:fb.game.object|fb.model.object, message:string, items:table[, options:table])`

- **Description**:  
  Shows a buy dialog (`0x2F` buy layout). Replaces the old dual-field dialog for shop lists. Each row is an item model plus price/count. On 6.51 NEW UI the client also returns a quantity.
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Portrait source
  - `message:string`: Dialog message
  - `items:table`: 1-based array of row tables:
    - `model:fb.model.item`: Item model
    - `price:number`: Display price
    - `count:number`: Stack count sent on the wire (`0` allowed)
    - `[percent:number]`: Optional percent badge; omit for none (`0xFF` on the wire)
  - `[options:table]`:
    - `pursuit:number`: Pursuit id (default: `0xFFFF`)
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**:  
  - `number`: 1-based selected row index
  - `number` (6.51 NEW UI): Client quantity
  - TOP → `(nil, DIALOG_RESULT.TOP)`
  - Nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local selected, count = me:buy(npc, "무엇을 사시겠습니까?", {
      { model = name2item("도토리"), price = 100, count = 0 },
      { model = name2item("목검"), price = 500, count = 1, percent = 80 },
  })
  if selected == nil then
      return
  end
  ```

---

<a id="dialog-functions-spell"></a>
### spell
#### `spell(obj:fb.game.object|fb.model.object, message:string, [opts:table])`

- **Description**:  
  Shows a local spell-slot picker dialog (S2C `0x2F` subtype **8**, TOP family). Options are filled from the client's local spell slots (not sent on the wire).  
  Character overrides `life:spell`; lookup overloads (`index` / `name` / `model`) still call [`life:spell`](builtin-life#spell). Same pattern as `item` (lookup vs dialog).
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Object or model to show dialog from
  - `message:string`: Dialog message
  - `[opts:table]`: Optional settings
    - `pursuit:number`: Pursuit id (default: `0xFFFF`)
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**: Selected slot index; TOP → `(nil, DIALOG_RESULT.TOP)`; nothing if `immediate` is `true`
- **Example**:  
  ```lua
  -- Dialog (e.g. magic erase)
  local slot, button = me:spell(npc, "스킬을 선택하세요.")
  if button == DIALOG_RESULT.QUIT then
      return
  end
  if button == DIALOG_RESULT.TOP then
      return
  end
  me:rmspell(slot)

  -- Lookup (delegates to life:spell)
  local sp = me:spell("금강퇴")
  if sp then
      sp:delay(0)
  end
  ```

---

<a id="dialog-functions-email"></a>
### email
#### `email(obj:fb.game.object|fb.model.object, message:string, [opts:table])`

- **Description**:  
  Shows the email-style dialog UI (S2C `0x30` subtype **9**). Wire fields `str1`/`str2` exist but the client ignores them; the builtin sends empty strings.
- **Parameters**:  
  - `obj:fb.game.object|fb.model.object`: Object or model to show dialog from
  - `message:string`: Dialog message
  - `[opts:table]`: Optional settings
    - `immediate:boolean`: Send and return immediately (default: `false`)
- **Return Value**: User input / button result, or nothing if `immediate` is `true`
- **Example**:  
  ```lua
  local s = me:email(npc, "이메일 계정을 입력하세요.")
  ```

## Game System Functions
<a id="game-system-functions-nation"></a>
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

<a id="game-system-functions-option"></a>
### option
Provides functionality to get or set character client options (`OPTION` enum).
Setting an option updates the character option state, pushes client option/`update_internal` packets, and notifies listeners (which may persist supported options to DB).

#### `option(key:number)`
- **Description**:  
  Returns whether the specified option is enabled.
- **Parameters**:  
  - `key:number`: Option key from the `OPTION` enum
- **Return Value**:  
  - `boolean`: True if the option is enabled, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local enabled = me:option(OPTION.LOCK_WALK_SPEED)
  me:message(string.format("이속고정(LOCK_WALK_SPEED): %s", enabled and "ON" or "OFF"))
  ```

#### `option(key:number, value:boolean)`
- **Description**:  
  Sets the specified option and syncs the client.
- **Parameters**:  
  - `key:number`: Option key from the `OPTION` enum
  - `value:boolean`: True to enable, false to disable
- **Return Value**:  
  - None
- **Notes**:  
  Common keys:
  - `OPTION.WHISPER`
  - `OPTION.GROUP`
  - `OPTION.ROAR`
  - `OPTION.NEWS`
  - `OPTION.MAGIC_EFFECT`
  - `OPTION.WEATHER_EFFECT`
  - `OPTION.FIXED_MOVE`
  - `OPTION.TRADE`
  - `OPTION.FAST_MOVE` — predictive self move ACK vs waiting for server `move_confirm`
  - `OPTION.PK_PROTECT`
  - `OPTION.EFFECT_SOUND`
  - `OPTION.LOCK_WALK_SPEED` — client sticky lock; ignores the effective `walk_speed` trailer (`me:speed()`) while ON (may need reconnect after OFF)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:option(OPTION.LOCK_WALK_SPEED, true)
  me:option(OPTION.FAST_MOVE, false)
  ```

---

<a id="game-system-functions-gain"></a>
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
  local items = map:belows(x, y, OBJECT_TYPE.ITEM)
  me:gain(table.unpack(items))
  ```

---

<a id="game-system-functions-detect"></a>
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

<a id="game-system-functions-world"></a>
### world
#### `world()`

- **Description**:  
  Returns the character's home-world id.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: World id
- **Example**:  
  ```lua
  local world_id = me:world()
  ```

---

<a id="game-system-functions-world_map"></a>
### world_map
#### `world_map(name:string)`

- **Description**:  
  Shows the world map and highlights the named location. Yields until the packet is sent.
- **Parameters**:  
  - `name:string`: World location name
- **Return Value**:  
  - `boolean`: `true` if the location was found and shown
- **Example**:  
  ```lua
  local shown = me:world_map("국내성")
  if not shown then
      me:message("알 수 없는 지역입니다")
  end
  ```

---

<a id="game-system-functions-ad"></a>
### ad
#### `ad([width:number][, height:number][, url:string][, time:number])`

- **Description**:  
  Displays an advertisement popup window to the character with a URL.
- **Parameters**:  
  - `[width:number]`: Width of the popup in pixels (default: 300)
  - `[height:number]`: Height of the popup in pixels (default: 120)
  - `[url:string]`: URL to display in the popup (default: "http://www.google.com")
  - `[time:number]`: Duration in seconds before auto-close (default: 60)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:ad(400, 200, "http://example.com/event", 30)
  ```

---

<a id="game-system-functions-web"></a>
### web
#### `web([type:number][, url:string][, message:string])`

- **Description**:  
  Opens a web page for the character with an optional message.
- **Parameters**:  
  - `[type:number]`: Web display type (default: 0)
  - `[url:string]`: URL to open (default: "http://www.google.com")
  - `[message:string]`: Message text to display (default: "default message")
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:web(0, "http://example.com", "이벤트 페이지")
  ```

---

<a id="game-system-functions-reward"></a>
### reward
#### `reward(reward_id:string)`

- **Description**:  
  Applies a predefined reward to the character by reward ID from the reward configuration table. Returns true on success, false if the reward ID is not found.
- **Parameters**:  
  - `reward_id:string`: Reward configuration ID
- **Return Value**:  
  - `boolean`: true on success, false if reward ID not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if me:reward("daily_login") then
      me:message("보상을 받았습니다!")
  else
      me:message("보상을 찾을 수 없습니다.")
  end
  ```

---

<a id="game-system-functions-save"></a>
### save
#### `save()`

- **Description**:  
  Saves this character immediately. Yields until the save finishes.
- **Parameters**:  
  - None
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:save()
  ```

---

<a id="game-system-functions-save_return_point"></a>
### save_return_point
#### `save_return_point()`

- **Description**:  
  Stores the character's current map and position as the return point used by `transfer_home`.
- **Parameters**:  
  - None
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:save_return_point()
  ```

---

<a id="game-system-functions-return_point"></a>
### return_point
#### `return_point()`

- **Description**:  
  Returns the saved return point.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table|nil`: `{ map, x, y }` or `nil` if none is saved
- **Example**:  
  ```lua
  local rp = me:return_point()
  if rp ~= nil then
      me:message(string.format("return map=%d (%d,%d)", rp.map, rp.x, rp.y))
  end
  ```

---

<a id="game-system-functions-transfer_home"></a>
### transfer_home
#### `transfer_home()`

- **Description**:  
  Transfers the character back to the saved return point (or home world). Yields until the transfer finishes.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: `true` if the transfer started successfully
- **Example**:  
  ```lua
  me:transfer_home()
  ```

---

<a id="game-system-functions-transfer_to"></a>
### transfer_to
#### `transfer_to(ip:string, port:number, host_id:number, dest:table)`

- **Description**:  
  Transfers the character to another game server. `dest` must contain either match fields or a map id. Yields until save and transfer finish. The transfer uses `ip` and `port`; `host_id` is the third positional argument (from `match_transfer().id`) so that `dest` is the fourth.
- **Parameters**:  
  - `ip:string`: Destination game server IP
  - `port:number`: Destination game server port
  - `host_id:number`: Destination host id from `match_transfer`
  - `dest:table`: Destination. Match: `{ match_id = string, match_type = number }`. Map: `{ map = number, position = {x, y} }` (`position` optional)
- **Return Value**:  
  - `boolean`: `true` if the transfer started
- **Example**:  
  ```lua
  local dest = match_transfer(match_id)
  me:transfer_to(dest.ip, dest.port, dest.id, {
      match_id = match_id,
      match_type = match_type
  })
  ```

---

<a id="game-system-functions-collection"></a>
### collection
#### `collection(group_id:number, slot:number[, on:boolean])`

- **Description**:  
  Unlocks or locks a collection slot for this character. Yields until the update finishes.
- **Client**: 6.51. No-op on other clients.
- **Parameters**:  
  - `group_id:number`: Collection group id
  - `slot:number`: Slot index in the group
  - `[on:boolean]`: `true` to unlock (default), `false` to lock
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:collection(1, 3, true)
  ```

---

<a id="game-system-functions-collection_unlock_all"></a>
### collection_unlock_all
#### `collection_unlock_all()`

- **Description**:  
  Unlocks every collection slot for this character. Yields until the update finishes.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: How many slots were newly unlocked
- **Example**:  
  ```lua
  local added = me:collection_unlock_all()
  me:message("unlocked: " .. added)
  ```

## Mob Functions
<a id="mob-functions-spawn_mob"></a>
### spawn_mob
#### `spawn_mob(name:string, [position:table|x:number, y:number], [owned:boolean])`

- **Description**:  
  Spawns a mob with the specified name at the given position. If no position is provided, spawns at the character's current location.
- **Parameters**:  
  - `name:string`: Name of the mob to spawn
  - `[position:table]`: Position as table {x, y} (optional)
  - `[x:number, y:number]`: Position as separate coordinates (optional)
  - `[owned:boolean]`: Whether the spawned mob is owned by the character (default: true)
- **Return Value**:  
  - `fb.game.mob|nil`: Spawned mob object or nil if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mob = me:spawn_mob("가재", {100, 200}, true)
  if mob then
      me:message("Spawned mob at position")
  end
  
  -- Spawn at character's current position
  local mob2 = me:spawn_mob("다람쥐")
  ```

---

<a id="mob-functions-spawned_mobs"></a>
### spawned_mobs
#### `spawned_mobs()`

- **Description**:  
  Returns a table containing all mobs spawned by this character.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table with indices as keys and spawned mob objects as values
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mobs = me:spawned_mobs()
  for i, mob in pairs(mobs) do
      me:message("Spawned mob " .. i .. ": " .. mob:model():name())
  end
  ```

---

<a id="mob-functions-teleport"></a>
### teleport
#### `teleport(target:fb.game.character)`

- **Description**:  
  Teleports the character to the target character's location.
- **Parameters**:  
  - `target:fb.game.character`: Target character to teleport to
- **Return Value**:  
  - `boolean`: true if teleport succeeded, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local target = find_character("PlayerName")
  if target then
      local success = me:teleport(target)
      if success then
          me:message("Teleported successfully")
      else
          me:message("Teleport failed")
      end
  end
  ```

---

<a id="mob-functions-rezen_force"></a>
### rezen_force
#### `rezen_force([is_global:boolean])`

- **Description**:  
  Forces resurrection of dead characters/mobs. If is_global is true, resurrects all dead objects globally. If false or not provided, only resurrects objects in the current map.
- **Parameters**:  
  - `[is_global:boolean]`: True to resurrect globally, false for current map only (default: false)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:rezen_force(false)  -- Resurrect in current map
  me:rezen_force(true)   -- Resurrect globally
  ```

## Spell Functions
<a id="spell-functions-mkspell"></a>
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

<a id="spell-functions-rmspell"></a>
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

## Client Protocol Functions
<a id="client-protocol-functions-ui"></a>
### ui
#### `ui(screen:number)`

- **Description**:  
  Opens a client UI screen for the character.
- **Parameters**:  
  - `screen:number`: UI screen ID (`UI_SCREEN.INVENTORY` = 0, `UI_SCREEN.SKILL` = 2, `UI_SCREEN.STATUS` = 4, `UI_SCREEN.BULLETIN` = 6, `UI_SCREEN.DETAIL` = 7, `UI_SCREEN.ACHIEVEMENT` = 8)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:ui(0)
  ```

---

<a id="client-protocol-functions-freeze"></a>
### freeze
#### `freeze(enabled:boolean)`

- **Description**:  
  Sends a freeze/unfreeze packet to the client, preventing or allowing player input.
- **Parameters**:  
  - `enabled:boolean`: `true` to freeze, `false` to unfreeze
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:freeze(true)
  me:freeze(false)
  ```

---

<a id="client-protocol-functions-friends_sync"></a>
### friends_sync
#### `friends_sync(enabled:number)`

- **Description**:  
  Sends a friends-list sync packet to the client.
- **Parameters**:  
  - `enabled:number`: Sync flag sent to the client (default: 0)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:friends_sync(1)
  ```

---

<a id="client-protocol-functions-item_throw_confirm"></a>
### item_throw_confirm
#### `item_throw_confirm(slot:number)`

- **Description**:  
  Prompts the client to confirm throwing away the item in the given inventory slot.
- **Parameters**:  
  - `slot:number`: Inventory slot index (default: 0)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:item_throw_confirm(3)
  ```

---

<a id="client-protocol-functions-timer"></a>
### timer
#### `timer(seconds:number, type:TIMER_TYPE)`

- **Description**:  
  Sets or clears the client timer UI for **this character only**.
- **Parameters**:  
  - `seconds:number`: Timer value in seconds. Unused when `type` is `TIMER_TYPE.OFF`.
  - `type:TIMER_TYPE`: `INCREASE` (count up), `DECREASE` (count down), or `OFF` (remove the timer widget)
- **Return Value**:  
  - None
- **See Also**:  
  - Global `timer()` in [Server Context](builtin-context#timer) — applies to all online characters on the game server
  - `map:timer()` in [Map](builtin-map#timer) — applies to characters on one map
- **Example**:  
  ```lua
  me:timer(30, TIMER_TYPE.DECREASE)
  me:timer(60, TIMER_TYPE.INCREASE)
  me:timer(0, TIMER_TYPE.OFF)
  ```

---

<a id="client-protocol-functions-holyday_screen"></a>
### holyday_screen
#### `holyday_screen(screen:number, direction:number[, position:table])`

- **Description**:  
  Sends a holiday/event screen packet to the client with the character's current hair look and optional position data.
- **Parameters**:  
  - `screen:number`: Screen identifier (default: 0)
  - `direction:number`: `DIRECTION` value (default: 0)
  - `[position:table]`: Optional `{x, y}` table with uint8 coordinates (default: 0, 0)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  me:holyday_screen(1, DIRECTION.SOUTH, { 10, 20 })
  ```

---

<a id="client-protocol-functions-popup_message"></a>
### popup_message
#### `popup_message([text:string[, param0:number[, param1:number[, param2:number[, param3:number]]]]])`

- **Description**:  
  Shows a long-lived parchment popup on the client (S2C `0x35`, resource 96). Display-only — the client does **not** submit text when the popup closes.  
  Size is driven by height/width factors: height ≈ `16 * (param1 + 2)`, width ≈ `16 * (param2 + 3)`. When `param3 ~= 0`, the client recenters the text width from string length.
- **Parameters**:  
  - `[text:string]`: Message body (default: `"시스템 메시지"`)
  - `[param0:number]`: Reserved byte (default: `0`; prefer leaving as `0`)
  - `[param1:number]`: Height factor (default: `2`)
  - `[param2:number]`: Width factor (default: `8`)
  - `[param3:number]`: Center-align flag; non-zero enables length-based width (default: `1`)
- **Return Value**:  
  - None
- **Notes**:  
  - Fire-and-forget (does not yield). For editable input that returns text, use [`popup_input`](#client-protocol-functions-popup_input).  
  - Distinct from `me:message(...)` (chat/status line).
- **Example**:  
  ```lua
  me:popup_message("점검이 예정되어 있습니다.")
  me:popup_message("긴 공지 문구", 0, 2, 8, 0)  -- center-align off
  ```

---

<a id="client-protocol-functions-popup_input"></a>
### popup_input
#### `popup_input([text:string[, param0:number[, param1:number[, param2:number[, param3:number[, options:table]]]]]])`

- **Description**:  
  Shows an **editable** short parchment popup (S2C `0x1B`, resource 95). By default the coroutine **yields** until the player closes the popup; the client then submits the edited text (C2S `0x23`) and Lua resumes with that string — same pattern as [`input`](#dialog-functions-input).  
  Presenter uses `param2` as height and `param3` as width (`param1` is overwritten on the client).
- **Parameters**:  
  - `[text:string]`: Initial text in the field (default: `"짧은 메시지"`)
  - `[param0:number]`: Echoed back on submit (default: `0`)
  - `[param1:number]`: Reserved / overwritten on client (default: `0`)
  - `[param2:number]`: Height factor (default: `2`)
  - `[param3:number]`: Width factor (default: `8`)
  - `[options:table]`: Optional settings
    - `immediate:boolean`: Send and return immediately without waiting (default: `false`)
- **Return Value**:  
  - Wait mode: edited text `string` from the client  
  - Immediate mode: nothing
- **Notes**:  
  - Parks on `ch.dialog` like `me:input` / `me:menu`. Do not open an NPC dialog and `popup_input` at the same time.  
  - Counts as a yield for group/clan lock safety (see warnings under Group/Clan Functions).
- **Example**:  
  ```lua
  local text = me:popup_input("이름을 입력하세요.", 0, 0, 2, 8)
  if text and #text > 0 then
      me:message("입력: " .. text)
  end

  -- Show only (no wait)
  me:popup_input("확인하세요", 0, 0, 2, 8, { immediate = true })
  ```

---

<a id="client-protocol-functions-notice"></a>
### notice
#### `notice([flag:number[, text:string]])`

- **Description**:  
  Sends a notice packet to this character.
- **Client**: 6.51. No-op on other clients.
- **Parameters**:  
  - `[flag:number]`: Notice flag (default: `1`)
  - `[text:string]`: Notice text (default: `"test"`)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:notice(1, "공지입니다")
  ```

---

<a id="client-protocol-functions-browser"></a>
### browser
#### `browser([type:number[, url:string[, key:string[, cookie:string]]]])`

- **Description**:  
  Opens the in-game browser.
- **Client**: 6.51. No-op on other clients.
- **Parameters**:  
  - `[type:number]`: Browser type (default: `0`)
  - `[url:string]`: URL to open (default: empty)
  - `[key:string]`: Optional key (default: empty)
  - `[cookie:string]`: Optional cookie (default: empty)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:browser(0, "https://example.com")
  ```

---

<a id="client-protocol-functions-group_portrait"></a>
### group_portrait
#### `group_portrait()`

- **Description**:  
  Sends a group portrait update to this character.
- **Client**: 6.51. No-op on other clients.
- **Parameters**:  
  - None
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:group_portrait()
  ```

---

<a id="client-protocol-functions-web_map_markers"></a>
### web_map_markers
#### `web_map_markers([x:number, y:number, name:string]...)`

- **Description**:  
  Sends web-map markers. Arguments are groups of `x, y, name`. `0` coordinates and empty names fall back to this character's position and name.
- **Client**: 6.51. No-op on other clients.
- **Parameters**:  
  - Marker triples: `x`, `y`, `name` (repeatable)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:web_map_markers(10, 20, "모험가")
  ```

---

<a id="client-protocol-functions-web_map"></a>
### web_map
#### `web_map()`

- **Description**:  
  Opens the web map with markers for other visible characters on this map.
- **Client**: 6.51. No-op on other clients.
- **Parameters**:  
  - None
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:web_map()
  ```

---

<a id="client-protocol-functions-move_confirm_noscroll"></a>
### move_confirm_noscroll
#### `move_confirm_noscroll([direction:number[, x:number[, y:number[, vx:number[, vy:number[, walk_queue_slot:number]]]]]])`

- **Description**:  
  Sends S2C `0x26`. Wire layout matches `move_confirm` (`0x0B`) (direction / position / viewport / walk slot).  
  **Purpose unknown** — when or why the server should send this instead of `move_confirm` is not established; do not rely on it in gameplay scripts.
- **Parameters**:  
  - `[direction:number]`: `DIRECTION` (default: current direction)
  - `[x:number]`, `[y:number]`: Position (default: current position)
  - `[vx:number]`, `[vy:number]`: Viewport (default: current viewport)
  - `[walk_queue_slot:number]`: Walk queue slot (default: `0`)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- Protocol probe only
  me:move_confirm_noscroll()
  ```

---

<a id="client-protocol-functions-c2s_relay"></a>
### c2s_relay
#### `c2s_relay([payload:string])`

- **Description**:  
  Sends S2C `0x4B` with a raw binary blob. The client is expected to echo that blob back as a C2S packet (not a display packet).  
  **Untested** — behavior has not been validated in gameplay; use only for protocol experiments.
- **Parameters**:  
  - `[payload:string]`: Raw bytes to relay. If omitted, defaults to a harmless C2S `miss` (`0x0C`) + self `oid` payload.
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  me:c2s_relay()  -- default: miss + self oid
  ```

---

<a id="client-protocol-functions-user_info"></a>
### user_info
#### `user_info([type:number[, s1:string[, s2:string[, s3:string[, s4:string[, s5:string[, s6:string[, s7:string[, s8:string]]]]]]]]])`

- **Description**:  
  Sends S2C `0x4D` to open the client USERINFO / profile form (`USERINFO.EPF`) with optional prefilled fields.  
  **Warning**: Calling this crashes the current client build (required client resource/file missing). Do not use in production scripts.
- **Parameters**:  
  - `[type:number]`: Form type (default: `0` empty form; `2` uses combo-label defaults)
  - `[s1:string]` through `[s8:string]`: Optional string fields (defaults depend on `type`)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- Avoid until the client ships USERINFO assets
  -- me:user_info(0)
  ```

## Marriage Functions
<a id="marriage-functions-marriage"></a>
### marriage
#### `marriage()`

- **Description**:  
  Returns a table with the character's current marriage state, including whether they are married, spouse ID and name, divorce count, and whether they can remarry.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table with fields `married` (boolean), `spouse_id` (number|nil), `spouse_name` (string), `divorce_count` (number), `can_remarry` (boolean)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local m = me:marriage()
  if m.married then
      me:message("결혼 중: " .. m.spouse_name)
  elseif m.can_remarry then
      me:message("재혼 가능합니다")
  end
  ```

---

<a id="marriage-functions-marry"></a>
### marry
#### `marry(target:fb.game.character)`

- **Description**:  
  Initiates a marriage between this character and the target character. Returns an error string on failure, or nil on success.
- **Parameters**:  
  - `target:fb.game.character`: Character to marry
- **Return Value**:  
  - `string|nil`: Error message string on failure, nil on success
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local target = name2ch("운영자")
  if target then
      local err = me:marry(target)
      if err then
          me:message("결혼 실패: " .. err)
      else
          me:message("결혼 성공!")
      end
  end
  ```

---

<a id="marriage-functions-divorce"></a>
### divorce
#### `divorce()`

- **Description**:  
  Initiates a divorce for the character. Returns an error string on failure, or nil on success.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string|nil`: Error message string on failure, nil on success
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local err = me:divorce()
  if err then
      me:message("이혼 실패: " .. err)
  else
      me:message("이혼 완료")
  end
  ```

## Quest Functions
<a id="quest-functions-quest"></a>
### quest
#### `quest(id:integer)`

- **Description**:  
  Returns the quest object for the specified quest ID.
- **Parameters**:  
  - `id:integer`: Quest ID
- **Return Value**:  
  - `fb.game.quest|nil`: Quest object if found, nil otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      me:message("Quest found")
  else
      me:message("Quest not found")
  end
  ```

---

<a id="quest-functions-start_quest"></a>
### start_quest
#### `start_quest(id:integer)`

- **Description**:  
  Starts a quest with the specified ID.
- **Parameters**:  
  - `id:integer`: Quest ID to start
- **Return Value**:  
  - `fb.game.quest|boolean`: Quest object if successful, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:start_quest(1001)
  if quest then
      me:message("Quest started successfully")
  else
      me:message("Failed to start quest")
  end
  ```

---

<a id="quest-functions-remove_quest"></a>
### remove_quest
#### `remove_quest(id:integer|quest:fb.game.quest)`

- **Description**:  
  Removes a quest by ID or quest object.
- **Parameters**:  
  - `id:integer`: Quest ID to remove, OR
  - `quest:fb.game.quest`: Quest object to remove
- **Return Value**:  
  - `boolean`: true if successful, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  -- Remove by ID
  local success = me:remove_quest(1001)
  
  -- Remove by quest object
  local quest = me:quest(1001)
  if quest then
      local success = me:remove_quest(quest)
  end
  ```

## Marketplace Functions
<a id="marketplace-functions-marketplace_list"></a>
### marketplace_list
#### `marketplace_list(item_index:number, count:number, price:number, [expire_hours:number])`

- **Description**:  
  Lists an item on the marketplace for sale. Returns nil on success or error message string on failure.
- **Parameters**:  
  - `item_index:number`: Inventory slot index of the item to list
  - `count:number`: Number of items to list
  - `price:number`: Price per item
  - `[expire_hours:number]`: Hours until listing expires (optional, default: 72)
- **Return Value**:  
  - `nil|string`: nil on success, error message string on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local result = me:marketplace_list(0, 10, 1000, 48)
  if result then
      me:message("Failed to list: " .. result)
  else
      me:message("Item listed successfully")
  end
  ```

---

<a id="marketplace-functions-marketplace_cancel"></a>
### marketplace_cancel
#### `marketplace_cancel(listing_id:string)`

- **Description**:  
  Cancels a marketplace listing by listing ID. Returns nil on success or error message string on failure.
- **Parameters**:  
  - `listing_id:string`: The unique ID of the listing to cancel
- **Return Value**:  
  - `nil|string`: nil on success, error message string on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local listings = me:marketplace_get_listings()
  if #listings > 0 then
      local result = me:marketplace_cancel(listings[1].id)
      if result then
          me:message("Failed to cancel: " .. result)
      else
          me:message("Listing cancelled")
      end
  end
  ```

---

<a id="marketplace-functions-marketplace_purchase"></a>
### marketplace_purchase
#### `marketplace_purchase(listing_id:string, purchase_count:number)`

- **Description**:  
  Purchases items from a marketplace listing. Returns nil on success or error message string on failure.
- **Parameters**:  
  - `listing_id:string`: The unique ID of the listing to purchase from
  - `purchase_count:number`: Number of items to purchase
- **Return Value**:  
  - `nil|string`: nil on success, error message string on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local result = me:marketplace_purchase("listing_id_123", 5)
  if result then
      me:message("Purchase failed: " .. result)
  else
      me:message("Purchase successful")
  end
  ```

---

<a id="marketplace-functions-marketplace_search"></a>
### marketplace_search
#### `marketplace_search(option_table:table)`

- **Description**:  
  Searches the marketplace with specified options. Returns table of search results or error message string on failure.
- **Parameters**:  
  - `option_table:table`: Table containing search options (item_name, min_price, max_price, etc.)
- **Return Value**:  
  - `table|string`: Table of search results or error message string on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local options = {
      item_name = "도토리",
      min_price = 100,
      max_price = 1000
  }
  local results = me:marketplace_search(options)
  if type(results) == "table" then
      me:message("Found " .. #results .. " listings")
  else
      me:message("Search failed: " .. results)
  end
  ```

---

<a id="marketplace-functions-marketplace_get_listings"></a>
### marketplace_get_listings
#### `marketplace_get_listings()`

- **Description**:  
  Returns a table of all active marketplace listings created by this character.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table of active listings
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local listings = me:marketplace_get_listings()
  me:message("You have " .. #listings .. " active listings")
  for _, listing in pairs(listings) do
      me:message("Item: " .. listing.item_name .. ", Price: " .. listing.price)
  end
  ```

---

<a id="marketplace-functions-marketplace_pending_listings"></a>
### marketplace_pending_listings
#### `marketplace_pending_listings()`

- **Description**:  
  Returns a table of all pending marketplace listings (sold items waiting to be collected).
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table of pending listings
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local pending = me:marketplace_pending_listings()
  me:message("You have " .. #pending .. " pending sales")
  for _, sale in pairs(pending) do
      me:message("Sold: " .. sale.item_name .. " for " .. sale.total_price)
  end
  ```

