# الوحدة تبدأ فاضية في الصنف الجديد ("اختار الوحدة")، ولازم تختار قبل الحفظ
MARK = '/*p004-units-empty*/'

def apply(s):
    if MARK in s:
        return s
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, a[:70]
        s = s.replace(a, b)
    rep("<select id=\"mu\">${['قطعة','متر','كرتونة']",
        "<select id=\"mu\"><option value=\"\" ${i.unit?'':'selected'}>اختار الوحدة…</option>${['قطعة','متر','كرتونة']")
    rep(".map(u=>`<option ${u===(i.unit||'قطعة')?'selected':''}>${esc(u)}</option>`)",
        ".map(u=>`<option ${u===i.unit?'selected':''}>${esc(u)}</option>`)")
    rep(",name:'',unit:'قطعة',buy:0", ",name:'',unit:'',buy:0")
    rep("  if(!v.name||!v.code){toast('اكتب الكود والاسم');return}\n",
        "  if(!v.name||!v.code){toast('اكتب الكود والاسم');return}\n  " + MARK + "if(!v.unit){toast('اختار الوحدة');return}\n")
    return s
