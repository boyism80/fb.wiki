## Built-in Functions Documentation (ClanMember)

이 문서는 클랜 멤버(clan.member) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [name](#name)
- [position](#position)

---

### name
#### `name()`

- **설명**:  
  클랜 멤버의 이름을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `string` — 멤버의 이름
- **예제**:  
  ```lua
  local member = --[[fb.game.clan.member 객체]]
  me:message("Member name: " .. member:name())
  ```

---

### position
#### `position()`

- **설명**:  
  클랜 멤버의 클랜 내 포지션(순번 또는 역할) 번호를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 포지션 번호
- **예제**:  
  ```lua
  local member = --[[fb.game.clan.member 객체]]
  me:message("Member position: " .. member:position())
  ```
