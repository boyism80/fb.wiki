## Built-in Functions Documentation (Castle)

This document describes functions available to castle type objects (`fb.game.castle`). Obtain a castle with the global `castle(divine_beast)` function.

- [divine_beast](#divine_beast)
- [owner_clan](#owner_clan)
- [siege_active](#siege_active)
- [siege_end_time](#siege_end_time)
- [start_siege](#start_siege)
- [end_siege](#end_siege)

---

### divine_beast
#### `divine_beast()`

- **Description**:  
  Returns the castle's four-symbol beast (`DIVINE_BEAST`).
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: `DIVINE_BEAST` enum value (`VERMILION_BIRD`, `WHITE_TIGER`, `BLACK_TORTOISE`, `AZURE_DRAGON`)
- **Example**:  
  ```lua
  local c = castle(DIVINE_BEAST.AZURE_DRAGON)
  if c ~= nil then
      me:message("beast=" .. c:divine_beast())
  end
  ```

---

### owner_clan
#### `owner_clan()`

- **Description**:  
  Returns the clan id that currently owns this castle.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number|nil`: Owner clan id, or `nil` if unowned
- **Example**:  
  ```lua
  local c = castle(DIVINE_BEAST.AZURE_DRAGON)
  local clan_id = c:owner_clan()
  ```

---

### siege_active
#### `siege_active()`

- **Description**:  
  Returns whether a siege war is currently running on this castle.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: `true` if siege is active
- **Example**:  
  ```lua
  local c = castle(DIVINE_BEAST.AZURE_DRAGON)
  if c:siege_active() then
      me:message("공성 진행 중")
  end
  ```

---

### siege_end_time
#### `siege_end_time()`

- **Description**:  
  Returns remaining siege seconds for this castle.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number|nil`: Remaining seconds, or `nil` if no siege is active
- **Example**:  
  ```lua
  local rem = castle(DIVINE_BEAST.AZURE_DRAGON):siege_end_time()
  ```

---

### start_siege
#### `start_siege(duration_seconds:number)`

- **Description**:  
  Starts a siege war on this castle for the given duration.
- **Parameters**:  
  - `duration_seconds:number`: Siege length in seconds
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  castle(DIVINE_BEAST.AZURE_DRAGON):start_siege(3600)
  ```

---

### end_siege
#### `end_siege([winner_clan_id:number])`

- **Description**:  
  Ends the siege on this castle. Optionally assigns a winner clan. Yields until the world-global castle service finishes.
- **Parameters**:  
  - `[winner_clan_id:number]`: Winning clan id. Omit to end without a winner.
- **Return Value**:  
  - `string|nil`: Error message on failure, otherwise `nil`
- **Example**:  
  ```lua
  local err = castle(DIVINE_BEAST.AZURE_DRAGON):end_siege(clan:id())
  if err ~= nil then
      me:message(err)
  end
  ```
