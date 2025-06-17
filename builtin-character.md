# Built-in Functions Documentation (Character)

이 문서는 캐릭터 타입의 객체가 사용할 수 있는 함수들을 설명합니다.

## Table of Contents
- [기본 정보 관련 함수](#basic-info-functions)
  - [look](#look)
  - [color](#color)
  - [sex](#sex)
  - [birthday](#birthday)
  - [active](#active)
  - [title](#title)
- [스탯 관련 함수](#stat-functions)
  - [level](#level)
  - [exp](#exp)
  - [base_hp](#base_hp)
  - [base_mp](#base_mp)
  - [base_str](#base_str)
  - [base_dex](#base_dex)
  - [base_int](#base_int)
  - [base_dam](#base_dam)
  - [base_hit](#base_hit)
- [아이템 관련 함수](#item-functions)
  - [item](#item)
  - [items](#items)
  - [equipments](#equipments)
  - [dropitem](#dropitem)
  - [mkitem](#mkitem)
  - [rmitem](#rmitem)
  - [weapon](#weapon)
  - [weapon_damage](#weapon_damage)
  - [armor_color](#armor_color)
- [상태 및 외형 관련 함수](#state-functions)
  - [state](#state)
  - [assert_state](#assert_state)
  - [disguise](#disguise)
  - [super_hide](#super_hide)
- [클래스 및 승급 관련 함수](#class-functions)
  - [class](#class)
  - [promotion](#promotion)
- [저장소 관련 함수](#storage-functions)
  - [deposited_money](#deposited_money)
  - [stored_item](#stored_item)
  - [store_item](#store_item)
  - [retrieve_item](#retrieve_item)
- [그룹 및 클랜 관련 함수](#group-clan-functions)
  - [group](#group)
  - [create_group](#create_group)
  - [clan](#clan)
  - [create_clan](#create_clan)
  - [destroy_clan](#destroy_clan)
- [업적 관련 함수](#achievement-functions)
  - [achievements](#achievements)
  - [achievement](#achievement)
  - [push_achievement](#push_achievement)
  - [erase_achievement](#erase_achievement)
- [커뮤니케이션 관련 함수](#communication-functions)
  - [whisper](#whisper)
  - [send_mail](#send_mail)
  - [dialog](#dialog)
  - [list](#list)
  - [input](#input)
  - [menu](#menu)
- [게임 시스템 관련 함수](#system-functions)
  - [nation](#nation)
  - [gain](#gain)
  - [detect](#detect)
  - [world](#world)
  - [script](#script)
  - [ad](#ad)
  - [web](#web)
  - [slot](#slot)
- [몹 관련 함수](#mob-functions)
  - [spawn_mob](#spawn_mob)
  - [spawned_mobs](#spawned_mobs)
  - [creature](#creature)
  - [teleport](#teleport)
  - [summon](#summon)
- [마법 관련 함수](#spell-functions)
  - [mkspell](#mkspell)
  - [rmspell](#rmspell)


---

### `look`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 현재 외형 ID를 반환합니다하거나 `value:number`를 전달하면, 캐릭터의 외형을 해당 ID로 변경합니다.

#### `look()`
- **설명**:  
  인자가 없을 때, 캐릭터의 현재 외형 ID를 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 외형 ID를 가져와 출력
  local current_look = me:look()
  me:message("Current look ID: " .. current_look)
  ```

#### `look(value:number)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터의 외형을 해당 ID로 변경합니다
- **파라미터**:
  - **`value:number`**: 설정할 외형 ID.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 외형을 ID 45로 변경
  me:look(45)
  me:message("Changed look to 45")
  ```

---

### `color`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 컬러(색상) 값을 반환합니다하거나 `value:number`를 전달하면, 캐릭터의 컬러를 해당 값으로 설정합니다.

#### `color()`
- **설명**:  
  인자가 없을 때, 캐릭터의 컬러(색상) 값을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 컬러 값을 출력
  local current_color = me:color()
  me:message("Current color: " .. current_color)
  ```

#### `color(value:number)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터의 컬러를 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 컬러 값 (0~255 범위).
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 컬러를 128로 변경
  me:color(128)
  me:message("Changed color to 128")
  ```

---

### `sex`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 성별을 `SEX_MAN`(남성) 또는 `SEX_WOMAN`(여성)으로 반환합니다하거나 `value`에 `SEX_MAN` 또는 `SEX_WOMAN`을 전달하면, 캐릭터의 성별을 해당 값으로 설정합니다.

#### `sex()`
- **설명**:  
  인자가 없을 때, 캐릭터의 성별을 `SEX_MAN`(남성) 또는 `SEX_WOMAN`(여성)으로 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 성별 출력
  local current_sex = me:sex()
  me:message("Current sex: " .. current_sex)  -- 0 또는 1
  ```

#### `sex(value:SEX_MAN|SEX_WOMAN)`
- **설명**:  
  `value`에 `SEX_MAN` 또는 `SEX_WOMAN`을 전달하면, 캐릭터의 성별을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:SEX_MAN|SEX_WOMAN`**: 설정할 성별.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 성별을 여성으로 변경
  me:sex(SEX_WOMAN)
  me:message("Changed sex to WOMAN")
  ```

---

### `money`
  호출된 객체(self)의 인자가 없을 때, 캐릭터가 보유한 금전을 반환합니다하거나 `value:number`를 전달하면, 캐릭터의 금전을 해당 값으로 설정합니다.

#### `money()`
- **설명**:  
  인자가 없을 때, 캐릭터가 보유한 금전을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 금전 출력
  local current_money = me:money()
  me:message("Current money: " .. current_money)
  ```

#### `money(value:number)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터의 금전을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 금전 (부호 없는 32비트 정수).
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 금전을 10000으로 설정
  me:money(10000)
  me:message("Set money to 10000")
  ```

---

### `exp`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 현재 경험치를 반환합니다하거나 `value:number`를 전달하면, 캐릭터의 경험치를 해당 값으로 설정합니다.

#### `exp()`
- **설명**:  
  인자가 없을 때, 캐릭터의 현재 경험치를 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 경험치 출력
  local current_exp = me:exp()
  me:message("Current exp: " .. current_exp)
  ```

#### `exp(value:number)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터의 경험치를 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 경험치 (부호 없는 32비트 정수).
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 경험치를 5000으로 설정
  me:exp(5000)
  me:message("Set exp to 5000")
  ```

---

### `item`
  
  두 가지 기능이 있습니다.  
  1. 인벤토리에서 아이템 획득  
  2. 다이얼로그를 통해 아이템 선택

#### `item(target)`

- **설명**:  
  `target`에 정수(ID), 문자열(이름), 혹은 아이템 모델 객체(`fb.game.item` 또는 `fb.model.item`)를 전달하면, 인벤토리에서 해당 아이템을 반환합니다. 아이템이 없으면 `nil`을 반환합니다.
- **파라미터**:  
  - **`target`**:  
    - **`index:number`**: 인벤토리 슬롯 번호 (1 기반)  
    - **`name:string`**: 아이템 이름  
    - **`item_obj:fb.game.item|fb.model.item`**: 아이템 모델 객체  
- **반환값**:  
  - **`item_obj`** 또는 `nil`
- **예제**:
  ```lua
  -- 인벤토리에서 ID=100인 아이템 획득
  local itm = me:item(100)
  if itm ~= nil then
    me:message("Got item: " .. itm:name())
  else
    me:message("Item not found")
  end
  ```

#### `item(target, message:string, options:table)`

- **설명**:  
  NPC/몬스터(`object_obj`) 다이얼로그 모드입니다.  
  - `target`에 오브젝트 모델 객체를 전달합니다.  
  - `message`: 다이얼로그에 출력할 메시지  
  - `options`: `{ {item_model_or_name, count}, ... }` 형태 테이블  
  호출 후 사용자 선택 결과(인덱스)를 반환하고, 선택하지 않거나 취소 시 `nil`을 반환합니다.
- **파라미터**:  
  - **`target:fb.game.object|fb.model.object`**: NPC/몬스터 모델 객체  
  - **`message:string`**: 다이얼로그에 표시할 메시지  
  - **`options:table`**: `{ {아이템모델_or_이름, 개수}, ... }`  
- **반환값**:  
  - **`number`**: 사용자 선택 인덱스 (1 기반) 또는 `nil`
- **예제**:
  ```lua
  local options = { {"도토리", 1}, {"토끼고기", 2} }
  local choice = me:item(npc_obj, "Which potion do you want?", options)
  if choice ~= nil then
    me:message("선택된 아이템 인덱스: " .. choice)
  else
    me:message("취소되었습니다.")
  end
  ```
---

### `items`
#### `items()`

- **설명**:  
  캐릭터의 인벤토리에 있는 모든 아이템을 테이블 형태로 반환합니다. 인덱스는 1부터 시작하며, 해당 슬롯에 아이템이 없으면 엔트리가 없습니다.  

- **파라미터**: 없음  

- **반환값**:  
  - **`table`**: `{ [index] = item_obj, ... }` 형태.  

- **예제**:  
  ```lua
  local inv = me:items()
  for idx, it in pairs(inv) do
      me:message("Slot " .. idx .. " has item: " .. it:name())
  end
  ```
---

### `equipments`
#### `equipments()`

- **설명**:  
  캐릭터가 장착 중인 모든 장비를 테이블 형태로 반환합니다. 인덱스는 `EQUIPMENT_PARTS` enum 값을 사용합니다. 장착이 없으면 해당 파트는 없습니다.  

- **파라미터**: 없음  

- **반환값**:  
  - **`table`**: `{ [part] = item_obj, ... }`. `part`는 `EQUIPMENT_PARTS` enum (`WEAPON`, `ARMOR` 등)입니다.  

- **예제**:  
  ```lua
  local eqs = me:equipments()
  for part, it in pairs(eqs) do
      me:message("Part " .. part .. " equipped with: " .. it:name())
  end
  ```
---

### `dropitem`
#### `dropitem(index:number, [drop_all:boolean])`

- **설명**:  
  인벤토리의 슬롯 `index`(1 기반)에서 아이템을 떨어뜨립니다.  
  - `drop_all`이 `true`일 경우, 해당 슬롯의 아이템을 전부 떨어뜨립니다.  
  - 생략 또는 `false`일 경우, 한 개만 떨어뜨립니다.  

- **파라미터**:  
  - **`index:number`**: 떨어뜨릴 슬롯 번호 (1 기반).  
  - **`drop_all:boolean`**: 전체 스택을 떨어뜨릴지 여부.  

- **반환값**:  
  - **`item_obj`**: 떨어진 아이템 객체.  
  - 아이템이 없으면 **`nil`**.  

- **예제**:  
  ```lua
  -- 슬롯 2에서 한 개만 떨어뜨리기
  local dropped = me:dropitem(2)
  if dropped == nil then
      me:message("Nothing dropped from slot 2")
  else
      me:message("Dropped item: " .. dropped:name())
  end

  -- 슬롯 3에서 전부 떨어뜨리기
  local dropped_all = me:dropitem(3, true)
  if dropped_all == nil then
      me:message("Nothing dropped from slot 3")
  else
      me:message("Dropped all items from slot 3")
  end
  ```
---

### `mkitem`
#### `mkitem(name:string, [count:number], [store:boolean])`

- **설명**:  
  아이템 모델 `name:string`을 현재 위치한 좌표에 `count`만큼 생성합니다.  
  - `store`가 `true`(기본값)일 경우, 생성된 아이템을 인벤토리에 넣습니다.  
  - `store`가 `false`일 경우, 아이템은 인벤토리에 들어가지 않고 현재 위치 좌표에 생성됩니다.  

- **파라미터**:  
  - **`name:string`**: 생성할 아이템 모델 이름.  
  - **`count:number`**: 생성할 개수.  
  - **`store:boolean`**: 인벤토리에 저장할지 여부.  

- **반환값**:  
  - **`item_obj`**: 생성된 아이템 객체.  
  - 생성 실패 시 **`nil`**.  

- **예제**:  
  ```lua
  -- 도토리 5개를 인벤토리에 생성
  local new_it = me:mkitem("도토리", 5)
  if new_it == nil then
      me:message("Failed to create 도토리")
  else
      me:message("Created 도토리 x5: " .. new_it:name())
  end

  -- 토끼고기 3개를 인벤토리에 저장하지 않고 현재 위치에 생성
  local temp_it = me:mkitem("토끼고기", 3, false)
  if temp_it == nil then
      me:message("Failed to create 토끼고기")
  else
      me:message("Created 토끼고기 x3 at position")
  end
  ```
---

### `rmitem`
#### `rmitem(item_ref|model_ref|string|index:number, [count:number], [delete_type:ITEM_DELETE_TYPE])`

- **설명**:  
  인벤토리에서 아이템을 제거(파괴)합니다.  
  1. **`item_ref:fb.game.item`**: 아이템 객체 전달 시 해당 객체를 제거합니다.  
  2. **`model_ref:fb.model.item`**: 모델 객체 전달 시 해당 모델 아이템을 제거합니다.  
  3. **`string`**: 아이템 이름 전달 시 해당 모델 이름의 아이템을 제거합니다.  
  4. **`index:number`**: 슬롯 번호(1 기반) 전달 시 해당 슬롯 아이템을 제거합니다.  

  `count`를 지정하면 해당 개수만큼 제거합니다.  
  `delete_type`를 지정하면, `ITEM_DELETE_TYPE_REMOVED`, `DROP`, `EAT` 등 제거 방식을 결정합니다.  

- **파라미터**:  
  - **`item_ref:fb.game.item`**, **`model_ref:fb.model.item`**, **`name:string`**, **`index:number`**: 제거할 아이템 식별자.  
  - **`count:number`**: 제거할 개수.  
  - **`delete_type:ITEM_DELETE_TYPE`**: 제거 방식.  

- **반환값**:  
  - 없음 (항상 `nil`, 내부 예외 무시).  

- **예제**:  
  ```lua
  -- 슬롯 4의 아이템 한 개 제거
  me:rmitem(4)

  -- "목도" 아이템 2개 제거
  me:rmitem("목도", 2)

  -- 특정 아이템 객체 제거
  local inv = me:items()
  local it_obj = inv[1]
  if it_obj ~= nil then
      me:rmitem(it_obj, 1, ITEM_DELETE_TYPE_DESTROY)
      me:message("Destroyed item: " .. it_obj:name())
  end
  ```
---

### `state`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 현재 상태(`STATE`)를 반환합니다하거나 `value:STATE`를 전달하면, 캐릭터의 상태를 해당 값으로 설정합니다.

#### `state()`
- **설명**:  
  인자가 없을 때, 캐릭터의 현재 상태(`STATE`)를 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 상태 출력
  local st = me:state()
  me:message("Current state: " .. st)
  ```

#### `state(value:STATE)`
- **설명**:  
  `value:STATE`를 전달하면, 캐릭터의 상태를 해당 값으로 설정합니다
- **파라미터**:
  - **`value:STATE`**: 설정할 상태. (예: `STATE_NORMAL(0)`, `STATE_GHOST(1)`, `STATE_TRANSLUCENCY` 등)
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 상태를 투명(STATE_TRANSLUCENCY)으로 변경
  me:state(STATE_TRANSLUCENCY)
  me:message("Changed state to TRANSLUCENCY")
  ```

---

### `disguise`
  호출된 객체(self)의 인자가 없이나 `nil`이 아닌 다른 값을 주지 않은 상태로 호출 시, 캐릭터가 변신 중이면 변신된 모델 ID를 반환하고, 아니면 `nil`을 반환합니다하거나 `value:number`를 전달하면, 캐릭터를 해당 모델 ID로 변신시킵니다.

#### `disguise()`
- **설명**:  
  인자가 없이나 `nil`이 아닌 다른 값을 주지 않은 상태로 호출 시, 캐릭터가 변신 중이면 변신된 모델 ID를 반환하고, 아니면 `nil`을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 변신 상태 확인
  local dv = me:disguise()
  if dv == nil then
      me:message("Not disguised")
  else
      me:message("Disguised as model ID: " .. dv)
  end
  ```

#### `disguise(value:number|nil)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터를 해당 모델 ID로 변신시킵니다
- **파라미터**:
  - **`value:number`**: 설정할 변신 모델 ID.
  - **`value:nil`**: 변신 해제.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 모델 ID 102로 변신
  me:disguise(102)
  me:message("Disguised as model 102")
  ```

---

### `class`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 직업(`CLASS`)을 반환합니다하거나 `value:CLASS`를 전달하면, 캐릭터의 직업을 해당 값으로 설정합니다.

#### `class()`
- **설명**:  
  인자가 없을 때, 캐릭터의 직업(`CLASS`)을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 직업 출력
  local cls = me:class()
  me:message("Current class: " .. cls)
  ```

#### `class(value:CLASS)`
- **설명**:  
  `value:CLASS`를 전달하면, 캐릭터의 직업을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:CLASS`**: 설정할 직업. (`CLASS_WARRIOR(1)`, `CLASS_MAGE(3)` 등)
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 직업을 마법사(MAGE)로 변경
  me:class(CLASS_MAGE)
  me:message("Changed class to MAGE")
  ```

---

### `promotion`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 현재 승급(전직) 상태 값을 반환합니다하거나 `value:number`를 전달하면, 캐릭터의 승급 상태를 해당 값으로 변경합니다.

#### `promotion()`
- **설명**:  
  인자가 없을 때, 캐릭터의 현재 승급(전직) 상태 값을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 승급 상태 출력
  local promo = me:promotion()
  me:message("Current promotion: " .. promo)
  ```

#### `promotion(value:number)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터의 승급 상태를 해당 값으로 변경합니다
- **파라미터**:
  - **`value:number`**: 설정할 승급 상태.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 승급 상태를 2로 변경
  me:promotion(2)
  me:message("Changed promotion to 2")
  ```

---

### `level`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 현재 레벨을 반환합니다하거나 `value:number`를 전달하면, 캐릭터의 레벨을 해당 값으로 설정합니다(0~255 범위).

#### `level()`
- **설명**:  
  인자가 없을 때, 캐릭터의 현재 레벨을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 레벨 출력
  local lv = me:level()
  me:message("Current level: " .. lv)
  ```

#### `level(value:number)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터의 레벨을 해당 값으로 설정합니다(0~255 범위)
- **파라미터**:
  - **`value:number`**: 설정할 레벨 (0~255).
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 레벨을 50으로 설정
  me:level(50)
  me:message("Set level to 50")
  ```

---

### `assert_state`
#### `assert_state(states...)`

- **설명**:  
  인자로 전달된 여러 `STATE` 값을 확인하여, 캐릭터가 모두 해당 상태를 만족하는지 검사합니다. 만족하지 않으면 예외 메시지를 문자열로 반환합니다.  

- **파라미터**:  
  - **`states...`**: 여러 개의 `STATE` 값 (`STATE_GHOST`, `STATE_RIDING` 등).  

- **반환값**:  
  - **`string`**: 예외 발생 시 예외 메시지.  
  - 조건 만족 시 `nil`.  

- **예제**:  
  ```lua
  local error = me:assert_state(STATE_GHOST, STATE_RIDING)
  if error ~= nil then
      me:message(error)
      return false
  end
  ```
---

### `deposited_money`
  호출된 객체(self)의 인자가 없을 때, 캐릭터가 은행에 예치한 금전을 반환합니다하거나 `value:number`를 전달하면, 은행 예치 금전을 해당 값으로 설정합니다.

#### `deposited_money()`
- **설명**:  
  인자가 없을 때, 캐릭터가 은행에 예치한 금전을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제: 현재 은행 예치 금전 출력
  local dep = me:deposited_money()
  me:message("Deposited money: " .. dep)
  ```

#### `deposited_money(value:number)`
- **설명**:  
  `value:number`를 전달하면, 은행 예치 금전을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 예치 금전.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제: 예치 금전을 20000으로 변경
  me:deposited_money(20000)
  me:message("Set deposited money to 20000")
  ```

---

### `stored_item`
  은행에 보관된 아이템을 조회하는 네 가지 모드를 제공합니다.

#### `stored_item()`

- **설명**:  
  인자 없이 호출 시, 은행에 보관된 모든 아이템을 배열 형태로 반환합니다.
- **파라미터**: 없음
- **반환값**:  
  - **`table`** `{ [1]=item1, [2]=item2, … }`
- **예제**:
  ```lua
  -- 은행에 보관된 모든 아이템 가져오기
  local items = me:stored_item()
  for i, it in ipairs(items) do
    me:message("Stored item #" .. i .. ": " .. it:name())
  end
  ```

#### `stored_item(index:number)`

- **설명**:  
  은행 보관 아이템 중, 0 기반 인덱스(`index`)에 해당하는 아이템을 반환하거나 `nil`을 반환합니다.
- **파라미터**:  
  - **`index:number`**: 0 기반 인덱스
- **반환값**:  
  - **`item_obj`** 또는 `nil`
- **예제**:
  ```lua
  -- 인덱스 0의 아이템 조회
  local itm0 = me:stored_item(0)
  if itm0 ~= nil then
    me:message("Stored item at index 0: " .. itm0:name())
  else
    me:message("No item at index 0")
  end
  ```

#### `stored_item(name:string)`

- **설명**:  
  은행 보관 아이템 중, 이름이 `name`인 아이템을 반환하거나 `nil`을 반환합니다.
- **파라미터**:  
  - **`name:string`**: 아이템 이름
- **반환값**:  
  - **`item_obj`** 또는 `nil`
- **예제**:
  ```lua
  -- 이름으로 아이템 조회
  local itm_name = me:stored_item("Iron Sword")
  if itm_name ~= nil then
    me:message("Found stored Iron Sword")
  else
    me:message("No Iron Sword in storage")
  end
  ```

#### `stored_item(item_obj:fb.game.item)`

- **설명**:  
  전달된 `fb.game.item` 객체와 동일 모델의 은행 보관 아이템을 반환하거나 `nil`을 반환합니다.
- **파라미터**:  
  - **`item_obj:fb.game.item`**: 조회할 아이템 객체
- **반환값**:  
  - **`item_obj`** 또는 `nil`
- **예제**:
  ```lua
  -- 객체로 조회
  local itm_ref = some_item_obj
  local itm_found = me:stored_item(itm_ref)
  if itm_found ~= nil then
    me:message("Stored item found for given object")
  else
    me:message("No matching item found in storage")
  end
  ```
---

### `store_item`
#### `store_item(item_obj:fb.game.item, [count:number])`

- **설명**:  
  인벤토리에 있는 `item_obj`를 은행에 보관합니다.  
  - `count` 지정 시, 해당 개수만큼 보관합니다.  

- **파라미터**:  
  - **`item_obj:fb.game.item`**: 보관할 인벤토리 아이템 객체.  
  - **`count:number`**: 보관할 개수.  

- **반환값**:  
  - **`boolean`**: 보관 성공 여부 (`true` 또는 `false`).  

- **예제**:  
  ```lua
  -- 첫 번째 인벤토리 아이템을 은행에 보관 (1개)
  local inv = me:items()
  local it = inv[1]
  if it ~= nil then
      local ok = me:store_item(it, 1)
      if ok then
          me:message("Stored 1 item to bank")
      else
          me:message("Failed to store item")
      end
  end
  ```
---

### `retrieve_item`
#### `retrieve_item(item_obj:fb.game.item, [count:number])`

- **설명**:  
  은행에 보관된 `item_obj`를 인벤토리로 되찾아옵니다.  
  - `count` 지정 시, 해당 개수만큼 되찾아옵니다.  

- **파라미터**:  
  - **`item_obj:fb.game.item`**: 은행 보관 아이템 객체.  
  - **`count:number`**: 되찾아올 개수.  

- **반환값**:  
  - **`item_obj`**: 되찾아온 새 아이템 객체.  
  - 없으면 **`nil`**.  

- **예제**:  
  ```lua
  -- 은행 보관 창에서 첫 번째 아이템을 되찾아오기
  local stored = me:stored_item()
  local sit = stored[1]
  if sit ~= nil then
      local ret = me:retrieve_item(sit, 1)
      if ret ~= nil then
          me:message("Retrieved item: " .. ret:name())
      else
          me:message("Failed to retrieve item")
      end
  end
  ```
---

### `group`
#### `group(name:string)`

- **설명**:  
  `name:string`에 해당하는 유저와 그룹을 생성하거나, 초대하거나, 추방합니다.  
  - 캐릭터가 그룹에 속해 있지 않으면 `create_group` 역할: 그룹 생성 후 `true` 반환.  
  - 캐릭터가 그룹에 속해 있으면,  
    - `name`이 현재 그룹원에 없으면 `초대`(`true` 반환),  
    - `name`이 그룹원에 있으면 `추방`(`true` 반환).  
  - 실패 시 `false` 반환.  

- **파라미터**:  
  - **`name:string`**: 유저 이름 (초대하거나, 생성하거나, 추방 대상).  

- **반환값**:  
  - **`boolean`**: 성공 시 `true`, 실패 시 `false`.  

- **예제**:  
  ```lua
  if group == nil then
      if me:create_group(name) then
          me:dialog(npc, "Group has been created.")
      end
  else
      local found = nil
      for _, member in pairs(group:members()) do
          if member == name then
              found = member
              break
          end
      end

      if me:create_group(name) then
          if found == nil then
              me:dialog(npc, "Member invited to the group.")
          else
              me:dialog(npc, "Member removed from the group.")
          end
      else
          me:dialog(npc, "Could not invite to the group.")
      end
  end
  ```
---

### `create_group`
#### `create_group(name:string)`  

- **설명**:  
  `name:string`에 해당하는 유저와 새로운 그룹을 생성하거나, 기존 그룹에 초대하거나, 추방합니다.  
  내부 로직은 위 `group` 함수 예제 참조.  

- **파라미터**:  
  - **`name:string`**: 유저 이름.  

- **반환값**:  
  - **`boolean`**: 성공 시 `true`, 실패 시 `false`.  

- **예제**:  
  ```lua
  -- Group creation or invitation/expulsion logic is handled by the `group` function.
  ```
---

### `clan`
#### `clan()`

- **설명**:  
  캐릭터가 현재 속한 문파(클랜) 객체를 반환합니다.  
  - 문파에 속해 있지 않으면 `nil`을 반환합니다.

- **파라미터**: 없음

- **반환값**:  
  - **`fb.game.clan | nil`**: 현재 캐릭터의 문파 객체 또는 문파가 없을 때 `nil`.

- **예제**:
  ```lua
  -- 문파가 있는지 확인
  local my_clan = me:clan()
  if my_clan == nil then
      me:message("You are not in a clan")
  else
      me:message("Your clan: " .. my_clan:name())
  end
  ```
---

### `create_clan`
#### `create_clan(name:string)`

- **설명**:  
  새로운 문파를 생성하거나, 이미 문파에 속해 있으면 문파에 다른 유저를 초대하거나 추방합니다.  
  - 캐릭터가 문파에 속해 있지 않으면, `name`을 새 문파 이름으로 문파를 생성합니다.  
  - 캐릭터가 문파에 이미 속해 있으면,  
    - `name`이 현재 그룹원에 없으면 해당 유저를 초대합니다.  
    - `name`이 현재 그룹원에 있으면 해당 유저를 문파에서 추방합니다.

- **파라미터**:  
  - **`name:string`**: 생성하거나 초대/추방할 대상의 이름.

- **반환값**:  
  - **`string | nil`**:  
    - 실패 시 오류 메시지.  
    - 성공 시 `nil`.

- **예제**:
  ```lua
  -- 아직 문파가 없을 때: 새 문파 생성
  local error = me:create_clan("Iron_Legion")
  if error ~= nil then
      me:dialog(npc, error)
  else
      me:dialog(npc, "Clan created: Iron_Legion")
  end

  -- 이미 문파에 속해 있을 때: 유저 초대 또는 추방
  local error2 = me:create_clan("Archer123")
  if error2 ~= nil then
      me:dialog(npc, error2)
  else
      me:dialog(npc, "Processed invitation/expulsion for Archer123")
  end
  ```
---

### `destroy_clan`
#### `destroy_clan()`

- **설명**:  
  캐릭터가 속한 문파를 해체합니다.  
  - 문파장이 아닐 때 또는 다른 오류가 발생하면 오류 메시지를 반환합니다.

- **파라미터**: 없음

- **반환값**:  
  - **`string | nil`**:  
    - 실패 시 오류 메시지.  
    - 성공 시 `nil`.

- **예제**:
  ```lua
  local error = me:destroy_clan()
  if error ~= nil then
      me:message(error)
  else
      me:message("Clan successfully disbanded")
  end
  ```
---

### `achievements`
#### `achievements()`

- **설명**:  
  캐릭터의 발자취(기록) 객체들을 테이블 형태로 반환합니다.  

- **파라미터**: 없음  

- **반환값**:  
  - **`table`**: `{ [1]=achievement1, [2]=achievement2, … }`.  

- **예제**:  
  ```lua
  local trs = me:achievements()
  for i, t in ipairs(trs) do
      me:message("Achievement[" .. i .. "] ID: " .. t:id())
  end
  ```
---

### `achievement`
#### `achievement(index:number)`

- **설명**:  
  캐릭터의 발자취 목록 중 `index`(1 기반)에 해당하는 객체를 반환합니다.  

- **파라미터**:  
  - **`index:number`**: 1 기반 인덱스.  

- **반환값**:  
  - **`achievement_obj`**: 해당 인덱스의 발자취 객체.  
  - 없으면 **`nil`**.  

- **예제**:  
  ```lua
  local t1 = me:achievement(1)
  if t1 == nil then
      me:message("No achievement at index 1")
  else
      me:message("Achievement 1 ID: " .. t1:id())
  end
  ```
---

### `push_achievement`
#### `push_achievement(achievement_id_or_obj, [text:string])`

- **설명**:  
  캐릭터의 발자취 목록에 새로운 발자취를 추가합니다.  
  1. **`achievement_id:number`**: `ctx.model.achievement`에서 유효한 ID를 전달하면, 해당 모델을 사용하여 발자취 추가.  
  2. **`achievement_obj:fb.game.achievement`**: 이미 생성된 발자취 객체를 전달하면, 해당 객체를 추가.  
  3. `text:string`을 지정하면, 해당 문자열을 발자취 설명에 추가합니다.  

- **파라미터**:  
  - **`achievement_id:number`** | **`achievement_obj:fb.game.achievement`**: 추가할 발자취 모델 혹은 객체.  
  - **`text:string`**: 발자취 설명 문자열.  

- **반환값**:  
  - **`achievement_obj`**: 추가된 새 발자취 객체.  
  - 중복되거나 유효하지 않으면 **`nil`**.  

- **예제**:  
  ```lua
  -- ID로 발자취 추가
  local new_tr = me:push_achievement(5, "Found secret route")
  if new_tr ~= nil then
      me:message("Pushed achievement ID 5")
  end

  -- 이미 생성된 발자취 객체 추가
  local existing = me:achievement(1)
  if existing ~= nil then
      local t2 = me:push_achievement(existing, "Updated achievement")
      if t2 ~= nil then
          me:message("Pushed existing achievement")
      end
  end
  ```
---

### `erase_achievement`
#### `erase_achievement(index:number)`

- **설명**:  
  캐릭터의 `index`(1 기반)에 해당하는 발자취를 삭제합니다.  

- **파라미터**:  
  - **`index:number`**: 1 기반 인덱스.  

- **반환값**:  
  - **`boolean`**: 삭제 성공 시 `true`, 실패 시 `false`.  

- **예제**:  
  ```lua
  local ok = me:erase_achievement(2)
  if ok then
      me:message("Erased achievement 2")
  else
      me:message("Failed to erase achievement 2")
  end
  ```
---

### `whisper`
#### `whisper(to:string, message:string)`

- **설명**:  
  `to:string` 대상에게 귓속말을 보냅니다.  
- **파라미터**:  
  - **`to:string`**: 귓속말 대상 캐릭터 이름.  
  - **`message:string`**: 보낼 메시지.  
- **반환값**:  
  - **`nil`** 또는 예외 메시지(문자열).  
- **예제**:  
  ```lua
  me:whisper("다람쥐", "Hello there!")
  ```
---

### `send_mail`
#### `send_mail(target:string, title:string, content:string[, items:table])`
- **설명**:  
  지정된 대상에게 메일을 보냅니다.
- **파라미터**:
  - **`target:string`**: 메일을 받을 캐릭터의 이름
  - **`title:string`**: 메일 제목
  - **`content:string`**: 메일 내용
  - **`items:table`**: (선택) 첨부할 아이템 목록
- **반환값**: 없음
- **예제**:
  ```lua
  me:send_mail("운영자", "테스트", "안녕하세요")
  ```

### `assert_state`
#### `assert_state(states...)`  
- **설명**:  
  여러 개의 `STATE` 인자를 받아, 캐릭터가 모두 해당 상태를 만족하는지 확인합니다.  
  만족하지 않으면 예외 메시지를 문자열로 반환합니다.  
- **파라미터**:  
  - **`states...`**: `STATE` 값들.  
- **반환값**:  
  - **`string`**: 실패 시 예외 메시지, 정상 시 `nil`.  
- **예제**:  
  ```lua
  local error = me:assert_state(STATE_GHOST, STATE_RIDING)
  if error ~= nil then
      me:message(error)
      return false
  end
  ```
---

### `nation`
#### `nation(value:NATION)`

- **설명**:  
  캐릭터의 `NATION`을 지정하거나 반환합니다.  
  - `NATION` 값(`NATION_GOGURYEO(1)`, `NATION_BUYEO(2)`)을 전달하면 설정.  
  - 인자가 없으면 현재 국가 반환.  
- **파라미터**:  
  - **`value:NATION`**: 설정할 국가.  
- **반환값**:  
  - Getter 시 **`number`**: 현재 국가.  
  - Setter 시 반환값 없음.  
- **예제**:  
  ```lua
  -- Getter 예제
  local nt = me:nation()
  me:message("Current nation: " .. nt)

  -- Setter 예제: BUYEO로 변경
  me:nation(NATION_BUYEO)
  me:message("Changed nation to BUYEO")
  ```
---

### `weapon`
  호출된 객체(self)의 인자가 없으면, 장착 중인 무기 객체를 반환합니다하거나 `weapon_obj:fb.

#### `weapon()`
- **설명**:  
  인자가 없으면, 장착 중인 무기 객체를 반환합니다
- **파라미터**: 없음
- **반환값**: `weapon_obj`
- **예제**:
  ```lua
  -- Getter 예제
  local w = me:weapon()
  if w == nil then
      me:message("No weapon equipped")
  else
      me:message("Equipped weapon: " .. w:name())
  end
  ```

#### `weapon(weapon_obj:fb.game.weapon)`
- **설명**:  
  `weapon_obj:fb
- **파라미터**:
  - **`weapon_obj:fb.game.weapon`**: 장착할 무기 객체.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  local inv = me:items()
  if inv[1] ~= nil then
      me:weapon(inv[1])
      me:message("Equipped new weapon")
  end
  ```

---

### `title`
  캐릭터의 칭호를 가져오거나 설정하는 두 가지 기능을 합니다.

#### `title()`
- **설명**:  
  호출된 객체(self)의 현재 칭호 문자열을 반환합니다.
- **파라미터**: 없음
- **반환값**: `string` (현재 칭호)
- **예제**:
  ```lua
  -- 칭호 조회
  local t = me:title()
  me:message("Current Title: " .. (t or "None"))
  ```

#### `title(value:string)`
- **설명**:  
  호출된 객체(self)의 칭호를 `value`로 설정합니다.
- **파라미터**:  
  - **`value:string`** : 설정할 칭호
- **반환값**: 없음
- **예제**:
  ```lua
  -- 칭호 설정
  me:title("Champion")
  me:message("Set Title to Champion")
  ```


---

### `gain`
#### `gain(item1:fb.game.item, item2:fb.game.item, ...)`

- **설명**:  
  하나 이상의 `fb.game.item` 객체를 인자로 받아, 해당 아이템들을 인벤토리에 추가합니다.  
- **파라미터**:  
  - **`item1:fb.game.item, item2:fb.game.item, ...`**: 인벤토리에 추가할 아이템 객체들.  
- **반환값**: 없음.  
- **예제**:  
  ```lua
  local inv = me:items()
  if inv[1] ~= nil and inv[2] ~= nil then
      me:gain(inv[1], inv[2])
      me:message("Gained items from provided objects")
  end
  ```
---

### `weapon_damage`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 무기 피해량을 반환합니다하거나 `value:number`를 전달하면, 캐릭터의 무기 피해량을 해당 값으로 설정합니다.

#### `weapon_damage()`
- **설명**:  
  인자가 없으면, 캐릭터의 무기 피해량을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local wd = me:weapon_damage()
  me:message("Weapon damage: " .. wd)
  ```

#### `weapon_damage(value:number)`
- **설명**:  
  `value:number`를 전달하면, 캐릭터의 무기 피해량을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 무기 피해량.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:weapon_damage(150)
  me:message("Set weapon damage to 150")
  ```

---

### `detect`
  호출된 객체(self)의 인자가 없으면, 캐릭터가 투명 상태인지 감지 상태(`boolean`)를 반환합니다하거나 `value:boolean`을 전달하면, 캐릭터의 투명 상태 감지 기능을 활성화(`true`) 또는 비활성화(`false`)합니다.

#### `detect()`
- **설명**:  
  인자가 없으면, 캐릭터가 투명 상태인지 감지 상태(`boolean`)를 반환합니다
- **파라미터**: 없음
- **반환값**: `boolean`
- **예제**:
  ```lua
  -- Getter 예제
  local d = me:detect()
  me:message("Detect on? " .. tostring(d))
  ```

#### `detect(value:boolean)`
- **설명**:  
  `value:boolean`을 전달하면, 캐릭터의 투명 상태 감지 기능을 활성화(`true`) 또는 비활성화(`false`)합니다
- **파라미터**:
  - **`value:boolean`**: 투명 상태 감지 활성화 여부.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:detect(true)
  me:message("Enabled detect")
  ```

---

### `spawn_mob`
  캐릭터 주변 또는 지정된 위치에 몬스터를 소환하는 세 가지 모드를 제공합니다.

#### `spawn_mob(name:string)`

- **설명**:  
  호출된 객체(self)의 현재 위치에 `name` 모델의 몬스터를 소환합니다.
- **파라미터**:  
  - **`name:string`**: 소환할 몬스터 모델 이름
- **반환값**:  
  - **`mob_obj`**: 소환된 몬스터 객체 또는 `nil`  
- **예제**:
  ```lua
  -- 캐릭터 위치에 '다람쥐' 소환
  local m1 = me:spawn_mob("다람쥐")
  if m1 ~= nil then
      me:message("Spawned squirrel at my position")
  end
  ```

#### `spawn_mob(name:string, pos_table:table)`

- **설명**:  
  호출된 객체(self)의 주변이 아닌, 지정된 좌표(`pos_table={x, y}`)에 `name` 모델의 몬스터를 소환합니다.
- **파라미터**:  
  - **`name:string`**: 소환할 몬스터 모델 이름  
  - **`pos_table:table`**: `{ x:number, y:number }` 형태 테이블  
- **반환값**:  
  - **`mob_obj`** 또는 `nil`  
- **예제**:
  ```lua
  -- 좌표 {100,150}에 '토끼' 소환
  local m2 = me:spawn_mob("토끼", {100, 150})
  if m2 ~= nil then
      me:message("Spawned rabbit at (100,150)")
  end
  ```

#### `spawn_mob(name:string, x:number, y:number, owned:boolean)`

- **설명**:  
  호출된 객체(self)의 지정 좌표(`x`, `y`)에 `name` 모델의 몬스터를 소환하고, `owned`를 통해 소환 주인을 설정합니다.
- **파라미터**:  
  - **`name:string`**: 소환할 몬스터 모델 이름  
  - **`x:number`**, **`y:number`**: 좌표  
  - **`owned:boolean`**: 소환 주인 설정 (`true`이면 캐릭터 소유)  
- **반환값**:  
  - **`mob_obj`** 또는 `nil`  
- **예제**:
  ```lua
  -- 좌표(100,150)에 '토끼' 소환, owned=false
  local m3 = me:spawn_mob("토끼", 100, 150, false)
  if m3 ~= nil then
      me:message("Spawned rabbit at (100,150) without ownership")
  end
  ```
---

### `spawned_mobs`
#### `spawned_mobs()`

- **설명**:  
  캐릭터가 소환한 모든 몬스터 객체를 테이블 형태로 반환합니다.  

- **파라미터**: 없음  

- **반환값**:  
  - **`table`**: `{ [1]=mob1, [2]=mob2, … }`.  

- **예제**:  
  ```lua
  local mobs = me:spawned_mobs()
  for i, mb in ipairs(mobs) do
      me:message("Spawned mob[" .. i .. "]: " .. mb:name())
  end
  ```
---

### `base_hp`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 기본 체력(`base_hp`)을 반환합니다하거나 `value:number`를 전달하면, 기본 체력을 해당 값으로 설정합니다.

#### `base_hp()`
- **설명**:  
  인자가 없으면, 캐릭터의 기본 체력(`base_hp`)을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local bhp = me:base_hp()
  me:message("Base HP: " .. bhp)
  ```

#### `base_hp(value:number)`
- **설명**:  
  `value:number`를 전달하면, 기본 체력을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 기본 체력.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:base_hp(500)
  me:message("Set base HP to 500")
  ```

---

### `base_mp`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 기본 마나(`base_mp`)를 반환합니다하거나 `value:number`를 전달하면, 기본 마나를 해당 값으로 설정합니다.

#### `base_mp()`
- **설명**:  
  인자가 없으면, 캐릭터의 기본 마나(`base_mp`)를 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local bmp = me:base_mp()
  me:message("Base MP: " .. bmp)
  ```

#### `base_mp(value:number)`
- **설명**:  
  `value:number`를 전달하면, 기본 마나를 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 기본 마나.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:base_mp(300)
  me:message("Set base MP to 300")
  ```

---

### `base_str`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 기본 힘(`base_str`)을 반환합니다하거나 `value:number`를 전달하면, 기본 힘을 해당 값으로 설정합니다.

#### `base_str()`
- **설명**:  
  인자가 없으면, 캐릭터의 기본 힘(`base_str`)을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local bs = me:base_str()
  me:message("Base STR: " .. bs)
  ```

#### `base_str(value:number)`
- **설명**:  
  `value:number`를 전달하면, 기본 힘을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 기본 힘.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:base_str(20)
  me:message("Set base STR to 20")
  ```

---

### `base_dex`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 기본 민첩(`base_dex`)을 반환합니다하거나 `value:number`를 전달하면, 기본 민첩을 해당 값으로 설정합니다.

#### `base_dex()`
- **설명**:  
  인자가 없으면, 캐릭터의 기본 민첩(`base_dex`)을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local bd = me:base_dex()
  me:message("Base DEX: " .. bd)
  ```

#### `base_dex(value:number)`
- **설명**:  
  `value:number`를 전달하면, 기본 민첩을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 기본 민첩.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:base_dex(15)
  me:message("Set base DEX to 15")
  ```

---

### `base_int`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 기본 지능(`base_int`)을 반환합니다하거나 `value:number`를 전달하면, 기본 지능을 해당 값으로 설정합니다.

#### `base_int()`
- **설명**:  
  인자가 없으면, 캐릭터의 기본 지능(`base_int`)을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local bi = me:base_int()
  me:message("Base INT: " .. bi)
  ```

#### `base_int(value:number)`
- **설명**:  
  `value:number`를 전달하면, 기본 지능을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 기본 지능.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:base_int(12)
  me:message("Set base INT to 12")
  ```

---

### `base_dam`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 기본 공격력(`base_dam`)을 반환합니다하거나 `value:number`를 전달하면, 기본 공격력을 해당 값으로 설정합니다.

#### `base_dam()`
- **설명**:  
  인자가 없으면, 캐릭터의 기본 공격력(`base_dam`)을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local bdg = me:base_dam()
  me:message("Base damage: " .. bdg)
  ```

#### `base_dam(value:number)`
- **설명**:  
  `value:number`를 전달하면, 기본 공격력을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 기본 공격력.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:base_dam(25)
  me:message("Set base damage to 25")
  ```

---

### `base_hit`
  호출된 객체(self)의 인자가 없으면, 캐릭터의 기본 명중률(`base_hit`)을 반환합니다하거나 `value:number`를 전달하면, 기본 명중률을 해당 값으로 설정합니다.

#### `base_hit()`
- **설명**:  
  인자가 없으면, 캐릭터의 기본 명중률(`base_hit`)을 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local bh = me:base_hit()
  me:message("Base hit: " .. bh)
  ```

#### `base_hit(value:number)`
- **설명**:  
  `value:number`를 전달하면, 기본 명중률을 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 기본 명중률.
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:base_hit(80)
  me:message("Set base hit to 80")
  ```

---

### `armor_color`
  호출된 객체(self)의 인자가 없으면, 캐릭터가 착용 중인 방어구의 컬러(`armor_color`)를 반환합니다하거나 `value:number`를 전달하면, 방어구 컬러를 해당 값으로 설정합니다.

#### `armor_color()`
- **설명**:  
  인자가 없으면, 캐릭터가 착용 중인 방어구의 컬러(`armor_color`)를 반환합니다
- **파라미터**: 없음
- **반환값**: `number`
- **예제**:
  ```lua
  -- Getter 예제
  local ac = me:armor_color()
  me:message("Armor color: " .. ac)
  ```

#### `armor_color(value:number)`
- **설명**:  
  `value:number`를 전달하면, 방어구 컬러를 해당 값으로 설정합니다
- **파라미터**:
  - **`value:number`**: 설정할 방어구 컬러 (0~255).
- **반환값**: 없음
- **예제**:
  ```lua
  -- Setter 예제
  me:armor_color(64)
  me:message("Set armor color to 64")
  ```

---

### `mkspell`
#### `mkspell(name:string)`

- **설명**:  
  캐릭터의 주문 목록에 스펠 `name:string`을 추가합니다. 추가된 슬롯 인덱스를 반환하며, 실패 시 `0`을 반환합니다.  

- **파라미터**:  
  - **`name:string`**: 추가할 스펠 이름. (`비영사천문` 또는 `누리의기원`)  

- **반환값**:  
  - **`number`**: 추가된 슬롯 인덱스 (1 기반). 실패 시 `0`.  

- **예제**:  
  ```lua
  local slot = me:mkspell("비영사천문")
  if slot == 0 then
      me:message("Failed to add spell")
  else
      me:message("Added spell at slot: " .. slot)
  end
  ```
---

### `rmspell`
  캐릭터의 주문 목록에서 스펠을 제거하는 세 가지 기능을 제공합니다.

#### `rmspell()`

- **설명**:  
  호출된 객체(self)가 알고 있는 모든 스펠을 제거합니다.
- **파라미터**: 없음
- **반환값**: 없음
- **예제**:
  ```lua
  -- 모든 스펠 제거
  me:rmspell()
  me:message("Removed all spells")
  ```

#### `rmspell(slot:number)`

- **설명**:  
  호출된 객체(self)의 스펠 목록에서, 지정된 슬롯(`slot`)의 스펠을 제거합니다.
- **파라미터**:  
  - **`slot:number`**: 제거할 스펠의 슬롯 인덱스(1 기반)
- **반환값**: 없음
- **예제**:
  ```lua
  -- 첫 번째 슬롯 스펠 제거
  me:rmspell(1)
  me:message("Removed spell in slot 1")
  ```

#### `rmspell(name:string)`

- **설명**:  
  호출된 객체(self)의 스펠 목록에서, 이름이 `name`인 스펠을 제거합니다.
- **파라미터**:  
  - **`name:string`**: 제거할 스펠의 이름
- **반환값**: 없음
- **예제**:
  ```lua
  -- 이름이 "비영사천문"인 스펠 제거
  me:rmspell("비영사천문")
  me:message("Removed spell '비영사천문'")
  ```
---

### `world`
#### `world(name:string)`

- **설명**:  
  월드맵을 표시합니다.  
  - `name:string`에 해당하는 월드맵을 보여줍니다.  
  - 월드맵을 찾을 수 없으면 `false` 반환, 정상 표시 시 `true` 반환.  

- **파라미터**:  
  - **`name:string`**: 월드맵 이름.  

- **반환값**:  
  - **`boolean`**: 성공 시 `true`, 실패 시 `false`.  

- **예제**:  
  ```lua
  local ok = me:world("장안성")
  if not ok then
      me:message("Failed to display world map")
  end
  ```
---

### `script`
#### `script(func_name:string)`

- **설명**:  
  `scripts/script.lua` 파일 내의 함수 `func_name:string`을 실행합니다.  
- **파라미터**:  
  - **`func_name:string`**: 실행할 함수 이름.  
- **반환값**:  
  - 없음. 예외는 내부에서 처리.  
- **예제**:  
  ```lua
  me:script("auto_save")
  ```
---

### `ad`
#### `ad(width:number, height:number, url:string, time:number)`

- **설명**:  
  유저에게 광고를 띄웁니다.  
  - `width:number`, `height:number`: 광고 크기.  
  - `url:string`: 광고 이미지/링크 URL.  
  - `time:number`: 표시 시간(초).  

- **파라미터**:  
  - **`width:number`**: 광고 가로 크기.  
  - **`height:number`**: 광고 세로 크기.  
  - **`url:string`**: 광고 URL.  
  - **`time:number`**: 표시 시간(초).  

- **반환값**:  
  - 없음.  

- **예제**:  
  ```lua
  me:ad(300, 250, "http://example.com/ad.jpg", 10)
  ```
---

### `web`
#### `web(type:number, url:string, message:string)`

- **설명**:  
  유저에게 웹 페이지를 띄웁니다.  
  - `type:number`: 웹 페이지 유형
  - `url:string`: 표시할 웹 페이지 URL.  
  - `message:string`: 웹페이지 상단에 표시할 메시지.  

- **파라미터**:  
  - **`type:number`**: 웹페이지 유형.  
  - **`url:string`**: 웹페이지 URL.  
  - **`message:string`**: 상단에 표시할 메시지.  

- **반환값**:  
  - 없음.  

- **예제**:  
  ```lua
  me:web(0, "http://example.com", "Visit our site!")
  ```
---

### `birthday`
#### `birthday(value:number)`

- **설명**:  
  생년월일을 하나의 정수로 설정하거나 반환합니다. 정수는 `YYMMDD` 형식으로 처리됩니다.  
- **파라미터**:  
  - **`value:number`**: 설정할 생년월일(예: `950510`).  
- **반환값**:  
  - Getter 시 **`number`**: 현재 생년월일 정수.  
  - Setter 시 반환값 없음.  
- **예제**:  
  ```lua
  -- Setter 예제
  me:birthday(950510)
  me:message("Birthday set to 950510")

  -- Getter 예제
  local bd = me:birthday()
  me:message("Birthday: " .. bd)
  ```
---

### `active`
#### `active(item_obj:fb.game.item)`

- **설명**:  
  보유한 아이템을 사용합니다. `item_obj`가 인벤토리에 있으면 사용, 없으면 아무 동작도 하지 않습니다.  
- **파라미터**:  
  - **`item_obj:fb.game.item`**: 사용할 아이템 객체.  
- **반환값**:  
  - 없음.  

- **예제**:  
  ```lua
  local inv = me:items()
  local it = inv[1]
  if it ~= nil then
      me:active(it)
      me:message("Used item: " .. it:name())
  end
  ```
---

### `dialog`
#### `dialog(target, message:string, [show_prev:boolean], [show_next:boolean])`

- **설명**:  
  대화(다이얼로그) 창을 표시합니다.  
  - `target`: 다이얼로그를 표시할 대화 상대 객체 (`fb.game.object` 또는 `fb.model.object`, 예: NPC 모델, 몬스터 모델 등).  
  - `message:string`: 다이얼로그에 표시할 메시지.  
  - `show_prev:boolean`: "Prev" 버튼을 표시할지 여부. 기본값은 `true`.  
  - `show_next:boolean`: "Next" 버튼을 표시할지 여부. 기본값은 `true`.  
  - 유저가 버튼을 누르면, 아래 값 중 하나를 반환합니다:  
    - `DIALOG_RESULT_NEXT` (다음으로 진행)  
    - `DIALOG_RESULT_QUIT` (창을 닫음)  

- **파라미터**:  
  - **`target:fb.game.object|fb.model.object`**: 다이얼로그를 표시할 객체 모델 (NPC, MOB, 등).  
  - **`message:string`**: 표시할 메시지.  
  - **`show_prev:boolean`**: "Prev" 버튼을 표시할지 여부.  
  - **`show_next:boolean`**: "Next" 버튼을 표시할지 여부.  

- **반환값**:  
  - **`number`**: 버튼 선택 결과.  
    - `DIALOG_RESULT_NEXT` (1)  
    - `DIALOG_RESULT_QUIT` (2)  
    - 취소/닫기 동작 없으면 `nil`.  

- **예제**:  
  ```lua
  -- Prev 버튼 없이 Next 버튼만 표시
  local result = me:dialog(npc, "Please read carefully until the end. To prevent frequent account hacking, set a second password.", false, true)
  if result == DIALOG_RESULT_QUIT then
      return
  end

  -- Prev와 Next 버튼 둘 다 표시
  local choice = me:dialog(npc, "Do you wish to proceed to the next step?", true, true)
  if choice == DIALOG_RESULT_NEXT then
      me:message("Proceeding to next step")
  elseif choice == DIALOG_RESULT_QUIT then
      me:message("Next selected")
  end
  ```

---

### `list`
#### `list(target, message:string, options:table)`

- **설명**:  
  리스트 다이얼로그 창을 표시합니다.  
  - `target`: 다이얼로그를 표시할 대화 상대 객체 (`fb.game.object`, 예: NPC 모델, 몬스터 모델 등).  
  - `message:string`: 다이얼로그 상단에 표시할 메시지.  
  - `options:table`: `{ "Option1", "Option2", ... }` 형태의 선택지 리스트를 제공합니다.  
  - 유저가 옵션을 선택하면, 선택된 옵션의 인덱스를 반환합니다. 취소하거나 잘못된 호출일 경우 `nil`을 반환합니다.

- **파라미터**:  
  - **`target:fb.game.object|fb.model.object`**: 다이얼로그를 표시할 객체 모델 (NPC, MOB, 등).  
  - **`message:string`**: 다이얼로그에 표시할 메시지.  
  - **`options:table`**: `{ "Option1", "Option2", ... }` 형태의 선택지 리스트.  

- **반환값**:  
  - **`number`**: 유저가 선택한 옵션 인덱스.  
  - **`nil`**: 유저가 취소했거나, `options`가 비어 있거나, 잘못된 호출일 경우.

- **예제**:  
  ```lua
  -- 예제 1: 생년월일 확인 다이얼로그
  local answer = me:list(npc, string.format("Is your birthday %s?", me:birthday()), {"Yes", "No"})
  if answer == nil then
      return
  end
  if answer == 1 then
      me:message("User confirmed birthday")
  else
      me:message("User denied birthday")
  end

  -- 예제 2: 사용 가능한 스펠 목록 다이얼로그
  local learned_spells = {}
  for _, spell in pairs(me:spells()) do
      table.insert(learned_spells, spell:model():name())
  end

  local selected = me:list(npc, "Choose a spell to forget:", learned_spells)
  if selected == nil then
      return
  end

  me:message("Selected spell: " .. learned_spells[selected])
  ```
---

### `input`
#### `input(target, prompt:string, [prefix:string, suffix:string, length:number, prev:boolean])`

- **설명**:  
  유저에게 입력창을 표시하여 문자열을 입력받습니다.  
  - **기본 모드** (인자 2개):  
    - `target`과 `prompt:string`만 전달하면, 단순 문자열 입력창을 띄웁니다.  
    - 사용자가 값을 입력하고 확인하면, 입력된 문자열을 반환합니다.  
    - 사용자가 "Quit"(취소) 버튼을 누르면 `nil`을 반환합니다.  
  - **확장 모드** (인자 ≥ 4개):  
    - `prompt:string` 외에 `prefix:string`, `suffix:string`, `length:number`, `prev:boolean`을 전달하여,  
      - 입력 필드 위쪽에 `prefix`를, 아래쪽에 `suffix`를 고정으로 표시할 수 있습니다.  
      - `length:number`를 지정하면 입력 가능한 최대 글자 수를 제한합니다 (`uint8_t` 범위).  
      - `prev:boolean`이 `true`이면 "Prev" 버튼을 함께 표시합니다.  
    - 사용자가 "Quit" 버튼을 누르면 `DIALOG_RESULT_QUIT` 값을 반환합니다.  

- **파라미터**:  
  1. **`target:fb.game.object|fb.model.object`**  
     입력창을 표시할 대상 객체(예: NPC 모델, 몬스터 모델 등).  
  2. **`prompt:string`**  
     입력창 상단에 표시할 메시지.  
  3. **`prefix:string`**  
     입력 필드 위쪽에 고정으로 표시할 문자열.  
  4. **`suffix:string`**  
     입력 필드 아래쪽에 고정으로 표시할 문자열.  
  5. **`length:number`**  
     입력 가능한 최대 글자 수 (`uint8_t` 범위). 지정하지 않으면 제한 없음.  
  6. **`prev:boolean`**  
     `true`로 설정 시 "Prev" 버튼을 함께 표시합니다. 기본값은 `false`.  

- **반환값**:  
  - **`string`** : 사용자가 입력한 문자열.  

- **예제**:  
  ```lua
  -- 기본 모드: 단순 문자열 입력
  local name = me:input(npc, "Enter your nickname:")
  if name == nil then
      -- 사용자가 Cancel/Quit 선택
      return
  end
  me:message("Nickname: " .. name)

  -- 확장 모드: prefix와 suffix, 길이 제한, Previous 버튼 활성화
  local birthday = me:input(
      npc,
      "Set your secondary password:",   -- prompt
      "My birthday is ",                -- prefix
      ".",                              -- suffix
      8,                                -- 최대 8글자 입력
      true                              -- Previous 버튼 표시
  )
  if birthday == DIALOG_RESULT_QUIT then
      -- 사용자가 Quit 버튼을 누름
      return
  end
  -- 예: birthday == "My birthday is 19950510."
  me:message("Your full input: " .. birthday)

  -- 기본 모드: 숫자/문자열 구분 없이 입력 받음
  local count = me:input(npc, "How many items do you want to sell?")
  if count == nil then
      -- 사용자가 Cancel/Quit을 선택했을 때
      return
  end
  me:message("Sell count: " .. count)
  ```
---

### `menu`
#### `menu(target, title:string, options:table)`

- **설명**:  
  메뉴 창을 띄워 사용자 선택을 반환합니다.  
  - `target`: 메뉴를 표시할 객체(`fb.game.object`/`fb.model.object`).  
  - `title`: 메뉴 상단에 표시할 메시지.  
  - `options`: `{ "Option1", "Option2", ... }` 형태 리스트.  
- **파라미터**:  
  - **`target:fb.game.object|fb.model.object`**: 메뉴 대상.  
  - **`title:string`**: 메뉴 제목.  
  - **`options:table`**: 선택지 리스트.  
- **반환값**:  
  - **`number`**: 선택 인덱스 (1 기반). 취소 시 `nil`.  
- **예제**:  
  ```lua
  local choice = me:menu(npc, "Proceed?", {"Yes", "No"})
  if choice == 1 then
      me:message("You chose Yes")
  else
      me:message("Canceled or No")
  end
  ```
---

### `slot`
#### `slot(target, message:string, slots:table)`

- **설명**:  
  인벤토리의 특정 슬롯 또는 여러 슬롯을 선택할 수 있는 다이얼로그를 표시합니다.  
  - `target`: 대화 상대 객체 (`fb.game.object` 또는 `fb.model.object`, 예: NPC 모델, 몬스터 모델 등).  
  - `message:string`: 다이얼로그 상단에 표시할 메시지.  
  - `slots:table`: `{ idx1, idx2, … }` 형태의 숫자 배열로, 표시하고자 하는 인벤토리 슬롯 번호(1 기반)를 나열합니다.  
    - 예) `{2, 5, 7}`이면 슬롯 2, 5, 7에 있는 아이템 목록만 다이얼로그에 표시합니다.  
  - 다이얼로그에는 각 슬롯에 해당하는 아이템 이름과 개수가 표시되고, 유저는 목록에서 하나를 선택할 수 있습니다.  
  - 사용자가 슬롯을 선택하면, 해당 슬롯 번호(1 기반)를 **`number`**로 반환합니다.  
  - 사용자가 취소하거나 선택 없이 창을 닫으면 **`nil`**을 반환합니다.

- **파라미터**:  
  1. **`target:fb.game.object|fb.model.object`**  
     다이얼로그를 표시할 객체 모델 (NPC, 몹 등).  
  2. **`message:string`**  
     다이얼로그 상단에 표시할 메시지.  
  3. **`slots:table`**  
     `{ idx1, idx2, … }` 형태의 숫자 배열. 각 값은 인벤토리 슬롯 번호(1 기반)입니다.  
     - 테이블의 순서에 따라 다이얼로그 목록 항목의 순서도 결정됩니다.  
     - 빈 테이블 `{}`을 전달하면 목록에 아무 것도 표시되지 않습니다.  

- **반환값**:  
  - **`number`**: 사용자가 선택한 슬롯 번호(1 기반).  
  - **`nil`**: 사용자가 취소했거나, `slots`가 비어 있거나, 잘못된 호출일 경우.

- **예제**:  
  ```lua
  -- 1) 전체 인벤토리 슬롯을 다이얼로그로 표시
  local inv = me:items()  -- 인벤토리 테이블 가져오기
  local all_slots = {}
  for idx, it in pairs(inv) do
      table.insert(all_slots, idx)
  end

  local selected_slot = me:slot(npc, "Select an item slot:", all_slots)
  if selected_slot == nil then
      return
  end
  me:message("You selected slot: " .. selected_slot)

  -- 2) 특정 슬롯(예: 슬롯 2와 4)만 다이얼로그로 표시
  local choice = me:slot(npc, "Choose between slot 2 and 4:", {2, 4})
  if choice == nil then
      return
  end
  me:message("You selected slot: " .. choice)
  ```

---
### `super_hide`
  호출된 객체(self)의 인자가 없을 때, 캐릭터의 현재 슈퍼 히든 모드를 확인합니다. `value:bool`를 전달하면, 캐릭터의 슈퍼 히든 모드를 설정합니다.

#### `super_hide()`
- **설명**:  
  인자가 없을 때, 캐릭터의 슈퍼 히든 상태인지를 확인합니다.
- **파라미터**: 없음
- **반환값**: `bool`
- **예제**:
  ```lua
  local hidden = me:super_hide()
  me:message("Current super_hide ID: " .. hidden)
  ```

#### `super_hide(value:bool)`
- **설명**:  
  `value:bool`를 전달하면, 슈퍼 히든 모드를 설정합니다.
- **파라미터**:
  - **`value:bool`**: 슈퍼 히든 상태 여부
- **반환값**: 없음
- **예제**:
  ```lua
  me:super_hide(true)
  me:message("super_hide on")
  ```

### `creature`
#### `creature()`
- **설명**:  
  캐릭터의 생명체 타입을 반환합니다.
- **파라미터**: 없음
- **반환값**: `number` (CREATURE enum 값)
- **예제**:
  ```lua
  local creature_type = me:creature()
  me:message("Creature type: " .. creature_type)
  ```

### `teleport`
#### `teleport(map:fb.game.map, x:number, y:number)`
- **설명**:  
  캐릭터를 지정된 맵의 좌표로 순간이동시킵니다.
- **파라미터**:
  - **`map:fb.game.map`**: 이동할 맵
  - **`x:number`**: x 좌표
  - **`y:number`**: y 좌표
- **반환값**: 없음
- **예제**:
  ```lua
  local map = --[[fb.game.map 객체]]
  me:teleport(map, 100, 200)
  ```

### `summon`
#### `summon(target:string)`
- **설명**:  
  지정된 캐릭터를 현재 위치로 소환합니다.
- **파라미터**:
  - **`target:string`**: 소환할 캐릭터의 이름
- **반환값**: 없음
- **예제**:
  ```lua
  me:summon("운영자")
  ```