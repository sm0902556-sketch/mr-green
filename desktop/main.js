// إم أر جرين للأدوات الصحية — نسخة الكمبيوتر 
// برمجة المبرمج محمد سعيد 01123840671
// البرنامج جوه التطبيق وبيتحدث لوحده من ريبو mr-green على GitHub، والبيانات محفوظة على الكمبيوتر.
const { app, BrowserWindow, shell, Menu, Notification } = require('electron');
const path = require('path');
const fs = require('fs');

if (!app.requestSingleInstanceLock()) app.quit();
let win;
function create() {
  win = new BrowserWindow({
    width: 1280, height: 820, minWidth: 900, minHeight: 600,
    title: 'إم أر جرين للأدوات الصحية', icon: path.join(__dirname, 'build/icon.png'),
    backgroundColor: '#111111', autoHideMenuBar: true,
    webPreferences: { contextIsolation: true, sandbox: true, spellcheck: false }
  });
  Menu.setApplicationMenu(null);
  win.maximize();
  win.loadFile(path.join(__dirname, 'index.html'));
  // أي PDF أو ملف بيتحفظ لوحده على سطح المكتب في فولدر «فواتير إم أر جرين»
  win.webContents.on('did-finish-load', () => { win.webContents.executeJavaScript('window.MRG_DESK=1;window.MRG_TP=1').catch(() => {}); });
  win.webContents.session.on('will-download', (e, item) => {
    let dir = path.join(app.getPath('desktop'), 'فواتير إم أر جرين');
    try { fs.mkdirSync(dir, { recursive: true }); } catch (_) { dir = app.getPath('desktop'); }
    const t = win.webContents.getTitle() || '';
    let name = item.getFilename() || 'ملف.pdf';
    if (t.startsWith('MRGDL|')) name = t.slice(6).replace(/[\\/:*?"<>|]/g, '');
    const ext = path.extname(name), base = path.basename(name, ext);
    let p = path.join(dir, name), n = 2;
    while (fs.existsSync(p)) p = path.join(dir, `${base} (${n++})${ext}`);
    item.setSavePath(p);
    item.once('done', (_, state) => {
      if (state === 'completed' && Notification.isSupported()) {
        const nt = new Notification({ title: 'إم أر جرين', body: 'اتحفظ على سطح المكتب: ' + path.basename(p) });
        nt.on('click', () => shell.showItemInFolder(p)); nt.show();
      }
    });
  });
  // الطابعة الحرارية: قايمة الطابعات + طباعة الإيصال على طول على الطابعة المختارة
  win.webContents.on('page-title-updated', async (e, t) => {
    const back = (fn, v) => win.webContents.executeJavaScript(`window.${fn}&&${fn}(${JSON.stringify(v)})`).catch(() => {});
    if (t.startsWith('MRGPRN|')) {
      try { const l = await win.webContents.getPrintersAsync(); back('onPrinters', l.map(p => ({ name: p.name, displayName: p.displayName || p.name }))); }
      catch (_) { back('onPrinters', []); }
    } else if (t.startsWith('MRGTP|')) {
      let o = {}; try { o = JSON.parse(t.slice(6)); } catch (_) {}
      const w = Math.max(30, +o.w || 58), h = Math.max(30, +o.h || 100);
      win.webContents.print({ silent: true, deviceName: o.d || '', printBackground: true, margins: { marginType: 'none' },
        pageSize: { width: Math.round(w * 1000), height: Math.round(h * 1000) } },
        (ok, err) => back('onTpDone', ok ? 'ok' : /deviceName/i.test(err || '') ? 'الطابعة المختارة مش موجودة — اختارها تاني من الإعدادات' : ('مقدرتش أطبع' + (err ? ' (' + err + ')' : ''))));
    }
  });
  // أي رابط برّه البرنامج (واتساب...) يفتح في المتصفح
  win.webContents.setWindowOpenHandler(({ url }) => { shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith('file:')) { e.preventDefault(); shell.openExternal(url); } });
  // F5 تحديث
  win.webContents.on('before-input-event', (e, i) => {
    if (i.type !== 'keyDown') return;
    if (i.key === 'F5') win.webContents.reload();
    if (i.key === 'F12' && i.control && i.shift) win.webContents.openDevTools();
  });
}
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
