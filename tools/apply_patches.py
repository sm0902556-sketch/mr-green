# بيطبّق التعديلات اللي في tools/patches على index.html بالترتيب، ويرفع رقم النسخة عشان التطبيقات تتحدث لوحدها
# المبرمج محمد سعيد 01123840671
import glob, importlib.util, json, re, time

s0 = open('index.html', encoding='utf-8').read()
s = s0
for f in sorted(glob.glob('tools/patches/*.py')):
    spec = importlib.util.spec_from_file_location('p', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    s = m.apply(s); print('ok', f)
if s != s0:
    old = re.search(r'NESR_BUILD=(\d+)', s).group(1)
    new = str(int(time.strftime('%y%m%d%H%M', time.gmtime())))
    if new <= old: new = str(int(old) + 1)
    assert s.count('NESR_BUILD=' + old) == 1 and s.count('>%s){' % old) == 1
    s = s.replace('NESR_BUILD=' + old, 'NESR_BUILD=' + new).replace('>%s){' % old, '>%s){' % new)
    open('index.html', 'w', encoding='utf-8').write(s)
    json.dump({'build': int(new)}, open('version.json', 'w'))
    print('build', new)
else:
    print('no change')
