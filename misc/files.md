# Files

## Vanilla Files and Objects

### Explicit

* `common/character_interactions/00_artifact_interactions.txt`
  * `destroy_artifact_interaction`
* `common/decisions/dlc_decisions/ep_3/06_ep3_laamp_decisions.txt`
  * `visit_local_settlement_decision`
* `common/scripted_effects/00_ep1_artifact_effects.txt`
  * `destroy_artifact_aniconist_effect`
* `events/dlc/ep3/ep3_laamp_decision_events.txt`
  * `ep3_laamp_decision_event.1000`
  * `ep3_laamp_decision_event.1001`
  * `ep3_laamp_decision_event.1020`
  * `ep3_laamp_decision_event.1021`
  * `ep3_laamp_decision_event.1060`
  * `ep3_laamp_decision_event.1061`
  * `ep3_laamp_decision_event.1063`
  * `ep3_laamp_decision_event.1065`
* `gui/window_inventory.gui`
  * Entire file

### Implicit

* `common/artifacts/types/00_types.txt`
  * Entire file
    * => `common/script_values/at_gui_values.txt`
* `common/modifiers/00_artifact_modifiers.txt`
  * Entire file
    * => `common/scripted_triggers/at_artifact_modifier_triggers.txt`
* `common/modifiers/00_historical_artifact_modifiers.txt`
  * Entire file
    * => `common/scripted_triggers/at_artifact_modifier_triggers.txt`
* `common/scripted_triggers/00_pet_triggers.txt`
  * `can_laamp_sell_eagle_trigger`
    * => `common/scripted_triggers/at_event_triggers.txt`
      * `at_can_laamp_sell_eagle_trigger`
