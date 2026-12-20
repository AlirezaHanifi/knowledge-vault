"""Exception aggregation in a tiny URL dispatcher (Figures 10.1 and 10.2),
and a substring that throws vs one that clips (section 10.5).

Standard library only, deterministic. Counts try/except sites with ast, so the
numbers come from the code below, not from a hand count.
"""
import ast
import inspect
import sys


class NoSuchParameter(Exception):
    """Aborts the current request; carries the message for the error response."""


def get_parameter(params, name):
    if name not in params:
        raise NoSuchParameter(f"parameter '{name}' not present in URL")
    return params[name]


# ---- Version A (Figure 10.1): a handler around every call ------------------

def a_photo(params):
    try:
        photo = get_parameter(params, "photo_id")
    except NoSuchParameter as e:
        return f"400 {e}"
    try:
        message = get_parameter(params, "message")
    except NoSuchParameter as e:
        return f"400 {e}"
    return f"200 photo {photo}: {message}"


def a_user(params):
    try:
        user = get_parameter(params, "user_id")
    except NoSuchParameter as e:
        return f"400 {e}"
    return f"200 user {user}"


def a_login(params):
    try:
        login = get_parameter(params, "login")
    except NoSuchParameter as e:
        return f"400 {e}"
    try:
        get_parameter(params, "password")
    except NoSuchParameter as e:
        return f"400 {e}"
    return f"200 welcome {login}"


# ---- Version B (Figure 10.2): one handler in the dispatcher ----------------

def b_photo(params):
    return f"200 photo {get_parameter(params, 'photo_id')}: {get_parameter(params, 'message')}"


def b_user(params):
    return f"200 user {get_parameter(params, 'user_id')}"


def b_login(params):
    login = get_parameter(params, "login")
    get_parameter(params, "password")
    return f"200 welcome {login}"


ROUTES_A = {"/photo": a_photo, "/user": a_user, "/login": a_login}
ROUTES_B = {"/photo": b_photo, "/user": b_user, "/login": b_login}


def dispatch_a(path, params):
    return ROUTES_A[path](params)


def dispatch_b(path, params):
    try:
        return ROUTES_B[path](params)
    except NoSuchParameter as e:  # the single handler
        return f"400 {e}"


def try_sites(*funcs):
    """Number of try statements in the source of the given functions."""
    total = 0
    for f in funcs:
        tree = ast.parse(inspect.getsource(f))
        total += sum(isinstance(n, ast.Try) for n in ast.walk(tree))
    return total


# ---- substring: throws vs clips (section 10.5) ------------------------------

def substring_throws(s, begin, end):
    if begin < 0 or end > len(s) or begin > end:
        raise IndexError(f"begin {begin}, end {end}, length {len(s)}")
    return s[begin:end]


def substring_clips(s, begin, end):
    """Characters with index >= begin and < end (if any)."""
    return s[max(begin, 0):max(end, 0)]


def safe_substring(s, begin, end):
    """What every caller of the throwing version ends up writing."""
    begin = max(begin, 0)
    end = min(end, len(s))
    if begin >= end:
        return ""
    return substring_throws(s, begin, end)


def main():
    print("== URL dispatcher: 3 handlers, 5 getParameter calls ==")
    a = try_sites(a_photo, a_user, a_login)
    b = try_sites(dispatch_b)
    b_handlers = try_sites(b_photo, b_user, b_login)
    print(f"version A (Figure 10.1): try/except sites = {a} (in handlers)")
    print(f"version B (Figure 10.2): try/except sites = {b_handlers} in handlers + {b} in dispatcher")
    print()
    requests = [
        ("/photo", {"photo_id": "7", "message": "hi"}),
        ("/photo", {"photo_id": "7"}),
        ("/user", {}),
        ("/login", {"login": "sam"}),
    ]
    print(f"{'request':32} {'version A':44} version B")
    same = True
    for path, params in requests:
        ra, rb = dispatch_a(path, params), dispatch_b(path, params)
        same &= ra == rb
        label = path + " " + ",".join(sorted(params)) if params else path
        print(f"{label:32} {ra:44} {rb}")
    print(f"identical behaviour: {same}")
    print()

    print("== substring: throws vs clips ==")
    s = "hello"
    cases = [(1, 3), (-2, 3), (2, 99), (4, 1), (-5, -1)]
    print(f"{'begin,end':10} {'throws':38} {'clips':8} caller-side workaround")
    for begin, end in cases:
        try:
            t = repr(substring_throws(s, begin, end))
        except IndexError as e:
            t = f"IndexError: {e}"
        print(f"{begin:>3},{end:<5} {t:38} {substring_clips(s, begin, end)!r:8} {safe_substring(s, begin, end)!r}")
    print("every caller of the throwing version needs the workaround; the clipping version needs none")


if __name__ == "__main__":
    sys.exit(main())
