## Built-in Functions Documentation (Context)

이 문서는 스크립트에서 전역으로 사용할 수 있는 함수들을 설명합니다.

- [seed](#seed)
- [sleep](#sleep)
- [name2mob](#name2mob)
- [name2spell](#name2spell)
- [name2npc](#name2npc)
- [name2map](#name2map)
- [name2ch](#name2ch)
- [name2item](#name2item)
- [pursuit_sell](#pursuit_sell)
- [pursuit_sell_price](#pursuit_sell_price)
- [pursuit_sell_name](#pursuit_sell_name)
- [pursuit_buy](#pursuit_buy)
- [timer](#timer)
- [weather](#weather)
- [bright](#bright)
- [name_with](#name_with)
- [assert_korean](#assert_korean)
- [cp949](#cp949)
- [debug](#debug)
- [name2class](#name2class)
- [class2name](#class2name)
- [save](#save)
- [mknpc](#mknpc)
- [maps](#maps)
- [shutdown](#shutdown)
- [broadcast](#broadcast)
- [assert_alive](#assert_alive)

---
### `seed`
#### `seed()`

- **설명**:  
  무작위 시드를 생성하여 반환합니다.
- **반환값**:
  정수
- **예제**:
  ```lua
  local rand_seed = seed()
  me:message("Random seed: " .. rand_seed)
  ```

---
### `sleep`
#### `sleep(ms:number)`

- **설명**:  
  지정한 밀리초(ms)만큼 비동기적으로 대기합니다.
- **파라미터**:
  - **`ms:number`** : 대기할 시간(밀리초)
- **반환값**:
  없음
- **예제**:
  ```lua
  me:message("Start sleeping...")
  sleep(1000)
  me:message("Awake after 1 second")
  ```

---
### `name2mob`
#### `name2mob(name:string)`

- **설명**:  
  문자열로 주어진 몬스터 이름에 해당하는 몬스터 객체를 반환합니다.
- **파라미터**:
  - **`name:string`** : 몬스터 이름("다람쥐" 또는 "토끼")
- **반환값**:
  몬스터 객체 또는 nil
- **예제**:
  ```lua
  local mob_obj = name2mob("토끼")
  if mob_obj == nil then
      me:message("No such mob.")
  else
      me:message("Mob found: " .. tostring(mob_obj))
  end
  ```

---
### `name2spell`
#### `name2spell(name:string)`

- **설명**:  
  문자열로 주어진 스펠 이름에 해당하는 스펠 객체를 반환합니다.
- **파라미터**:
  - **`name:string`** : 스펠 이름("비영사천문" 또는 "누리의기원")
- **반환값**:
  스펠 객체 또는 nil
- **예제**:
  ```lua
  local spell_obj = name2spell("비영사천문")
  if spell_obj == nil then
      me:message("No such spell.")
  else
      me:message("Spell found: " .. tostring(spell_obj))
  end
  ```

---
### `name2npc`
#### `name2npc(name:string)`

- **설명**:  
  문자열로 주어진 NPC 이름에 해당하는 NPC 객체를 반환합니다.
- **파라미터**:
  - **`name:string`** : NPC 이름("낙랑")
- **반환값**:
  NPC 객체 또는 nil
- **예제**:
  ```lua
  local npc_obj = name2npc("낙랑")
  if npc_obj == nil then
      me:message("No such NPC.")
  else
      me:message("NPC found: " .. tostring(npc_obj))
  end
  ```

---
### `name2map`
#### `name2map(name:string)`

- **설명**:  
  문자열로 주어진 맵 이름에 해당하는 맵 객체를 반환합니다.
- **파라미터**:
  - **`name:string`** : 맵 이름("국내성" 또는 "부여성")
- **반환값**:
  맵 객체 또는 nil
- **예제**:
  ```lua
  local map_obj = name2map("국내성")
  if map_obj == nil then
      me:message("No such map.")
  else
      me:message("Map found: " .. tostring(map_obj))
  end
  ```

---
### `name2ch`
#### `name2ch(name:string)`

- **설명**:  
  문자열로 주어진 캐릭터 이름에 해당하는 캐릭터 객체를 반환합니다.
- **파라미터**:
  - **`name:string`** : 캐릭터 이름("운영자")
- **반환값**:
  캐릭터 객체 또는 nil
- **예제**:
  ```lua
  local ch_obj = name2ch("운영자")
  if ch_obj == nil then
      me:message("No such character.")
  else
      me:message("Character found: " .. tostring(ch_obj))
  end
  ```

---
### `name2item`
#### `name2item(name:string)`

- **설명**:  
  문자열로 주어진 아이템 이름에 해당하는 아이템 객체를 반환합니다.
- **파라미터**:
  - **`name:string`** : 아이템 이름("도토리", "토끼고기", "목도", "목검")
- **반환값**:
  아이템 객체 또는 nil
- **예제**:
  ```lua
  local item_obj = name2item("도토리")
  if item_obj == nil then
      me:message("No such item.")
  else
      me:message("Item found: " .. tostring(item_obj))
  end
  ```

---
### `pursuit_sell`
#### `pursuit_sell(pursuit:number)`

- **설명**:  
  특정 추적 그룹에 해당하는 판매 목록을 테이블로 반환합니다.
- **파라미터**:
  - **`pursuit:number`** : 추적 그룹 ID
- **반환값**:
  테이블 (각 항목: {아이템 객체, 가격})
- **예제**:
  ```lua
  local sell_list = pursuit_sell(1)
  for i = 1, #sell_list do
      local entry = sell_list[i]
      local item_obj = entry[1]
      local price = entry[2]
      me:message("Sell " .. tostring(item_obj) .. " at " .. price)
  end
  ```

---
### `pursuit_sell_price`
#### `pursuit_sell_price(pursuit:number, name:string)`

- **설명**:  
  특정 추적 그룹의 아이템 이름에 해당하는 판매 가격을 반환합니다.
- **파라미터**:
  - **`pursuit:number`** : 추적 그룹 ID
  - **`name:string`** : 아이템 이름("도토리")
- **반환값**:
  정수 (가격) 또는 없음
- **예제**:
  ```lua
  local price = pursuit_sell_price(1, "도토리")
  if price == nil then
      me:message("No price found.")
  else
      me:message("Price: " .. price)
  end
  ```

---
### `pursuit_sell_name`
#### `pursuit_sell_name(pursuit:number)`

- **설명**:  
  특정 추적 그룹의 판매 그룹 이름을 반환합니다.
- **파라미터**:
  - **`pursuit:number`** : 추적 그룹 ID
- **반환값**:
  문자열 (그룹 이름) 또는 없음
- **예제**:
  ```lua
  local group_name = pursuit_sell_name(1)
  if group_name == nil then
      me:message("No group name.")
  else
      me:message("Group: " .. group_name)
  end
  ```

---
### `pursuit_buy`
#### `pursuit_buy(pursuit:number)`

- **설명**:  
  특정 추적 그룹에 해당하는 구매 목록을 테이블로 반환합니다.
- **파라미터**:
  - **`pursuit:number`** : 추적 그룹 ID
- **반환값**:
  테이블 (각 항목: {아이템 객체, 가격})
- **예제**:
  ```lua
  local buy_list = pursuit_buy(1)
  for i = 1, #buy_list do
      local entry = buy_list[i]
      local item_obj = entry[1]
      local price = entry[2]
      me:message("Buy " .. tostring(item_obj) .. " at " .. price)
  end
  ```

---
### `timer`
#### `timer(value:number, [decrease]:boolean)`

- **설명**:  
  모든 캐릭터에 대해 지정한 값으로 타이머를 증가하거나 감소시킵니다. 감소 여부를 생략하면 증가합니다.
- **파라미터**:
  - **`value:number`** : 타이머 값
  - **`decrease:boolean`** : 감소 여부(선택) 기본값: false
- **반환값**:
  없음
- **예제**:
  ```lua
  timer(60)      -- 모든 캐릭터 타이머 60만큼 증가
  timer(30, true) -- 모든 캐릭터 타이머 30만큼 감소
  ```

---
### `weather`
#### `weather(value:number)`

- **설명**:  
  모든 캐릭터의 날씨를 지정한 타입으로 설정합니다.
- **파라미터**:
  - **`value:number`** : 날씨 타입(WEATHER_TYPE enum 값)
- **반환값**:
  없음
- **예제**:
  ```lua
  weather(WEATHER_TYPE_SUNNY)  -- 날씨를 SUNNY로 설정
  ```

---
### `bright`
#### `bright(value:number)`

- **설명**:  
  모든 캐릭터의 밝기를 지정한 값으로 설정합니다.
- **파라미터**:
  - **`value:number`** : 밝기 값
- **반환값**:
  없음
- **예제**:
  ```lua
  bright(50)  -- 밝기를 50으로 설정
  ```

---
### `name_with`
#### `name_with(name:string, [first]:string, [second]:string)`

- **설명**:  
  주어진 문자열 마지막 한글 음절의 종성 유무에 따라 적절한 접미사(기본: "을" 또는 "를")를 붙여 반환합니다.
- **파라미터**:
  - **`name:string`** : 기본 이름
  - **`first:string`** : 첫 번째 접미사(선택)
  - **`second:string`** : 두 번째 접미사(선택)
- **반환값**:
  문자열
- **예제**:
  ```lua
  local res1 = name_with("사과")         -- "사과를"
  me:message("Result: " .. res1)
  
  local res2 = name_with("책", "을", "를")
  me:message("Result: " .. res2)
  ```

---
### `assert_korean`
#### `assert_korean(text:string)`

- **설명**:  
  주어진 문자열이 모두 한글인지 검사하여 결과를 반환합니다.
- **파라미터**:
  - **`text:string`** : 검사할 문자열
- **반환값**:
  불리언
- **예제**:
  ```lua
  local ok = assert_korean("테스트")
  me:message("Is all Korean: " .. tostring(ok))
  ```

---
### `cp949`
#### `cp949(text:string)`

- **설명**:  
  주어진 문자열을 CP949 인코딩으로 변환하여 반환합니다.
- **파라미터**:
  - **`text:string`** : 변환할 문자열
- **반환값**:
  문자열
- **예제**:
  ```lua
  local converted = cp949("테스트")
  me:message("Converted: " .. converted)
  ```

---
### `debug`
#### `debug()`

- **설명**:  
  빌드가 디버그 모드인지 확인하여 true/false를 반환합니다.
- **반환값**:
  불리언
- **예제**:
  ```lua
  local is_debug = debug()
  me:message("Is debug build: " .. tostring(is_debug))
  ```

---
### `name2class`
#### `name2class(name:string)`

- **설명**:  
  문자열로 주어진 클래스 이름에 해당하는 클래스 ID와 승급 레벨을 반환합니다.
- **파라미터**:
  - **`name:string`** : 클래스 이름
- **반환값**:
  정수, 정수 (클래스 ID 및 승급 레벨)
- **예제**:
  ```lua
  local class_id, promo = name2class("전사")
  me:message("Class: " .. class_id .. ", Promotion: " .. promo)
  ```

---
### `class2name`
#### `class2name(cls:number, promotion:number)`

- **설명**:  
  클래스 ID와 승급 레벨로부터 클래스 이름을 반환합니다.
- **파라미터**:
  - **`cls:number`** : 클래스 ID (CLASS enum 값)
  - **`promotion:number`** : 승급 레벨
- **반환값**:
  문자열 또는 nil
- **예제**:
  ```lua
  local cls_name = class2name(CLASS_WARRIOR, 0)
  if cls_name == nil then
      me:message("No such class.")
  else
      me:message("Class name: " .. cls_name)
  end
  ```

---
### `save`
#### `save()`

- **설명**:  
  모든 캐릭터 데이터를 저장합니다.
- **반환값**:
  없음
- **예제**:
  ```lua
  save()
  ```

---
### `mknpc`
#### `mknpc(name:string, [map_ref]:string|map|map_model, [pos_table]:{x, y}, [x, y]:number, number, [direction]:number)`

- **설명**:  
  지정된 이름과 위치, 방향으로 NPC를 생성하여 반환합니다.
- **파라미터**:
  - **`name:string`** : NPC 모델 이름("낙랑")
  - **`map_ref:string|map|map_model`** : 맵 참조 (이름 또는 객체, 선택)
  - **`pos_table:{x, y}`** : 좌표 {x, y} 테이블(선택)
  - **`x, y:number, number`** : 개별 X, Y 좌표(선택)
  - **`direction:number`** : 방향 (DIRECTION enum 값, 선택, 기본: DIRECTION_BOTTOM) 기본값: DIRECTION_BOTTOM
- **반환값**:
  NPC 객체 또는 nil
- **예제**:
  ```lua
  local npc1 = mknpc("낙랑", "국내성")
  me:message("NPC created: " .. tostring(npc1))
  
  local map_obj = name2map("부여성")
  local npc2 = mknpc("낙랑", map_obj, {100, 150}, DIRECTION_RIGHT)
  me:message("NPC created: " .. tostring(npc2))
  ```

---
### `maps`
#### `maps()`

- **설명**:  
  모든 맵 객체를 테이블로 반환합니다.
- **반환값**:
  맵 객체 목록 테이블
- **예제**:
  ```lua
  local all_maps = maps()
  for i = 1, #all_maps do
      me:message("Map: " .. tostring(all_maps[i]))
  end
  ```

---
### `shutdown`
#### `shutdown()`

- **설명**:  
  서버를 종료하도록 요청합니다.
- **반환값**:
  없음
- **예제**:
  ```lua
  shutdown()
  ```

---
### `broadcast`
#### `broadcast(text:string, [type]:number, [broad_type]:number)`

- **설명**:  
  서버 전역 또는 월드 방송을 수행합니다.
- **파라미터**:
  - **`text:string`** : 방송할 메시지
  - **`type:number`** : MESSAGE_TYPE enum 값(선택, 기본: MESSAGE_TYPE_STATE) 기본값: MESSAGE_TYPE_STATE
  - **`broad_type:number`** : BROADCAST_TYPE enum 값(선택, 기본: BROADCAST_TYPE_GLOBAL) 기본값: BROADCAST_TYPE_GLOBAL
- **반환값**:
  없음
- **예제**:
  ```lua
  broadcast("Server restart in 5 minutes.")
  broadcast("Hello world!", MESSAGE_TYPE_GENERAL, BROADCAST_TYPE_WORLD)
  ```

---
### `assert_alive`
#### `assert_alive(obj:object)`

- **설명**:  
  주어진 객체가 살아있는 상태인지 검사하여 결과를 반환합니다.
- **파라미터**:
  - **`obj:object`** : 검사할 객체
- **반환값**:
  불리언
- **예제**:
  ```lua
  local is_alive = assert_alive(name2ch("운영자"))
  me:message("Is alive: " .. tostring(is_alive))
  ```
