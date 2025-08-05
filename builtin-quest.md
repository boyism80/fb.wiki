## Built-in Functions Documentation (Quest)

This document describes functions available to quest type objects.

- [model](mdc:#fb-game-quest::model)
- [step](mdc:#fb-game-quest::step)
- [progress](mdc:#fb-game-quest::progress)
- [inc_progress](mdc:#fb-game-quest::inc_progress)
- [inc_step](mdc:#fb-game-quest::inc_step)
- [complete](mdc:#fb-game-quest::complete)
- [completed](mdc:#fb-game-quest::completed)
- [completed_progress](mdc:#fb-game-quest::completed_progress)
- [completed_step](mdc:#fb-game-quest::completed_step)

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
      -- Access model properties
  end
  ```

---

<a id="fb-game-quest::step"></a>
### step
#### `step()`

- **Description**:  
  Returns the current step number of the quest.
- **Parameters**:  
  - None
- **Return Value**:  
  - `integer`: Current step number (1-based)
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local current_step = quest:step()
      me:message("Current step: " .. current_step)
  end
  ```

---

<a id="fb-game-quest::progress"></a>
### progress
#### `progress()`

- **Description**:  
  Returns the current progress value of the quest.
- **Parameters**:  
  - None
- **Return Value**:  
  - `integer`: Current progress value
- **Example**:  
  ```lua
  -- This is a real usage example from game scripts
  local quest = me:quest(1001)
  if quest then
      local progress = quest:progress()
      me:message("Progress: " .. progress)
  end
  ```

---

<a id="fb-game-quest::inc_progress"></a>
### inc_progress
#### `inc_progress(value:integer)`

- **Description**:  
  Increases the quest progress by the specified value.
- **Parameters**:  
  - `value:integer` (optional): Amount to increase progress (default: 1)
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
#### `inc_step(value:integer)`

- **Description**:  
  Increases the quest step by the specified value.
- **Parameters**:  
  - `value:integer` (optional): Amount to increase step (default: 1)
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