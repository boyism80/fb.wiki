## Built-in Functions Documentation (Object)

이 문서는 오브젝트 타입의 객체가 사용할 수 있는 함수들을 설명합니다. npc, item, mob, character 모두 object 타입을 상속하므로 어떠한 객체라도 모두 사용할 수 있습니다.

- [__eq](#__eq)
- [__tostring](#__tostring)
- [model](#model)
- [id](#id)
- [name](#name)
- [sound](#sound)
- [position](#position)
- [front_position](#front_position)
- [direction](#direction)
- [chat](#chat)
- [buff](#buff)
- [unbuff](#unbuff)
- [isbuff](#isbuff)
- [buffs](#buffs)
- [effect](#effect)
- [map](#map)
- [mkitem](#mkitem)
- [sight_in](#sight_in)
- [nears](#nears)
- [front](#front)
- [is](#is)
- [thread](#thread)
- [ptr](#ptr)
- [near](#near)
- [hidden](#hidden)

---
## Object functions

### `__eq`
#### `__eq(other:object)`

- **설명**:  
  두 객체가 동일한지 비교합니다. 객체의 sequence 값을 비교합니다.
- **파라미터**:
  - **`other:object`** : 비교할 다른 객체
- **반환값**:
  불리언 (true 또는 false)
- **예제**:
  ```lua
  local other = name2ch("다른캐릭터")
  if me == other then
      me:message("Same object")
  end
  ```

---
### `__tostring`
#### `__tostring()`

- **설명**:  
  객체를 문자열로 변환할 때 호출됩니다. 객체의 이름을 반환합니다.
- **파라미터**: 없음
- **반환값**:
  문자열 (객체의 이름)
- **예제**:
  ```lua
  local str = tostring(me)  -- me:name()과 동일
  me:message("Object string: " .. str)
  ```

---
### `model`
#### `model()`

- **설명**:  
  호출된 객체(self)의 기반 모델 객체를 반환합니다.
- **반환값**:
  모델 객체
- **예제**:
  ```lua
  local model_obj = me:model()
  me:message("Model obtained: " .. tostring(model_obj))
  ```

---
### `id`
#### `id()`

- **설명**:  
  호출된 객체(self)의 고유 식별자(sequence)를 정수로 반환합니다.
- **반환값**:
  정수
- **예제**:
  ```lua
  local obj_id = me:id()
  me:message("Object ID: " .. obj_id)
  ```

---
### `name`
#### `name()`

- **설명**:  
  호출된 객체(self)의 이름을 문자열로 반환합니다.
- **반환값**:
  문자열
- **예제**:
  ```lua
  local obj_name = me:name()
  me:message("Object Name: " .. obj_name)
  ```

---
### `sound`
#### `sound(sound_id:number)`

- **설명**:  
  호출된 객체(self)가 지정된 sound_id에 해당하는 효과음을 재생합니다.
- **파라미터**:
  - **`sound_id:number`** : 재생할 효과음의 열거형 값(SOUND enum)
- **반환값**:
  없음
- **예제**:
  ```lua
  me:sound(5)
  ```

---
### `position`
#### `position()`
#### `position(pos_table:{x, y})`
#### `position(x:number, y:number)`

- **설명**:  
  호출된 객체(self)의 좌표를 가져오거나 설정합니다.
- **파라미터**:
  - **`pos_table:{x, y}`** : 좌표 {x, y} 테이블
    또는
  - **`x:number`** : X 좌표
  - **`y:number`** : Y 좌표
- **반환값**:
  getter: x, y (숫자, 숫자)  
  setter: 없음
- **예제**:
  ```lua
  -- 현재 위치 가져오기
  local pos_x, pos_y = me:position()
  me:message("Current pos: " .. pos_x .. "," .. pos_y)

  -- 테이블로 위치 설정
  me:position({150, 200})

  -- 개별 좌표로 위치 설정
  me:position(100, 120)
  ```

---
### `front_position`
#### `front_position([step]:number)`

- **설명**:  
  호출된 객체(self)의 정면 위치를 반환합니다.
- **파라미터**:
  - **`step:number`** : 기본값 1, 현재 바라보는 방향에서 step만큼 떨어진 위치 계산 기본값: 1
- **반환값**:
  x, y (숫자, 숫자)
- **예제**:
  ```lua
  local fx, fy = me:front_position()
  me:message("Front pos: " .. fx .. "," .. fy)

  local fx2, fy2 = me:front_position(2)
  me:message("Two steps ahead: " .. fx2 .. "," .. fy2)
  ```

---
### `direction`
#### `direction([dir]:number)`

- **설명**:  
  호출된 객체(self)의 방향을 가져오거나 설정합니다.
- **파라미터**:
  - **`dir:number`** : DIRECTION enum 값(선택)
- **반환값**:
  getter: direction (정수); setter: 없음
- **예제**:
  ```lua
  local dir_val = me:direction()
  me:message("Current dir: " .. dir_val)

  me:direction(2)
  ```

---
### `chat`
#### `chat(message:string, [type]:number, [decorate]:boolean)`

- **설명**:  
  호출된 객체(self)이 채팅을 수행합니다. ITEM 타입인 경우 채팅하지 않습니다.
- **파라미터**:
  - **`message:string`** : 출력할 문자열
  - **`type:number`** : CHAT_TYPE enum 값(선택, 기본: CHAT_TYPE.NORMAL) 기본값: CHAT_TYPE.NORMAL
  - **`decorate:boolean`** : 장식 효과 적용 여부(선택, 기본: true) 기본값: true
- **반환값**:
  없음
- **예제**:
  ```lua
  me:chat("Hello, world!")
  me:chat("Hi there!", CHAT_TYPE.WHISPER, false)
  ```

---
### `buff`
#### `buff(spell_or_name:spell|string, seconds:number, [caster]:object)`

- **설명**:  
  호출된 객체(self)에 버프를 적용합니다.
- **파라미터**:
  - **`spell_or_name:spell|string`** : 버프 이름("무장" 또는 "보호") 또는 fb.model.spell userdata
  - **`seconds:number`** : 지속 시간(초)
  - **`caster:object`** : 시전자 객체(선택)
- **반환값**:
  버프 객체 또는 nil
- **예제**:
  ```lua
  -- 이름으로 버프 적용
  local buff_obj = me:buff("무장", 60, me)
  if buff_obj == nil then
      me:message("Failed to apply buff.")
  else
      me:message("Buff applied.")
  end

  -- 스펠 객체로 버프 적용
  local spell = spell2model("보호")
  local buff_obj = me:buff(spell, 30)
  if buff_obj then
      me:message("Protection buff applied.")
  end
  ```

---
### `unbuff`
#### `unbuff(name_or_buff_or_spell:string|buff|spell)`

- **설명**:  
  호출된 객체(self)에게서 버프를 제거합니다.
- **파라미터**:
  - **`name_or_buff_or_spell:string|buff|spell`** : 버프 이름("무장" 또는 "보호"), buff 객체 또는 fb.model.spell userdata
- **반환값**:
  불리언 (true 또는 false)
- **예제**:
  ```lua
  local removed = me:unbuff("무장")
  if removed then
      me:message("Buff removed.")
  else
      me:message("No such buff.")
  end
  ```

---
### `isbuff`
#### `isbuff(name_or_buff_or_spell1:string|buff|spell, [name_or_buff_or_spell2,...]:string|buff|spell)`

- **설명**:  
  호출된 객체(self)이 특정 버프를 가지고 있는지 검사합니다.
- **파라미터**:
  - **`name_or_buff_or_spell1:string|buff|spell`** : 검사할 버프1
  - **`name_or_buff_or_spell2,...:string|buff|spell`** : 검사할 추가 버프(선택)
- **반환값**:
  불리언
- **예제**:
  ```lua
  if me:isbuff("무장", "보호") then
      me:message("Has buff.")
  else
      me:message("No buff.")
  end
  ```

---
### `buffs`
#### `buffs()`

- **설명**:  
  호출된 객체(self)가 가진 모든 버프 객체를 반환합니다.
- **반환값**:
  버프 객체 목록 테이블
- **예제**:
  ```lua
  local all_buffs = me:buffs()
  for i = 1, #all_buffs do
      me:message("Buff: " .. tostring(all_buffs[i]))
  end
  ```

---
### `effect`
#### `effect(effect_id:number)`

- **설명**:  
  호출된 객체(self)에 시각적 효과를 발생시킵니다.
- **파라미터**:
  - **`effect_id:number`** : 효과 ID
- **반환값**:
  없음
- **예제**:
  ```lua
  me:effect(10)
  ```

---
### `map`
#### `map([map_ref]:map|map_model|number|string, [pos_table]:{x, y}, [x, y]:number, number)`

- **설명**:  
  호출된 객체(self)의 맵 이동 및 조회 기능을 제공합니다.
- **파라미터**:
  - **`map_ref:map|map_model|number|string`** : 맵 참조 (fb.game.map, fb.model.map, ID, 이름)
  - **`pos_table:{x, y}`** : 좌표 {x, y} 테이블(선택)
  - **`x, y:number, number`** : 개별 X, Y 좌표(선택)
- **반환값**:
  getter: 맵 객체 또는 nil; setter: 불리언
- **예제**:
  ```lua
  local current_map = me:map()
  if current_map == nil then
      me:message("No map.")
  else
      me:message("On map: " .. tostring(current_map))
  end

  local success = me:map("국내성")
  me:message("Move to map: " .. tostring(success))

  local success2 = me:map("부여성", {100, 150})
  me:message("Move to Buyeo: " .. tostring(success2))

  local some_map = name2map("국내성")
  local success3 = me:map(some_map, 200, 250)
  me:message("Move: " .. tostring(success3))
  ```

---
### `mkitem`
#### `mkitem(name:string)`

- **설명**:  
  호출된 객체(self) 위치에 아이템을 생성합니다.
- **파라미터**:
  - **`name:string`** : 아이템 이름("도토리", "토끼고기", "목도", "목검" 중 하나)
- **반환값**:
  아이템 객체 또는 nil
- **예제**:
  ```lua
  local new_item = me:mkitem("도토리")
  if new_item == nil then
      me:message("Failed to create item.")
  else
      me:message("Item created: " .. tostring(new_item))
  end
  ```

---
### `sight_in`
#### `sight_in([filter]:number)`

- **설명**:  
  호출된 객체(self)의 시야 범위 내에 있는 객체 목록을 반환합니다.
- **파라미터**:
  - **`filter:number`** : OBJECT_TYPE enum 값(선택, 기본: OBJECT_TYPE.UNKNOWN) 기본값: OBJECT_TYPE.UNKNOWN
- **반환값**:
  객체 목록 테이블
- **예제**:
  ```lua
  local nearby = me:sight_in(OBJECT_TYPE.CHARACTER)
  for i = 1, #nearby do
      me:message("Sight object: " .. tostring(nearby[i]))
  end
  ```

---
### `nears`
#### `nears([filter]:number, [points_table]:{{x, y}, ...}, [width, height]:number, number, [all]:boolean)`

- **설명**:  
  호출된 객체(self)의 가까운 영역에 있는 객체 목록을 반환합니다.
- **파라미터**:
  - **`filter:number`** : OBJECT_TYPE enum 값(선택, 기본: OBJECT_TYPE.UNKNOWN) 기본값: OBJECT_TYPE.UNKNOWN
  - **`points_table:{{x, y}, ...}`** : 특정 좌표 테이블(선택)
  - **`width, height:number, number`** : 사각형 범위 너비/높이(선택)
  - **`all:boolean`** : 중복 제거 여부(선택, 기본: true) 기본값: true
- **반환값**:
  객체 목록 테이블
- **예제**:
  ```lua
  local list1 = me:nears(OBJECT_TYPE.MONSTER)
  for i = 1, #list1 do
      me:message("Near monster: " .. tostring(list1[i]))
  end

  local pts = { {100, 100}, {200, 200} }
  local list2 = me:nears(OBJECT_TYPE.CHARACTER, pts, true)
  for i = 1, #list2 do
      me:message("Near at points: " .. tostring(list2[i]))
  end

  local list3 = me:nears(OBJECT_TYPE.CHARACTER, 50, 50, false)
  for i = 1, #list3 do
      me:message("Range search: " .. tostring(list3[i]))
  end
  ```

---
### `front`
#### `front(filter:number)`

- **설명**:  
  호출된 객체(self)의 정면에서 첫 번째로 만나는 객체를 반환합니다.
- **파라미터**:
  - **`filter:number`** : OBJECT_TYPE enum 값
- **반환값**:
  객체 또는 nil
- **예제**:
  ```lua
  local fobj = me:front(OBJECT_TYPE.NPC)
  if fobj == nil then
      me:message("No front NPC.")
  else
      me:message("Front NPC: " .. tostring(fobj))
  end
  ```

---
### `is`
#### `is(type:number)`

- **설명**:  
  호출된 객체(self)가 특정 타입인지 검사합니다.
- **파라미터**:
  - **`type:number`** : OBJECT_TYPE enum 값
- **반환값**:
  불리언
- **예제**:
  ```lua
  if me:is(OBJECT_TYPE.ITEM) then
      me:message("This is an item.")
  else
      me:message("Not an item.")
  end
  ```

---
### `thread`
#### `thread()`

- **설명**:  
  호출된 객체(self)에 할당된 스레드를 반환합니다.
- **반환값**:
  쓰레드 객체 또는 nil
- **예제**:
  ```lua
  local thr = me:thread()
  if thr == nil then
      me:message("No thread.")
  else
      me:message("Thread obtained.")
  end
  ```

---
### `ptr`
#### `ptr()`

- **설명**:  
  호출된 객체(self)의 포인터 주소를 정수로 반환합니다.
- **반환값**:
  정수
- **예제**:
  ```lua
  local address = me:ptr()
  me:message("Object ptr: " .. address)
  ```

---
### `near`
#### `near(other_object:object)`

- **설명**:  
  호출된 객체(self)와 other_object가 같은 맵 내에서 인접한지 검사합니다.
- **파라미터**:
  - **`other_object:object`** : 비교할 객체
- **반환값**:
  불리언
- **예제**:
  ```lua
  local some_char = name2char("운영자")
  if me:near(some_char) then
      me:message("Nearby.")
  else
      me:message("Not nearby.")
  end
  ```

---
### `hidden`
#### `hidden(obj:object)`

- **설명**:  
  obj가 나를 볼 수 있는 상태인지의 여부를 확인합니다.
- **파라미터**:
  - **`obj:object`** : 나를 볼 수 있는지 확인하는 상대방
- **반환값**:
  boolean
- **예제**:
  ```lua
  local ch1 = name2char("운영자")
  local ch1 = name2char("이용자")
  if ch1:hidden(ch2) then
      ch1:message("ch2 cannot see ch1")
  else
      ch1:message("ch2 can see ch1")
  end
  ```
