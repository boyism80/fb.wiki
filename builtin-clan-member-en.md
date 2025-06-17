## Built-in Functions Documentation (ClanMember)

This document describes the functions that can be used by clan member (clan.member) type objects.

- [name](#name)
- [position](#position)

---

### name
#### `name()`

- **Description**:  
  Returns the name of the clan member.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string` — Member's name
- **Example**:  
  ```lua
  local member = --[[fb.game.clan.member object]]
  me:message("Member name: " .. member:name())
  ```

---

### position
#### `position()`

- **Description**:  
  Returns the position (order or role) number of the clan member within the clan.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number` — Position number
- **Example**:  
  ```lua
  local member = --[[fb.game.clan.member object]]
  me:message("Member position: " .. member:position())
  ``` 