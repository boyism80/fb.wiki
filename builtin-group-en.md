## Built-in Functions Documentation (Group)

This document describes functions available to group type objects.

- [master](#master)
- [members](#members)
- [nears](#nears)
- [message](#message)

---

### master
#### `master()`

- **Description**:  
  Returns the name of the group's master (leader).
- **Parameters**:  
  - None
- **Return Value**:  
  - `string` — Master name
- **Example**:  
  ```lua
  local group_obj = --[[fb.game.group object]]
  me:message("Group master: " .. group_obj:master())
  ```

---

### members
#### `members()`

- **Description**:  
  Returns a list of member names belonging to the group as an array.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table` — List of `string` type member names
- **Example**:  
  ```lua
  local group_obj = --[[fb.game.group object]]
  local list = group_obj:members()
  for i, name in ipairs(list) do
      me:message("Member " .. i .. ": " .. name)
  end
  ```

---

### nears
#### `nears(map:fb.game.map, position:table)`

- **Description**:  
  Returns a list of group member objects near the given `position` coordinates within the specified map.
- **Parameters**:  
  - `map:fb.game.map` — Target map object  
  - `position:table` — Coordinate table `{x, y}` (index 1: x, 2: y)
- **Return Value**:  
  - `table` — List of `fb.game.character` type member objects
- **Example**:  
  ```lua
  local group_obj = --[[fb.game.group object]]
  local map_obj = fb.model.map:get("국내성")
  local nearby = group_obj:nears(map_obj, {100, 200})
  for _, member in ipairs(nearby) do
      me:message("Nearby: " .. member:name())
  end
  ```

---

### message
#### `message(text:string[, type:number])`

- **Description**:  
  Sends a `text` message to group chat.  
  `type` is the message type (`MESSAGE_TYPE_*` enum), with default value `MESSAGE_TYPE_STATE`.
- **Parameters**:  
  - `text:string` — Message content to send  
  - `[type:number]` — Message type (optional, default `MESSAGE_TYPE_STATE`)
- **Return Value**:
  - `string` — Error message on failure
  - `nil` — On success
- **Example**:  
  ```lua
  local group_obj = --[[fb.game.group object]]
  -- Use default type
  group_obj:message("Hello group!")
  me:message("Message sent")

  -- Specify explicit type
  group_obj:message("Warning!", MESSAGE_TYPE_ALERT)
  me:message("Message sent")
  ``` 