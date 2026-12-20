"""Special-purpose vs general-purpose text class for a GUI editor.

Illustrates A Philosophy of Software Design, chapter 6 (pp. 41-44). The book gives the
method names (backspace, delete, deleteSelection; insert, delete, changePosition) in Java;
this Python version, the UI operations, the line counts and the "new feature" are the vault's.
A Position is a plain character offset here, which is a simplification of the book's type.
"""
import inspect

# ---------- design A: special-purpose text class (one method per UI action) ----------


class SpecialText:
    def __init__(self, s=""):
        self.s = s

    def type_char(self, cursor, ch):
        self.s = self.s[:cursor] + ch + self.s[cursor:]
        return cursor + 1

    def backspace(self, cursor):
        if cursor == 0:
            return 0
        self.s = self.s[:cursor - 1] + self.s[cursor:]
        return cursor - 1

    def delete(self, cursor):
        self.s = self.s[:cursor] + self.s[cursor + 1:]
        return cursor

    def delete_selection(self, sel):
        start, end = sel
        self.s = self.s[:start] + self.s[end:]
        return start

    def cut_selection(self, sel):
        start, end = sel
        cut = self.s[start:end]
        self.delete_selection(sel)
        return cut


def special_ui_backspace(text, cursor):
    return text.backspace(cursor)


def special_ui_delete_key(text, cursor):
    return text.delete(cursor)


def special_ui_delete_selection(text, cursor, sel):
    return text.delete_selection(sel)


def special_ui_cut(text, cursor, sel):
    return text.cut_selection(sel), sel[0]


# ---------- design B: general-purpose text class (insert / delete range / positions) ----------


class GeneralText:
    def __init__(self, s=""):
        self.s = s

    def insert(self, position, new_text):
        self.s = self.s[:position] + new_text + self.s[position:]

    def delete(self, start, end):
        self.s = self.s[:start] + self.s[end:]

    def change_position(self, position, num_chars):
        return max(0, min(len(self.s), position + num_chars))

    def read(self, start, end):
        return self.s[start:end]


def general_ui_backspace(text, cursor):
    new = text.change_position(cursor, -1)
    text.delete(new, cursor)
    return new


def general_ui_delete_key(text, cursor):
    text.delete(cursor, text.change_position(cursor, 1))
    return cursor


def general_ui_delete_selection(text, cursor, sel):
    text.delete(*sel)
    return sel[0]


def general_ui_cut(text, cursor, sel):
    cut = text.read(*sel)
    text.delete(*sel)
    return cut, sel[0]


# ---------- the same UI script on both designs ----------

START = "hello big world"


def script(text, ui):
    """cursor at 5: backspace, delete key, delete selection [6, 9), then cut the first 2 chars."""
    cursor = 5
    cursor = ui["backspace"](text, cursor)
    cursor = ui["delete"](text, cursor)
    cursor = ui["delete_selection"](text, cursor, (cursor + 1, cursor + 4))
    clip, cursor = ui["cut"](text, cursor, (0, 2))
    return text.s, clip


def public_methods(cls):
    return [n for n, f in inspect.getmembers(cls, inspect.isfunction) if not n.startswith("_")]


def code_lines(*funcs):
    """Non-blank, non-comment lines of code in the given functions."""
    total = 0
    for f in funcs:
        for line in inspect.getsource(f).splitlines():
            t = line.strip()
            if t and not t.startswith("#") and not t.startswith('"""'):
                total += 1
    return total


SPECIAL_UI = dict(backspace=special_ui_backspace, delete=special_ui_delete_key,
                  delete_selection=special_ui_delete_selection, cut=special_ui_cut)
GENERAL_UI = dict(backspace=general_ui_backspace, delete=general_ui_delete_key,
                  delete_selection=general_ui_delete_selection, cut=general_ui_cut)


# ---------- a new UI feature: delete the word left of the cursor ----------


def special_ui_delete_word_left(text, cursor):
    return text.delete_word_left(cursor)           # needs a NEW method in SpecialText


def special_text_delete_word_left(self, cursor):   # what SpecialText would have to gain
    head = self.s[:cursor].rstrip(" ")
    start = head.rfind(" ") + 1
    self.s = self.s[:start] + self.s[cursor:]
    return start


def general_ui_delete_word_left(text, cursor):    # only UI code; GeneralText is untouched
    head = text.read(0, cursor).rstrip(" ")
    start = head.rfind(" ") + 1
    text.delete(start, cursor)
    return start


def main() -> None:
    results = {}
    for name, cls, ui in (("special", SpecialText, SPECIAL_UI), ("general", GeneralText, GENERAL_UI)):
        results[name] = script(cls(START), ui)
    assert results["special"] == results["general"]
    print(f"start text: {START!r}")
    print(f"after the script, both designs give: {results['special'][0]!r} (clipboard {results['special'][1]!r})\n")

    sm, gm = public_methods(SpecialText), public_methods(GeneralText)
    sl = code_lines(*SPECIAL_UI.values())
    gl = code_lines(*GENERAL_UI.values())
    st = code_lines(*(getattr(SpecialText, m) for m in sm))
    gt = code_lines(*(getattr(GeneralText, m) for m in gm))
    print(f"{'':28}{'special':>9}{'general':>9}")
    print(f"{'text-class public methods':28}{len(sm):>9}{len(gm):>9}")
    print(f"{'text-class lines of code':28}{st:>9}{gt:>9}")
    print(f"{'UI lines of code (4 ops)':28}{sl:>9}{gl:>9}")
    print(f"{'total lines':28}{st + sl:>9}{gt + gl:>9}")
    ui_named = {"backspace", "delete", "delete_selection", "cut_selection"}   # one per UI key or action
    print(f"{'methods named after a UI key':28}{len(ui_named & set(sm)):>9}{len(ui_named & (set(gm) - {'delete'})):>9}\n")

    # New feature: ctrl+backspace. How many places must change?
    before = {"special": st, "general": gt}
    sw = code_lines(special_text_delete_word_left)
    st_after = st + sw
    sample = "alpha beta gamma"
    g = GeneralText(sample)
    cur = general_ui_delete_word_left(g, len(sample))
    s = SpecialText(sample)
    cur2 = special_text_delete_word_left(s, len(sample))
    assert (g.s, cur) == (s.s, cur2)
    print("new feature: delete the word left of the cursor (ctrl+backspace)")
    print(f"{'':28}{'special':>9}{'general':>9}")
    # The special class has no method that can do it; the general class already can (the call below works unchanged).
    added = {"special": 0 if hasattr(SpecialText, "delete_word_left") else 1, "general": 0}
    print(f"{'text-class methods added':28}{added['special']:>9}{added['general']:>9}")
    print(f"{'places that change':28}{1 + added['special']:>9}{1 + added['general']:>9}")
    print(f"{'text-class lines added':28}{sw:>9}{0:>9}")
    print(f"{'UI lines added':28}{code_lines(special_ui_delete_word_left):>9}{code_lines(general_ui_delete_word_left):>9}")
    print(f"result on {sample!r}: {g.s!r}")


if __name__ == "__main__":
    main()
