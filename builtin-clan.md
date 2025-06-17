## Built-in Functions Documentation (Clan)

이 문서는 클랜(clan) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [name](#name)
- [members](#members)
- [nears](#nears)
- [title](#title)
- [join](#join)
- [leave](#leave)
- [message](#message)

---

### name
#### `name()`

- **설명**:  
  클랜의 고유 이름을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `string` — 클랜 이름
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  me:message("Clan name: " .. clan_obj:name())
  ```

---

### members
#### `members()`

- **설명**:  
  클랜에 속한 멤버(`fb.model.character`) 객체 리스트를 배열 형태로 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `table` — `fb.model.character` 객체들의 리스트
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  local mems = clan_obj:members()
  for i, member in ipairs(mems) do
      me:message("Member " .. i .. ": " .. member:name())
  end
  ```

---

### nears
#### `nears(map:fb.game.map, position:table)`

- **설명**:  
  지정된 맵의 특정 위치 주변에 있는 캐릭터(`fb.model.character`) 객체 리스트를 배열 형태로 반환합니다.
- **파라미터**:  
  - `map:fb.game.map` — 검색할 맵 객체
  - `position:table` — 검색할 위치 좌표 (x, y 값을 가진 테이블)
- **반환값**:  
  - `table` — `fb.model.character` 객체들의 리스트
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  local map_obj = --[[fb.game.map 객체]]
  local pos = {100, 200}  -- x=100, y=200
  local close_chars = clan_obj:nears(map_obj, pos)
  for _, ch in ipairs(close_chars) do
      me:message("Nearby: " .. ch:name())
  end
  ```

---

### title
#### `title()`

- **설명**:  
  클랜의 타이틀을 반환합니다. 설정된 값이 없으면 `nil`을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `string` | `nil` — 현재 타이틀
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  local t = clan_obj:title()
  me:message("Current title: " .. (t or "None"))
  ```

#### `title(new_title:string)`

- **설명**:  
  클랜의 타이틀을 `new_title`로 설정합니다.
- **파라미터**:  
  - `new_title:string` — 설정할 타이틀 이름
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  clan_obj:title("ChampionClan")
  me:message("Title set to ChampionClan")
  ```

---

### join
#### `join(member:fb.model.character)`

- **설명**:  
  지정한 캐릭터를 클랜에 가입시킵니다.
- **파라미터**:  
  - `member:fb.model.character` — 가입시킬 캐릭터 객체
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  local ch = fb.model.character:get("운영자")
  clan_obj:join(ch)
  me:message("Character joined clan")
  ```

---

### leave
#### `leave(member_name:string[, kick:boolean])`

- **설명**:  
  지정한 이름의 멤버를 클랜에서 탈퇴시킵니다.  
  `kick`이 `true`면 강제 추방, `false`면 자발적 탈퇴로 처리합니다.
- **파라미터**:  
  - `member_name:string` — 탈퇴시킬 멤버의 이름  
  - `[kick:boolean]` — 강제 추방 여부 (선택, 기본값 `false`)
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  clan_obj:leave("운영자")         -- 자발적 탈퇴
  clan_obj:leave("도적왕", true)  -- 강제 추방
  me:message("Member removed from clan")
  ```

---

### message
#### `message(text:string[, type:number])`

- **설명**:  
  클랜 채팅에 `text` 메시지를 전송합니다.  
  `type`은 메시지 유형(`MESSAGE_TYPE_*` enum, 기본값 `MESSAGE_TYPE_STATE`)입니다.
- **파라미터**:  
  - `text:string` — 전송할 메시지 내용  
  - `[type:number]` — 메시지 유형 (선택, 기본값 `MESSAGE_TYPE_STATE`)
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  local clan_obj = --[[fb.game.clan 객체]]
  clan_obj:message("Hello, clan!")  
  clan_obj:message("Warning!", MESSAGE_TYPE_ALERT)
  me:message("Message sent")
  ```
