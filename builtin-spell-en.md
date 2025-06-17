## Built-in Functions Documentation (Spell)

This document describes functions available to spell type objects.

- [model](#model)
- [delay](#delay)
- [delay2](#delay2)

---

### model
#### `model()`

- **Description**:  
  Returns the spell model (`fb.model.spell`) object that the spell object references.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.model.spell` — Spell model object
- **Example**:  
  ```lua
  local model = spell:model()
  me:message("Spell name: " .. model:name())
  ```

---

### delay
#### `delay()`

- **Description**:  
  Returns the current cooldown of the skill in seconds.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number` — Current cooldown in seconds
- **Example**:  
  ```lua
  local cd = spell:delay()
  me:message("Current cooldown: " .. cd .. "s")
  ```

#### `delay(value:number)`

- **Description**:  
  Sets the skill's cooldown to `value` seconds.
- **Parameters**:  
  - `value:number` — Cooldown to set in seconds
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  spell:delay(5)  -- Set cooldown to 5 seconds
  ```

---

### delay2
#### `delay2(value:number)`

- **Description**:  
  Sets the skill's cooldown to `value` seconds and notifies the owner.
  Use this function when you need to display the cooldown change to the client.
- **Parameters**:  
  - `value:number` — Cooldown to set in seconds
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  spell:delay2(10)  -- Set cooldown to 10 seconds and notify client
  ``` 