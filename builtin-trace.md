## Built-in Functions Documentation (Achievement)

이 문서는 기록(achievement) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [id](#id)
- [look](#look)
- [color](#color)
- [text](#text)

---

### id
#### `id()`

- **설명**:  
  기록 정보의 고유 ID를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — ID 값
- **예제**:  
  ```lua
  local achievement_obj = --[[fb.game.achievement 객체]]
  me:message("Achievement ID: " .. achievement_obj:id())
  ```

---

### look
#### `look()`

- **설명**:  
  기록 정보의 외형 ID를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 외형 ID
- **예제**:  
  ```lua
  local achievement_obj = --[[fb.game.achievement 객체]]
  me:message("Achievement look: " .. achievement_obj:look())
  ```

---

### color
#### `color()`

- **설명**:  
  기록 정보의 색상 값을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 색상 값
- **예제**:  
  ```lua
  local achievement_obj = --[[fb.game.achievement 객체]]
  me:message("Achievement color: " .. achievement_obj:color())
  ```

---

### text
#### `text()`

- **설명**:  
  기록 정보의 설명 텍스트를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `string` — 설명 텍스트
- **예제**:  
  ```lua
  local achievement_obj = --[[fb.game.achievement 객체]]
  me:message("Achievement text: " .. achievement_obj:text())
  ```
