# النسخة الاحتياطية على جيميل صاحب المعرض كل يوم (نفس سيرفر النسخ بتاع برامج المبرمج محمد سعيد — فولدر لوحده للمعرض)
MARK = '/*p002-gmail-backup*/'
URL = "https://script.google.com/macros/s/AKfycbyc_q4gl34iN8DgL8NCemQ0C8GAqwu_A4qIvKXDb20WQYDzAmxOE6qZHaarBn7IMS5X/exec"
GMAIL_BLOCK = "  <div style=\"background:#f3f8f3;border-radius:10px;padding:10px;margin:8px 0\">\n   <b style=\"color:var(--g)\">📧 نسخة احتياطية على جيميل صاحب المعرض كل يوم</b>\n   ${a.token?`<p style=\"margin-top:6px\">✅ متوصل بـ <b dir=\"ltr\">${esc(a.email)}</b> <button class=\"btn o s\" onclick=\"if(confirm('وقف النسخ الاحتياطي على الجيميل ده؟'))Object.assign(ab(),{token:'',pendingCode:false}),localStorage.removeItem(SK),save(),route()\">فصل</button></p>\n`\n   :a.pendingCode?`<p class=\"muted\" style=\"margin:6px 0\">اتبعت كود على <b dir=\"ltr\">${esc(a.email)}</b> — اكتبه هنا:</p><div class=\"row\"><div><input id=\"gmC\" inputmode=\"numeric\" placeholder=\"الكود\"></div><div style=\"flex:0\"><button class=\"btn\" onclick=\"confirmCode()\">تأكيد</button></div></div><p style=\"margin-top:6px\"><a href=\"javascript:void(Object.assign(ab(),{pendingCode:false}),save(),route())\" class=\"muted\">تغيير الإيميل / إعادة الإرسال</a></p>`\n   :`<div class=\"row\" style=\"margin-top:6px\"><div><input id=\"gmE\" dir=\"ltr\" type=\"email\" placeholder=\"name@gmail.com\" value=\"${esc(a.email||'')}\"></div><div style=\"flex:0\"><button class=\"btn\" onclick=\"sendCode()\">ابعت كود</button></div></div>`}\n  </div>\n"

def apply(s):
    if MARK in s:
        return s
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, a[:70]
        s = s.replace(a, b)
    rep("const SCRIPT_URL='demo'; // البيانات محفوظة على الجهاز", "const SCRIPT_URL='" + URL + "'; " + MARK)
    rep("async function gsCall(){throw new Error('مش متاحة في النسخة دي')}\n", "")
    rep("async function uploadGmail(){return null}\n", "")
    rep("آخر رفع على تليجرام:", "آخر رفع على جيميل: <b>${fdt(a.lastGmail)}</b> — على تليجرام:")
    rep("💾 اعمل نسخة دلوقتي ونزّلها ملف", "💾 اعمل نسخة دلوقتي وارفعها")
    i = s.index('  <div style="background:#f3f8f3;border-radius:10px;padding:10px;margin:8px 0;color:#333">📁 كل يوم بتتعمل')
    s = s[:i] + GMAIL_BLOCK + s[i:]
    return s
