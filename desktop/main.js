// إم أر جرين للأدوات الصحية — نسخة الكمبيوتر 
// برمجة المبرمج محمد سعيد 01123840671
// البرنامج جوه التطبيق وبيتحدث لوحده من ريبو mr-green على GitHub، والبيانات محفوظة على الكمبيوتر.
const { app, BrowserWindow, shell, Menu } = require('electron');
const path = require('path');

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
