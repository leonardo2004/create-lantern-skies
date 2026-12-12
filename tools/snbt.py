import re
def parse(text):
    """Minimal SNBT reader, enough for FTB Quests files."""
    tok = re.compile(r'\s*(?:(#[^\n]*)|([{}\[\]:,;])|("(?:\\.|[^"\\])*")|([^\s{}\[\]:,;"]+))')
    toks, pos = [], 0
    text = text.rstrip()
    while pos < len(text):
        m = tok.match(text, pos)
        if not m: raise ValueError(text[pos:pos+40])
        pos = m.end()
        if m[1]: continue
        toks.append(('p', m[2]) if m[2] else ('s', m[3]) if m[3] else ('w', m[4]))
    i = 0
    def value():
        nonlocal i
        k, v = toks[i]; i += 1
        if k == 'p' and v == '{':
            d = {}
            while toks[i] != ('p', '}'):
                if toks[i] == ('p', ','): i += 1; continue
                kk, key = toks[i]; i += 1
                if kk == 's': key = unq(key)
                # keys such as minecraft:x are tokenized around ':'
                while toks[i] == ('p', ':') and toks[i+2] == ('p', ':'): key += ':' + toks[i+1][1]; i += 2
                assert toks[i] == ('p', ':'), (key, toks[i]); i += 1
                d[key] = value()
            i += 1; return d
        if k == 'p' and v == '[':
            l = []
            if toks[i][0] == 'w' and toks[i+1] == ('p', ';'): i += 2
            while toks[i] != ('p', ']'):
                if toks[i] == ('p', ','): i += 1; continue
                l.append(value())
            i += 1; return l
        if k == 's': return unq(v)
        if v in ('true', 'false'): return v == 'true'
        m = re.fullmatch(r'(-?\d+)([bBsSlL]?)', v)
        if m: return int(m[1])
        m = re.fullmatch(r'(-?\d*\.?\d+(?:[eE]-?\d+)?)[dDfF]?', v)
        if m: return float(m[1])
        return v
    def unq(s):
        return re.sub(r'\\(.)', lambda m: {'n': '\n', 't': '\t'}.get(m[1], m[1]), s[1:-1])
    return value()
