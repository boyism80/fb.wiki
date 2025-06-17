## Built-in Functions Documentation (Life)

This document describes functions available to Life type objects. Life inherits from Object type and has hp, mp, etc. Both mob and character inherit from this type.

- [message](#message)
- [hp](#hp)
- [mp](#mp)
- [heal](#heal)
- [damage](#damage)
- [mp_up](#mp_up)
- [mp_down](#mp_down)
- [action](#action)
- [spell](#spell)
- [spells](#spells)
- [cast](#cast)
- [cc](#cc)
- [add_cc](#add_cc)
- [remove_cc](#remove_cc)
- [attack](#attack)
- [damage_rate](#damage_rate)
- [damage_derate](#damage_derate)
- [skill_damage_rate](#skill_damage_rate)
- [paralysis](#paralysis)
- [invincible](#invincible)
- [cover](#cover)
- [base_hp](#base_hp)
- [buff_hp](#buff_hp)
- [maxhp](#maxhp)
- [base_mp](#base_mp)
- [buff_mp](#buff_mp)
- [maxmp](#maxmp)
- [base_str](#base_str)
- [buff_str](#buff_str)
- [str](#str)
- [base_dex](#base_dex)
- [buff_dex](#buff_dex)
- [dex](#dex)
- [base_int](#base_int)
- [buff_int](#buff_int)
- [int](#int)
- [base_phydef](#base_phydef)
- [buff_phydef](#buff_phydef)
- [phydef](#phydef)
- [base_magdef](#base_magdef)
- [buff_magdef](#buff_magdef)
- [magdef](#magdef)
- [base_dam](#base_dam)
- [buff_dam](#buff_dam)
- [dam](#dam)
- [base_hit](#base_hit)
- [buff_hit](#buff_hit)
- [hit](#hit)


---
### `message`
#### `message(message:string, [type]:number)`

- **Description**:  
  The called object (self) sends a message. Does not work if object type is not CHARACTER.
- **Parameters**:
  - **`message:string`** : String to output
  - **`type:number`** : MESSAGE_TYPE enum value (optional, default: MESSAGE_TYPE_STATE)
- **Return Value**:
  None
- **Example**:
  ```lua
  me:message("Hello world!")
  me:message("Status update", MESSAGE_TYPE_STATE)
  ```

---
### `hp`
  Gets or sets the HP of the called object (self) with two functionalities.

#### `hp()`
- **Description**:  
  Returns the current HP of the called object (self).
- **Parameters**: None
- **Return Value**:  
  getter: `number` (current HP)
- **Example**:
  ```lua
  -- Get HP
  local current_hp = me:hp()
  me:message("Current HP: " .. current_hp)
  ```

#### `hp(value:number)`
- **Description**:  
  Sets the HP of the called object (self) to `value`.
- **Parameters**:  
  - **`value:number`** : HP value to set
- **Return Value**:  
  setter: None
- **Example**:
  ```lua
  -- Set HP
  me:hp(100)
  me:message("Set HP to 100")
  ```


---
### `mp`
  Gets or sets the MP of the called object (self) with two functionalities.

#### `mp()`
- **Description**:  
  Returns the current MP of the called object (self).
- **Parameters**: None
- **Return Value**:  
  getter: `number` (current MP)
- **Example**:
  ```lua
  -- Get MP
  local current_mp = me:mp()
  me:message("Current MP: " .. current_mp)
  ```

#### `mp(value:number)`
- **Description**:  
  Sets the MP of the called object (self) to `value`.
- **Parameters**:  
  - **`value:number`** : MP value to set
- **Return Value**:  
  setter: None
- **Example**:
  ```lua
  -- Set MP
  me:mp(50)
  me:message("Set MP to 50")
  ```


---
### `heal`
#### `heal(value:number)`

- **Description**:  
  Heals the called object (self) by the specified amount of HP.
- **Parameters**:
  - **`value:number`** : HP amount to heal
- **Return Value**:
  None
- **Example**:
  ```lua
  me:heal(30)
  ```

---
### `damage`
#### `damage(value:number, from:life, [critical]:boolean)`

- **Description**:  
  Inflicts specified damage to the called object (self). If critical is omitted, it defaults to false.
- **Parameters**:
  - **`value:number`** : Damage amount
  - **`from:life`** : Object that caused the damage
  - **`critical:boolean`** : Whether it's a critical hit (optional, default: false)
- **Return Value**:
  None
- **Example**:
  ```lua
  me:damage(20, attacker)
  me:damage(50, attacker, true)  -- Critical hit
  ```

---
### `mp_up`
#### `mp_up(value:number)`

- **Description**:  
  Increases the MP of the called object (self) by the specified amount.
- **Parameters**:
  - **`value:number`** : MP amount to increase
- **Return Value**:
  None
- **Example**:
  ```lua
  me:mp_up(20)
  ```

---
### `mp_down`
#### `mp_down(value:number)`

- **Description**:  
  Decreases the MP of the called object (self) by the specified amount.
- **Parameters**:
  - **`value:number`** : MP amount to decrease
- **Return Value**:
  None
- **Example**:
  ```lua
  me:mp_down(10)
  ```

---
### `action`
#### `action(value:number)`

- **Description**:  
  Sets the action state of the called object (self).
- **Parameters**:
  - **`value:number`** : Action state value to set
- **Return Value**:
  None
- **Example**:
  ```lua
  me:action(1)
  ```

---
### `spell`
#### `spell(index:number)`

- **Description**:  
  Returns the spell at the specified index from the called object's (self) spell list.
- **Parameters**:
  - **`index:number`** : Spell index (0-based)
- **Return Value**:
  Spell object or nil
- **Example**:
  ```lua
  local spell_obj = me:spell(0)  -- First spell
  if spell_obj then
      me:message("Spell: " .. tostring(spell_obj))
  end
  ```

---
### `spells`
#### `spells()`

- **Description**:  
  Returns all spells of the called object (self) as a table.
- **Parameters**: None
- **Return Value**:
  Table (list of spell objects)
- **Example**:
  ```lua
  local spell_list = me:spells()
  for i = 1, #spell_list do
      me:message("Spell " .. i .. ": " .. tostring(spell_list[i]))
  end
  ```

---
### `cast`
#### `cast(spell:object, x:number, y:number, [message]:string)`

- **Description**:  
  The called object (self) casts a spell at the specified coordinates.
- **Parameters**:
  - **`spell:object`** : Spell object to cast
  - **`x:number`** : X coordinate
  - **`y:number`** : Y coordinate
  - **`message:string`** : Optional message (default: empty)
- **Return Value**:
  None
- **Example**:
  ```lua
  local spell_obj = name2spell("누리의기원")
  me:cast(spell_obj, 100, 100, "Casting spell!")
  ```

---
### `cc`
#### `cc()`

- **Description**:  
  Returns the crowd control (CC) effects applied to the called object (self) as a table.
- **Parameters**: None
- **Return Value**:
  Table (list of CC effects)
- **Example**:
  ```lua
  local cc_list = me:cc()
  me:message("CC count: " .. #cc_list)
  ```

---
### `add_cc`
#### `add_cc(cc_type:number, duration:number)`

- **Description**:  
  Adds a crowd control effect to the called object (self).
- **Parameters**:
  - **`cc_type:number`** : CC type (CC_TYPE enum)
  - **`duration:number`** : Duration in milliseconds
- **Return Value**:
  None
- **Example**:
  ```lua
  me:add_cc(CC_TYPE_STUN, 3000)  -- 3 second stun
  ```

---
### `remove_cc`
#### `remove_cc(cc_type:number)`

- **Description**:  
  Removes a specific crowd control effect from the called object (self).
- **Parameters**:
  - **`cc_type:number`** : CC type to remove (CC_TYPE enum)
- **Return Value**:
  None
- **Example**:
  ```lua
  me:remove_cc(CC_TYPE_STUN)  -- Remove stun
  ```

---
### `attack`
#### `attack(target:life)`

- **Description**:  
  The called object (self) performs a basic attack on the target.
- **Parameters**:
  - **`target:life`** : Target to attack
- **Return Value**:
  None
- **Example**:
  ```lua
  local target = name2ch("적캐릭터")
  if target then
      me:attack(target)
  end
  ```

---
### `damage_rate`
#### `damage_rate(value:number)`

- **Description**:  
  Sets the damage multiplier for the called object (self).
- **Parameters**:
  - **`value:number`** : Damage multiplier value
- **Return Value**:
  None
- **Example**:
  ```lua
  me:damage_rate(1.2)  -- 20% damage increase
  ```

---
### `damage_derate`
#### `damage_derate(value:number)`

- **Description**:  
  Sets the damage reduction multiplier for the called object (self).
- **Parameters**:
  - **`value:number`** : Damage reduction multiplier value
- **Return Value**:
  None
- **Example**:
  ```lua
  me:damage_derate(0.8)  -- 20% damage reduction
  ```

---
### `skill_damage_rate`
#### `skill_damage_rate(value:number)`

- **Description**:  
  Sets the skill damage multiplier for the called object (self).
- **Parameters**:
  - **`value:number`** : Skill damage multiplier value
- **Return Value**:
  None
- **Example**:
  ```lua
  me:skill_damage_rate(1.5)  -- 50% skill damage increase
  ```

---
### `paralysis`
#### `paralysis(value:boolean)`

- **Description**:  
  Sets the paralysis state of the called object (self).
- **Parameters**:
  - **`value:boolean`** : true to paralyze, false to unparalyze
- **Return Value**:
  None
- **Example**:
  ```lua
  me:paralysis(true)  -- Paralyze
  ```

---
### `invincible`
#### `invincible(value:boolean)`

- **Description**:  
  Sets the invincibility state of the called object (self).
- **Parameters**:
  - **`value:boolean`** : true for invincible, false to disable
- **Return Value**:
  None
- **Example**:
  ```lua
  me:invincible(true)  -- Make invincible
  ```

---
### `cover`
#### `cover(value:boolean)`

- **Description**:  
  Sets the stealth/cover state of the called object (self).
- **Parameters**:
  - **`value:boolean`** : true for stealth, false to disable
- **Return Value**:
  None
- **Example**:
  ```lua
  me:cover(true)  -- Enter stealth
  ```

---
### `base_hp`
#### `base_hp()`

- **Description**:  
  Returns the base HP of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base HP)
- **Example**:
  ```lua
  local base = me:base_hp()
  ```

---
### `buff_hp`
#### `buff_hp()`

- **Description**:  
  Returns the buff HP bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff HP)
- **Example**:
  ```lua
  local buff = me:buff_hp()
  ```

---
### `maxhp`
#### `maxhp()`

- **Description**:  
  Returns the maximum HP of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (maximum HP)
- **Example**:
  ```lua
  local max = me:maxhp()
  ```

---
### `base_mp`
#### `base_mp()`

- **Description**:  
  Returns the base MP of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base MP)
- **Example**:
  ```lua
  local base = me:base_mp()
  ```

---
### `buff_mp`
#### `buff_mp()`

- **Description**:  
  Returns the buff MP bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff MP)
- **Example**:
  ```lua
  local buff = me:buff_mp()
  ```

---
### `maxmp`
#### `maxmp()`

- **Description**:  
  Returns the maximum MP of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (maximum MP)
- **Example**:
  ```lua
  local max = me:maxmp()
  ```

---
### `base_str`
#### `base_str()`

- **Description**:  
  Returns the base strength of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base strength)
- **Example**:
  ```lua
  local base = me:base_str()
  ```

---
### `buff_str`
#### `buff_str()`

- **Description**:  
  Returns the buff strength bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff strength)
- **Example**:
  ```lua
  local buff = me:buff_str()
  ```

---
### `str`
#### `str()`

- **Description**:  
  Returns the total strength of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (total strength)
- **Example**:
  ```lua
  local total = me:str()
  ```

---
### `base_dex`
#### `base_dex()`

- **Description**:  
  Returns the base dexterity of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base dexterity)
- **Example**:
  ```lua
  local base = me:base_dex()
  ```

---
### `buff_dex`
#### `buff_dex()`

- **Description**:  
  Returns the buff dexterity bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff dexterity)
- **Example**:
  ```lua
  local buff = me:buff_dex()
  ```

---
### `dex`
#### `dex()`

- **Description**:  
  Returns the total dexterity of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (total dexterity)
- **Example**:
  ```lua
  local total = me:dex()
  ```

---
### `base_int`
#### `base_int()`

- **Description**:  
  Returns the base intelligence of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base intelligence)
- **Example**:
  ```lua
  local base = me:base_int()
  ```

---
### `buff_int`
#### `buff_int()`

- **Description**:  
  Returns the buff intelligence bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff intelligence)
- **Example**:
  ```lua
  local buff = me:buff_int()
  ```

---
### `int`
#### `int()`

- **Description**:  
  Returns the total intelligence of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (total intelligence)
- **Example**:
  ```lua
  local total = me:int()
  ```

---
### `base_phydef`
#### `base_phydef()`

- **Description**:  
  Returns the base physical defense of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base physical defense)
- **Example**:
  ```lua
  local base = me:base_phydef()
  ```

---
### `buff_phydef`
#### `buff_phydef()`

- **Description**:  
  Returns the buff physical defense bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff physical defense)
- **Example**:
  ```lua
  local buff = me:buff_phydef()
  ```

---
### `phydef`
#### `phydef()`

- **Description**:  
  Returns the total physical defense of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (total physical defense)
- **Example**:
  ```lua
  local total = me:phydef()
  ```

---
### `base_magdef`
#### `base_magdef()`

- **Description**:  
  Returns the base magic defense of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base magic defense)
- **Example**:
  ```lua
  local base = me:base_magdef()
  ```

---
### `buff_magdef`
#### `buff_magdef()`

- **Description**:  
  Returns the buff magic defense bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff magic defense)
- **Example**:
  ```lua
  local buff = me:buff_magdef()
  ```

---
### `magdef`
#### `magdef()`

- **Description**:  
  Returns the total magic defense of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (total magic defense)
- **Example**:
  ```lua
  local total = me:magdef()
  ```

---
### `base_dam`
#### `base_dam()`

- **Description**:  
  Returns the base damage of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base damage)
- **Example**:
  ```lua
  local base = me:base_dam()
  ```

---
### `buff_dam`
#### `buff_dam()`

- **Description**:  
  Returns the buff damage bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff damage)
- **Example**:
  ```lua
  local buff = me:buff_dam()
  ```

---
### `dam`
#### `dam()`

- **Description**:  
  Returns the total damage of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (total damage)
- **Example**:
  ```lua
  local total = me:dam()
  ```

---
### `base_hit`
#### `base_hit()`

- **Description**:  
  Returns the base hit rate of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (base hit rate)
- **Example**:
  ```lua
  local base = me:base_hit()
  ```

---
### `buff_hit`
#### `buff_hit()`

- **Description**:  
  Returns the buff hit rate bonus of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (buff hit rate)
- **Example**:
  ```lua
  local buff = me:buff_hit()
  ```

---
### `hit`
#### `hit()`

- **Description**:  
  Returns the total hit rate of the called object (self).
- **Parameters**: None
- **Return Value**: `number` (total hit rate)
- **Example**:
  ```lua
  local total = me:hit()
  ``` 