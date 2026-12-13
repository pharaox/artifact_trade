# Files

## Vanilla Files and Objects

### Explicit

* `common/character_interactions/00_artifact_interactions.txt`
  * `destroy_artifact_interaction`
* `common/decisions/dlc_decisions/ep_3/06_ep3_laamp_decisions.txt`
  * `visit_local_settlement_decision`
* `common/decisions/dlc_decisions/gdp/gdp_visit_holding_decision.txt`
  * `gdp_visit_holding_decision`
* `common/scripted_effects/00_ep1_artifact_effects.txt`
  * `destroy_artifact_aniconist_effect`
* `common/scripted_triggers/gdp_visit_holding_triggers.txt`
  * `visit_holding_guilds_blocked_trigger`
* `events/dlc/ep3/ep3_laamp_decision_events.txt`
  * `ep3_laamp_decision_event.1000`
  * `ep3_laamp_decision_event.1001`
  * `ep3_laamp_decision_event.1020`
  * `ep3_laamp_decision_event.1021`
  * `ep3_laamp_decision_event.1060`
  * `ep3_laamp_decision_event.1061`
  * `ep3_laamp_decision_event.1063`
  * `ep3_laamp_decision_event.1065`
* `events/dlc/gdp/gdp_visit_holding_decision_event.txt`
  * `gdp_visit_holding_decision_event.1110`
* `gui/window_inventory.gui`
  * Entire file

### Implicit

* `common/artifacts/types/00_types.txt`
  * Entire file
    * => `common/script_values/at_gui_values.txt`
* `common/event_themes/00_event_themes.txt`
  * `merchant`: icon and sound
    * => `events/at_decision_events_1000.txt`
      * `at_decision_events.1000`: `override_icon` and `override_sound` for merchants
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
* `events/dlc/gdp/gdp_visit_holding_decision_event.txt`
  * `gdp_visit_holding_decision_event.1000`: title, description, and leave option texts
    * => `events/at_decision_events_1000.txt`
      * `at_decision_events.1000`: title, description, and leave option texts for merchants
* `localization/english/dlc/gdp/gdp_visit_holding_decision_event_l_english.yml`
  * `gdp_visit_holding_decision_tt`
    * => `localization/replace/english/zzz_at_vls_decision_l_english.yml`
      * `vls_decision_slot_1_vanilla_merchant_tt_overwrite`: the vanilla tooltip without buying artifacts
