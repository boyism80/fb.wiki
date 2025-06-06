# Builtin Lua Functions

## Table of Contents
- [Context functions](#context-functions)
  - [seed](#seed)
  - [sleep](#sleepmsnumber)
  - [name2mob](#name2mobnamestring)
  - [name2spell](#name2spellnamestring)
  - [name2npc](#name2npcnamestring)
  - [name2map](#name2mapnamestring)
  - [name2ch](#name2chnamestring)
  - [name2item](#name2itemnamestring)
  - [pursuit_sell](#pursuit_sellpursuitnumber)
  - [pursuit_sell_price](#pursuit_sell_pricepursuitnumber-namestring)
  - [pursuit_sell_name](#pursuit_sell_namepursuitnumber)
  - [pursuit_buy](#pursuit_buypursuitnumber)
  - [timer](#timervaluenumber-decreaseboolean)
  - [weather](#weathervaluenumber)
  - [bright](#brightvaluenumber)
  - [name_with](#name_withnamestring-firststring-secondstring)
  - [assert_korean](#assert_koreantextstring)
  - [cp949](#cp949textstring)
  - [debug](#debug)
  - [name2class](#name2classnamestring)
  - [class2name](#class2nameclsnumber-promotionnumber)
  - [save](#save)
  - [mknpc](#mknpcnamestring-map_refstringmapmap_model-pos_tablex-y-x-ynumber-number-directionnumber)
  - [maps](#maps)
  - [shutdown](#shutdown)
  - [broadcast](#broadcasttextstring-typenumber-broad_typenumber)
  - [assert_alive](#assert_aliveobjobject)

- [Object functions](#object-functions)
  - [model](#model)
  - [id](#id)
  - [name](#name)
  - [sound](#soundsound_idnumber)
  - [position](#positionpos_tablex-y-x-ynumber-number)
  - [front_position](#front_positionstepnumber)
  - [direction](#directiondirnumber)
  - [chat](#chatmessagestring-typenumber-decorateboolean)
  - [buff](#buffspell_or_namespellstring-secondsnumber-casterobject)
  - [unbuff](#unbuffname_or_buff_or_spellstringbuffspell)
  - [isbuff](#isbuffname_or_buff_or_spell1stringbuffspell-name_or_buff_or_spell2stringbuffspell)
  - [buffs](#buffs)
  - [effect](#effecteffect_idnumber)
  - [map](#mapmap_refmapmap_modelnumberstring-pos_tablex-y-x-ynumber-number)
  - [mkitem](#mkitemnamestring)
  - [sight_in](#sight_infilternumber)
  - [nears](#nearsfilternumber-points_tablex-y-width-heightnumber-number-allboolean)
  - [front](#frontfilternumber)
  - [is](#istypenumber)
  - [thread](#thread)
  - [ptr](#ptr)
  - [near](#nearother_objectobject)

- [Life functions](#life-functions)
  - [message](#messagemessagestring-typenumber)
  - [hp](#hpvaluenumber)
  - [mp](#mpvaluenumber)
  - [heal](#healvaluenumber)
  - [damage](#damagevaluenumber-fromlife-criticalboolean)
  - [mp_up](#mp_upvaluenumber)
  - [mp_down](#mp_downvaluenumber)
  - [action](#actionactionnumber-durationnumber-soundnumber)
  - [spell](#spellindexnumber)
  - [spells](#spells)
  - [cast](#castnamestring-youlife)
  - [cc](#ccccnumber)
  - [add_cc](#add_ccccnumber)
  - [remove_cc](#remove_ccccnumber)
  - [attack](#attackdurationnumber)
  - [damage_rate](#damage_ratevaluenumber)
  - [damage_derate](#damage_deratevaluenumber)

- [Character functions](#character-functions)
  - [look](#lookvaluenumber)
  - [color](#colorvaluenumber)
  - [sex](#sexvaluesex_mansex_woman)
  - [money](#moneyvaluenumber)
  - [exp](#expvaluenumber)
  - [item](#itemtarget-messagestring-optionstable)
  - [items](#items)
  - [equipments](#equipments)
  - [dropitem](#dropitemindexnumber-drop_allboolean)
  - [mkitem](#mkitemnamestring-countnumber-storeboolean)
  - [rmitem](#rmitemitem_refmodel_refstringindexnumber-countnumber-delete_typeitem_delete_type)
  - [state](#statevaluestate)
  - [disguise](#disguisevaluenumbernil)
  - [class](#classvalueclass)
  - [promotion](#promotionvaluenumber)
  - [level](#levelvaluenumber)
  - [assert_state](#assert_statestates)
  - [admin](#adminvalueboolean)
  - [deposited_money](#deposited_moneyvaluenumber)
  - [stored_item](#stored_itemindexstringitem_obj)
  - [store_item](#store_itemitem_objfbgameitem-countnumber)
  - [retrieve_item](#retrieve_itemitem_objfbgameitem-countnumber)
  - [group](#groupnamestring)
  - [create_group](#create_groupnamestring)
  - [clan](#clan)
  - [create_clan](#create_clannamestring)
  - [destroy_clan](#destroy_clan)
  - [clan:name](#clanname)
  - [clan:members](#clanmembers)
  - [clan:title](#clantitlenew_titlestring)
  - [clan:join](#clanjointargetfbgamecharacter)
  - [clan:leave](#clanleavemember_namestring-forceboolean)
  - [clan:message](#clanmessagemessagestring)
  - [traces](#traces)
  - [trace](#traceindexnumber)
  - [push_trace](#push_tracetrace_id_or_obj-textstring)
  - [erase_trace](#erase_traceindexnumber)
  - [whisper](#whispertostring-messagestring)
  - [assert_state](#assert_statestates)
  - [nation](#nationvaluenation)
  - [weapon](#weaponweapon_objfbgameweapon)
  - [title](#titlevaluestring)
  - [gain](#gainitem1fbgameitem-item2fbgameitem)
  - [weapon_damage](#weapon_damagevaluenumber)
  - [detect](#detectvalueboolean)
  - [spawn_mob](#spawn_mobnamestring-pos_tablexnumber-ynumber-ownedboolean)
  - [spawned_mobs](#spawned_mobs)
  - [base_hp](#base_hpvaluenumber)
  - [base_mp](#base_mpvaluenumber)
  - [base_str](#base_strvaluenumber)
  - [base_dex](#base_dexvaluenumber)
  - [base_int](#base_intvaluenumber)
  - [base_dam](#base_damvaluenumber)
  - [base_hit](#base_hitvaluenumber)
  - [armor_color](#armor_colorvaluenumber)
  - [mkspell](#mkspellnamestring)
  - [rmspell](#rmspellvalue)
  - [world](#worldnamestring)
  - [script](#scriptfunc_namestring)
  - [ad](#adwidthnumber-heightnumber-urlstring-timenumber)
  - [web](#webtypenumber-urlstring-messagestring)
  - [birthday](#birthdayvaluenumber)
  - [active](#activeitem_objfbgameitem)
  - [dialog](#dialogtarget-messagestring-show_prevboolean-show_nextboolean)
  - [list](#listtarget-messagestring-optionstable)
  - [input](#inputtarget-promptstring-prefixstring-suffixstring-lengthnumber-prevboolean)
  - [menu](#menutarget-titlestring-optionstable)
  - [slot](#slottarget-messagestring-slotstable)

## Context functions

### `seed()`

- **설명**:  
  무작위 시드를 생성하여 반환합니다.
- **반환값**:
  정수
- **예제**:
  ```lua
  local rand_seed = seed()
  me:message("Random seed: " .. rand_seed)
  ```

### `sleep(ms:number)`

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

### `name2mob(name:string)`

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

### `name2spell(name:string)`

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

### `name2npc(name:string)`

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

### `name2map(name:string)`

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

### `name2ch(name:string)`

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

### `name2item(name:string)`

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

### `pursuit_sell(pursuit:number)`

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

### `pursuit_sell_price(pursuit:number, name:string)`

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

### `pursuit_sell_name(pursuit:number)`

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

### `pursuit_buy(pursuit:number)`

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

### `timer(value:number, [decrease]:boolean)`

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

### `weather(value:number)`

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

### `bright(value:number)`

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

### `name_with(name:string, [first]:string, [second]:string)`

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

### `assert_korean(text:string)`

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

### `cp949(text:string)`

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

### `debug()`

- **설명**:  
  빌드가 디버그 모드인지 확인하여 true/false를 반환합니다.
- **반환값**:
  불리언
- **예제**:
  ```lua
  local is_debug = debug()
  me:message("Is debug build: " .. tostring(is_debug))
  ```

### `name2class(name:string)`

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

### `class2name(cls:number, promotion:number)`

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

### `save()`

- **설명**:  
  모든 캐릭터 데이터를 저장합니다.
- **반환값**:
  없음
- **예제**:
  ```lua
  save()
  ```

### `mknpc(name:string, [map_ref]:string|map|map_model, [pos_table]:{x, y}, [x, y]:number, number, [direction]:number)`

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

### `maps()`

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

### `shutdown()`

- **설명**:  
  서버를 종료하도록 요청합니다.
- **반환값**:
  없음
- **예제**:
  ```lua
  shutdown()
  ```

### `broadcast(text:string, [type]:number, [broad_type]:number)`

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

### `assert_alive(obj:object)`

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

## Object functions

### `model()`

- **설명**:  
  호출된 객체(self)의 기반 모델 객체를 반환합니다.
- **반환값**:
  모델 객체
- **예제**:
  ```lua
  local model_obj = me:model()
  me:message("Model obtained: " .. tostring(model_obj))
  ```

### `id()`

- **설명**:  
  호출된 객체(self)의 고유 식별자(sequence)를 정수로 반환합니다.
- **반환값**:
  정수
- **예제**:
  ```lua
  local obj_id = me:id()
  me:message("Object ID: " .. obj_id)
  ```

### `name()`

- **설명**:  
  호출된 객체(self)의 이름을 문자열로 반환합니다.
- **반환값**:
  문자열
- **예제**:
  ```lua
  local obj_name = me:name()
  me:message("Object Name: " .. obj_name)
  ```

### `sound(sound_id:number)`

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

### `position([pos_table]:{x, y}, [x, y]:number, number)`

- **설명**:  
  호출된 객체(self)의 좌표를 가져오거나 설정합니다.
- **파라미터**:
  - **`pos_table:{x, y}`** : 좌표 {x, y} 테이블(선택)
  - **`x, y:number, number`** : 개별 X, Y 좌표(선택)
- **반환값**:
  getter: x, y (숫자, 숫자); setter: 없음
- **예제**:
  ```lua
  -- Get position
  local pos_x, pos_y = me:position()
  me:message("Current pos: " .. pos_x .. "," .. pos_y)

  -- Set position (table)
  me:position({150, 200})

  -- Set position (args)
  me:position(100, 120)
  ```

### `front_position([step]:number)`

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

### `direction([dir]:number)`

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

### `chat(message:string, [type]:number, [decorate]:boolean)`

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

### `buff(spell_or_name:spell|string, seconds:number, [caster]:object)`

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
  local buff_obj = me:buff("무장", 60, me)
  if buff_obj == nil then
      me:message("Failed to apply buff.")
  else
      me:message("Buff applied.")
  end
  ```

### `unbuff(name_or_buff_or_spell:string|buff|spell)`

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

### `isbuff(name_or_buff_or_spell1:string|buff|spell, [name_or_buff_or_spell2,...]:string|buff|spell)`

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

### `buffs()`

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

### `effect(effect_id:number)`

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

### `map([map_ref]:map|map_model|number|string, [pos_table]:{x, y}, [x, y]:number, number)`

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

### `mkitem(name:string)`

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

### `sight_in([filter]:number)`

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

### `nears([filter]:number, [points_table]:{{x, y}, ...}, [width, height]:number, number, [all]:boolean)`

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

### `front(filter:number)`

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

### `is(type:number)`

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

### `thread()`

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

### `ptr()`

- **설명**:  
  호출된 객체(self)의 포인터 주소를 정수로 반환합니다.
- **반환값**:
  정수
- **예제**:
  ```lua
  local address = me:ptr()
  me:message("Object ptr: " .. address)
  ```

### `near(other_object:object)`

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

## Life functions

### `message(message:string, [type]:number)`

- **설명**:  
  호출된 객체(self)가 메시지를 보냅니다. 객체 타입이 CHARACTER가 아니면 동작하지 않습니다.
- **파라미터**:
  - **`message:string`** : 출력할 문자열
  - **`type:number`** : MESSAGE_TYPE enum 값(선택, 기본: MESSAGE_TYPE_STATE) 기본값: MESSAGE_TYPE_STATE
- **반환값**:
  없음
- **예제**:
  ```lua
  me:message("Hello world!")
  me:message("Status update", MESSAGE_TYPE_STATE)
  ```

### `hp([value]:number)`

- **설명**:  
  호출된 객체(self)의 체력을 가져오거나 설정합니다.
- **파라미터**:
  - **`value:number`** : 체력 설정값(선택)
- **반환값**:
  getter: 정수(현재 HP); setter: 없음
- **예제**:
  ```lua
  -- HP 조회
  local current_hp = me:hp()
  me:message("Current HP: " .. current_hp)
  
  -- HP 설정
  me:hp(100)
  ```

### `mp([value]:number)`

- **설명**:  
  호출된 객체(self)의 마나를 가져오거나 설정합니다.
- **파라미터**:
  - **`value:number`** : 마나 설정값(선택)
- **반환값**:
  getter: 정수(현재 MP); setter: 없음
- **예제**:
  ```lua
  -- MP 조회
  local current_mp = me:mp()
  me:message("Current MP: " .. current_mp)
  
  -- MP 설정
  me:mp(50)
  ```

### `heal(value:number)`

- **설명**:  
  호출된 객체(self)의 HP를 지정한 값만큼 회복합니다.
- **파라미터**:
  - **`value:number`** : 회복할 HP 값
- **반환값**:
  없음
- **예제**:
  ```lua
  me:heal(30)
  ```

### `damage(value:number, from:life, [critical]:boolean)`

- **설명**:  
  호출된 객체(self)에게 지정한 피해를 입힙니다. 치명타 여부를 생략하면 false로 처리됩니다.
- **파라미터**:
  - **`value:number`** : 피해량
  - **`from:life`** : 피해를 입힌 객체
  - **`critical:boolean`** : 치명타 여부(선택, 기본: false) 기본값: false
- **반환값**:
  없음
- **예제**:
  ```lua
  me:damage(20, attacker)
  me:damage(50, attacker, true)  -- 치명타
  ```

### `mp_up(value:number)`

- **설명**:  
  호출된 객체(self)의 MP를 지정한 값만큼 증가시킵니다.
- **파라미터**:
  - **`value:number`** : 증가시킬 MP 값
- **반환값**:
  없음
- **예제**:
  ```lua
  me:mp_up(10)
  ```

### `mp_down(value:number)`

- **설명**:  
  호출된 객체(self)의 MP를 지정한 값만큼 감소시킵니다.
- **파라미터**:
  - **`value:number`** : 감소시킬 MP 값
- **반환값**:
  없음
- **예제**:
  ```lua
  me:mp_down(10)
  ```

### `action(action:number, [duration]:number, [sound]:number)`

- **설명**:  
  호출된 객체(self)가 지정된 행동을 수행합니다. duration 또는 sound를 생략할 수 있으며, 생략 시 기본값을 사용합니다.
- **파라미터**:
  - **`action:number`** : ACTION enum 값
  - **`duration:number`** : DURATION enum 값(선택, 기본: DURATION_SPELL) 기본값: DURATION_SPELL
  - **`sound:number`** : 재생할 사운드 ID(선택, 기본: 0) 기본값: 0
- **반환값**:
  없음
- **예제**:
  ```lua
  me:action(ACTION_ATTACK)
  me:action(ACTION_SPELL, DURATION_SPELL, 5)
  ```

### `spell(index:number)`

- **설명**:  
  호출된 객체(self)의 스펠 목록에서 지정된 인덱스에 해당하는 스펠 객체를 반환합니다.
- **파라미터**:
  - **`index:number`** : 스펠 인덱스
- **반환값**:
  스펠 객체 또는 nil
- **예제**:
  ```lua
  local sp = me:spell(1)
  if sp == nil then
      me:message("No such spell.")
  else
      me:message("Spell: " .. tostring(sp))
  end
  ```

### `spells()`

- **설명**:  
  호출된 객체(self)의 모든 스펠 객체 목록을 테이블로 반환합니다.
- **반환값**:
  스펠 객체 목록 테이블
- **예제**:
  ```lua
  local all_spells = me:spells()
  for i = 1, #all_spells do
      me:message("Spell: " .. tostring(all_spells[i]))
  end
  ```

### `cast(name:string, [you]:life)`

- **설명**:  
  호출된 객체(self)가 지정된 스펠을 시전합니다. you를 생략하면 자신에게 시전합니다.
- **파라미터**:
  - **`name:string`** : 스펠 이름
  - **`you:life`** : 대상 객체(선택)
- **반환값**:
  없음
- **예제**:
  ```lua
  me:cast("비영사천문")
  me:cast("부활", target)
  ```

### `cc([cc]:number)`

- **설명**:  
  호출된 객체(self)의 군중 제어 상태를 가져오거나 설정합니다. 인자를 생략하면 현재 CC 상태를 반환합니다.
- **파라미터**:
  - **`cc:number`** : CROWD_CONTROL enum 값(선택)
- **반환값**:
  getter: 정수(현재 CC 상태); setter: 없음
- **예제**:
  ```lua
  -- CC 조회
  local current_cc = me:cc()
  me:message("Current CC: " .. current_cc)
  
  -- CC 설정
  me:cc(CROWD_CONTROL_STUN)
  ```

### `add_cc(cc:number)`

- **설명**:  
  호출된 객체(self)에 지정된 군중 제어 상태를 추가합니다.
- **파라미터**:
  - **`cc:number`** : CROWD_CONTROL enum 값
- **반환값**:
  없음
- **예제**:
  ```lua
  me:add_cc(CROWD_CONTROL_STUN)
  ```

### `remove_cc(cc:number)`

- **설명**:  
  호출된 객체(self)의 지정된 군중 제어 상태를 제거합니다.
- **파라미터**:
  - **`cc:number`** : CROWD_CONTROL enum 값
- **반환값**:
  없음
- **예제**:
  ```lua
  me:remove_cc(CROWD_CONTROL_STUN)
  ```

### `attack([duration]:number)`

- **설명**:  
  호출된 객체(self)가 공격을 수행합니다. duration을 생략하면 DURATION_ATTACK을 사용합니다.
- **파라미터**:
  - **`duration:number`** : DURATION enum 값(선택, 기본: DURATION_ATTACK) 기본값: DURATION_ATTACK
- **반환값**:
  없음
- **예제**:
  ```lua
  me:attack()
  me:attack(DURATION_ATTACK)
  ```

### `damage_rate([value]:number)`

- **설명**:  
  호출된 객체(self)의 데미지 비율을 가져오거나 설정합니다. 인자를 생략하면 현재 값을 반환합니다.
- **파라미터**:
  - **`value:number`** : 데미지 비율 설정값(선택)
- **반환값**:
  getter: 정수(현재 데미지 비율); setter: 없음
- **예제**:
  ```lua
  -- 데미지 비율 조회
  local dr = me:damage_rate()
  me:message("Damage Rate: " .. dr)
  
  -- 데미지 비율 설정
  me:damage_rate(120)
  ```

### `damage_derate([value]:number)`

- **설명**:  
  호출된 객체(self)의 데미지 경감 비율을 가져오거나 설정합니다. 인자를 생략하면 현재 값을 반환합니다.
- **파라미터**:
  - **`value:number`** : 데미지 경감 비율 설정값(선택)
- **반환값**:
  getter: 정수(현재 데미지 경감 비율); setter: 없음
- **예제**:
  ```lua
  -- 데미지 경감 비율 조회
  local ddr = me:damage_derate()
  me:message("Damage Derate: " .. ddr)
  
  -- 데미지 경감 비율 설정
  me:damage_derate(80)
  ```

## Character functions

# Character

### `look([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 현재 외형 ID를 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터의 외형을 해당 ID로 변경합니다.  

- **파라미터**:  
  - **`value:number`** (선택, 기본값 없음): 설정할 외형 ID.  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터의 외형 ID.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 외형 ID를 가져와 출력
  local current_look = me:look()
  me:message("Current look ID: " .. current_look)

  -- Setter 예제: 외형을 ID 45로 변경
  me:look(45)
  me:message("Changed look to 45")
  ```
---

### `color([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 컬러(색상) 값을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터의 컬러를 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택, 기본값 없음): 설정할 컬러 값 (0~255 범위).  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터의 현재 컬러 값.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 컬러 값을 출력
  local current_color = me:color()
  me:message("Current color: " .. current_color)

  -- Setter 예제: 컬러를 128로 변경
  me:color(128)
  me:message("Changed color to 128")
  ```
---

### `sex([value:SEX_MAN|SEX_WOMAN])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 성별을 `SEX_MAN`(남성) 또는 `SEX_WOMAN`(여성)으로 반환합니다.  
  2. **Setter**: `value`에 `SEX_MAN` 또는 `SEX_WOMAN`을 전달하면, 캐릭터의 성별을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:SEX_MAN|SEX_WOMAN`** (선택, 기본값 없음): 설정할 성별.  

- **반환값**:  
  - Getter 시 **`number`**: `SEX_MAN`(0) 또는 `SEX_WOMAN`(1).  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 성별 출력
  local current_sex = me:sex()
  me:message("Current sex: " .. current_sex)  -- 0 또는 1

  -- Setter 예제: 성별을 여성으로 변경
  me:sex(SEX_WOMAN)
  me:message("Changed sex to WOMAN")
  ```
---

### `money([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터가 보유한 금전을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터의 금전을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택, 기본값 없음): 설정할 금전 (부호 없는 32비트 정수).  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터가 보유한 금전.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 금전 출력
  local current_money = me:money()
  me:message("Current money: " .. current_money)

  -- Setter 예제: 금전을 10000으로 설정
  me:money(10000)
  me:message("Set money to 10000")
  ```
---

### `exp([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 현재 경험치를 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터의 경험치를 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택, 기본값 없음): 설정할 경험치 (부호 없는 32비트 정수).  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터의 현재 경험치.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 경험치 출력
  local current_exp = me:exp()
  me:message("Current exp: " .. current_exp)

  -- Setter 예제: 경험치를 5000으로 설정
  me:exp(5000)
  me:message("Set exp to 5000")
  ```
---

### `item(target, [message:string, options:table])`

- **설명**:  
  **기능 1 (item 획득)**:  
  - `target`에 정수(ID), 문자열(이름), 혹은 아이템 모델 객체(`fb.game.item` 또는 `fb.model.item`)를 전달하면, 해당 아이템을 반환합니다.  
    - 정수나 문자열이면 인벤토리에서 찾아 반환합니다.  
    - 아이템 모델 객체면, 그 모델에 해당하는 아이템을 반환합니다.  
  - 아이템이 없으면 `nil`을 반환합니다.  

  **기능 2 (item 다이얼로그 표시)**:  
  - `target`에 오브젝트 모델 객체(npc, mob)를 전달하고,  
    `message`에 다이얼로그에 출력할 텍스트,  
    `options`에 `{ {item, count}, ... }` 형태 테이블을 전달하면,  
    다이얼로그를 표시하고 유저 선택 결과(인덱스)를 반환합니다. 선택하지 않거나 취소 시 `nil`.  

- **파라미터**:  
  - **`target`**:  
    - **`index:number`**: 인벤토리 슬롯 번호 (1 기반).  
    - **`name:string`**: 아이템 이름.  
    - **`item_obj:fb.game.item|fb.model.item`**: 아이템 모델 객체.  
    - **`object_obj:fb.game.object|fb.model.object`**: NPC/몬스터 모델 객체 (다이얼로그 모드).  
  - **`message:string`** (선택, 다이얼로그 모드일 때 필수): 다이얼로그에 표시할 영어 메시지.  
  - **`options:table`** (선택, 다이얼로그 모드일 때 필수): `{ {item_model_or_name, count}, ... }` 형태 테이블.  

- **반환값**:  
  - **`item_obj`**: 아이템 획득 시 아이템 객체 또는 `nil`.  
  - 다이얼로그 모드 시 **`number`**: 유저가 선택한 옵션 인덱스 (1 기반). 취소 시 `nil`.  

- **예제**:  
  ```lua
  -- 예제: 인벤토리에서 아이템 획득
  local first_item = me:item(1)
  if first_item == nil then
      me:message("No item in slot 1")
  else
      me:message("Item in slot 1: " .. first_item:name())
  end

  -- 예제: 이름으로 아이템 획득
  local dotori = me:item("도토리")
  if dotori == nil then
      me:message("No '도토리' found")
  else
      me:message("Found '도토리'")
  end

  -- 예제: 다이얼로그 모드
  local list = {}
  for _, stored_item in pairs(me:stored_item()) do
      local model = stored_item:model() -- item model (item name도 가능)
      local count = stored_item:count() -- item count
      table.insert(list, {model, count})
  end

  local selected = me:item(npc, "Here are my stored items. What do you want?", list)
  if selected == nil then
      return DIALOG_RESULT_NEXT
  end
  ```
---

### `items()`

- **설명**:  
  캐릭터의 인벤토리에 있는 모든 아이템을 테이블 형태로 반환합니다. 인덱스는 1부터 시작하며, 해당 슬롯에 아이템이 없으면 엔트리가 없습니다.  

- **파라미터**:  
  - 없음  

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

### `equipments()`

- **설명**:  
  캐릭터가 장착 중인 모든 장비를 테이블 형태로 반환합니다. 인덱스는 `EQUIPMENT_PARTS` enum 값을 사용합니다. 장착이 없으면 해당 파트는 없습니다.  

- **파라미터**:  
  - 없음  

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

### `dropitem(index:number, [drop_all:boolean])`

- **설명**:  
  인벤토리의 슬롯 `index`(1 기반)에서 아이템을 떨어뜨립니다.  
  - `drop_all`이 `true`일 경우, 해당 슬롯의 아이템을 전부 떨어뜨립니다.  
  - 생략 또는 `false`일 경우, 한 개만 떨어뜨립니다.  

- **파라미터**:  
  - **`index:number`**: 떨어뜨릴 슬롯 번호 (1 기반).  
  - **`drop_all:boolean`** (선택, 기본값 `false`): 전체 스택을 떨어뜨릴지 여부.  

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

### `mkitem(name:string, [count:number], [store:boolean])`

- **설명**:  
  아이템 모델 `name:string`을 현재 위치한 좌표에 `count`만큼 생성합니다.  
  - `store`가 `true`(기본값)일 경우, 생성된 아이템을 인벤토리에 넣습니다.  
  - `store`가 `false`일 경우, 아이템은 인벤토리에 들어가지 않고 현재 위치 좌표에 생성됩니다.  

- **파라미터**:  
  - **`name:string`**: 생성할 아이템 모델 이름.  
  - **`count:number`** (선택, 기본값 `1`): 생성할 개수.  
  - **`store:boolean`** (선택, 기본값 `true`): 인벤토리에 저장할지 여부.  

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

### `rmitem(item_ref|model_ref|string|index:number, [count:number], [delete_type:ITEM_DELETE_TYPE])`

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
  - **`count:number`** (선택, 기본값 `1`): 제거할 개수.  
  - **`delete_type:ITEM_DELETE_TYPE`** (선택, 기본값 `ITEM_DELETE_TYPE_REMOVED`): 제거 방식.  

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

### `state([value:STATE])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 현재 상태(`STATE`)를 반환합니다.  
  2. **Setter**: `value:STATE`를 전달하면, 캐릭터의 상태를 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:STATE`** (선택, 기본값 없음): 설정할 상태. (예: `STATE_NORMAL(0)`, `STATE_GHOST(1)`, `STATE_TRANSLUCENCY` 등)  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터의 현재 상태.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 상태 출력
  local st = me:state()
  me:message("Current state: " .. st)

  -- Setter 예제: 상태를 투명(STATE_TRANSLUCENCY)으로 변경
  me:state(STATE_TRANSLUCENCY)
  me:message("Changed state to TRANSLUCENCY")
  ```
---

### `disguise([value:number|nil])`

- **설명**:  
  1. **Getter**: 인자가 없이나 `nil`이 아닌 다른 값을 주지 않은 상태로 호출 시, 캐릭터가 변신 중이면 변신된 모델 ID를 반환하고, 아니면 `nil`을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터를 해당 모델 ID로 변신시킵니다.  
  3. **Undisguise**: `value`에 `nil`을 명시적으로 전달하면, 변신을 해제합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 변신 모델 ID.  
  - **`value:nil`**: 변신 해제.  

- **반환값**:  
  - Getter 시 **`number`**: 변신된 모델 ID 또는 `nil`.  
  - Setter/Undisguise 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 변신 상태 확인
  local dv = me:disguise()
  if dv == nil then
      me:message("Not disguised")
  else
      me:message("Disguised as model ID: " .. dv)
  end

  -- Setter 예제: 모델 ID 102로 변신
  me:disguise(102)
  me:message("Disguised as model 102")

  -- Undisguise 예제: 변신 해제 (nil 명시)
  me:disguise(nil)
  me:message("Removed disguise")
  ```
---

### `class([value:CLASS])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 직업(`CLASS`)을 반환합니다.  
  2. **Setter**: `value:CLASS`를 전달하면, 캐릭터의 직업을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:CLASS`** (선택, 기본값 없음): 설정할 직업. (`CLASS_WARRIOR(1)`, `CLASS_MAGE(3)` 등)  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터의 현재 직업.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 직업 출력
  local cls = me:class()
  me:message("Current class: " .. cls)

  -- Setter 예제: 직업을 마법사(MAGE)로 변경
  me:class(CLASS_MAGE)
  me:message("Changed class to MAGE")
  ```
---

### `promotion([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 현재 승급(전직) 상태 값을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터의 승급 상태를 해당 값으로 변경합니다.  

- **파라미터**:  
  - **`value:number`** (선택, 기본값 없음): 설정할 승급 상태.  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터의 현재 승급 상태.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 승급 상태 출력
  local promo = me:promotion()
  me:message("Current promotion: " .. promo)

  -- Setter 예제: 승급 상태를 2로 변경
  me:promotion(2)
  me:message("Changed promotion to 2")
  ```
---

### `level([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 현재 레벨을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터의 레벨을 해당 값으로 설정합니다(0~255 범위). 설정 후 서버에 업데이트 패킷을 전송합니다.  

- **파라미터**:  
  - **`value:number`** (선택, 기본값 없음): 설정할 레벨 (0~255).  

- **반환값**:  
  - Getter 시 **`number`**: 캐릭터의 현재 레벨.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 레벨 출력
  local lv = me:level()
  me:message("Current level: " .. lv)

  -- Setter 예제: 레벨을 50으로 설정
  me:level(50)
  me:message("Set level to 50")
  ```
---

### `assert_state(states...)`

- **설명**:  
  인자로 전달된 여러 `STATE` 값을 확인하여, 캐릭터가 모두 해당 상태를 만족하는지 검사합니다. 만족하지 않으면 예외 메시지(영어)를 문자열로 반환합니다.  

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

### `admin([value:boolean])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터의 관리자 권한 여부를 `true/false`로 반환합니다.  
  2. **Setter**: `value:boolean`을 전달하면, 캐릭터의 관리자 권한을 설정합니다.  

- **파라미터**:  
  - **`value:boolean`** (선택, 기본값 없음): `true`면 관리자 권한 부여, `false`면 해제.  

- **반환값**:  
  - Getter 시 **`boolean`**: 관리자 권한 여부.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 관리자 여부 확인
  local is_admin = me:admin()
  me:message("Is admin? " .. tostring(is_admin))

  -- Setter 예제: 관리자 권한 부여
  me:admin(true)
  me:message("Granted admin privileges")
  ```
---

### `deposited_money([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없을 때, 캐릭터가 은행에 예치한 금전을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 은행 예치 금전을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택, 기본값 없음): 설정할 예치 금전.  

- **반환값**:  
  - Getter 시 **`number`**: 은행 예치 금전.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제: 현재 은행 예치 금전 출력
  local dep = me:deposited_money()
  me:message("Deposited money: " .. dep)

  -- Setter 예제: 예치 금전을 20000으로 변경
  me:deposited_money(20000)
  me:message("Set deposited money to 20000")
  ```
---

### `stored_item([index|string|item_obj])`

- **설명**:  
  은행에 보관된 아이템을 조회합니다.  
  1. 인자 없이 호출 시, 은행에 보관된 모든 아이템을 배열 형태로 반환합니다.  
  2. `index:number`(0 기반)를 전달하면 해당 인덱스의 아이템을 반환하거나 `nil`을 반환합니다.  
  3. `name:string`을 전달하면 해당 이름의 아이템을 반환하거나 `nil`을 반환합니다.  
  4. `item_obj:fb.game.item` 객체를 전달하면, 동일 모델의 은행 보관 아이템을 반환하거나 `nil`을 반환합니다.  

- **파라미터**:  
  - **`index:number`** (선택): 0 기반 인덱스.  
  - **`name:string`** (선택): 아이템 이름.  
  - **`item_obj:fb.game.item`** (선택): 아이템 객체.  

- **반환값**:  
  - 인자 없이 호출 시: **`table`** `{ [1]=item1, [2]=item2, … }`.  
  - 특정 인자 시: 해당 아이템 객체 또는 `nil`.  

- **예제**:  
  ```lua
  -- 전체 리스트 가져오기
  local stored = me:stored_item()
  for i, it in ipairs(stored) do
      me:message("Stored item[" .. i .. "]: " .. it:name())
  end

  -- 인덱스 0의 아이템 가져오기
  local si0 = me:stored_item(0)
  if si0 ~= nil then
      me:message("Index 0 stored: " .. si0:name())
  else
      me:message("No stored item at index 0")
  end

  -- 이름으로 가져오기
  local found = me:stored_item("목검")
  if found ~= nil then
      me:message("Found stored MOKGUN: " .. found:name())
  else
      me:message("No stored 목검")
  end
  ```
---

### `store_item(item_obj:fb.game.item, [count:number])`

- **설명**:  
  인벤토리에 있는 `item_obj`를 은행에 보관합니다.  
  - `count` 지정 시, 해당 개수만큼 보관합니다.  

- **파라미터**:  
  - **`item_obj:fb.game.item`**: 보관할 인벤토리 아이템 객체.  
  - **`count:number`** (선택, 기본값 `1`): 보관할 개수.  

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

### `retrieve_item(item_obj:fb.game.item, [count:number])`

- **설명**:  
  은행에 보관된 `item_obj`를 인벤토리로 되찾아옵니다.  
  - `count` 지정 시, 해당 개수만큼 되찾아옵니다.  

- **파라미터**:  
  - **`item_obj:fb.game.item`**: 은행 보관 아이템 객체.  
  - **`count:number`** (선택, 기본값 `1`): 되찾아올 개수.  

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

### `group([name:string])`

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
          me:dialog(npc, "그룹이 생성되었습니다.")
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
              me:dialog(npc, "그룹에 초대했습니다.")
          else
              me:dialog(npc, "그룹에서 추방했습니다.")
          end
      else
          me:dialog(npc, "그룹에 초대할 수 없습니다.")
      end
  end
  ```
---

### `create_group(name:string)`  

- **설명**:  
  `name:string`에 해당하는 유저와 새로운 그룹을 생성하거나, 기존 그룹에 초대하거나, 추방합니다.  
  내부 로직은 위 `group` 함수 예제 참조.  

- **파라미터**:  
  - **`name:string`**: 유저 이름.  

- **반환값**:  
  - **`boolean`**: 성공 시 `true`, 실패 시 `false`.  

- **예제**:  
  ```lua
  -- 그룹 생성 또는 초대/추방 로직은 `group` 함수에서 다룸.
  ```
---

### `clan()`

- **설명**:  
  캐릭터가 현재 속한 문파(클랜) 객체를 반환합니다.  
  - 문파에 속해 있지 않으면 `nil`을 반환합니다.

- **파라미터**:  
  - 없음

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

### `create_clan(name:string)`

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
    - 실패 시 오류 메시지(영어 문자열).  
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

### `destroy_clan()`

- **설명**:  
  캐릭터가 속한 문파를 해체합니다.  
  - 문파장이 아닐 때 또는 다른 오류가 발생하면 오류 메시지를 반환합니다.

- **파라미터**:  
  - 없음

- **반환값**:  
  - **`string | nil`**:  
    - 실패 시 오류 메시지(영어 문자열).  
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

### `clan:name()`

- **설명**:  
  현재 문파 객체의 이름을 반환합니다.

- **파라미터**:  
  - 없음

- **반환값**:  
  - **`string`**: 문파 이름.

- **예제**:
  ```lua
  local my_clan = me:clan()
  if my_clan ~= nil then
      local clan_name = my_clan:name()
      me:message("Clan name: " .. clan_name)
  end
  ```
---

### `clan:members()`

- **설명**:  
  현재 문파 객체에 속한 모든 멤버들의 캐릭터 객체를 테이블 형태로 반환합니다.

- **파라미터**:  
  - 없음

- **반환값**:  
  - **`table`**: `{ [1]=member1, [2]=member2, … }` 형태의 캐릭터 객체 리스트.

- **예제**:
  ```lua
  local my_clan = me:clan()
  if my_clan ~= nil then
      local members = my_clan:members()
      for i, member in ipairs(members) do
          me:message("Member[" .. i .. "]: " .. member:name())
      end
  end
  ```
---

### `clan:title(new_title:string)`

- **설명**:  
  현재 문파의 칭호(이름)를 변경합니다.  
  - 실패 시 오류 메시지를 반환합니다.

- **파라미터**:  
  - **`new_title:string`**: 새로 설정할 문파 칭호(영어).

- **반환값**:  
  - **`string | nil`**:  
    - 실패 시 오류 메시지(영어 문자열).  
    - 성공 시 `nil`.

- **예제**:
  ```lua
  local my_clan = me:clan()
  if my_clan == nil then
      me:dialog(npc, "No clan to rename")
      return
  end

  local error = my_clan:title("Shield_Warriors")
  if error ~= nil then
      me:dialog(npc, error)
  else
      me:dialog(npc, "Clan title changed to Shield_Warriors")
  end
  ```
---

### `clan:join(target:fb.game.character)`

- **설명**:  
  현재 문파에 `target` 캐릭터를 가입시킵니다.  
  - `target`이 이미 가입되어 있거나 다른 오류 발생 시 오류 메시지를 반환합니다.

- **파라미터**:  
  - **`target:fb.game.character`**: 초대할 캐릭터 객체.

- **반환값**:  
  - **`string | nil`**:  
    - 실패 시 오류 메시지(영어 문자열).  
    - 성공 시 `nil`.

- **예제**:
  ```lua
  -- 앞서 nears 테이블에서 찾은 캐릭터 객체 found
  local my_clan = me:clan()
  if my_clan == nil then
      me:dialog(npc, "No clan to join")
      return
  end

  local error = my_clan:join(found)
  if error ~= nil then
      found:dialog(npc, error)
  else
      found:dialog(npc, "You have joined clan " .. my_clan:name())
      me:dialog(npc, found:name() .. " accepted invitation")
  end
  ```
---

### `clan:leave(member_name:string, force:boolean)`

- **설명**:  
  문파에서 `member_name`에 해당하는 멤버를 추방하거나, 멤버 스스로 탈퇴하게 합니다.  
  - `force`가 `true`면 강제 추방을 시도합니다.  
  - 실패 시 오류 메시지를 반환합니다.

- **파라미터**:  
  - **`member_name:string`**: 추방할 멤버의 캐릭터 이름.  
  - **`force:boolean`**: `true`면 강제 추방, `false`면 자발적 탈퇴.

- **반환값**:  
  - **`string | nil`**:  
    - 실패 시 오류 메시지(영어 문자열).  
    - 성공 시 `nil`.

- **예제**:
  ```lua
  local my_clan = me:clan()
  if my_clan == nil then
      me:dialog(npc, "No clan to leave")
      return
  end

  -- 강제 추방 예제
  local error = my_clan:leave("RoguePlayer", true)
  if error ~= nil then
      me:dialog(npc, error)
  else
      me:dialog(npc, "RoguePlayer has been expelled")
  end
  ```
---

### `clan:message(message:string)`

- **설명**:  
  현재 문파 내 모든 멤버에게 `message`를 전송합니다.  
  - 실패 시 오류 메시지를 반환합니다.

- **파라미터**:  
  - **`message:string`**: 문파 전체에 보낼 메시지(영어).

- **반환값**:  
  - **`string | nil`**:  
    - 실패 시 오류 메시지(영어 문자열).  
    - 성공 시 `nil`.

- **예제**:
  ```lua
  local my_clan = me:clan()
  if my_clan == nil then
      me:dialog(npc, "No clan to message")
      return
  end

  local error = my_clan:message("Prepare for battle at dawn")
  if error ~= nil then
      me:dialog(npc, error)
  else
      me:dialog(npc, "Clan message sent")
  end
  ```
---

### `traces()`

- **설명**:  
  캐릭터의 발자취(기록) 객체들을 테이블 형태로 반환합니다.  

- **파라미터**: 없음  

- **반환값**:  
  - **`table`**: `{ [1]=trace1, [2]=trace2, … }`.  

- **예제**:  
  ```lua
  local trs = me:traces()
  for i, t in ipairs(trs) do
      me:message("Trace[" .. i .. "] ID: " .. t:id())
  end
  ```
---

### `trace(index:number)`

- **설명**:  
  캐릭터의 발자취 목록 중 `index`(1 기반)에 해당하는 객체를 반환합니다.  

- **파라미터**:  
  - **`index:number`**: 1 기반 인덱스.  

- **반환값**:  
  - **`trace_obj`**: 해당 인덱스의 발자취 객체.  
  - 없으면 **`nil`**.  

- **예제**:  
  ```lua
  local t1 = me:trace(1)
  if t1 == nil then
      me:message("No trace at index 1")
  else
      me:message("Trace 1 ID: " .. t1:id())
  end
  ```
---

### `push_trace(trace_id_or_obj, [text:string])`

- **설명**:  
  캐릭터의 발자취 목록에 새로운 발자취를 추가합니다.  
  1. **`trace_id:number`**: `ctx.model.trace`에서 유효한 ID를 전달하면, 해당 모델을 사용하여 발자취 추가.  
  2. **`trace_obj:fb.game.trace`**: 이미 생성된 발자취 객체를 전달하면, 해당 객체를 추가.  
  3. `text:string`을 지정하면, 해당 문자열을 발자취 설명에 추가합니다.  

- **파라미터**:  
  - **`trace_id:number`** | **`trace_obj:fb.game.trace`**: 추가할 발자취 모델 혹은 객체.  
  - **`text:string`** (선택): 발자취 설명 문자열.  

- **반환값**:  
  - **`trace_obj`**: 추가된 새 발자취 객체.  
  - 중복되거나 유효하지 않으면 **`nil`**.  

- **예제**:  
  ```lua
  -- ID로 발자취 추가
  local new_tr = me:push_trace(5, "Found secret route")
  if new_tr ~= nil then
      me:message("Pushed trace ID 5")
  end

  -- 이미 생성된 발자취 객체 추가
  local existing = me:trace(1)
  if existing ~= nil then
      local t2 = me:push_trace(existing, "Updated trace")
      if t2 ~= nil then
          me:message("Pushed existing trace")
      end
  end
  ```
---

### `erase_trace(index:number)`

- **설명**:  
  캐릭터의 `index`(1 기반)에 해당하는 발자취를 삭제합니다.  

- **파라미터**:  
  - **`index:number`**: 1 기반 인덱스.  

- **반환값**:  
  - **`boolean`**: 삭제 성공 시 `true`, 실패 시 `false`.  

- **예제**:  
  ```lua
  local ok = me:erase_trace(2)
  if ok then
      me:message("Erased trace 2")
  else
      me:message("Failed to erase trace 2")
  end
  ```
---

### `whisper(to:string, message:string)`

- **설명**:  
  `to:string` 대상에게 귓속말을 보냅니다.  
- **파라미터**:  
  - **`to:string`**: 귓속말 대상 캐릭터 이름.  
  - **`message:string`**: 보낼 메시지 (영어).  
- **반환값**:  
  - **`nil`** 또는 예외 메시지(문자열).  
- **예제**:  
  ```lua
  me:whisper("다람쥐", "Hello there!")
  ```
---

### `assert_state(states...)`  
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

### `nation([value:NATION])`

- **설명**:  
  캐릭터의 `NATION`을 지정하거나 반환합니다.  
  - `NATION` 값(`NATION_GOGURYEO(1)`, `NATION_BUYEO(2)`)을 전달하면 설정.  
  - 인자가 없으면 현재 국가 반환.  
- **파라미터**:  
  - **`value:NATION`** (선택): 설정할 국가.  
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

### `weapon([weapon_obj:fb.game.weapon])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 장착 중인 무기 객체를 반환합니다.  
  2. **Setter**: `weapon_obj:fb.game.weapon`을 전달하면, 해당 무기를 장착합니다.  
- **파라미터**:  
  - **`weapon_obj:fb.game.weapon`** (선택): 장착할 무기 객체.  
- **반환값**:  
  - Getter 시 **`weapon_obj`** 또는 `nil`.  
  - Setter 시 반환값 없음.  
- **예제**:  
  ```lua
  -- Getter 예제
  local w = me:weapon()
  if w == nil then
      me:message("No weapon equipped")
  else
      me:message("Equipped weapon: " .. w:name())
  end

  -- Setter 예제
  local inv = me:items()
  if inv[1] ~= nil then
      me:weapon(inv[1])
      me:message("Equipped new weapon")
  end
  ```
---

### `title([value:string])`

- **설명**:  
  캐릭터의 칭호를 반환하거나 설정합니다.  
- **파라미터**:  
  - **`value:string`** (선택): 설정할 칭호 문자열 (영어).  
- **반환값**:  
  - Getter 시 **`string`**: 현재 칭호.  
  - Setter 시 반환값 없음.  
- **예제**:  
  ```lua
  -- Getter 예제
  local t = me:title()
  me:message("Current title: " .. (t or "None"))

  -- Setter 예제
  me:title("Champion")
  me:message("Title set to Champion")
  ```
---

### `gain(item1:fb.game.item, item2:fb.game.item, ...)`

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

### `weapon_damage([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 무기 피해량을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 캐릭터의 무기 피해량을 해당 값으로 설정합니다.  
- **파라미터**:  
  - **`value:number`** (선택): 설정할 무기 피해량.  
- **반환값**:  
  - Getter 시 **`number`**: 무기 피해량.  
  - Setter 시 반환값 없음.  
- **예제**:  
  ```lua
  -- Getter 예제
  local wd = me:weapon_damage()
  me:message("Weapon damage: " .. wd)

  -- Setter 예제
  me:weapon_damage(150)
  me:message("Set weapon damage to 150")
  ```
---

### `detect([value:boolean])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터가 투명 상태인지 감지 상태(`boolean`)를 반환합니다.  
  2. **Setter**: `value:boolean`을 전달하면, 캐릭터의 투명 상태 감지 기능을 활성화(`true`) 또는 비활성화(`false`)합니다.  
- **파라미터**:  
  - **`value:boolean`** (선택): 투명 상태 감지 활성화 여부.  
- **반환값**:  
  - Getter 시 **`boolean`**: 현재 감지 상태.  
  - Setter 시 반환값 없음.  
- **예제**:  
  ```lua
  -- Getter 예제
  local d = me:detect()
  me:message("Detect on? " .. tostring(d))

  -- Setter 예제
  me:detect(true)
  me:message("Enabled detect")
  ```
---

### `spawn_mob(name:string, [pos_table]|[x:number, y:number, owned:boolean])`

- **설명**:  
  캐릭터 주변 또는 지정된 위치에 몬스터를 소환합니다.  
  - `name:string`: 소환할 몬스터 모델 이름.  
  - 위치 지정:  
    - `pos_table` `{x, y}` 형식 테이블로 전달  
    - `x, y, owned:boolean`로 전달 (owned 기본값 `true`)  
  - 위치를 생략하면 캐릭터 현재 위치에 소환.  

- **파라미터**:  
  - **`name:string`**: 소환할 몬스터 모델 이름.  
  - **`pos_table:table`** (선택): `{x, y}` 형태 좌표.  
  - **`x:number, y:number, owned:boolean`** (선택): 위치 및 소환 주인 설정.  

- **반환값**:  
  - **`mob_obj`**: 소환된 몬스터 객체.  
  - 실패 시 **`nil`**.  

- **예제**:  
  ```lua
  -- 캐릭터 위치에 '다람쥐' 소환
  local m1 = me:spawn_mob("다람쥐")
  if m1 ~= nil then
      me:message("Spawned squirrel at my position")
  end

  -- 좌표 {100, 150}에 '토끼' 소환, owned=false
  local m2 = me:spawn_mob("토끼", {100, 150}, false)
  if m2 ~= nil then
      me:message("Spawned rabbit at (100,150)")
  end
  ```
---

### `spawned_mobs()`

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

### `base_hp([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 기본 체력(`base_hp`)을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 기본 체력을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 기본 체력.  

- **반환값**:  
  - Getter 시 **`number`**: 기본 체력.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local bhp = me:base_hp()
  me:message("Base HP: " .. bhp)

  -- Setter 예제
  me:base_hp(500)
  me:message("Set base HP to 500")
  ```
---

### `base_mp([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 기본 마나(`base_mp`)를 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 기본 마나를 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 기본 마나.  

- **반환값**:  
  - Getter 시 **`number`**: 기본 마나.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local bmp = me:base_mp()
  me:message("Base MP: " .. bmp)

  -- Setter 예제
  me:base_mp(300)
  me:message("Set base MP to 300")
  ```
---

### `base_str([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 기본 힘(`base_str`)을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 기본 힘을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 기본 힘.  

- **반환값**:  
  - Getter 시 **`number`**: 기본 힘.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local bs = me:base_str()
  me:message("Base STR: " .. bs)

  -- Setter 예제
  me:base_str(20)
  me:message("Set base STR to 20")
  ```
---

### `base_dex([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 기본 민첩(`base_dex`)을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 기본 민첩을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 기본 민첩.  

- **반환값**:  
  - Getter 시 **`number`**: 기본 민첩.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local bd = me:base_dex()
  me:message("Base DEX: " .. bd)

  -- Setter 예제
  me:base_dex(15)
  me:message("Set base DEX to 15")
  ```
---

### `base_int([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 기본 지능(`base_int`)을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 기본 지능을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 기본 지능.  

- **반환값**:  
  - Getter 시 **`number`**: 기본 지능.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local bi = me:base_int()
  me:message("Base INT: " .. bi)

  -- Setter 예제
  me:base_int(12)
  me:message("Set base INT to 12")
  ```
---

### `base_dam([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 기본 공격력(`base_dam`)을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 기본 공격력을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 기본 공격력.  

- **반환값**:  
  - Getter 시 **`number`**: 기본 공격력.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local bdg = me:base_dam()
  me:message("Base damage: " .. bdg)

  -- Setter 예제
  me:base_dam(25)
  me:message("Set base damage to 25")
  ```
---

### `base_hit([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터의 기본 명중률(`base_hit`)을 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 기본 명중률을 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 기본 명중률.  

- **반환값**:  
  - Getter 시 **`number`**: 기본 명중률.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local bh = me:base_hit()
  me:message("Base hit: " .. bh)

  -- Setter 예제
  me:base_hit(80)
  me:message("Set base hit to 80")
  ```
---

### `armor_color([value:number])`

- **설명**:  
  1. **Getter**: 인자가 없으면, 캐릭터가 착용 중인 방어구의 컬러(`armor_color`)를 반환합니다.  
  2. **Setter**: `value:number`를 전달하면, 방어구 컬러를 해당 값으로 설정합니다.  

- **파라미터**:  
  - **`value:number`** (선택): 설정할 방어구 컬러 (0~255).  

- **반환값**:  
  - Getter 시 **`number`**: 방어구 컬러.  
  - Setter 시 반환값 없음.  

- **예제**:  
  ```lua
  -- Getter 예제
  local ac = me:armor_color()
  me:message("Armor color: " .. ac)

  -- Setter 예제
  me:armor_color(64)
  me:message("Set armor color to 64")
  ```
---

### `mkspell(name:string)`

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

### `rmspell([value])`

- **설명**:  
  캐릭터의 주문 목록에서 스펠을 제거합니다.  
  1. 인자 없이 호출 시, 모든 스펠을 제거합니다.  
  2. 인자가 정수(`slot:number`)일 때, 해당 슬롯의 스펠을 제거합니다.  
  3. 인자가 문자열(`name:string`)일 때, 해당 이름의 스펠을 제거합니다.  

- **파라미터**:  
  - **`value:number|string`** (선택): 제거할 스펠 슬롯(정수) 또는 이름(문자열).  

- **반환값**:  
  - 없음. 내부 예외 무시.  

- **예제**:  
  ```lua
  -- 전체 스펠 제거
  me:rmspell()

  -- 슬롯 2의 스펠 제거
  me:rmspell(2)

  -- 이름으로 스펠 제거
  me:rmspell("누리의기원")
  me:message("Removed spell: 누리의기원")
  ```
---

### `world(name:string)`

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

### `script(func_name:string)`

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

### `ad(width:number, height:number, url:string, time:number)`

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

### `web(type:number, url:string, message:string)`

- **설명**:  
  유저에게 웹 페이지를 띄웁니다.  
  - `type:number`: 웹 페이지 유형
  - `url:string`: 표시할 웹 페이지 URL.  
  - `message:string`: 웹페이지 상단에 표시할 메시지(영어).  

- **파라미터**:  
  - **`type:number`**: 웹페이지 유형.  
  - **`url:string`**: 웹페이지 URL.  
  - **`message:string`**: 상단에 표시할 영어 메시지.  

- **반환값**:  
  - 없음.  

- **예제**:  
  ```lua
  me:web(0, "http://example.com", "Visit our site!")
  ```
---

### `birthday(value:number)`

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

### `active(item_obj:fb.game.item)`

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


### `dialog(target, message:string, [show_prev:boolean], [show_next:boolean])`

- **설명**:  
  대화(다이얼로그) 창을 표시합니다.  
  - `target`: 다이얼로그를 표시할 대화 상대 객체 (`fb.game.object` 또는 `fb.model.object`, 예: NPC 모델, 몬스터 모델 등).  
  - `message:string`: 다이얼로그에 표시할 영어 메시지.  
  - `show_prev:boolean` (선택): "Prev" 버튼을 표시할지 여부. 기본값은 `true`.  
  - `show_next:boolean` (선택): "Next" 버튼을 표시할지 여부. 기본값은 `true`.  
  - 유저가 버튼을 누르면, 아래 값 중 하나를 반환합니다:  
    - `DIALOG_RESULT_NEXT` (다음으로 진행)  
    - `DIALOG_RESULT_QUIT` (창을 닫음)  

- **파라미터**:  
  - **`target:fb.game.object|fb.model.object`**: 다이얼로그를 표시할 객체 모델 (NPC, MOB, 등).  
  - **`message:string`**: 표시할 영어 메시지.  
  - **`show_prev:boolean`** (선택, 기본값 `true`): "Prev" 버튼을 표시할지 여부.  
  - **`show_next:boolean`** (선택, 기본값 `false`): "Next" 버튼을 표시할지 여부.  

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


### `list(target, message:string, options:table)`

- **설명**:  
  리스트 다이얼로그 창을 표시합니다.  
  - `target`: 다이얼로그를 표시할 대화 상대 객체 (`fb.game.object`, 예: NPC 모델, 몬스터 모델 등).  
  - `message:string`: 다이얼로그 상단에 표시할 영어 메시지.  
  - `options:table`: `{ "Option1", "Option2", ... }` 형태의 선택지 리스트를 제공합니다.  
  - 유저가 옵션을 선택하면, 선택된 옵션의 인덱스를 반환합니다. 취소하거나 잘못된 호출일 경우 `nil`을 반환합니다.

- **파라미터**:  
  - **`target:fb.game.object|fb.model.object`**: 다이얼로그를 표시할 객체 모델 (NPC, MOB, 등).  
  - **`message:string`**: 다이얼로그에 표시할 영어 메시지.  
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
### `input(target, prompt:string, [prefix:string, suffix:string, length:number, prev:boolean])`

- **설명**:  
  유저에게 입력창을 표시하여 문자열을 입력받습니다.  
  - **기본 모드** (인자 2개):  
    - `target`과 `prompt:string`만 전달하면, 단순 문자열 입력창을 띄웁니다.  
    - 사용자가 값을 입력하고 확인하면, 입력된 문자열을 반환합니다.  
    - 사용자가 “Quit”(취소) 버튼을 누르면 `nil`을 반환합니다.  
  - **확장 모드** (인자 ≥ 4개):  
    - `prompt:string` 외에 `prefix:string`, `suffix:string`, `length:number`, `prev:boolean`을 전달하여,  
      - 입력 필드 위쪽에 `prefix`를, 아래쪽에 `suffix`를 고정으로 표시할 수 있습니다.  
      - `length:number`를 지정하면 입력 가능한 최대 글자 수를 제한합니다 (`uint8_t` 범위).  
      - `prev:boolean`이 `true`이면 “Prev” 버튼을 함께 표시합니다.  
    - 사용자가 “Quit” 버튼을 누르면 `DIALOG_RESULT_QUIT` 값을 반환합니다.  

- **파라미터**:  
  1. **`target:fb.game.object|fb.model.object`**  
     입력창을 표시할 대상 객체(예: NPC 모델, 몬스터 모델 등).  
  2. **`prompt:string`**  
     입력창 상단에 표시할 영어 메시지.  
  3. **`prefix:string`** (선택, 확장 모드에서만 사용)  
     입력 필드 위쪽에 고정으로 표시할 영어 문자열.  
  4. **`suffix:string`** (선택, 확장 모드에서만 사용)  
     입력 필드 아래쪽에 고정으로 표시할 영어 문자열.  
  5. **`length:number`** (선택, 확장 모드에서만 사용)  
     입력 가능한 최대 글자 수 (`uint8_t` 범위). 지정하지 않으면 제한 없음.  
  6. **`prev:boolean`** (선택, 확장 모드에서만 사용)  
     `true`로 설정 시 “Prev” 버튼을 함께 표시합니다. 기본값은 `false`.  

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

### `menu(target, title:string, options:table)`

- **설명**:  
  메뉴 창을 띄워 사용자 선택을 반환합니다.  
  - `target`: 메뉴를 표시할 객체(`fb.game.object`/`fb.model.object`).  
  - `title`: 메뉴 상단에 표시할 영어 메시지.  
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


### `slot(target, message:string, slots:table)`

- **설명**:  
  인벤토리의 특정 슬롯 또는 여러 슬롯을 선택할 수 있는 다이얼로그를 표시합니다.  
  - `target`: 대화 상대 객체 (`fb.game.object` 또는 `fb.model.object`, 예: NPC 모델, 몬스터 모델 등).  
  - `message:string`: 다이얼로그 상단에 표시할 영어 메시지.  
  - `slots:table`: `{ idx1, idx2, … }` 형태의 숫자 배열로, 표시하고자 하는 인벤토리 슬롯 번호(1 기반)를 나열합니다.  
    - 예) `{2, 5, 7}`이면 슬롯 2, 5, 7에 있는 아이템 목록만 다이얼로그에 표시합니다.  
  - 다이얼로그에는 각 슬롯에 해당하는 아이템 이름과 개수가 표시되고, 유저는 목록에서 하나를 선택할 수 있습니다.  
  - 사용자가 슬롯을 선택하면, 해당 슬롯 번호(1 기반)를 **`number`**로 반환합니다.  
  - 사용자가 취소하거나 선택 없이 창을 닫으면 **`nil`**을 반환합니다.

- **파라미터**:  
  1. **`target:fb.game.object|fb.model.object`**  
     다이얼로그를 표시할 객체 모델 (NPC, 몹 등).  
  2. **`message:string`**  
     다이얼로그 상단에 표시할 영어 메시지.  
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