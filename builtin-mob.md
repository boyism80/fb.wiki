## Built-in Functions Documentation (Mob)

이 문서는 mob 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [target](#target)
- [oblivion](#oblivion)
- [owner](#owner)
- [items](#items)

---

### `target`
호출된 객체(self)의 타겟을 가져오거나 설정하는 두 가지 기능을 제공합니다. 

#### `target()`
- **설명**:  
  mob 객체의 현재 타겟을 반환합니다.  
- **파라미터**:  
  없음  
- **반환값**:  
  `fb.game.life` 또는 `nil`  
- **예제**:
  ```lua
  local t = mob:target()
  if t then
      mob:message("Target ID: " .. t:id())
  end
  ```

#### `target(target:fb.game.life)`
- **설명**:  
  mob 객체의 타겟을 설정합니다.  
- **파라미터**:  
  - `target:fb.game.life` (설정할 타겟 객체)  
- **반환값**:  
  없음  
- **예제**:
  ```lua
  mob:target(other_life)
  ```
---

### `oblivion`
호출된 객체(self)의 타겟에서 제외된 대상을 가져오거나 설정하는 두 가지 기능을 제공합니다.

#### `oblivion()`
- **설명**:  
  mob 객체의 타겟에서 제외된 대상을 반환합니다.  
- **파라미터**:  
  없음  
- **반환값**:  
  `fb.game.life` 또는 `nil`  
- **예제**:
  ```lua
  local o = mob:oblivion()
  if o then
      mob:message("Excluded target ID: " .. o:id())
  end
  ```

#### `oblivion(oblivion:fb.game.life)`
- **설명**:  
  mob 객체의 타겟에서 제외할 대상을 설정합니다.  
- **파라미터**:  
  - `oblivion:fb.game.life` (제외할 대상)  
- **반환값**:  
  없음  
- **예제**:
  ```lua
  mob:oblivion(other_life)
  ```
---

### `owner`
mob 객체의 소유자를 조회합니다.

#### `owner()`
- **설명**:  
  mob 객체의 owner(소유자)를 반환합니다.  
- **파라미터**:  
  없음  
- **반환값**:  
  `fb.game.character` 또는 `nil`  
- **예제**:
  ```lua
  local owner = mob:owner()
  if owner then
      mob:message("Owner: " .. owner:name())
  end
  ```
---

### `items`
mob 객체가 가진 아이템 목록을 조회합니다.

#### `items()`
- **설명**:  
  mob 객체의 아이템들을 배열 형태로 반환합니다.  
- **파라미터**:  
  없음  
- **반환값**:  
  `table` (fb.game.item 객체들의 리스트)  
- **예제**:
  ```lua
  local inv = mob:items()
  for i, item in ipairs(inv) do
      mob:message("Item[" .. i .. "]: " .. item:name())
  end
  ```
