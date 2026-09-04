## Built-in Functions Documentation (Match)

This document describes functions available to match session objects (`fb.game.match`). Match scripts under `scripts/match/{id}.lua` receive this object as `match`.

- [id](#id)
- [type](#type)
- [state](#state)
- [wait](#wait)
- [finish](#finish)
- [members](#members)
- [member_count](#member_count)
- [expected](#expected)
- [map](#map)

---

### id
#### `id()`

- **Description**:  
  Returns the match session id string.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Match id
- **Example**:  
  ```lua
  local match_id = match:id()
  ```

---

### type
#### `type()`

- **Description**:  
  Returns the matchmaking type of this session (`MATCH_TYPE`).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Match type id
- **Example**:  
  ```lua
  local match_type = match:type()
  ```

---

### state
#### `state()`

- **Description**:  
  Returns the current match lifecycle state as a string.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: `'waiting'`, `'playing'`, `'ending'`, or `'closed'`
- **Example**:  
  ```lua
  if match:state() == 'waiting' and match:member_count() == 1 then
      match:wait(30)
  end
  ```

---

### wait
#### `wait(seconds:number)`

- **Description**:  
  Starts or refreshes the waiting-phase timer. When it expires the match begins playing.
- **Parameters**:  
  - `seconds:number`: Wait duration in seconds
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  match:wait(30)
  ```

---

### finish
#### `finish([grace_seconds:number])`

- **Description**:  
  Ends the match. `on_end` runs for each member, then after `grace_seconds` the session closes and members transfer home.
- **Parameters**:  
  - `[grace_seconds:number]`: Seconds to wait before close (default: `0`)
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  match:finish(5)
  ```

---

### members
#### `members()`

- **Description**:  
  Returns the characters currently in this match.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: 1-based array of `fb.game.character`
- **Example**:  
  ```lua
  for _, ch in ipairs(match:members()) do
      ch:message('매치가 시작되었습니다.', MESSAGE_TYPE.STATE)
  end
  ```

---

### member_count
#### `member_count()`

- **Description**:  
  Returns how many characters are in this match.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Member count
- **Example**:  
  ```lua
  if match:member_count() == 1 then
      match:wait(30)
  end
  ```

---

### expected
#### `expected()`

- **Description**:  
  Returns the expected player count for this match type.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Expected member count
- **Example**:  
  ```lua
  local need = match:expected()
  ```

---

### map
#### `map(model_id:number)`

- **Description**:  
  Returns the instance map created for this match from the given source map model id.
- **Parameters**:  
  - `model_id:number`: Source map model id
- **Return Value**:  
  - `fb.game.map|nil`: Match instance map, or `nil` if it does not exist
- **Example**:  
  ```lua
  local m = match:map(map:model().id)
  ```
