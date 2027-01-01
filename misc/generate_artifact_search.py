#!/usr/bin/env python3
"""Generates gui/at_artifact_search.gui, the artifact name search.

The GUI can't check whether a text contains another one. It can only trim a set of
characters from its start or end, and compare texts. So the search goes letter by
letter: trim everything before the first letter of the search text, then trim each of
its letters in turn. If a trim changes nothing, that letter isn't there, so try again
from the next occurrence of the first letter.

- Once per search (AT_ArtifactSearchStart, or Enter in AT_ArtifactSearchEdit), the
  search text is split into letters. Each letter is a set with its lower and upper case.
  It's found with one yes / no check for each bit of its code.
- Once per search and artifact (AT_ArtifactSearchMatch), the letters are checked. A state
  can't stop halfway, but it can choose the next state, so most artifacts stop early:
  - at_search_match: find the first letter, and check the second one
  - at_search_step_0 and 1: check one more letter, or find the first letter again after a
    wrong one
  - at_search_report: report the artifact to script, if all letters are right
- When no artifact is being checked anymore, script filters and sorts the reported
  artifacts as usual.

States triggered by other states may run later, when other artifacts have been checked in
between, and an artifact may be triggered twice. So all progress is stored for each
artifact, and the steps depend only on it:
- at_search_rest: the text after the first letter, to find it again
- at_search_text: the text after the last right letter
- at_search_index: the next letter to check

A trim removes all repetitions of a letter at once. To count them, the text before the
trim is compared with one or two letters plus the text after it. If it's neither, there
are 3 or more.

The game trims bytes, not characters. Characters with accents and of other alphabets
have 2 or 3 bytes in UTF-8: a lead byte, and 1 or 2 more from 0x80 to 0xBF. So each byte
is a separate letter here, and accents must be typed to find them. The lead byte of the
first character isn't checked.

Links in names are skipped only to find the first letter, so the search text can't be
partly inside a link.

Only the first LETTERS letters are checked, and the text after an unknown byte is
ignored. Run this script again only after changing it, not for new artifacts or
versions.
"""
from pathlib import Path

LETTERS = 32  # Letters of the search text to check, only affects the start of a search
# GUI code can't contain single bytes, only characters. So bytes from 0x80 to 0xBF are
# written with the lead byte 0xD4, which no name should have (rare Cyrillic and Armenian).
LOW_BYTES = [chr(0x500 + i) for i in range(0x20)]  # 0x80 to 0x9F
HIGH_BYTES = [chr(0x520 + i) for i in range(0x20)]  # 0xA0 to 0xBF
# Lead bytes of Latin, Greek, Cyrillic, Chinese, Japanese, and Korean, and of punctuation
LEAD_BYTES = [[i] for i in range(0xC2, 0xD0)] + [[0xD0, 0xD1], [0xD2], [0xD3]] + [[i] for i in range(0xE1, 0xEE)] + [[0xEF]]
CYRILLIC_LEADS = f"at_search_lead_{LEAD_BYTES.index([0xD0, 0xD1])}"


def get_lead_character(lead):
    """A character with this lead byte."""
    return (bytes([lead, 0x90]) if lead < 0xE0 else bytes([lead, 0x90, 0x90])).decode()


# Each item is a letter, with the lower case before the upper case. They differ by 0x20 in
# ASCII, and also in the last byte of most accented letters (e.g. C3 A9 and C3 89), and of
# Cyrillic ones, if the lead bytes 0xD0 and 0xD1 are the same letter.
ALPHABET = [c + c.upper() for c in "abcdefghijklmnopqrstuvwxyz"]
ALPHABET += [" ", "-_"] + list("0123456789.,:;!?&/+")
ALPHABET += [high + low for low, high in zip(LOW_BYTES, HIGH_BYTES)]
# The next item is in localization, as quotes and parentheses can cause problems in GUI
# code. It matches any of them, regardless of their number.
QUOTES = "Localize('AT_SEARCH_QUOTES')"
QUOTES_CODE = len(ALPHABET) + 1
# Names can contain links, e.g. to a character. Their code starts and ends with the byte 0x15,
# which the game also uses for #! in localization.
FORMAT_BYTE = "TrimBackChars(Localize('AT_SEARCH_FORMAT_END'), '!')"
# The last items are the lead bytes, which are found when a search starts
BITS = (QUOTES_CODE + len(LEAD_BYTES)).bit_length()
OUTPUT = Path(__file__).parent.parent / "gui/at_artifact_search.gui"

# A state triggered by name only works if it animates something, otherwise the game logs
# "Animation triggered has no valid state properties or sound effects"
ANIMATED = "alpha = 1"

LOWER = "'abcdefghijklmnopqrstuvwxyz-" + "".join(HIGH_BYTES) + "'"
UPPER = "'ABCDEFGHIJKLMNOPQRSTUVWXYZ_" + "".join(LOW_BYTES) + "'"
TYPED = "at_artifact_name_search_typed"  # The text in the search field
SEARCH = "at_artifact_name_search"  # The text of the last search
SEARCH_ID = "at_search_id"  # Different for each search, to run it once for each artifact
NAME = "Scope.Artifact.GetNameNoTooltip"
NO_MATCH = "'~'"  # Not in the alphabet, so it's never trimmed
SECOND = "'i'"  # Index of the second letter
ARTIFACT_ID = "UIntToString(Scope.Artifact.GetID)"
APPLY_FRAMES = 5  # Frames to wait for new rows to be created, and between checks if all are done


def get(name):
    return f"GetVariableSystem.Get('{name}')"


def put(name, value):
    return f"GetVariableSystem.Set('{name}', {value})"


def get_own(name):
    """A variable of the current artifact."""
    return f"GetVariableSystem.Get(Concatenate('{name}_', {ARTIFACT_ID}))"


def put_own(name, value):
    return f"GetVariableSystem.Set(Concatenate('{name}_', {ARTIFACT_ID}), {value})"


def get_letter(name, index):
    """A variable of the letter with this index, which is a text with one i for each letter before it."""
    return f"GetVariableSystem.Get(Concatenate('{name}_', {index}))"


def trigger(state):
    return f"PdxGuiWidget.TriggerAnimation({state})"


def execute(gui, scopes=""):
    return f"GetScriptedGui({gui}).Execute(GuiScope.SetRoot(GetPlayer.MakeScope){scopes}.End)"


def trim(text, chars):
    return f"TrimFrontChars({text}, {chars})"


def count_letter(text, rest, lower, upper):
    """How often the text has the letter before the rest: '1', '2', or '3' for 3 or more."""
    single = f"Or(EqualTo_string({text}, Concatenate({lower}, {rest})), EqualTo_string({text}, Concatenate({upper}, {rest})))"
    pairs = [f"EqualTo_string({text}, Concatenate({first}, Concatenate({second}, {rest})))" for first in (lower, upper) for second in (lower, upper)]
    double = f"Or(Or({pairs[0]}, {pairs[1]}), Or({pairs[2]}, {pairs[3]}))"
    return f"Select_CString({single}, '1', Select_CString({double}, '2', '3'))"


def count_found(text, rest, index):
    return count_letter(text, rest, get_letter("at_search_lower", index), get_letter("at_search_upper", index))


def is_wrong_count(found, index):
    """Whether this count isn't one of the right counts of the letter."""
    return f"Not(StringIsEmpty({trim(get(found), get_letter('at_search_count', index))}))"


def is_wrong(text, rest, index):
    """Whether the text doesn't start with this letter, or has it too rarely or too often in a row."""
    return f"Or(Or(StringIsEmpty({get_letter('at_search_letter', index)}), EqualTo_string({rest}, {text})), {is_wrong_count('at_search_found', index)})"


def is_first_wrong():
    """Whether the first letter was found too rarely in a row."""
    return is_wrong_count("at_search_first_found", "''")


def trim_back(text, chars):
    return f"TrimBackChars({text}, {chars})"


def concatenate(parts):
    """All parts in this order, nested as little as possible."""
    if len(parts) == 1:
        return parts[0]
    middle = len(parts) // 2
    return f"Concatenate({concatenate(parts[:middle])}, {concatenate(parts[middle:])})"


def alphabet_steps():
    """For each bit, stores the letters with and without this bit in their code."""
    for i, leads in enumerate(LEAD_BYTES):
        yield put(f"at_search_lead_{i}", concatenate([trim_back(f"'{get_lead_character(lead)}'", f"'{LOW_BYTES[0x10]}'") for lead in leads]))
    # Codes start at 1, so that no letter is left if the text is empty
    codes = list(enumerate(ALPHABET, 1))
    lead_codes = [(QUOTES_CODE + 1 + i, get(f"at_search_lead_{i}")) for i in range(len(LEAD_BYTES))]
    yield put("at_search_leads", concatenate([lead for _, lead in lead_codes]))
    yield put("at_search_alphabet", concatenate([f"'{''.join(ALPHABET)}'", QUOTES, get("at_search_leads")]))
    for bit in range(BITS):
        for value, name in ((1, "ones"), (0, "zeros")):
            parts = ["'" + "".join(c for i, c in codes if i >> bit & 1 == value) + "'"]
            parts += [chars for i, chars in [(QUOTES_CODE, QUOTES)] + lead_codes if i >> bit & 1 == value]
            yield put(f"at_search_{name}_{bit}", concatenate(parts))


def other_letters(text):
    """All letters except the first letter of the text, or all letters if it has none."""
    result = ""
    for bit in range(BITS):
        ones, zeros = get(f"at_search_ones_{bit}"), get(f"at_search_zeros_{bit}")
        part = f"Select_CString(EqualTo_string({trim(text, ones)}, {text}), {ones}, {zeros})"
        result = f"Concatenate({result}, {part})" if result else part
    return result


def edit_steps():
    # The GUI can't read the text of an edit field, only game code can. So let the game store
    # it as the name for saving a game rules preset, copy it, and restore the previous name.
    yield put("at_previous_preset_name", "GetGameRules.GetPresetSaveName")
    yield "AccessGameRules.OnPresetSaveNameEdit"
    yield put(TYPED, "GetGameRules.GetPresetSaveName")
    yield f"AccessGameRules.OnPresetSaveNameChange({get('at_previous_preset_name')})"
    yield "GetVariableSystem.Clear('at_previous_preset_name')"


def start_steps():
    alphabet, others, rest, after = get("at_search_alphabet"), get("at_search_others"), get("at_search_rest"), get("at_search_next")
    yield put(SEARCH, get(TYPED))
    yield from alphabet_steps()
    # Start after the first lead byte. In Cyrillic, almost every letter has the same one, so
    # finding it first would be very slow.
    yield put("at_search_rest", trim(get(SEARCH), get("at_search_leads")))
    for i in range(LETTERS):
        index = "i" * i
        letter, lower, upper = (get(f"at_search_{name}_{index}") for name in ("letter", "lower", "upper"))
        yield put("at_search_others", other_letters(rest))
        yield put(f"at_search_letter_{index}", trim(trim_back(alphabet, others), others))
        if i == 0:
            # The letters before and after the first one are skipped to find it, and also links
            before, behind = trim_back(trim_back(alphabet, others), letter), trim(trim(alphabet, others), letter)
            yield put("at_search_skip", concatenate([before, behind, FORMAT_BYTE]))
        yield put(f"at_search_lower_{index}", trim_back(letter, UPPER))
        yield put(f"at_search_upper_{index}", trim(letter, LOWER))
        yield put("at_search_next", trim(rest, letter))
        # The right counts of the letter in a row. At both ends, the name may have more.
        yield put("at_search_found", count_letter(rest, after, lower, upper))
        is_end = "StringIsEmpty('')" if i == 0 else f"StringIsEmpty({after})"
        or_more = f"Select_CString(EqualTo_string({get('at_search_found')}, '1'), '123', Select_CString(EqualTo_string({get('at_search_found')}, '2'), '23', '3'))"
        # These are several characters in one letter, so they can't be counted
        is_uncountable = f"Or(EqualTo_string({letter}, {QUOTES}), EqualTo_string({letter}, {get(CYRILLIC_LEADS)}))"
        yield put(f"at_search_count_{index}", f"Select_CString({is_uncountable}, '123', Select_CString({is_end}, {or_more}, {get('at_search_found')}))")
        yield put("at_search_rest", after)
    yield put(SEARCH_ID, f"Concatenate({get(SEARCH_ID)}, 'i')")
    yield execute("'at_artifacts_window_start_name_search_gui'")
    # Artifacts that already have a row. New rows are checked when they are created.
    yield "PdxGuiTriggerAllAnimations('at_search_match')"
    yield "PdxGuiTriggerAllAnimations('at_search_apply_0')"


def clear_steps():
    yield f"GetVariableSystem.Clear('{TYPED}')"
    yield f"GetVariableSystem.Clear('{SEARCH}')"


def find_steps(text):
    """Finds the first letter in the text. If nothing is trimmed from the place, it isn't there."""
    yield put("at_search_place", trim(text, get("at_search_skip")))
    yield put("at_search_rest", trim(get("at_search_place"), get("at_search_letter_")))
    yield put("at_search_first_found", count_found(get("at_search_place"), get("at_search_rest"), "''"))


def select_next(is_found, is_last):
    found = f"Select_CString({is_last}, 'at_search_report', 'at_search_next_step_0')"
    return f"Select_CString({is_found}, {found}, 'at_search_next_step_0')"


def unless_not_found(result):
    return f"Select_CString(EqualTo_string({get('at_search_rest')}, {get('at_search_place')}), 'at_search_done', {result})"


def match_steps():
    rest, after, second = get("at_search_rest"), get("at_search_next"), get("at_search_letter_i")
    yield put_own("at_search_checked", get(SEARCH_ID))
    yield from find_steps(NAME)
    yield put("at_search_next", trim(rest, second))
    yield put("at_search_found", count_found(rest, after, SECOND))
    is_second_wrong = f"And(Not(StringIsEmpty({second})), {is_wrong(rest, after, SECOND)})"
    yield put("at_search_is_wrong", f"Select_CString(Or({is_first_wrong()}, {is_second_wrong}), 'yes', 'no')")
    is_right = f"EqualTo_string({get('at_search_is_wrong')}, 'no')"
    yield put_own("at_search_rest", rest)
    yield put_own("at_search_text", f"Select_CString({is_right}, {after}, {NO_MATCH})")
    yield put_own("at_search_index", "'ii'")
    yield trigger(unless_not_found(select_next(is_right, f"StringIsEmpty({get('at_search_letter_ii')})")))


def step_steps(next_step):
    index, text, after, rest = get("at_search_index"), get("at_search_text"), get("at_search_next"), get("at_search_rest")
    is_right = f"EqualTo_string({get('at_search_is_wrong')}, 'no')"
    next_index = f"Concatenate({index}, 'i')"
    yield put("at_search_index", get_own("at_search_index"))
    yield put("at_search_text", get_own("at_search_text"))
    yield put("at_search_next", trim(text, get_letter("at_search_letter", index)))
    yield put("at_search_found", count_found(text, after, index))
    yield put("at_search_is_wrong", f"Select_CString({is_wrong(text, after, index)}, 'yes', 'no')")
    # Only used if the letter is wrong
    yield from find_steps(get_own("at_search_rest"))
    yield put("at_search_first", f"Select_CString({is_first_wrong()}, {NO_MATCH}, {rest})")
    is_only = f"And(StringIsEmpty({get('at_search_letter_i')}), Not({is_first_wrong()}))"
    found_first = unless_not_found(f"Select_CString({is_only}, 'at_search_report', '{next_step}')")
    is_last = f"StringIsEmpty({get_letter('at_search_letter', next_index)})"
    yield put_own("at_search_rest", f"Select_CString({is_right}, {get_own('at_search_rest')}, {rest})")
    yield put_own("at_search_text", f"Select_CString({is_right}, {after}, {get('at_search_first')})")
    yield put_own("at_search_index", f"Select_CString({is_right}, {next_index}, {SECOND})")
    yield trigger(f"Select_CString({is_right}, Select_CString({is_last}, 'at_search_report', '{next_step}'), {found_first})")


def report_steps():
    yield put("at_search_is_busy", "'yes'")
    # Report only once per search, and not for a previous search that was still running
    is_new = f"And(EqualTo_string({get_own('at_search_checked')}, {get(SEARCH_ID)}), Not(EqualTo_string({get_own('at_search_reported')}, {get(SEARCH_ID)})))"
    yield put("at_search_result", f"Select_CString({is_new}, 'at_artifacts_window_add_name_match_gui', 'at_artifacts_window_skip_name_match_gui')")
    yield put_own("at_search_reported", get_own("at_search_checked"))
    yield execute(get("at_search_result"), ".AddScope('artifact', Scope.Artifact.MakeScope)")


def state(name, steps=(), indent=1, next=None, duration=None, trigger_when=None):
    tabs = chr(9) * indent
    fields = [f'name = "{name}"', ANIMATED]
    if next:
        fields.append(f'next = "{next}"')
    if duration:
        fields.append(f"duration = {duration}")
    if trigger_when:
        fields.append(f'trigger_when = "[{trigger_when}]"')
    fields += [f'on_start = "[{step}]"' for step in steps]
    return f"{tabs}state = {{\n" + "".join(f"{tabs}\t{field}\n" for field in fields) + f"{tabs}}}"


def match_states():
    is_unchecked = f"Not(EqualTo_string({get_own('at_search_checked')}, {get(SEARCH_ID)}))"
    yield state("at_search_match", match_steps(), trigger_when=f"And(Not(StringIsEmpty({get(SEARCH)})), {is_unchecked})")
    # The game ignores a trigger for the state that it's just leaving, so a step can't repeat
    # itself. Two copies take turns, each after a state that leads to it.
    for i in range(2):
        yield state(f"at_search_next_step_{i}", [put("at_search_is_busy", "'yes'")], next=f"at_search_step_{i}")
        yield state(f"at_search_step_{i}", step_steps(f"at_search_next_step_{1 - i}"))
    yield state("at_search_report", report_steps())
    yield state("at_search_done")


def apply_states():
    def wait(name, next, steps=()):
        for i in range(APPLY_FRAMES):
            following = f"{name}_{i + 1}" if i < APPLY_FRAMES - 1 else next
            yield state(f"{name}_{i}", steps if i == 0 else (), 3, following, 0.01)

    # Wait until no artifact has been busy for a few frames
    yield from wait("at_search_apply", "at_search_wait_0")
    yield from wait("at_search_wait", "at_search_wait_end", [put("at_search_is_busy", "'no'")])
    yield state("at_search_wait_end", [trigger(f"Select_CString(EqualTo_string({get('at_search_is_busy')}, 'yes'), 'at_search_wait_0', 'at_search_apply_end')")], 3)
    gui = f"Select_CString(StringIsEmpty({get(SEARCH)}), 'at_artifacts_window_clear_name_search_gui', 'at_artifacts_window_apply_name_search_gui')"
    yield state("at_search_apply_end", [execute(gui)], 3)


def lines(key, steps, indent):
    return "\n".join(f'{indent}{key} = "[{step}]"' for step in steps)


OUTPUT.write_text(encoding="utf-8-sig", data=f"""# Generated by misc/generate_artifact_search.py, do not edit

template AT_ArtifactSearchEdit {{
{lines("ontextedited", edit_steps(), chr(9))}
{lines("onreturnpressed", start_steps(), chr(9))}
}}

template AT_ArtifactSearchStart {{
{lines("onclick", start_steps(), chr(9))}
}}

template AT_ArtifactSearchClear {{
{lines("onclick", clear_steps(), chr(9))}
}}

# Runs once for each artifact and search
template AT_ArtifactSearchMatch {{
{(chr(10) * 2).join(match_states())}
}}

types at_types_artifact_search {{
	# Outside the list, which only has the displayed artifacts
	type at_artifact_matcher = widget {{
		size = {{ 0 0 }}
		alwaystransparent = yes

		widget = {{
			size = {{ 0 0 }}

{(chr(10) * 2).join(apply_states())}
		}}

		flowcontainer = {{
			visible = "[Not(StringIsEmpty({get(SEARCH)}))]"
			datamodel = "[GetPlayer.MakeScope.GetList('at_artifacts_window_all_artifacts')]"

			item = {{
				widget = {{
					size = {{ 0 0 }}
					using = AT_ArtifactSearchMatch
				}}
			}}
		}}
	}}
}}
""")
