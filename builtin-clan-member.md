## Built-in Functions Documentation (Clan Member)

This document describes functions available to clan member type objects.

- [name](#name)
- [role](#role)

---

### name
#### `name()`

- **Description**:  
  Returns the name of the clan member.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Member name
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      for _, member in pairs(clan:members()) do
          me:message("Clan member: " .. member:name())
      end
  end
  ```

---

### role
#### `role()`

- **Description**:  
  Returns the role of the clan member within the clan hierarchy.
- **Parameters**:  
  - None
- **Return Value**:  
  - `CLAN_ROLE`: Member role enum value (e.g., `CLAN_ROLE.MASTER`, `CLAN_ROLE.MEMBER`)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      for _, member in pairs(clan:members()) do
          local member_role = member:role()
          me:message(member:name() .. " has role: " .. member_role)
      end
  end
  ```