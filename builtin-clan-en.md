## Built-in Functions Documentation (Clan)

This document describes functions available to clan type objects.

- [name](#name)
- [members](#members)
- [nears](#nears)
- [title](#title)
- [join](#join)
- [leave](#leave)
- [message](#message)

---

### name
#### `name()`

- **Description**:  
  Returns the unique name of the clan.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string` — Clan name
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  me:message("Clan name: " .. clan_obj:name())
  ```

---

### members
#### `members()`

- **Description**:  
  Returns a list of member (`fb.model.character`) objects belonging to the clan as an array.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table` — List of `fb.model.character` objects
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  local mems = clan_obj:members()
  for i, member in ipairs(mems) do
      me:message("Member " .. i .. ": " .. member:name())
  end
  ```

---

### nears
#### `nears(map:fb.game.map, position:table)`

- **Description**:  
  Returns a list of character (`fb.model.character`) objects near the specified position on the given map as an array.
- **Parameters**:  
  - `map:fb.game.map` — Map object to search in
  - `position:table` — Position coordinates to search (table with x, y values)
- **Return Value**:  
  - `table` — List of `fb.model.character` objects
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  local map_obj = --[[fb.game.map object]]
  local pos = {100, 200}  -- x=100, y=200
  local close_chars = clan_obj:nears(map_obj, pos)
  for _, ch in ipairs(close_chars) do
      me:message("Nearby: " .. ch:name())
  end
  ```

---

### title
#### `title()`

- **Description**:  
  Returns the clan's title. Returns `nil` if no title is set.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string` | `nil` — Current title
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  local t = clan_obj:title()
  me:message("Current title: " .. (t or "None"))
  ```

#### `title(new_title:string)`

- **Description**:  
  Sets the clan's title to `new_title`.
- **Parameters**:  
  - `new_title:string` — Title name to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  clan_obj:title("ChampionClan")
  me:message("Title set to ChampionClan")
  ```

---

### join
#### `join(member:fb.model.character)`

- **Description**:  
  Makes the specified character join the clan.
- **Parameters**:  
  - `member:fb.model.character` — Character object to join
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  local ch = fb.model.character:get("운영자")
  clan_obj:join(ch)
  me:message("Character joined clan")
  ```

---

### leave
#### `leave(member_name:string[, kick:boolean])`

- **Description**:  
  Removes the member with the specified name from the clan.  
  If `kick` is `true`, it's treated as forced expulsion; if `false`, as voluntary departure.
- **Parameters**:  
  - `member_name:string` — Name of the member to remove  
  - `[kick:boolean]` — Whether it's forced expulsion (optional, default `false`)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  clan_obj:leave("운영자")         -- Voluntary departure
  clan_obj:leave("도적왕", true)  -- Forced expulsion
  me:message("Member removed from clan")
  ```

---

### message
#### `message(text:string[, type:number])`

- **Description**:  
  Sends a `text` message to clan chat.  
  `type` is the message type (`MESSAGE_TYPE_*` enum, default `MESSAGE_TYPE_STATE`).
- **Parameters**:  
  - `text:string` — Message content to send  
  - `[type:number]` — Message type (optional, default `MESSAGE_TYPE_STATE`)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  local clan_obj = --[[fb.game.clan object]]
  clan_obj:message("Hello, clan!")  
  clan_obj:message("Warning!", MESSAGE_TYPE_ALERT)
  me:message("Message sent")
  ``` 