# خصم على الفاتورة بالنسبة: قايمة من 3% لـ 20% أو تكتب النسبة بإيدك (وبيتحسب المبلغ لوحده)
MARK = '/*p001-discount-pct*/'

def apply(s):
    if MARK in s:
        return s
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, a[:70]
        s = s.replace(a, b)
    # الحساب: لو فيه نسبة، المبلغ = (المجموع - خصم الأصناف) × النسبة
    rep("  const net=n2(sum-ld-(+cur.discount||0));\n",
        "  " + MARK + "if(+cur.discPct>0)cur.discount=n2((sum-ld)*(+cur.discPct)/100);\n  const net=n2(sum-ld-(+cur.discount||0));\n")
    # الواجهة
    rep('<div><label>خصم على الفاتورة</label><input type="number" step="any" value="${cur.discount||0}" onchange="cur.discount=+this.value||0;drawTotals()"></div>',
        '<div><label>خصم على الفاتورة</label>'
        '<div style="display:flex;gap:6px;align-items:center;margin-bottom:6px">'
        '<select style="flex:1;min-width:105px" onchange="if(this.value===\'m\'){$(\'#dPct\').focus();return}cur.discPct=+this.value||0;if(!cur.discPct)cur.discount=0;drawTotals()">'
        '<option value="0">بدون نسبة</option>${[3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20].map(p=>`<option value="${p}" ${+cur.discPct===p?\'selected\':\'\'}>${p}%</option>`).join(\'\')}'
        '${+cur.discPct&&(cur.discPct<3||cur.discPct>20||cur.discPct%1)?`<option selected>${cur.discPct}%</option>`:\'\'}<option value="m">✍️ اكتب نسبة…</option></select>'
        '<input id="dPct" type="number" step="any" min="0" max="100" style="width:64px;flex:none" placeholder="نسبة" value="${+cur.discPct||\'\'}" onchange="cur.discPct=+this.value||0;if(!cur.discPct)cur.discount=0;drawTotals()"><b>%</b></div>'
        '<input type="number" step="any" value="${cur.discount||0}" onchange="cur.discPct=0;cur.discount=+this.value||0;drawTotals()">'
        '<small class="muted">${+cur.discPct?\'= \'+cur.discPct+\'% من \'+fm(n2(sum-ld)):\'أو اكتب المبلغ\'}</small></div>')
    # الطباعة / PDF
    rep("${+inv.discount?`<tr><td>إجمالي الخصم</td>",
        "${+inv.discount?`<tr><td>إجمالي الخصم${+inv.discPct?' ('+inv.discPct+'%)':''}</td>")
    return s
