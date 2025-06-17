# Built-in Functions Documentation (Achievement)

## Table of Contents
- [Achievement Object Functions](#achievement-object-functions)

---
## Achievement Object Functions
<a name="achievement-object-functions"></a>

### `model()`
1. **설명**: Achievement의 모델 객체를 반환합니다.
2. **파라미터**:
   - 없음
3. **반환값**: `fb.model.achievement`: Achievement 모델 객체
4. **예제**:
```lua
local achievement = --[[fb.game.achievement 객체]]
local model = achievement:model()
```

### `text()`
1. **설명**: Achievement의 텍스트를 반환합니다. 사용자 정의 텍스트가 있으면 그것을 반환하고, 없으면 모델의 텍스트를 반환합니다.
2. **파라미터**:
   - 없음
3. **반환값**: `string`: Achievement 텍스트
4. **예제**:
```lua
local achievement = --[[fb.game.achievement 객체]]
me:message(achievement:text())
``` 