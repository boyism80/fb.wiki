# Built-in Functions Documentation (Model)

## Table of Contents

- [fb.model.spell](#fb.model.spell)
- [fb.model.map](#fb.model.map)
- [fb.model.object](#fb.model.object)
- [fb.model.mob](#fb.model.mob)
- [fb.model.npc](#fb.model.npc)
- [fb.model.life](#fb.model.life)
- [fb.model.item](#fb.model.item)
- [fb.model.weapon](#fb.model.weapon)
- [fb.model.achievement](#fb.model.achievement)

---
### fb.model.spell
<a name="fb.model.spell"></a>

**Model**: `fb::model::spell`

#### `type()`
1. **Description**: Returns the spell type (`SPELL_TYPE_*` enum) value.
2. **Parameters**:
   - None
3. **Return Value**: `number`: `SPELL_TYPE_*` enum value (e.g., `SPELL_TYPE_INPUT`)
4. **Example**:
```lua
me:message("type -> " .. model:type()))
```

#### `name()`
1. **Description**: Returns the spell name.
2. **Parameters**:
   - None
3. **Return Value**: `string`: Spell name (e.g., `누리의기원`)
4. **Example**:
```lua
local model = --[[fb.model.spell object]]
me:message(model:name())  -- "누리의기원"
```

#### `message()`
1. **Description**: Returns the message to display when the spell is cast.
2. **Parameters**:
   - None
3. **Return Value**: `string`: Spell message
4. **Example**:
```lua
me:message("message -> " .. model:message()))
```

---
### fb.model.map
<a name="fb.model.map"></a>

**Model**: `fb::model::map`

#### `id()`
1. **Description**: Returns the unique ID of the map.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Map ID
4. **Example**:
```lua
me:message("id -> " .. model:id()))
```

#### `name()`
1. **Description**: Returns the name of the map.
2. **Parameters**:
   - None
3. **Return Value**: `string`: Map name (e.g., `국내성`)
4. **Example**:
```lua
me:message("name -> " .. model:name()))
```

#### `root()`
1. **Description**: Returns the root map object. Returns `nil` if none exists.
2. **Parameters**:
   - None
3. **Return Value**: `fb.model.map` | `nil`
4. **Example**:
```lua
me:message("root -> " .. model:root()))
```

#### `cardinal(direction:number)`
1. **Description**: Returns map information connected in the specified direction (`CARDINAL_DIRECTION_*`) as a table. Returns `nil` if none exists.
2. **Parameters**:
   - `direction`: `number` (`CARDINAL_DIRECTION_EAST`, `CARDINAL_DIRECTION_WEST`, `CARDINAL_DIRECTION_SOUTH`, `CARDINAL_DIRECTION_NORTH`)
3. **Return Value**: `table` | `nil`
4. **Example**:
```lua
local model = --[[fb.model.map object]]
local east_map = model:cardinal(CARDINAL_DIRECTION_EAST)
if east_map then
    me:message("East map: " .. east_map.id)
end
```

#### `revive()`
1. **Description**: Returns a table containing revive point map information by direction. Returns `nil` if none exists.
2. **Parameters**:
   - None
3. **Return Value**: `table` | `nil`
4. **Example**:
```lua
me:message("revive -> " .. model:revive()))
```

#### `option()`
1. **Description**: Returns the option value of the map.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Option value
4. **Example**:
```lua
me:message("option -> " .. model:option()))
```

---
### fb.model.object
<a name="fb.model.object"></a>

**Model**: `fb::model::object`

#### `name()`
1. **Description**: Returns the name of the object.
2. **Parameters**:
   - None
3. **Return Value**: `string`: Object name
4. **Example**:
```lua
me:message("name -> " .. model:name()))
```

#### `look()`
1. **Description**: Returns the appearance ID of the object.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Appearance ID
4. **Example**:
```lua
me:message("look -> " .. model:look()))
```

#### `color()`
1. **Description**: Returns the color value of the object.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Color value
4. **Example**:
```lua
me:message("color -> " .. model:color()))
```

---
### fb.model.mob
<a name="fb.model.mob"></a>

**Model**: `fb::model::mob`

#### `speed()`
1. **Description**: Returns the movement speed of the monster.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Movement speed
4. **Example**:
```lua
me:message("speed -> " .. model:speed()))
```

#### `size()`
1. **Description**: Returns the size of the monster.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Size
4. **Example**:
```lua
me:message("size -> " .. model:size()))
```

#### `damage()`
1. **Description**: Returns the base damage of the monster.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Damage value
4. **Example**:
```lua
me:message("damage -> " .. model:damage()))
```

#### `drop()`
1. **Description**: Returns a table containing the monster's drop information.
2. **Parameters**:
   - None
3. **Return Value**: `table`: List of drop information (each entry in format `{id=item_id, count=quantity, percent=probability}`)
4. **Example**:
```lua
local drops = model:drop()
for i = 1, #drops do
    local entry = drops[i]
    me:message("Drop: ID=" .. entry.id .. ", Count=" .. entry.count .. ", Percent=" .. entry.percent)
end
```

---
### fb.model.npc
<a name="fb.model.npc"></a>

**Model**: `fb::model::npc`

#### `pursuit()`
1. **Description**: Returns the pursuit group ID of the NPC.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Pursuit group ID
4. **Example**:
```lua
me:message("pursuit -> " .. model:pursuit()))
```

---
### fb.model.life
<a name="fb.model.life"></a>

**Model**: `fb::model::life`

#### `hp()`
1. **Description**: Returns the base HP of the life object.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Base HP
4. **Example**:
```lua
me:message("hp -> " .. model:hp()))
```

#### `mp()`
1. **Description**: Returns the base MP of the life object.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Base MP
4. **Example**:
```lua
me:message("mp -> " .. model:mp()))
```

---
### fb.model.item
<a name="fb.model.item"></a>

**Model**: `fb::model::item`

#### `price()`
1. **Description**: Returns the price of the item.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Item price
4. **Example**:
```lua
me:message("price -> " .. model:price()))
```

#### `capacity()`
1. **Description**: Returns the capacity (stack size) of the item.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Item capacity
4. **Example**:
```lua
me:message("capacity -> " .. model:capacity()))
```

---
### fb.model.weapon
<a name="fb.model.weapon"></a>

**Model**: `fb::model::weapon`

#### `damage()`
1. **Description**: Returns the damage of the weapon.
2. **Parameters**:
   - None
3. **Return Value**: `number`: Weapon damage
4. **Example**:
```lua
me:message("damage -> " .. model:damage()))
```

---
### fb.model.achievement
<a name="fb.model.achievement"></a>

**Model**: `fb::model::achievement`

#### `condition()`
1. **Description**: Returns the condition required to achieve this achievement.
2. **Parameters**:
   - None
3. **Return Value**: `string`: Achievement condition
4. **Example**:
```lua
me:message("condition -> " .. model:condition()))
```

#### `description()`
1. **Description**: Returns the description of the achievement.
2. **Parameters**:
   - None
3. **Return Value**: `string`: Achievement description
4. **Example**:
```lua
me:message("description -> " .. model:description()))
``` 