## Built-in Functions Documentation (Achievement)

This document describes functions available to achievement type objects (`fb.game.achievement`).

- [id](#id)
- [text](#text)
- [icon](#icon)
- [color](#color)

---

### id
#### `id()`

- **Description**:  
  Returns the unique ID of the achievement.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Achievement ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local ach = me:achievement(1)
  if ach then
      me:message("Achievement ID: " .. ach:id())
  end
  ```

---

### text
#### `text()`

- **Description**:  
  Returns the text associated with the achievement. If custom text has been set on this achievement instance, returns that; otherwise returns the default text.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Achievement text
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local ach = me:achievement(1)
  if ach then
      me:message("Achievement: " .. ach:text())
  end
  ```

---

### icon
#### `icon()`

- **Description**:  
  Returns the icon ID of the achievement.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Achievement icon ID
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local ach = me:achievement(1)
  if ach then
      me:message("Achievement icon: " .. ach:icon())
  end
  ```

---

### color
#### `color()`

- **Description**:  
  Returns the color value of the achievement.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Achievement color value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local ach = me:achievement(1)
  if ach then
      me:message("Achievement color: " .. ach:color())
  end
  ```
