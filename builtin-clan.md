## Built-in Functions Documentation (Clan)

This document describes functions available to clan type objects.

- [name](#name)
- [members](#members)
- [nears](#nears)
- [title](#title)
- [join](#join)
- [leave](#leave)
- [kick](#kick)
- [change_role](#change_role)
- [message](#message)

---

### name
#### `name()`

- **Description**:  
  Returns the unique name of the clan.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`:  Clan name
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan ~= nil then
      local clan_name = clan:name()
      local selected = me:menu(npc, string.format('클랜 이름 : %s', clan_name), 
          {'문파 칭호 바꾸기', '문파 해체', '문파 가입', '문파 추방', '메시지'})
  end
  ```

---

### members
#### `members()`

- **Description**:  
  Returns a list of member (`fb.model.character`) objects belonging to the clan as an array.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`:  List of `fb.model.character` objects
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      local members = clan:members()
      me:message(string.format("Clan has %d members", #members))
      for i, member in ipairs(members) do
          me:message("Member " .. i .. ": " .. member:name())
      end
  end
  ```

---

### nears
#### `nears(map:fb.game.map, position:table)`

- **Description**:  
  Returns a list of character (`fb.model.character`) objects near the specified position on the given map as an array.
- **Parameters**:  
  - `map:fb.game.map`:  Map object to search in
  - `position:table`:  Position coordinates to search (table with x, y values)
- **Return Value**:  
  - `table`:  List of `fb.model.character` objects
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local group = me:group()
  if group then
      local map = me:map()
      for _, ch in pairs(group:nears(map, { me:position() })) do
          if me ~= ch then
              ch:heal(hp)
              ch:message(string.format('%s님이 %s 외워주셨습니다.', me:name(), name_with(spell:name())))
          end
      end
  end
  ```

---

### title
#### `title()`

- **Description**:  
  Returns the clan's title. Returns `nil` if no title is set.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string` | `nil`:  Current title
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      local title = clan:title()
      me:message("Clan title: " .. (title or "None"))
  end
  ```

#### `title(changer:fb.game.character, title:string)`

- **Description**:  
  Sets the title of the clan that the changer belongs to. The changer must have Master role or higher privileges to modify the clan title.
- **Parameters**:  
  - `changer:fb.game.character`: Character object performing the title change (must have Master role or higher)
  - `title:string`: Title name to set
- **Return Value**:  
  - `string|nil`: Error message if the operation fails, `nil` if successful
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      local error = clan:title(me, "문파 칭호는")
      if error ~= nil then
          me:dialog(npc, error)
      else
          me:dialog(npc, "문파 칭호 변경 성공")
      end
  end
  ```

---

### join
#### `join(inviter:fb.model.character, invitee:fb.model.character)`

- **Description**:  
  Makes the specified character join the clan through an invitation from another clan member. The inviter must have sufficient privileges (Mate or higher) to invite members.
- **Parameters**:  
  - `inviter:fb.model.character`: Character object performing the invitation (must have Mate or higher position)
  - `invitee:fb.model.character`: Character object to be invited to the clan
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  local new_member = name2ch("낙랑")
  if clan and new_member then
      clan:join(me, new_member)  -- me invites new_member to the clan
      me:message("New member joined the clan")
  end
  ```

---

### leave
#### `leave(member_name:string)`

- **Description**:  
  Removes the member with the specified name from the clan as a voluntary departure.
- **Parameters**:  
  - `member_name:string`:  Name of the member to remove
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      clan:leave("낙랑")         -- Voluntary departure
      me:message("Member left clan")
  end
  ```

---

### kick
#### `kick(kicker_name:string, target_name:string)`

- **Description**:  
  Forces the target member to leave the clan by an authorized kicker. The kicker must have sufficient privileges to kick the target.
- **Parameters**:  
  - `kicker_name:string`:  Name of the character performing the kick
  - `target_name:string`:  Name of the member to kick
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      clan:kick("운영자", "낙랑")  -- Kick "낙랑" by "운영자"
      me:message("Member kicked from clan")
  end
  ```

---

### change_role
#### `change_role(changer:fb.game.character, target:string, role:CLAN_ROLE)`

- **Description**:  
  Changes the role of a clan member. Only authorized clan members can change roles of members with lower privileges.
- **Parameters**:  
  - `changer:fb.game.character`: The character performing the role change (must have sufficient privileges)
  - `target:string`: Name of the character whose role will be changed
  - `role:CLAN_ROLE`: New role to assign (MATE, OFFICER, DEPUTY, MASTER)
- **Return Value**:  
  - `string|nil`: Error message if the operation fails, nil if successful
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan == nil then
      me:dialog(npc, '클랜 없음')
      return
  end

  local name = me:input(npc, '상대 이름 입력')
  local role = me:input(npc, '직책 입력')
  local error = clan:change_role(me, name, tonumber(role))
  if error ~= nil then
      me:dialog(npc, error)
  else
      me:dialog(npc, '직책 변경 성공')
  end
  ```

---

### message
#### `message(text:string[, type:MESSAGE_TYPE])`

- **Description**:  
  Sends a message to all clan members.
- **Parameters**:  
  - `text:string`: Message content to send to clan members
  - `type:MESSAGE_TYPE`: Message type (optional, default: MESSAGE_TYPE.NOTIFY)
- **Return Value**:  
  - `string|nil`: Error message if the operation fails, `nil` if successful
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local clan = me:clan()
  if clan then
      local message = me:input(npc, '내용')
      local error = clan:message(message)
      if error ~= nil then
          me:dialog(npc, error)
      end
  end
  ```