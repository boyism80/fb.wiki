## Built-in Functions Documentation (Door)

This document describes functions available to door type objects.

- [toggle](#toggle)
- [lock](#lock)
- [locked](#locked)
- [opened](#opened)

---

### toggle
#### `toggle()`

- **Description**:  
  Toggles the open/closed state of the door.  
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean` — Open state (`true`) or closed state (`false`) after toggle
- **Example**:  
  ```lua
  local door_obj = --[[fb.game.door object]]
  local is_open = door_obj:toggle()
  me:message("Door opened: " .. tostring(is_open))
  ```

---

### lock
#### `lock(value:boolean)`

- **Description**:  
  Sets the lock state of the door.  
- **Parameters**:  
  - `value:boolean` — `true` to lock, `false` to unlock
- **Return Value**:  
  - `boolean` — Locked state (`true`) or unlocked state (`false`) after setting
- **Example**:  
  ```lua
  local door_obj = --[[fb.game.door object]]
  local is_locked = door_obj:lock(true)
  me:message("Door locked: " .. tostring(is_locked))
  ```

---

### locked
#### `locked()`

- **Description**:  
  Returns the current lock state of the door.  
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean` — Locked state (`true`) or unlocked state (`false`)
- **Example**:  
  ```lua
  local door_obj = --[[fb.game.door object]]
  local state = door_obj:locked()
  me:message("Locked state: " .. tostring(state))
  ```

---

### opened
#### `opened()`

- **Description**:  
  Returns the current open state of the door.  
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean` — Open state (`true`) or closed state (`false`)
- **Example**:  
  ```lua
  local door_obj = --[[fb.game.door object]]
  local state = door_obj:opened()
  me:message("Opened state: " .. tostring(state))
  ``` 