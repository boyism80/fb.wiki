## Built-in Functions Documentation (Buff)

This document describes functions available to buff type objects.

- [model](#model)
- [time](#time)

---

### model
#### `model()`

- **Description**:  
  Returns the spell model (`fb.model.spell`) object that this buff object references.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.model.spell` — Spell model object
- **Example**:  
  ```lua
  local buff_obj = --[[fb.game.buff object]]
  local spell_model = buff_obj:model()
  me:message("Spell name: " .. spell_model:name())
  ```

---

### time
#### `time()`

- **Description**:  
  Returns the remaining duration of the buff in seconds.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number` — Remaining time in seconds
- **Example**:  
  ```lua
  local buff_obj = --[[fb.game.buff object]]
  local remaining = buff_obj:time()
  me:message("Remaining time: " .. remaining)
  ```

#### `time(value:number)`

- **Description**:  
  Sets the remaining duration of the buff to `value` seconds.
- **Parameters**:  
  - `value:number` — Time to set in seconds
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  local buff_obj = --[[fb.game.buff object]]
  buff_obj:time(60)
  me:message("Buff duration set to 60 seconds")
  ``` 