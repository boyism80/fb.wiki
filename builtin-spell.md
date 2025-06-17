## Built-in Functions Documentation (Spell)

이 문서는 주문(spell) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [model](#model)
- [delay](#delay)
- [delay2](#delay2)

---

### model
#### `model()`

- **설명**:  
  주문 객체가 참조하는 스펠 모델(`fb.model.spell`) 객체를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `fb.model.spell` — 스펠 모델 객체
- **예제**:  
  ```lua
  local model = spell:model()
  me:message("Spell name: " .. model:name())
  ```

---

### delay
#### `delay()`

- **설명**:  
  스킬의 현재 쿨타임(초)을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 현재 쿨타임(초)
- **예제**:  
  ```lua
  local cd = spell:delay()
  me:message("Current cooldown: " .. cd .. "s")
  ```

#### `delay(value:number)`

- **설명**:  
  스킬의 쿨타임을 `value` 초로 설정합니다.
- **파라미터**:  
  - `value:number` — 설정할 쿨타임(초)
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  spell:delay(5)  -- 쿨타임을 5초로 설정
  ```

---

### delay2
#### `delay2(value:number)`

- **설명**:  
  스킬의 쿨타임을 `value` 초로 설정하고, 소유자에게 알립니다.
  이 함수는 클라이언트에 쿨타임 변경을 표시해야 할 때 사용합니다.
- **파라미터**:  
  - `value:number` — 설정할 쿨타임(초)
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  spell:delay2(10)  -- 쿨타임을 10초로 설정하고 클라이언트에 알림
  ```
