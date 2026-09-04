## Built-in Functions Documentation (Clan)

This document describes functions available to clan type objects.

- [name](#name)
- [id](#id)
- [members](#members)
- [nears](#nears)
- [title](#title)
- [join](#join)
- [leave](#leave)
- [kick](#kick)
- [change_role](#change_role)
- [message](#message)
- [money](#money)
- [allied_clan_id](#allied_clan_id)
- [enemy_clan_ids](#enemy_clan_ids)
- [is_allied](#is_allied)
- [is_hostile](#is_hostile)
- [request_ally](#request_ally)
- [break_ally](#break_ally)
- [declare_enemy](#declare_enemy)
- [end_enemy](#end_enemy)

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

---

### id
#### `id()`

- **Description**:  
  Returns the clan's unique numeric id.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Clan id
- **Example**:  
  ```lua
  local clan_id = me:clan():id()
  ```

---

### money
Provides clan treasury access.

#### `money()`
- **Description**:  
  Returns the current clan treasury amount.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Treasury money
- **Example**:  
  ```lua
  local n = me:clan():money()
  ```

#### `money(delta:number)`
- **Description**:  
  Adds `delta` to the clan treasury (negative to withdraw). Yields until the clan service finishes.
- **Parameters**:  
  - `delta:number`: Amount to add (may be negative)
- **Return Value**:  
  - `number|nil`: New treasury amount on success
  - `string|nil`: Error message on failure
- **Example**:  
  ```lua
  local money, err = me:clan():money(1000)
  if err ~= nil then
      me:message(err)
  end
  ```

---

### allied_clan_id
#### `allied_clan_id()`

- **Description**:  
  Returns the allied clan id, if any.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number|nil`: Allied clan id, or `nil`
- **Example**:  
  ```lua
  local ally = me:clan():allied_clan_id()
  ```

---

### enemy_clan_ids
#### `enemy_clan_ids()`

- **Description**:  
  Returns enemy clan ids.
- **Parameters**:  
  - None
- **Return Value**:  
  - `table`: 1-based array of clan ids
- **Example**:  
  ```lua
  for _, id in ipairs(me:clan():enemy_clan_ids()) do
      me:message("enemy " .. id)
  end
  ```

---

### is_allied
#### `is_allied(other:number|fb.game.clan)`

- **Description**:  
  Returns whether this clan is allied with `other`.
- **Parameters**:  
  - `other:number|fb.game.clan`: Other clan id or clan object
- **Return Value**:  
  - `boolean`: `true` if allied
- **Example**:  
  ```lua
  if me:clan():is_allied(other:clan()) then
      me:message("동맹 클랜입니다")
  end
  ```

---

### is_hostile
#### `is_hostile(other:number|fb.game.clan)`

- **Description**:  
  Returns whether this clan is hostile toward `other`.
- **Parameters**:  
  - `other:number|fb.game.clan`: Other clan id or clan object
- **Return Value**:  
  - `boolean`: `true` if hostile
- **Example**:  
  ```lua
  if me:clan():is_hostile(other:clan()) then
      me:message("적대 클랜입니다")
  end
  ```

---

### request_ally
#### `request_ally(requester:fb.game.character, target:number|fb.game.clan)`

- **Description**:  
  Requests an alliance with another clan. Yields until the clan service finishes.
- **Parameters**:  
  - `requester:fb.game.character`: Character making the request (must have privilege)
  - `target:number|fb.game.clan`: Target clan id or clan object
- **Return Value**:  
  - `string|nil`: Error message on failure, `nil` on success
- **Example**:  
  ```lua
  local err = me:clan():request_ally(me, other:clan())
  if err ~= nil then
      me:dialog(npc, err)
  end
  ```

---

### break_ally
#### `break_ally(requester:fb.game.character)`

- **Description**:  
  Breaks the current alliance. Yields until the clan service finishes.
- **Parameters**:  
  - `requester:fb.game.character`: Character breaking the alliance
- **Return Value**:  
  - `string|nil`: Error message on failure, `nil` on success
- **Example**:  
  ```lua
  local err = me:clan():break_ally(me)
  ```

---

### declare_enemy
#### `declare_enemy(requester:fb.game.character, target:number|fb.game.clan)`

- **Description**:  
  Declares another clan as an enemy. Yields until the clan service finishes.
- **Parameters**:  
  - `requester:fb.game.character`: Character declaring hostility
  - `target:number|fb.game.clan`: Target clan id or clan object
- **Return Value**:  
  - `string|nil`: Error message on failure, `nil` on success
- **Example**:  
  ```lua
  local err = me:clan():declare_enemy(me, other:clan())
  ```

---

### end_enemy
#### `end_enemy(requester:fb.game.character, target:number|fb.game.clan)`

- **Description**:  
  Ends hostility with another clan. Yields until the clan service finishes.
- **Parameters**:  
  - `requester:fb.game.character`: Character ending hostility
  - `target:number|fb.game.clan`: Target clan id or clan object
- **Return Value**:  
  - `string|nil`: Error message on failure, `nil` on success
- **Example**:  
  ```lua
  local err = me:clan():end_enemy(me, other:clan())
  ```