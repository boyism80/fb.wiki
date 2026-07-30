## Built-in Functions Documentation (Context)

This document describes global context functions available in the game environment.

- [Utility Functions](#utility-functions)
  - [log](#log)
  - [seed](#seed)
  - [sleep](#sleep)
  - [now](#now)
  - [time_forward](#time_forward)
  - [time_backward](#time_backward)
  - [datetime](#datetime)
  - [property](#property)
- [Lookup Functions by Name](#lookup-functions-by-name)
  - [name2mob](#name2mob)
  - [name2spell](#name2spell)
  - [name2npc](#name2npc)
  - [name2map](#name2map)
  - [name2ch](#name2ch)
  - [name2item](#name2item)
- [Lookup Functions by ID](#lookup-functions-by-id)
  - [id2mob](#id2mob)
  - [id2spell](#id2spell)
  - [id2npc](#id2npc)
  - [id2map](#id2map)
  - [id2ch](#id2ch)
  - [id2item](#id2item)
- [Pursuit/Commerce Functions](#pursuit-commerce-functions)
  - [pursuit_sell](#pursuit_sell)
  - [pursuit_sell_price](#pursuit_sell_price)
  - [pursuit_buy](#pursuit_buy)
- [Server Management](#server-management)
  - [broadcast](#broadcast)
  - [timer](#timer)
  - [weather](#weather)
  - [bright](#bright)
  - [save](#save)
  - [maps](#maps)
  - [mknpc](#mknpc)
  - [shutdown](#shutdown)
  - [exp_multiplier](#exp_multiplier)
  - [drop_rate_multiplier](#drop_rate_multiplier)
- [Admin Functions](#admin-functions)
  - [ban](#ban)
  - [unban](#unban)
- [Korean Language Support](#korean-language-support)
  - [name_with](#name_with)
  - [assert_korean](#assert_korean)
  - [CP949](#cp949)
- [Development Functions](#development-functions)
  - [debug](#debug)
  - [assert_alive](#assert_alive)
  - [regex](#regex)
- [Class Conversion](#class-conversion)
  - [name2class](#name2class)
  - [class2name](#class2name)

---

## Utility Functions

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

---

## Lookup Functions by Name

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

### name2map
#### `name2map(name:string)`

- **Description**:  
  Gets a map model by name.
- **Parameters**:  
  - `name:string`:  Name of the map
- **Return Value**:  
  - `fb.model.map|nil`:  Map model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local target_map = name2map("국내성")
  if target_map then
      me:message("Found map: " .. target_map:model():name())
  end
  ```

---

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

---

## Lookup Functions by ID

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

### id2map
#### `id2map(id:number)`

- **Description**:  
  Gets a map model by its unique ID.
- **Parameters**:  
  - `id:number`: Map model ID
- **Return Value**:  
  - `fb.model.map|nil`: Map model object or nil if not found
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local map_model = id2map(4001)
  if map_model then
      me:message("Found map: " .. map_model:name())
  end
  ```

---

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

## Pursuit/Commerce Functions

Sell and buy tables are referenced by ID from the NPC model (`fb.model.npc:sell()`, `fb.model.npc:buy()`).  
The sell table has no group name field. If an NPC offers multiple sell categories, the NPC script should use `lib.npc.shop` with `lib.npc.show_sell_menu(me, npc, categories)` where `categories` is an ordered array of `{ label, sell_id }` pairs.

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

---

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

## Server Management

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

### timer
#### `timer(value:number, decrease:boolean)`

- **Description**:  
  Sets a timer for **all online characters on this game server**.
- **Parameters**:  
  - `value:number`: Timer value in seconds
  - `decrease:boolean`: If `true`, counts down (`TIMER_TYPE.DECREASE`); if `false`, counts up (`TIMER_TYPE.INCREASE`)
- **Return Value**:  
  - None
- **See Also**:  
  - `character:timer()` in [Character](builtin-character#client-protocol-functions-timer) — sends the timer packet to one character only
- **Example**:  
  ```lua
  timer(300, true)  -- 5 minute countdown for everyone on this server
  ```

---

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

## Admin Functions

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

---

## Korean Language Support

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

### assert_korean
#### `assert_korean(text:string[, completed:boolean])`

- **Description**:  
  Checks whether `text` is entirely Hangul in **CP949/EUC-KR bytes** (empty → `false`).  
  Call `CP949(...)` first when the string may be UTF-8 (e.g. on Linux).  
  - `completed=true` (default): **완성형** Hangul syllables only (KS X 1001 **and** CP949 extended). Rejects jamo (`ㅋ`, `ㅏ`, …).  
  - `completed=false`: Hangul syllables (including CP949 extended) **or** Hangul jamo.  
  Note: KS X 1001-only checking is **not** this API — that is used internally by delirious chat scramble (`is_ksx1001_hangul`).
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

---

## Development Functions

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

---

## Class Conversion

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

---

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