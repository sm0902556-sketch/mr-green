# تحويل البرنامج لنسخة رسمية لإم أر جرين: من غير بيانات وهمية ومن غير شريط "تجريبي"
# المبرمج محمد سعيد 01123840671
import re, json, time, sys

def sub(path, pairs, regex=()):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        if a not in s:
            sys.exit(f'{path}: مش لاقي: {a[:60]}')
        s = s.replace(a, b)
    for a, b in regex:
        s, k = re.subn(a, b, s, flags=re.S)
        if not k:
            sys.exit(f'{path}: regex مش لاقي: {a[:60]}')
    open(path, 'w', encoding='utf-8').write(s)

BUILD = int(time.strftime('%y%m%d%H%M', time.gmtime()))
s = open('index.html', encoding='utf-8').read()
old = re.search(r'NESR_BUILD=(\d+)', s).group(1)
sub('index.html', [
    ('<title>إم أر جرين للأدوات الصحية — نسخة تجريبية</title>', '<title>إم أر جرين للأدوات الصحية</title>'),
    ('demoSeed(defaultDB())', 'defaultDB()'),
    ("'nesr_demo_", "'mrgreen_"),
    ("'nesr_code", "'mrgreen_code"),
    ('sm0902556-sketch/nesr-demo/main/', 'sm0902556-sketch/mr-green/main/'),
    ('NESR_BUILD=' + old, 'NESR_BUILD=' + str(BUILD)),
    ('>%s){' % old, '>%d){' % BUILD),
    ("// نسخة تجريبية: مفيش سيرفر", "// البيانات محفوظة على الجهاز"),
    ("/* ===== نسخة تجريبية: مفيش اتصال بأي سيرفر ===== */", "/* ===== البيانات على الجهاز: مفيش اتصال بأي سيرفر ===== */"),
    ("مش متاحة في النسخة التجريبية", "مش متاحة في النسخة دي"),
    ("المستخدمين والمزامنة بين الموبايل والكمبيوتر شغالين في النسخة الكاملة بس.", "المزامنة بين الأجهزة مش مفعّلة — كل جهاز ليه بياناته، وخد نسخة احتياطية أول بأول."),
], regex=[(r'\n<div id="demoRib".*?</div>', '')])
s = open('index.html', encoding='utf-8').read()
assert 'تجريب' not in s.replace("m:'بيانات تجريبية وهمية للعرض'", ''), 'لسه فيه كلمة تجريبي'
json.dump({'build': BUILD}, open('version.json', 'w'))

# ---- النسخ الاحتياطي: على الجهاز كل يوم + ملف في التنزيلات + تليجرام (اختياري)
sub('index.html', [
    ("async function uploadTG(){return null}\n", ""),
    ("'amana-backup-", "'mrgreen-backup-"),
    ("آخر رفع على جيميل: <b>${fdt(a.lastGmail)}</b> — على تليجرام:", "آخر رفع على تليجرام:"),
    ("💾 اعمل نسخة وارفعها دلوقتي", "💾 اعمل نسخة دلوقتي ونزّلها ملف"),
    ('<details style="margin:8px 0"><summary style="cursor:pointer;color:var(--mut)">✈️ تليجرام (اختياري)</summary>',
     '<details open style="margin:8px 0"><summary style="cursor:pointer;color:var(--g);font-weight:bold">✈️ نسخة على تليجرام كل يوم (اختياري)</summary>'),
    ("  saveLocalCopy(data);a.last=Date.now();save();\n",
     "  saveLocalCopy(data);a.last=Date.now();save();\n  if(manual||window.Android){try{dl(new File([JSON.stringify(data)],bkName(),{type:'application/json'}))}catch(e){}}\n"),
], regex=[(r'<div style="background:#f3f8f3;border-radius:10px;padding:10px;margin:8px 0">\s*<b style="color:var\(--g\)">📧 جيميل.*?\n  </div>\n',
           '<div style="background:#f3f8f3;border-radius:10px;padding:10px;margin:8px 0;color:#333">📁 كل يوم بتتعمل نسخة لوحدها: بتتحفظ جوه البرنامج (آخر 7 أيام)، وعلى الموبايل بتنزل كمان ملف في التنزيلات ← فولدر «إم أر جرين». انقل الملف ده على جيميل أو درايف كل فترة عشان لو الموبايل ضاع.</div>\n')])
print('backup ok')

A = 'android/app/'
sub(A + 'build.gradle', [("applicationId 'com.msaeed.nesrdemo'", "applicationId 'com.msaeed.mrgreen'")])
sub(A + 'src/main/AndroidManifest.xml', [('إم أر جرين (تجريبي)', 'إم أر جرين'), ('com.msaeed.nesrdemo.files', 'com.msaeed.mrgreen.files')])
sub(A + 'src/main/java/com/msaeed/nesr/MainActivity.java', [('(نسخة تجريبية)', ''), ('ريبو nesr-demo', 'ريبو mr-green')])
sub('desktop/package.json', [('"com.msaeed.nesrdemo"', '"com.msaeed.mrgreen"'), ('(تجريبي)', ''), ('mr-green', 'mr-green')])
sub('desktop/main.js', [('(تجريبية)', ''), ('ريبو nesr-demo', 'ريبو mr-green')])
sub('README.md', [('— نسخة تجريبية', ''), ('nesr-demo', 'mr-green')])
print('official ok', BUILD)
