## Built-in Functions Documentation (Matchmaker)

This document describes functions available to matchmaker type objects (`fb.game.matchmaker`).

- [mu](#fb-game-matchmaker::mu)
- [sigma](#fb-game-matchmaker::sigma)
- [registered](#fb-game-matchmaker::registered)
- [registry_id](#fb-game-matchmaker::registry_id)
- [pending_match_id](#fb-game-matchmaker::pending_match_id)
- [register](#fb-game-matchmaker::register)
- [unregister](#fb-game-matchmaker::unregister)
- [confirm](#fb-game-matchmaker::confirm)
- [decline](#fb-game-matchmaker::decline)

---

<a id="fb-game-matchmaker::mu"></a>
### mu
#### `mu(match_type:integer)`

- **Description**:  
  Returns the current mu (mean skill rating) for the given matchmaking type.
- **Parameters**:  
  - `match_type:integer`: Matchmaking queue type (`MATCH_TYPE` enum value)
- **Return Value**:  
  - `number|nil`: Mu value, or `nil` if no rating exists for the type
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local mu = mm:mu(MATCH_TYPE.SOME_QUEUE)
  if mu then
      me:message("mu: " .. mu, MESSAGE_TYPE.STATE)
  end
  ```

---

<a id="fb-game-matchmaker::sigma"></a>
### sigma
#### `sigma(match_type:integer)`

- **Description**:  
  Returns the current sigma (rating uncertainty) for the given matchmaking type.
- **Parameters**:  
  - `match_type:integer`: Matchmaking queue type (`MATCH_TYPE` enum value)
- **Return Value**:  
  - `number|nil`: Sigma value, or `nil` if no rating exists for the type
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local sigma = mm:sigma(MATCH_TYPE.SOME_QUEUE)
  ```

---

<a id="fb-game-matchmaker::registered"></a>
### registered
#### `registered()`

- **Description**:  
  Returns whether the character is currently registered in a matchmaking queue.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: `true` if registered
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  if mm:registered() then
      me:message("Already in queue", MESSAGE_TYPE.STATE)
  end
  ```

---

<a id="fb-game-matchmaker::registry_id"></a>
### registry_id
#### `registry_id()`

- **Description**:  
  Returns the current registry id while registered in a queue.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string|nil`: Registry id, or `nil` if not registered
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local registry_id = mm:registry_id()
  ```

---

<a id="fb-game-matchmaker::pending_match_id"></a>
### pending_match_id
#### `pending_match_id()`

- **Description**:  
  Returns the pending match id while a proposed match awaits confirmation.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string|nil`: Match id, or `nil` if no pending match
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local match_id = mm:pending_match_id()
  ```

---

<a id="fb-game-matchmaker::register"></a>
### register
#### `register(match_type:integer)`

- **Description**:  
  Enrolls the character (or group, when group master) into the given matchmaking queue.  
  On success, `on_matchmaking_register` is invoked from Lua.
- **Parameters**:  
  - `match_type:integer`: Matchmaking queue type
- **Return Value**:  
  - `nil` on success
  - `string` error message on failure (suitable for `me:message`)
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local error = mm:register(MATCH_TYPE.SOME_QUEUE)
  if error then
      me:message(error, MESSAGE_TYPE.STATE)
  end
  ```

---

<a id="fb-game-matchmaker::unregister"></a>
### unregister
#### `unregister()`

- **Description**:  
  Unregisters the current queue enrollment.  
  On success, `on_matchmaking_unregister` is invoked from Lua.
- **Parameters**:  
  - None
- **Return Value**:  
  - `nil` on success
  - `string` error message on failure
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local error = mm:unregister()
  if error then
      me:message(error, MESSAGE_TYPE.STATE)
  end
  ```

---

<a id="fb-game-matchmaker::confirm"></a>
### confirm
#### `confirm()`

- **Description**:  
  Confirms participation in the currently pending proposed match. Uses `pending_match_id()`.  
  On success, `on_matchmaking_confirm` is invoked from Lua.
- **Parameters**:  
  - None
- **Return Value**:  
  - `nil` on success
  - `string` error message on failure (including when there is no pending match)
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local error = mm:confirm()
  if error then
      me:message(error, MESSAGE_TYPE.STATE)
  end
  ```

---

<a id="fb-game-matchmaker::decline"></a>
### decline
#### `decline()`

- **Description**:  
  Declines the currently pending proposed match. Uses `pending_match_id()`.  
  On success, `on_matchmaking_decline` is invoked from Lua.
- **Parameters**:  
  - None
- **Return Value**:  
  - `nil` on success
  - `string` error message on failure (including when there is no pending match)
- **Example**:  
  ```lua
  local mm = me:matchmaker()
  local error = mm:decline()
  if error then
      me:message(error, MESSAGE_TYPE.STATE)
  end
  ```

---

## See Also

- [`me:matchmaker()`](builtin-character#matchmaking-functions-matchmaker) on character
- Matchmaking event callbacks in `scripts/interaction.lua`: `on_matchmaking_register`, `on_matchmaking_unregister`, `on_matchmaking_confirm`, `on_matchmaking_decline`, `on_matchmaking_proposed`, `on_matchmaking_ready`, `on_matchmaking_dissolved`
