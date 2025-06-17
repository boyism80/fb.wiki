## Built-in Functions Documentation (Group)

이 문서는 그룹(group) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [master](#master)
- [members](#members)
- [nears](#nears)
- [message](#message)

---

### master
#### `master()`

- **설명**:  
  그룹의 마스터(리더) 이름을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `string` — 마스터 이름
- **예제**:  
  ```lua
  local group_obj = --[[fb.game.group 객체]]
  me:message("Group master: " .. group_obj:master())
  ```

---

### members
#### `members()`

- **설명**:  
  그룹에 속한 멤버의 이름 리스트를 배열 형태로 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `table` — `string` 타입 멤버 이름 리스트
- **예제**:  
  ```lua
  local group_obj = --[[fb.game.group 객체]]
  local list = group_obj:members()
  for i, name in ipairs(list) do
      me:message("Member " .. i .. ": " .. name)
  end
  ```

---

### nears
#### `nears(map:fb.game.map, position:table)`

- **설명**:  
  지정한 맵 내에서 주어진 `position` 좌표 주변에 있는 그룹 멤버 객체 리스트를 반환합니다.
- **파라미터**:  
  - `map:fb.game.map` — 대상 맵 객체  
  - `position:table` — 좌표 테이블 `{x, y}` (인덱스 1: x, 2: y)
- **반환값**:  
  - `table` — `fb.game.character` 타입 멤버 객체 리스트
- **예제**:  
  ```lua
  local group_obj = --[[fb.game.group 객체]]
  local map_obj = fb.model.map:get("국내성")
  local nearby = group_obj:nears(map_obj, {100, 200})
  for _, member in ipairs(nearby) do
      me:message("Nearby: " .. member:name())
  end
  ```

---

### message
#### `message(text:string[, type:number])`

- **설명**:  
  그룹 채팅에 `text` 메시지를 전송합니다.  
  `type`은 메시지 유형(`MESSAGE_TYPE_*` enum)이며, 기본값은 `MESSAGE_TYPE_STATE`입니다.
- **파라미터**:  
  - `text:string` — 전송할 메시지 내용  
  - `[type:number]` — 메시지 유형 (선택, 기본값 `MESSAGE_TYPE_STATE`)
- **반환값**:
  - `string` — 실패 시 오류 메시지
  - `nil` — 성공 시
- **예제**:  
  ```lua
  local group_obj = --[[fb.game.group 객체]]
  -- 기본 유형 사용
  group_obj:message("Hello group!")
  me:message("Message sent")

  -- 명시적 유형 지정
  group_obj:message("Warning!", MESSAGE_TYPE_ALERT)
  me:message("Message sent")
  ```
