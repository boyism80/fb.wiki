## Built-in Functions Documentation (Map)

이 문서는 맵(map) 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

- [model](#model)
- [width](#width)
- [height](#height)
- [area](#area)
- [objects](#objects)
- [nears](#nears)
- [movable](#movable)
- [door](#door)
- [doors](#doors)
- [contains](#contains)
- [belows](#belows)
- [tile](#tile)
- [at](#at)

---

### model
#### `model()`

- **설명**:  
  맵 객체가 기반하고 있는 모델(`fb.model.map`) 객체를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `fb.model.map` — 맵 모델 객체
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local model = map_obj:model()
  me:message("Map name: " .. model:name())
  ```

---

### width
#### `width()`

- **설명**:  
  맵의 가로 폭(블록 단위)을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 가로 폭
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  me:message("Width: " .. map_obj:width())
  ```

---

### height
#### `height()`

- **설명**:  
  맵의 세로 높이(블록 단위)를 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number` — 세로 높이
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  me:message("Height: " .. map_obj:height())
  ```

---

### area
#### `area()`

- **설명**:  
  맵의 가로 폭과 세로 높이 두 값을 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `number, number` — 가로 폭, 세로 높이
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local w, h = map_obj:area()
  me:message("Area: " .. w .. "x" .. h)
  ```

---

### objects
#### `objects()`

- **설명**:  
  맵에 존재하는 모든 오브젝트(`fb.game.object`) 리스트를 배열 형태로 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `table` — `fb.game.object` 객체 리스트
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local objs = map_obj:objects()
  me:message("Object count: " .. #objs)
  ```

---

### movable
#### `movable(obj:userdata, position:table)`
#### `movable(obj:userdata, x:number, y:number)`
#### `movable(obj:userdata[, step:number])`

- **설명**:  
  지정한 위치 또는 오브젝트 전방(`step` 거리) 위치가 이동 가능한지 여부를 반환합니다.  
- **파라미터**:  
  1. `obj:userdata` — 이동 가능 여부를 체크할 오브젝트 객체
  2. `position:table` — `{x, y}` 좌표  
     또는  
     `x:number`, `y:number` — 좌표  
     또는  
     `step:number` — 전방 거리(선택, 기본값 `1`)  
- **반환값**:  
  - `boolean` — 이동 가능하면 `true`, 그렇지 않으면 `false`
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local ch = name2ch("운영자")

  -- 테이블 좌표로 체크
  me:message("Movable: " .. tostring(map_obj:movable(ch, {50, 50})))

  -- 숫자 좌표로 체크
  me:message("Movable: " .. tostring(map_obj:movable(ch, 50, 50)))

  -- 캐릭터 전방 위치 체크
  me:message("Front movable: " .. tostring(map_obj:movable(ch, 2)))
  ```

---

### door
#### `door(ch:userdata)`

- **설명**:  
  지정한 캐릭터 주변에 있는 `Door` 오브젝트를 반환합니다.
- **파라미터**:  
  - `ch:userdata` — 캐릭터 객체 (`name2ch("운영자")` 사용)
- **반환값**:  
  - `fb.game.door` — 문 객체  
  - `nil` — 없을 경우
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local ch = name2ch("운영자")
  local door_obj = map_obj:door(ch)
  if door_obj then me:message("Door found") end
  ```

---

### doors
#### `doors()`

- **설명**:  
  맵에 존재하는 모든 `Door` 오브젝트를 배열로 반환합니다.
- **파라미터**:  
  - 없음
- **반환값**:  
  - `table` — `fb.game.door` 객체 리스트
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local all_doors = map_obj:doors()
  me:message("Total doors: " .. #all_doors)
  ```

---

### contains
#### `contains(obj:userdata)`

- **설명**:  
  지정한 오브젝트(`fb.game.object`)가 이 맵에 존재하는지 여부를 반환합니다.
- **파라미터**:  
  - `obj:userdata` — 오브젝트 객체 (`name2ch("운영자")` 등)
- **반환값**:  
  - `boolean` — 존재하면 `true`, 그렇지 않으면 `false`
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local ch = name2ch("운영자")
  me:message("Contains: " .. tostring(map_obj:contains(ch)))
  ```

---

### belows
#### `belows(x:number, y:number[, type:number])`

- **설명**:  
  지정한 좌표에 정확히 위치한 오브젝트 리스트를 반환합니다.  
  `type`은 객체 유형(`OBJECT_TYPE_*` enum)이며, 기본값은 `OBJECT_TYPE_UNKNOWN`입니다.
- **파라미터**:  
  - `x:number` — x 좌표  
  - `y:number` — y 좌표  
  - `[type:number]` — 객체 유형 (선택, 기본값 `OBJECT_TYPE_UNKNOWN`)
- **반환값**:  
  - `table` — `fb.game.object` 객체 리스트
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local objs = map_obj:belows(15, 15)
  for _, obj in ipairs(objs) do
      me:message("Object here: " .. obj:look())
  end
  ```

---

### tile
#### `tile(x:number, y:number)`

- **설명**:  
  지정한 좌표의 타일 정보를 반환합니다.
- **파라미터**:  
  - `x:number`, `y:number` — 좌표
- **반환값**:  
  - `number` — 타일 ID  
  - `number` — 해당 좌표의 오브젝트 ID  
  - `boolean` — 차단 여부(`true` = 이동 불가, `false` = 이동 가능)
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local id, objId, blocked = map_obj:tile(10, 10)
  me:message("Tile ID: " .. id .. ", Object: " .. objId .. ", Blocked: " .. tostring(blocked))
  ```

#### `tile(x:number, y:number, value:number)`

- **설명**:  
  지정한 좌표의 오브젝트 ID를 `value`로 설정합니다.
- **파라미터**:  
  - `x:number`, `y:number` — 좌표  
  - `value:number` — 설정할 오브젝트 ID
- **반환값**:  
  - 없음
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  map_obj:tile(10, 10, 5)
  me:message("Tile object set")
  ```

---

### at
#### `at(x:number, y:number[, type:number])`

- **설명**:  
  지정한 좌표에 정확히 위치한 오브젝트를 반환합니다.  
  `type`은 객체 유형(`OBJECT_TYPE_*` enum)이며, 기본값은 `OBJECT_TYPE_UNKNOWN`입니다.
- **파라미터**:  
  - `x:number`, `y:number` — 좌표  
  - `[type:number]` — 객체 유형 (선택, 기본값 `OBJECT_TYPE_UNKNOWN`)
- **반환값**:  
  - `userdata` — `fb.game.object` 객체  
  - `nil` — 없을 경우
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  local obj = map_obj:at(12, 12)
  if obj then me:message("Object at location") end
  ```

---

### nears
#### `nears(position:table[, type:number])`

- **설명**:  
  주어진 좌표 주변에 있는 오브젝트(`fb.game.object`) 리스트를 반환합니다.  
  `type`은 객체 유형(`OBJECT_TYPE_*` enum)이며, 기본값은 `OBJECT_TYPE_UNKNOWN`입니다.
- **파라미터**:  
  - `position:table` — `{x, y}` 좌표  
  - `[type:number]` — 객체 유형 (선택, 기본값 `OBJECT_TYPE_UNKNOWN`)
- **반환값**:  
  - `table` — `fb.game.object` 객체 리스트
- **예제**:  
  ```lua
  local map_obj = --[[fb.game.map 객체]]
  
  -- 모든 타입의 오브젝트 검색
  local nearby = map_obj:nears({100, 200})
  for _, obj in ipairs(nearby) do
      me:message("Nearby object: " .. obj:look())
  end

  -- 특정 타입의 오브젝트만 검색
  local nearby_chars = map_obj:nears({100, 200}, OBJECT_TYPE_CHARACTER)
  for _, ch in ipairs(nearby_chars) do
      me:message("Nearby character: " .. ch:look())
  end
  ```
