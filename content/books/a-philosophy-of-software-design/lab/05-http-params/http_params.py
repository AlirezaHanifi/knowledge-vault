"""HTTP parameter handling: a shallow API against a deep one (APOSD, 5.6).

Twelve handlers read parameters from a request. Each is written twice:
  design A  reads the library's raw maps and decodes and converts by itself;
  design B  calls get_parameter(name) / get_int_parameter(name).
Then the protocol changes three times. We run every handler against the new
wire format and count the ones that now return a wrong value.
Standard library only, no randomness: the output is always the same.
"""
from urllib.parse import quote, unquote, unquote_plus

# (handler, [(parameter, type, where it travels: q = first line, b = body, value)])
SPEC = [
    ("show_photo",     [("photo_id", int, "q", 246)]),
    ("create_comment", [("photo_id", int, "q", 246), ("comment", str, "b", "What a cute baby!"), ("priority", str, "b", "low")]),
    ("search",         [("q", str, "q", "c++ tips"), ("page", int, "q", 2)]),
    ("tag_photo",      [("photo_id", int, "q", 246), ("tag", str, "b", "c++")]),
    ("delete_comment", [("comment_id", int, "b", 31)]),
    ("list_comments",  [("photo_id", int, "q", 246), ("limit", int, "q", 20)]),
    ("like",           [("photo_id", int, "b", 246)]),
    ("profile",        [("user", str, "q", "ali reza")]),
    ("rename_album",   [("album_id", int, "q", 7), ("name", str, "b", "Trip 2+1")]),
    ("export",         [("format", str, "q", "csv"), ("photo_id", int, "q", 246)]),
    ("report",         [("reason", str, "b", "too loud & rude"), ("photo_id", int, "q", 246)]),
    ("follow",         [("user", str, "b", "sara")]),
]
STYLE = {"show_photo": "q", "create_comment": "split", "search": "q", "tag_photo": "split",
         "delete_comment": "b", "list_comments": "q", "like": "b", "profile": "q",
         "rename_album": "split", "export": "q", "report": "split", "follow": "b"}
# where each handler's parameters travel under the "move" change: query <-> body
FLIP = {"q": "b", "b": "q"}


class Rules:
    def __init__(self, plus_space=True, pairs=False, move=False):
        self.plus_space, self.pairs, self.move = plus_space, pairs, move


def encode(value, rules):
    s = quote(str(value), safe="" if rules.plus_space else "+")
    return s.replace("%20", "+") if rules.plus_space else s


def wire(params, rules):
    """The raw query string and body string a client sends for one handler."""
    parts = {"q": [], "b": []}
    for name, _t, where, value in params:
        parts[FLIP[where] if rules.move else where].append(name + "=" + encode(value, rules))
    return "&".join(parts["q"]), "&".join(parts["b"])


def split_pairs(text):
    return [tuple(p.split("=", 1)) for p in text.split("&")] if text else []


# ---- design A: shallow. The request hands out its raw maps. -------------------
class RequestA:
    def __init__(self, query, body, rules):
        qs, bs = split_pairs(query), split_pairs(body)
        self._q = qs if rules.pairs else dict(qs)
        self._b = bs if rules.pairs else dict(bs)

    def get_params(self):         # the raw map of the first line
        return self._q

    def get_body_params(self):    # the raw map of the body
        return self._b


def handler_a(name, params):
    style = STYLE[name]

    def run(req):
        out = {}
        for pname, ptype, _where, _v in params:
            if style == "q":
                raw = req.get_params()[pname]
            elif style == "b":
                raw = req.get_body_params()[pname]
            else:  # "split": this handler knows which parameter is in which place
                raw = (req.get_params() if _where == "q" else req.get_body_params())[pname]
            out[pname] = int(raw) if ptype is int else unquote_plus(raw)
        return out
    return run


# ---- design B: deep. One class knows location, encoding and types. ------------
class RequestB:
    def __init__(self, query, body, rules):
        self._rules = rules
        merged = {}
        for k, v in split_pairs(query) + split_pairs(body):   # first line, then body
            merged.setdefault(k, v)
        self._params = merged

    def _decode(self, raw):       # the only place that knows the encoding
        return unquote_plus(raw) if self._rules.plus_space else unquote(raw)

    def get_parameter(self, name):
        return self._decode(self._params[name])

    def get_int_parameter(self, name):
        return int(self.get_parameter(name))


def handler_b(name, params):
    def run(req):
        return {p: (req.get_int_parameter(p) if t is int else req.get_parameter(p)) for p, t, _w, _v in params}
    return run


def failures(request_class, handler_factory, rules):
    bad = []
    for name, params in SPEC:
        q, b = wire(params, rules)
        expected = {p: v for p, _t, _w, v in params}
        try:
            got = handler_factory(name, params)(request_class(q, b, rules))
        except Exception:
            got = None
        if got != expected:
            bad.append(name)
    return bad


CHANGES = [
    ("0. baseline (nothing changes)", Rules(), 0),
    ("1. a map becomes a list of pairs (repeated names)", Rules(pairs=True), 1),
    ("2. '+' now means a plus sign; space is %20", Rules(plus_space=False), 1),
    ("3. the client moves parameters between line and body", Rules(move=True), 0),
]


def main():
    decoders_a = sum(1 for _n, ps in SPEC if any(t is str for _p, t, _w, _v in ps))
    print(f"{len(SPEC)} handlers; {decoders_a} of them decode a string parameter by hand in design A\n")
    print(f"{'change':<56}{'A: sites':>9}{'B: sites':>9}{'B: library':>11}")
    for label, rules, lib_b in CHANGES:
        a, b = failures(RequestA, handler_a, rules), failures(RequestB, handler_b, rules)
        print(f"{label:<56}{len(a):>9}{len(b):>9}{lib_b:>11}")
        if rules.plus_space is False:
            print(f"    A fails in: {', '.join(a)}")
    print("\nsites = handlers that return a wrong value or crash and so must be edited;")
    print("library = functions edited inside design B's request class (counted by hand: _decode, the store).")


if __name__ == "__main__":
    main()
