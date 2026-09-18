## Built-in Functions Documentation (Context)

This document describes global context functions available in the game environment.

- [Utility Functions](#utility-functions)
  - [log](#utility-functions-log)
  - [seed](#utility-functions-seed)
  - [sleep](#utility-functions-sleep)
  - [now](#utility-functions-now)
  - [time_forward](#utility-functions-time_forward)
  - [time_backward](#utility-functions-time_backward)
  - [datetime](#utility-functions-datetime)
  - [to_lunar](#utility-functions-to_lunar)
  - [from_lunar](#utility-functions-from_lunar)
  - [event_is](#utility-functions-event_is)
  - [property](#utility-functions-property)
- [Lookup Functions by Name](#lookup-functions-by-name)
  - [name2mob](#lookup-functions-by-name-name2mob)
  - [name2spell](#lookup-functions-by-name-name2spell)
  - [name2npc](#lookup-functions-by-name-name2npc)
  - [name2map](#lookup-functions-by-name-name2map)
  - [name2ch](#lookup-functions-by-name-name2ch)
  - [name2item](#lookup-functions-by-name-name2item)
- [Lookup Functions by ID](#lookup-functions-by-id)
  - [id2mob](#lookup-functions-by-id-id2mob)
  - [id2spell](#lookup-functions-by-id-id2spell)
  - [id2npc](#lookup-functions-by-id-id2npc)
  - [id2map](#lookup-functions-by-id-id2map)
  - [id2ch](#lookup-functions-by-id-id2ch)
  - [id2item](#lookup-functions-by-id-id2item)
  - [id2clan](#lookup-functions-by-id-id2clan)
- [Pursuit/Commerce Functions](#pursuitcommerce-functions)
  - [pursuit_sell](#pursuitcommerce-functions-pursuit_sell)
  - [pursuit_sell_price](#pursuitcommerce-functions-pursuit_sell_price)
  - [pursuit_buy](#pursuitcommerce-functions-pursuit_buy)
- [Server Management](#server-management)
  - [broadcast](#server-management-broadcast)
  - [timer](#server-management-timer)
  - [weather](#server-management-weather)
  - [weather_reroll](#server-management-weather_reroll)
  - [bright](#server-management-bright)
  - [save](#server-management-save)
  - [maps](#server-management-maps)
  - [mknpc](#server-management-mknpc)
  - [shutdown](#server-management-shutdown)
  - [crash](#server-management-crash)
  - [exp_multiplier](#server-management-exp_multiplier)
  - [drop_rate_multiplier](#server-management-drop_rate_multiplier)
  - [reload_table](#server-management-reload_table)
  - [castle](#server-management-castle)
  - [siege_active](#server-management-siege_active)
  - [match_transfer](#server-management-match_transfer)
  - [is_cross](#server-management-is_cross)
- [Admin Functions](#admin-functions)
  - [ban](#admin-functions-ban)
  - [unban](#admin-functions-unban)
- [Korean Language Support](#korean-language-support)
  - [name_with](#korean-language-support-name_with)
  - [assert_korean](#korean-language-support-assert_korean)
  - [CP949](#korean-language-support-CP949)
- [Development Functions](#development-functions)
  - [debug](#development-functions-debug)
  - [assert_alive](#development-functions-assert_alive)
  - [regex](#development-functions-regex)
- [Class Conversion](#class-conversion)
  - [name2class](#class-conversion-name2class)
  - [class2name](#class-conversion-class2name)
## Utility Functions
<a id="utility-functions-log"></a>
### log
#### `log(message:string)`

- **Description**:  
  Logs a message to the server log for debugging and monitoring purposes.
- **Parameters**:  
  - `message:string`: Message to log
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  log("Player entered special area")
  log("Quest completed: " .. quest_name)
  ```

---

<a id="utility-functions-seed"></a>
### seed
#### `seed()`

- **Description**:  
  Generates a random seed value for use in random number generation.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`:  Random seed value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local random_seed = seed()
  ```

---

<a id="utility-functions-sleep"></a>
### sleep
#### `sleep(milliseconds:number)`

- **Description**:  
  Pauses script execution for the specified number of milliseconds.
- **Parameters**:  
  - `milliseconds:number`:  Time to sleep in milliseconds
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  sleep(1000)  -- Wait 1 second
  me:message("One second has passed")
  ```

---

<a id="utility-functions-now"></a>
### now
#### `now()`

- **Description**:  
  Returns the current server time as seconds since the Unix epoch. Useful for time comparisons, cooldown tracking, and scheduling logic.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current time in seconds since epoch
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local start_time = now()
  sleep(5000)
  local elapsed = now() - start_time
  me:message("Elapsed: " .. elapsed .. " seconds")
  ```

#### `now(datetime:string)`

- **Description**:  
  Sets the virtual current server time to the provided datetime string. This request is sent to the internal server and propagated to all relevant servers in the same world through MQ.
- **Parameters**:  
  - `datetime:string`: Target datetime string in `YYYY-MM-DD HH:MM:SS` format
- **Return Value**:  
  - `boolean`: Returns `true` on success
  - `boolean, string`: Returns `false` and an error message on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success, error_message = now("2026-06-18 12:00:00")
  if not success then
      me:message("Failed to set time: " .. (error_message or "unknown error"))
  end
  ```

#### `now("reset")`

- **Description**:  
  Resets the virtual time offset so server time returns to real system time. This request is sent to the internal server and propagated through MQ.
- **Parameters**:  
  - `"reset"`: Literal string to request offset reset
- **Return Value**:  
  - `boolean`: Returns `true` on success
  - `boolean, string`: Returns `false` and an error message on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success, error_message = now("reset")
  if not success then
      me:message("Failed to reset time offset: " .. (error_message or "unknown error"))
  end
  ```

---

<a id="utility-functions-time_forward"></a>
### time_forward
#### `time_forward(span:string)`

- **Description**:  
  Moves virtual server time forward by the given timespan. The timespan is parsed in C++, converted to a target datetime, then sent to the internal server for world-wide MQ propagation.
- **Parameters**:  
  - `span:string`: Timespan string (examples: `10.12:30:00`, `12:30:00`)
- **Return Value**:  
  - `boolean`: Returns `true` on success
  - `boolean, string`: Returns `false` and an error message on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success, error_message = time_forward("12:30:00")
  if not success then
      me:message("time_forward failed: " .. (error_message or "unknown error"))
  end
  ```

---

<a id="utility-functions-time_backward"></a>
### time_backward
#### `time_backward(span:string)`

- **Description**:  
  Moves virtual server time backward by the given timespan. The timespan is parsed in C++, converted to a target datetime, then sent to the internal server for world-wide MQ propagation.
- **Parameters**:  
  - `span:string`: Timespan string (examples: `10.12:30:00`, `12:30:00`)
- **Return Value**:  
  - `boolean`: Returns `true` on success
  - `boolean, string`: Returns `false` and an error message on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success, error_message = time_backward("1.00:00:00")
  if not success then
      me:message("time_backward failed: " .. (error_message or "unknown error"))
  end
  ```

---

<a id="utility-functions-datetime"></a>
### datetime
#### `datetime()`

- **Description**:  
  Returns the current server local date and time as a table with individual fields.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table with fields `year`, `month`, `day`, `hour`, `minute`, `second`
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local dt = datetime()
  if dt.hour >= 20 and dt.hour < 22 then
      me:message("이벤트 시간입니다!")
  end
  me:message(string.format("%d-%02d-%02d %02d:%02d:%02d", dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second))
  ```

---

<a id="utility-functions-to_lunar"></a>
### to_lunar
#### `to_lunar(dt:table)`

- **Description**:  
  Converts a solar `datetime()` table to a lunar date table.
- **Parameters**:  
  - `dt:table`: Solar datetime table from `datetime()`
- **Return Value**:  
  - `table|nil`: Lunar table with `year`, `month`, `day`, `leap`
  - `string|nil`: Error message when the first return is `nil`
- **Example**:  
  ```lua
  local lunar, err = to_lunar(datetime())
  if lunar then
      me:message(string.format("음력 %d-%d-%d", lunar.year, lunar.month, lunar.day))
  end
  ```

---

<a id="utility-functions-from_lunar"></a>
### from_lunar
#### `from_lunar(lunar:table[, hour:number[, minute:number[, second:number]]])`

- **Description**:  
  Converts a lunar date table back to a solar datetime table.
- **Parameters**:  
  - `lunar:table`: `{ year, month, day [, leap] }`
  - `[hour:number]`, `[minute:number]`, `[second:number]`: Time of day (default: `0`)
- **Return Value**:  
  - `table|nil`: Solar datetime table
  - `string|nil`: Error message when the first return is `nil`
- **Example**:  
  ```lua
  local solar, err = from_lunar({ year = 2026, month = 1, day = 1, leap = false }, 12, 0, 0)
  ```

---

<a id="utility-functions-event_is"></a>
### event_is
#### `event_is(id:string)`

- **Description**:  
  Returns whether the named period event is currently active.
- **Parameters**:  
  - `id:string`: Event id from the event table
- **Return Value**:  
  - `boolean`: `true` if the event exists and is active now
- **Example**:  
  ```lua
  if event_is('칠석') then
      me:message("칠석 이벤트 진행 중")
  end
  ```

---

<a id="utility-functions-property"></a>
### property
Provides access to server properties shared across all scripts. Values can be strings, numbers, or booleans. Properties are stored in memory for the server process lifetime only.

#### `property(key:string)`

- **Description**:  
  Gets the value of a server property by key.
- **Parameters**:  
  - `key:string`: Property key name
- **Return Value**:  
  - `string|number|boolean|nil`: Stored value or nil if key does not exist
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local val = property("event_active")
  if val then
      me:message("이벤트가 진행 중입니다")
  end
  ```

#### `property(key:string, value:string|number|boolean)`

- **Description**:  
  Sets the value of a server property by key.
- **Parameters**:  
  - `key:string`: Property key name
  - `value:string|number|boolean`: Value to store
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  property("event_active", true)
  property("event_score", 100)
  property("event_name", "봄맞이 이벤트")
  ```

## Lookup Functions by Name
<a id="lookup-functions-by-name-name2mob"></a>
### name2mob
#### `name2mob(name:string)`

- **Description**:  
  Gets a mob model by name.
- **Parameters**:  
  - `name:string`:  Name of the mob
- **Return Value**:  
  - `fb.model.mob|nil`:  Mob model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mob_model = name2mob("다람쥐")
  if mob_model then
      me:message("Found mob: " .. mob_model:name())
  end
  ```

---

<a id="lookup-functions-by-name-name2spell"></a>
### name2spell
#### `name2spell(name:string)`

- **Description**:  
  Gets a spell model by name.
- **Parameters**:  
  - `name:string`:  Name of the spell
- **Return Value**:  
  - `fb.model.spell|nil`:  Spell model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local spell_model = name2spell("비영사천문")
  if spell_model then
      me:message("Found spell: " .. spell_model:name())
  end
  ```

---

<a id="lookup-functions-by-name-name2npc"></a>
### name2npc
#### `name2npc(name:string)`

- **Description**:  
  Gets an NPC model by name.
- **Parameters**:  
  - `name:string`:  Name of the NPC
- **Return Value**:  
  - `fb.model.npc|nil`:  NPC model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local npc_model = name2npc("낙랑")
  if npc_model then
      me:message("Found NPC: " .. npc_model:name())
  end
  ```

---

<a id="lookup-functions-by-name-name2map"></a>
### name2map
#### `name2map(name:string)`

- **Description**:  
  Gets a loaded map entity by name (source map, slot 0).
- **Parameters**:  
  - `name:string`:  Name of the map
- **Return Value**:  
  - `fb.game.map|nil`:  Map object or nil if not found
- **Example**:  
  ```lua
  local target_map = name2map("국내성")
  if target_map then
      me:message("Found map: " .. target_map:model():name())
  end
  ```

---

<a id="lookup-functions-by-name-name2ch"></a>
### name2ch
#### `name2ch(name:string)`

- **Description**:  
  Gets a character object by name.
- **Parameters**:  
  - `name:string`:  Name of the character
- **Return Value**:  
  - `fb.game.character|nil`:  Character object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local target_char = name2ch("운영자")
  if target_char then
      me:message("Found character: " .. target_char:name())
  end
  ```

---

<a id="lookup-functions-by-name-name2item"></a>
### name2item
#### `name2item(name:string)`

- **Description**:  
  Gets an item model by name.
- **Parameters**:  
  - `name:string`:  Name of the item
- **Return Value**:  
  - `fb.model.item|nil`:  Item model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = name2item("도토리")
  if item_model then
      me:message("Found item: " .. item_model:name())
  end
  ```

## Lookup Functions by ID
<a id="lookup-functions-by-id-id2mob"></a>
### id2mob
#### `id2mob(id:number)`

- **Description**:  
  Gets a mob model by its unique ID.
- **Parameters**:  
  - `id:number`: Mob model ID
- **Return Value**:  
  - `fb.model.mob|nil`: Mob model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local mob_model = id2mob(1001)
  if mob_model then
      me:message("Found mob: " .. mob_model:name())
  end
  ```

---

<a id="lookup-functions-by-id-id2spell"></a>
### id2spell
#### `id2spell(id:number)`

- **Description**:  
  Gets a spell model by its unique ID.
- **Parameters**:  
  - `id:number`: Spell model ID
- **Return Value**:  
  - `fb.model.spell|nil`: Spell model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local spell_model = id2spell(2001)
  if spell_model then
      me:message("Found spell: " .. spell_model:name())
  end
  ```

---

<a id="lookup-functions-by-id-id2npc"></a>
### id2npc
#### `id2npc(id:number)`

- **Description**:  
  Gets an NPC model by its unique ID.
- **Parameters**:  
  - `id:number`: NPC model ID
- **Return Value**:  
  - `fb.model.npc|nil`: NPC model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local npc_model = id2npc(3001)
  if npc_model then
      me:message("Found NPC: " .. npc_model:name())
  end
  ```

---

<a id="lookup-functions-by-id-id2map"></a>
### id2map
#### `id2map(id:number)`

- **Description**:  
  Gets a loaded map entity by model id (source map, slot 0).
- **Parameters**:  
  - `id:number`: Map model ID
- **Return Value**:  
  - `fb.game.map|nil`: Map object or nil if not found
- **Example**:  
  ```lua
  local map = id2map(4001)
  if map then
      me:message("Found map: " .. map:model():name())
  end
  ```

---

<a id="lookup-functions-by-id-id2ch"></a>
### id2ch
#### `id2ch(id:number)`

- **Description**:  
  Gets a character object by its unique ID.
- **Parameters**:  
  - `id:number`: Character unique ID
- **Return Value**:  
  - `fb.game.character|nil`: Character object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local char = id2ch(10001)
  if char then
      me:message("Found character: " .. char:name())
  end
  ```

---

<a id="lookup-functions-by-id-id2item"></a>
### id2item
#### `id2item(id:number)`

- **Description**:  
  Gets an item model by its unique ID.
- **Parameters**:  
  - `id:number`: Item model ID
- **Return Value**:  
  - `fb.model.item|nil`: Item model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local item_model = id2item(5001)
  if item_model then
      me:message("Found item: " .. item_model:name())
  end
  ```

---

<a id="lookup-functions-by-id-id2clan"></a>
### id2clan
#### `id2clan(id:number)`

- **Description**:  
  Gets a loaded clan object by clan id.
- **Parameters**:  
  - `id:number`: Clan id
- **Return Value**:  
  - `fb.game.clan|nil`: Clan object or nil if not loaded
- **Example**:  
  ```lua
  local clan = id2clan(me:clan():id())
  ```

## Pursuit/Commerce Functions
<a id="pursuitcommerce-functions-pursuit_sell"></a>
### pursuit_sell
#### `pursuit_sell(sell_id:number)`

- **Description**:  
  Gets the list of items and prices for a sell table row ID.
- **Parameters**:  
  - `sell_id:number`: Sell table row ID
- **Return Value**:  
  - `table`: Array of `{item, price}` pairs (`item` is `fb.model.item`, `price` is `number`)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local sell_ids = npc:model():sell()
  if #sell_ids > 0 then
      for _, pair in pairs(pursuit_sell(sell_ids[1])) do
          local item, price = table.unpack(pair)
          me:message(item:name() .. " " .. price)
      end
  end
  ```

---

<a id="pursuitcommerce-functions-pursuit_sell_price"></a>
### pursuit_sell_price
#### `pursuit_sell_price(sell_id:number, item_name:string)`

- **Description**:  
  Gets the selling price of a specific item in a sell table row.
- **Parameters**:  
  - `sell_id:number`: Sell table row ID
  - `item_name:string`: Name of the item
- **Return Value**:  
  - `number|nil`: Selling price or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local price = pursuit_sell_price(2, "도토리")
  if price then
      me:message("Sell price: " .. price)
  end
  ```

---

<a id="pursuitcommerce-functions-pursuit_buy"></a>
### pursuit_buy
#### `pursuit_buy(buy_id:number)`

- **Description**:  
  Gets the list of items and prices for a buy table row ID.
- **Parameters**:  
  - `buy_id:number`: Buy table row ID
- **Return Value**:  
  - `table`: Array of `{item, price}` pairs (`item` is `fb.model.item`, `price` is `number`)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local buy_id = npc:model():buy()
  if buy_id ~= nil then
      for _, pair in pairs(pursuit_buy(buy_id)) do
          local item, price = table.unpack(pair)
          me:message(item:name() .. " " .. price)
      end
  end
  ```

## Server Management
<a id="server-management-broadcast"></a>
### broadcast
#### `broadcast(message:string[, message_type:MESSAGE_TYPE][, broadcast_type:BROADCAST_TYPE])`

- **Description**:  
  Broadcasts a message to all players or specific groups.
- **Parameters**:  
  - `message:string`: Message to broadcast
  - `[message_type:MESSAGE_TYPE]`: Message type (default: MESSAGE_TYPE.STATE)
  - `[broadcast_type:BROADCAST_TYPE]`: Broadcast scope (default: BROADCAST_TYPE.GLOBAL)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  broadcast("서버 점검이 시작됩니다")  -- Default message type and broadcast type
  broadcast("중요한 공지사항", MESSAGE_TYPE.NOTIFY)  -- With specific message type
  broadcast("전체 공지", MESSAGE_TYPE.WORLD, BROADCAST_TYPE.WORLD)  -- With specific types
  ```

---

<a id="server-management-timer"></a>
### timer
#### `timer(seconds:number, type:TIMER_TYPE)`

- **Description**:  
  Sets or clears the client timer UI for **all online characters on this game server**.
- **Parameters**:  
  - `seconds:number`: Timer value in seconds. Unused when `type` is `TIMER_TYPE.OFF`.
  - `type:TIMER_TYPE`: `INCREASE` (count up), `DECREASE` (count down), or `OFF` (remove the timer widget)
- **Return Value**:  
  - None
- **See Also**:  
  - `character:timer()` in [Character](builtin-character#client-protocol-functions-timer) — sends the timer packet to one character only
- **Example**:  
  ```lua
  timer(300, TIMER_TYPE.DECREASE)
  timer(0, TIMER_TYPE.OFF)
  ```

---

<a id="server-management-weather"></a>
### weather
#### `weather(weather_type:number)`

- **Description**:  
  Sets the weather for all characters in the server.
- **Parameters**:  
  - `weather_type:number`: Weather type value (WEATHER_TYPE enum)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  weather(1)  -- Set weather
  ```

---

<a id="server-management-weather_reroll"></a>
### weather_reroll
#### `weather_reroll()`

- **Description**:  
  Rerolls the server-wide weather and returns the previous and new values.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Previous `WEATHER_TYPE`
  - `number`: New `WEATHER_TYPE`
- **Example**:  
  ```lua
  local before, after = weather_reroll()
  ```

---

<a id="server-management-bright"></a>
### bright
#### `bright(brightness:number)`

- **Description**:  
  Sets the brightness level for all characters in the server.
- **Parameters**:  
  - `brightness:number`: Brightness level (0-255)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  bright(128)  -- Set medium brightness
  ```

---

<a id="server-management-save"></a>
### save
#### `save()`

- **Description**:  
  Triggers a save of all game data to the database.
- **Parameters**:  
  - None
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  save()  -- Save all game data
  ```

---

<a id="server-management-maps"></a>
### maps
#### `maps()`

- **Description**:  
  Returns a table containing all active map objects in the server.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: Table of fb.game.map objects
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local all_maps = maps()
  for _, map in pairs(all_maps) do
      me:message("Map: " .. map:model():name())
  end
  ```

---

<a id="server-management-mknpc"></a>
### mknpc
#### `mknpc(npc_name:string, map, position[, direction:DIRECTION])`

- **Description**:  
  Dynamically creates an NPC at the specified location.
- **Parameters**:  
  - `npc_name:string`: Name of the NPC model
  - `map`: Map object (fb.game.map), model (fb.model.map), or map name (string)
  - `position`: Position table {x, y} or x coordinate (number)
  - `[y:number]`: Y coordinate if x was provided as number
  - `[direction:DIRECTION]`: Direction the NPC faces (default: DIRECTION.BOTTOM)
- **Return Value**:  
  - `fb.game.npc|nil`: Created NPC object or nil on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local npc = mknpc("낙랑", me:map(), {100, 100})
  if npc then
      me:message("NPC created: " .. npc:name())
  end
  ```

---

<a id="server-management-shutdown"></a>
### shutdown
#### `shutdown()`

- **Description**:  
  Initiates a server shutdown sequence.
- **Parameters**:  
  - None
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  broadcast("서버가 5분 후 종료됩니다")
  sleep(300000)
  shutdown()
  ```

---

<a id="server-management-crash"></a>
### crash
#### `crash()`

- **Description**:  
  Aborts the current game process immediately (`std::abort`). Used to verify crash-watch / Discord alerts. There is no Lua-level role check; the in-game `/크래시` command is restricted to `ROLE.OWNER`.
- **Parameters**:  
  - None
- **Return Value**:  
  - None (the process does not return)
- **Example**:  
  ```lua
  crash()
  ```

---

<a id="server-management-exp_multiplier"></a>
### exp_multiplier
Provides functionality to get or set the experience multiplier. When setting, the change is broadcast to all game servers via internal server.

#### `exp_multiplier()`

- **Description**:  
  Returns the current experience multiplier. The multiplier is a direct multiplier value (e.g., 1.0 = 1.0x, 2.0 = 2.0x, 1.5 = 1.5x).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current experience multiplier
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local multiplier = exp_multiplier()
  me:message(string.format("현재 경험치 배율: %.2fx", multiplier), MESSAGE_TYPE.BROWN)
  ```

#### `exp_multiplier(value:number)`

- **Description**:  
  Sets the experience multiplier. The change is broadcast to all game servers via internal server.
- **Parameters**:  
  - `value:number`: Experience multiplier value
- **Return Value**:  
  - `boolean`: Returns `true` on success
  - `boolean, string`: Returns `false` and error message on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local value = tonumber(table.unpack(args))
  if not value or value < 0 then
      me:message("배율은 0 이상의 숫자여야 합니다.")
      return true
  end
  exp_multiplier(value)
  me:message(string.format("경험치 배율을 %.2fx로 설정했습니다. (모든 게임 서버에 적용됩니다)", value), MESSAGE_TYPE.BROWN)
  
  -- With error handling
  local success, error_msg = exp_multiplier(1.5)
  if not success then
      log("Failed to set multiplier: " .. error_msg)
  end
  ```

---

<a id="server-management-drop_rate_multiplier"></a>
### drop_rate_multiplier
Provides functionality to get or set the drop rate multiplier. The drop rate is capped at 100% maximum. When setting, the change is broadcast to all game servers via internal server.

#### `drop_rate_multiplier()`

- **Description**:  
  Returns the current drop rate multiplier. The multiplier is a direct multiplier value (e.g., 1.0 = 1.0x, 2.0 = 2.0x, 1.5 = 1.5x).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current drop rate multiplier
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local multiplier = drop_rate_multiplier()
  me:message(string.format("현재 드롭률 배율: %.2fx", multiplier), MESSAGE_TYPE.BROWN)
  ```

#### `drop_rate_multiplier(value:number)`

- **Description**:  
  Sets the drop rate multiplier. The change is broadcast to all game servers via internal server. The drop rate is capped at 100% maximum.
- **Parameters**:  
  - `value:number`: Drop rate multiplier value
- **Return Value**:  
  - `boolean`: Returns `true` on success
  - `boolean, string`: Returns `false` and error message on failure
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local value = tonumber(table.unpack(args))
  if not value or value < 0 then
      me:message("배율은 0 이상의 숫자여야 합니다.")
      return true
  end
  drop_rate_multiplier(value)
  me:message(string.format("드롭률 배율을 %.2fx로 설정했습니다. (모든 게임 서버에 적용됩니다)", value), MESSAGE_TYPE.BROWN)
  
  -- With error handling
  local success, error_msg = drop_rate_multiplier(1.5)
  if not success then
      log("Failed to set multiplier: " .. error_msg)
  end
  ```

---

<a id="server-management-reload_table"></a>
### reload_table
#### `reload_table()`

- **Description**:  
  Reloads game tables on all hosts via internal HTTP/AMQP. Yields until the request completes.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: `true` on success
  - `boolean, string`: `false` and error message on failure
- **Example**:  
  ```lua
  local ok, err = reload_table()
  if not ok then
      log(err)
  end
  ```

---

<a id="server-management-castle"></a>
### castle
#### `castle(divine_beast:DIVINE_BEAST)`

- **Description**:  
  Returns the castle for the given four-symbol beast. Yields if the castle is not yet cached in this process.
- **Parameters**:  
  - `divine_beast:DIVINE_BEAST`: Beast id
- **Return Value**:  
  - `fb.game.castle|nil`: Castle object
- **See Also**:  
  - [Castle](builtin-castle)
- **Example**:  
  ```lua
  local c = castle(DIVINE_BEAST.AZURE_DRAGON)
  ```

---

<a id="server-management-siege_active"></a>
### siege_active
#### `siege_active(divine_beast:DIVINE_BEAST)`

- **Description**:  
  Returns whether a siege is active for the given castle. Does not yield; returns `false` if the castle is not cached yet.
- **Parameters**:  
  - `divine_beast:DIVINE_BEAST`: Beast id
- **Return Value**:  
  - `boolean`: `true` if siege is active
- **Example**:  
  ```lua
  if siege_active(DIVINE_BEAST.AZURE_DRAGON) then
      me:message("공성 중")
  end
  ```

---

<a id="server-management-match_transfer"></a>
### match_transfer
#### `match_transfer(match_id:string)`

- **Description**:  
  Resolves which game server currently hosts the match session. Yields until internal HTTP returns.
- **Parameters**:  
  - `match_id:string`: Match session id
- **Return Value**:  
  - `table|nil`: `{ ip, port, id }` or `nil` if the match is not found
- **Example**:  
  ```lua
  local dest = match_transfer(match_id)
  if dest ~= nil then
      me:transfer_to(dest.ip, dest.port, dest.id, { match_id = match_id, match_type = match_type })
  end
  ```

---

<a id="server-management-is_cross"></a>
### is_cross
#### `is_cross()`

- **Description**:  
  Returns whether this game process is a cross (match) server rather than a home-world server.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: `true` on a cross server
- **Example**:  
  ```lua
  if is_cross() then
      me:message("cross server")
  end
  ```

## Admin Functions
<a id="admin-functions-ban"></a>
### ban
#### `ban(actor:fb.game.character, player_name:string, reason:string[, days:number])`

- **Description**:  
  Bans a player from the server.
- **Parameters**:  
  - `actor:fb.game.character`: Character performing the ban (admin)
  - `player_name:string`: Name of the player to ban
  - `reason:string`: Reason for the ban
  - `[days:number]`: Number of days to ban (nil for permanent)
- **Return Value**:  
  - `boolean`: True on success, false on failure
  - `string`: Error message if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success, error = ban(me, "BadPlayer", "Violating rules", 7)
  if success then
      me:message("Player banned for 7 days")
  else
      me:message("Ban failed: " .. error)
  end
  ```

---

<a id="admin-functions-unban"></a>
### unban
#### `unban(actor:fb.game.character, player_name:string)`

- **Description**:  
  Removes a ban from a player.
- **Parameters**:  
  - `actor:fb.game.character`: Character performing the unban (admin)
  - `player_name:string`: Name of the player to unban
- **Return Value**:  
  - `boolean`: True on success, false on failure
  - `string`: Error message if failed
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local success, error = unban(me, "BadPlayer")
  if success then
      me:message("Player unbanned")
  else
      me:message("Unban failed: " .. error)
  end
  ```

## Korean Language Support
<a id="korean-language-support-name_with"></a>
### name_with
#### `name_with(name:string[, particles:table])`

- **Description**:  
  Adds appropriate Korean particles (은/는, 이/가) to a name based on whether it ends with a consonant.
- **Parameters**:  
  - `name:string`: Name to process
  - `[particles:table]`: Optional table with two particle options {consonant_particle, vowel_particle}
- **Return Value**:  
  - `string`: Name with appropriate particle
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local text = name_with("철수", {"이", "가"})  -- Returns "철수가"
  local text2 = name_with("영희", {"은", "는"})  -- Returns "영희는"
  me:message(text .. " 입장했습니다")
  ```

---

<a id="korean-language-support-assert_korean"></a>
### assert_korean
#### `assert_korean(text:string[, completed:boolean])`

- **Description**:  
  Checks whether `text` is entirely Hangul in **CP949/EUC-KR bytes** (empty → `false`).  
  Call `CP949(...)` first when the string may be UTF-8 (e.g. on Linux).  
  - `completed=true` (default): **완성형** Hangul syllables only (KS X 1001 **and** CP949 extended). Rejects jamo (`ㅋ`, `ㅏ`, …).  
  - `completed=false`: Hangul syllables (including CP949 extended) **or** Hangul jamo.
- **Parameters**:  
  - `text:string`: CP949 bytes to validate
  - `[completed:boolean]`: Syllable-only (완성형) mode (default: `true`)
- **Return Value**:  
  - `boolean`: `true` if every character pair passes the rules above
- **Example**:  
  ```lua
  local cp949 = CP949(input_text)
  if assert_korean(cp949) == false then
      me:message("완성형 한글만 사용할 수 있습니다")
      return
  end

  -- Allow jamo as well
  if assert_korean(cp949, false) then
      me:message("한글(자모 포함)입니다")
  end
  ```

---

<a id="korean-language-support-CP949"></a>
### CP949
#### `CP949(text:string)`

- **Description**:  
  Converts text to CP949 encoding.
- **Parameters**:  
  - `text:string`: Text to convert
- **Return Value**:  
  - `string`: CP949 encoded text
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local encoded = CP949("한글 텍스트")
  ```

## Development Functions
<a id="development-functions-debug"></a>
### debug
#### `debug()`

- **Description**:  
  Returns whether the server is running in debug mode.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: True if in debug mode, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if debug() then
      log("Debug mode is active")
  end
  ```

---

<a id="development-functions-assert_alive"></a>
### assert_alive
#### `assert_alive(object:fb.game.object)`

- **Description**:  
  Checks if an object reference is still valid and alive.
- **Parameters**:  
  - `object:fb.game.object`: Object to check
- **Return Value**:  
  - `boolean`: True if object is alive, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  if assert_alive(target_mob) then
      me:message("Target is still alive")
  end
  ```

---

<a id="development-functions-regex"></a>
### regex
#### `regex(pattern:string, text:string)`

- **Description**:  
  Performs regular expression matching with named groups.
- **Parameters**:  
  - `pattern:string`: Regex pattern with named groups (e.g., "(?P<name>\\w+)")
  - `text:string`: Text to match against
- **Return Value**:  
  - `table|nil`: Table of matched named groups, or nil if no match
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local matches = regex("(?P<name>\\w+) is (?P<age>\\d+)", "Alice is 25")
  if matches then
      me:message("Name: " .. matches.name .. ", Age: " .. matches.age)
  end
  ```

## Class Conversion
<a id="class-conversion-name2class"></a>
### name2class
#### `name2class(class_name:string)`

- **Description**:  
  Converts a class name to class and promotion enum values.
- **Parameters**:  
  - `class_name:string`: Name of the class
- **Return Value**:  
  - `CLASS`: Class enum value
  - `number`: Promotion level
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local class_type, promotion = name2class("도사")
  if class_type then
      me:message("Class: " .. class_type .. ", Promotion: " .. promotion)
  end
  ```

---

<a id="class-conversion-class2name"></a>
### class2name
#### `class2name(class:CLASS, promotion:number)`

- **Description**:  
  Converts class and promotion enum values to a class name.
- **Parameters**:  
  - `class:CLASS`: Class enum value
  - `promotion:number`: Promotion level
- **Return Value**:  
  - `string|nil`: Class name or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local class_name = class2name(CLASS.MAGE, 1)
  if class_name then
      me:message("Class name: " .. class_name)
  end
  ```

