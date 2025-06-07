## Built-in Functions Documentation (Buff)

이 문서는 버프(buff) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [model](#model)
- [time](#time)

---

### model
#### `model()`

- **설명**:  
  이 버프 객체가 참조하는 스펠 모델(`fb.model.spell`) 객체를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `fb.model.spell` — 스펠 모델 객체
- **예제**:  
  ```lua
  local buff_obj = --[[fb.game.buff 객체]]
  local spell_model = buff_obj:model()
  me:message("Spell name: " .. spell_model:name())
  ```

---

### time
#### `time()`

- **설명**:  
  버프의 남은 지속 시간을 초 단위로 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 남은 시간(초)
- **예제**:  
  ```lua
  local buff_obj = --[[fb.game.buff 객체]]
  local remaining = buff_obj:time()
  me:message("Remaining time: " .. remaining)
  ```

#### `time(value:number)`

- **설명**:  
  버프의 남은 지속 시간을 `value` 초로 설정합니다.
- **파라미터**:  
  - `value:number` — 설정할 시간(초)
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  local buff_obj = --[[fb.game.buff 객체]]
  buff_obj:time(60)
  me:message("Buff duration set to 60 seconds")
  ```
