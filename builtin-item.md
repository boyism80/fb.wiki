## Built-in Functions Documentation (Item)

이 문서는 게임 아이템(`fb.game.item`) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [model](#model)
- [count](#count)
- [durability](#durability)
- [rename](#rename)

---

### model
#### `model()`

- **설명**:  
  게임 아이템 객체가 기반하고 있는 모델(`fb.model.item`) 객체를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `fb.model.item` — 아이템 모델 객체
- **예제**:  
  ```lua
  local item_obj = --[[ fb.game.item 객체 ]]
  local model = item_obj:model()
  me:message("Item model name: " .. model:name())
  ```

---

### count
#### `count()`

- **설명**:  
  아이템 객체의 수량을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 아이템 수량
- **예제**:  
  ```lua
  local item_obj = --[[ fb.game.item 객체 ]]
  me:message("Count: " .. item_obj:count())
  ```

---

### durability
#### `durability()`

- **설명**:  
  아이템의 현재 내구도를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 내구도 값  
  - `nil` — 내구도 정보가 없으면
- **예제**:  
  ```lua
  local item_obj = --[[ fb.game.item 객체 ]]
  local d = item_obj:durability()
  me:message("Durability: " .. (d or "none"))
  ```

#### `durability(value:number)`

- **설명**:  
  아이템의 내구도를 `value`로 설정합니다.
- **파라미터**:  
  - `value:number` — 설정할 내구도
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  local item_obj = --[[ fb.game.item 객체 ]]
  item_obj:durability(50)
  me:message("Durability set to 50")
  ```

---

### rename
#### `rename()`

- **설명**:  
  무기 객체에 설정된 커스텀 이름을 반환합니다.  
  아이템이 무기가 아니면 `false`를, 이름이 설정되지 않았다면 `nil`을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `string` — 커스텀 이름  
  - `boolean` (`false`) — 무기 객체가 아닐 때  
  - `nil` — 이름이 설정되지 않았을 때
- **예제**:  
  ```lua
  local item_obj = --[[ fb.game.item 객체 ]]
  local name = item_obj:rename()
  if name then
      me:message("Custom name: " .. name)
  else
      me:message("No custom name or not a weapon")
  end
  ```

#### `rename(name:string|nil)`

- **설명**:  
  무기 객체의 커스텀 이름을 설정하거나 초기화합니다.  
  `name`이 문자열이면 해당 이름으로 설정하고, `nil`이면 커스텀 이름을 초기화합니다.
- **파라미터**:  
  - `name:string|nil` — 설정할 커스텀 이름 또는 `nil`(초기화)
- **반환값**:  
  - `boolean` (`false`) — 무기 객체가 아닐 때
  - 없음 — 성공 시
- **예제**:  
  ```lua
  local item_obj = --[[ fb.game.item 객체 ]]
  -- 이름 설정
  item_obj:rename("Legendary Sword")
  me:message("Renamed item")
  
  -- 이름 초기화
  item_obj:rename(nil)
  me:message("Reset custom name")
  ```
