## Built-in Functions Documentation (Door)

이 문서는 도어(door) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [toggle](#toggle)
- [lock](#lock)
- [locked](#locked)
- [opened](#opened)

---

### toggle
#### `toggle()`

- **설명**:  
  도어의 열림/닫힘 상태를 토글(toggle)합니다.  
- **파라미터**:  
  - 없음
- **반환값**:  
  - `boolean` — 토글 후 열린 상태(`true`) 또는 닫힌 상태(`false`)
- **예제**:  
  ```lua
  local door_obj = --[[fb.game.door 객체]]
  local is_open = door_obj:toggle()
  me:message("Door opened: " .. tostring(is_open))
  ```

---

### lock
#### `lock(value:boolean)`

- **설명**:  
  도어의 잠금 상태를 설정합니다.  
- **파라미터**:  
  - `value:boolean` — `true`면 잠그기, `false`면 잠금 해제
- **반환값**:  
  - `boolean` — 설정 후 잠긴 상태(`true`) 또는 해제된 상태(`false`)
- **예제**:  
  ```lua
  local door_obj = --[[fb.game.door 객체]]
  local is_locked = door_obj:lock(true)
  me:message("Door locked: " .. tostring(is_locked))
  ```

---

### locked
#### `locked()`

- **설명**:  
  도어의 현재 잠금 상태를 반환합니다.  
- **파라미터**:  
  - 없음
- **반환값**:  
  - `boolean` — 잠긴 상태(`true`) 또는 해제된 상태(`false`)
- **예제**:  
  ```lua
  local door_obj = --[[fb.game.door 객체]]
  local state = door_obj:locked()
  me:message("Locked state: " .. tostring(state))
  ```

---

### opened
#### `opened()`

- **설명**:  
  도어의 현재 열림 상태를 반환합니다.  
- **파라미터**:  
  - 없음
- **반환값**:  
  - `boolean` — 열린 상태(`true`) 또는 닫힌 상태(`false`)
- **예제**:  
  ```lua
  local door_obj = --[[fb.game.door 객체]]
  local state = door_obj:opened()
  me:message("Opened state: " .. tostring(state))
  ```
