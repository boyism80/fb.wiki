# Built-in Functions Documentation (Achievement)

## Table of Contents
- [Achievement Object Functions](#achievement-object-functions)

---
## Achievement Object Functions
<a name="achievement-object-functions"></a>

### `model()`
1. **Description**: Returns the model object of the Achievement.
2. **Parameters**:
   - None
3. **Return Value**: `fb.model.achievement`: Achievement model object
4. **Example**:
```lua
local achievement = --[[fb.game.achievement object]]
local model = achievement:model()
```

### `text()`
1. **Description**: Returns the text of the Achievement. If there is custom text, it returns that; otherwise, it returns the model's text.
2. **Parameters**:
   - None
3. **Return Value**: `string`: Achievement text
4. **Example**:
```lua
local achievement = --[[fb.game.achievement object]]
me:message(achievement:text())
``` 