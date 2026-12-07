# الوحدة قايمة تختار منها: قطعة — متر — كرتونة
MARK = '/*p003-units*/'

def apply(s):
    if MARK in s:
        return s
    a = '<input id="mu" value="${esc(i.unit)}" list="units"><datalist id="units"><option>قطعة</option><option>طقم</option><option>متر</option><option>ماسورة</option><option>كرتونة</option><option>خدمة</option></datalist>'
    b = ('<select id="mu">${[\'قطعة\',\'متر\',\'كرتونة\'].concat(i.unit&&![\'قطعة\',\'متر\',\'كرتونة\'].includes(i.unit)?[i.unit]:[])'
         '.map(u=>`<option ${u===(i.unit||\'قطعة\')?\'selected\':\'\'}>${esc(u)}</option>`).join(\'\')}</select><!--' + MARK + '-->')
    assert s.count(a) == 1
    s = s.replace(a, b)
    c = ",name:'',unit:'كجم',buy:0"
    assert s.count(c) == 1
    return s.replace(c, ",name:'',unit:'قطعة',buy:0")
