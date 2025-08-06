## Built-in Functions Documentation (Quest)

This document describes functions available to quest type objects.

- [model](#fb-game-quest::model)
- [step](#fb-game-quest::step)
- [progress](#fb-game-quest::progress)
- [param](#fb-game-quest::param)
- [inc_progress](#fb-game-quest::inc_progress)
- [inc_step](#fb-game-quest::inc_step)
- [complete](#fb-game-quest::complete)
- [completed](#fb-game-quest::completed)
- [completed_progress](#fb-game-quest::completed_progress)
- [completed_step](#fb-game-quest::completed_step)

---

<a id="fb-game-quest::model"></a>
### model
#### `model()`

- **Description**:  
  Returns the quest model for the current step.
- **Parameters**:  
  - None
- **Return Value**:  
  - `fb.model.quest`: The quest model object for the current step
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local model = quest:model()
      me:message("Quest model: " .. model:name())
  end
  ```

---

<a id="fb-game-quest::step"></a>
### step
Provides functionality to get or set the quest step.

#### `step()`
- **Description**:  
  Returns the current step number of the quest.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current step number (1-based)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local current_step = quest:step()
      me:message("Current step: " .. current_step)
  end
  ```

#### `step(value:number)`
- **Description**:  
  Sets the quest step to the specified value.
- **Parameters**:  
  - `value:number`: New step number to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      quest:step(3)  -- Set quest to step 3
      me:message("Quest step set to 3")
  end
  ```

---

<a id="fb-game-quest::progress"></a>
### progress
Provides functionality to get or set the quest progress.

#### `progress()`
- **Description**:  
  Returns the current progress value of the quest.
- **Parameters**:  
  - None
- **Return Value**:  
  - `number`: Current progress value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local progress = quest:progress()
      me:message("Progress: " .. progress)
  end
  ```

#### `progress(value:number)`
- **Description**:  
  Sets the quest progress to the specified value.
- **Parameters**:  
  - `value:number`: New progress value to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      quest:progress(50)  -- Set progress to 50
      me:message("Quest progress set to 50")
  end
  ```

---

<a id="fb-game-quest::param"></a>
### param
Provides functionality to get or set the quest parameter.

#### `param()`
- **Description**:  
  Returns the current quest parameter string.
- **Parameters**:  
  - None
- **Return Value**:  
  - `string`: Current quest parameter
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local param = quest:param()
      me:message("Quest parameter: " .. param)
  end
  ```

#### `param(value:string)`
- **Description**:  
  Sets the quest parameter to the specified string.
- **Parameters**:  
  - `value:string`: New parameter string to set
- **Return Value**:  
  - None
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      quest:param("custom_data")  -- Set parameter to "custom_data"
      me:message("Quest parameter set")
  end
  ```

---

<a id="fb-game-quest::inc_progress"></a>
### inc_progress
#### `inc_progress([value:number])`

- **Description**:  
  Increases the quest progress by the specified value.
- **Parameters**:  
  - `value:number` (optional): Amount to increase progress (default: 1)
- **Return Value**:  
  - `boolean`: true if successful, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local success = quest:inc_progress(5)
      if success then
          me:message("Progress increased by 5")
      end
  end
  ```

---

<a id="fb-game-quest::inc_step"></a>
### inc_step
#### `inc_step([value:number])`

- **Description**:  
  Increases the quest step by the specified value.
- **Parameters**:  
  - `value:number` (optional): Amount to increase step (default: 1)
- **Return Value**:  
  - `boolean`: true if successful, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local success = quest:inc_step(1)
      if success then
          me:message("Advanced to next step")
      end
  end
  ```

---

<a id="fb-game-quest::complete"></a>
### complete
#### `complete()`

- **Description**:  
  Completes the quest.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: true if successful, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local success = quest:complete()
      if success then
          me:message("Quest completed!")
      end
  end
  ```

---

<a id="fb-game-quest::completed"></a>
### completed
#### `completed()`

- **Description**:  
  Checks if the quest is completed.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: true if quest is completed, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      if quest:completed() then
          me:message("Quest is already completed")
      end
  end
  ```

---

<a id="fb-game-quest::completed_progress"></a>
### completed_progress
#### `completed_progress()`

- **Description**:  
  Checks if the current step progress is completed.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: true if current step progress is completed, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      if quest:completed_progress() then
          me:message("Current step progress is complete")
      end
  end
  ```

---

<a id="fb-game-quest::completed_step"></a>
### completed_step
#### `completed_step()`

- **Description**:  
  Checks if all quest steps are completed.
- **Parameters**:  
  - None
- **Return Value**:  
  - `boolean`: true if all steps are completed, false otherwise
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      if quest:completed_step() then
          me:message("All quest steps are completed")
      end
  end
  ``` 