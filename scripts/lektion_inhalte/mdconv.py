import re, html as H
def inline(s):
    s = H.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)
    return s
def md_body(path):
    md = open(path, encoding='utf-8').read()
    parts = md.split('\n---\n')
    return parts[1]
def to_html(md, hl_words, lead):
    out = ['<p class="lead">%s</p>' % lead]
    para = []; ul = []
    def flush():
        nonlocal para, ul
        if para: out.append('<p>%s</p>' % inline(' '.join(para))); para = []
        if ul: out.append('<ul>%s</ul>' % ''.join('<li>%s</li>' % inline(x) for x in ul)); ul = []
    for ln in md.split('\n'):
        s = ln.strip()
        if not s: flush(); continue
        if s.startswith('## '): flush(); out.append('<h3>%s</h3>' % inline(s[3:])); continue
        if s.startswith('> '): flush(); out.append('<blockquote>%s</blockquote>' % inline(s[2:])); continue
        if s.startswith('- '): ul.append(s[2:]); continue
        para.append(s)
    flush()
    h = '\n      '.join(out)
    for w in hl_words:
        # first occurrence outside tags, whole word
        m = re.search(r'(?<![\wäöüÄÖÜß])' + re.escape(w) + r'(?![\wäöüÄÖÜß])(?![^<]*>)', h[h.find('</p>')+4:])
        assert m, w
        i = h.find('</p>')+4 + m.start()
        h = h[:i] + '[[' + w + ']]' + h[i+len(w):]
    return h
