/**
 * Circular Grooves – groove submissions.
 *
 * A Google Apps Script web app that receives .cgroove files from the app's "Share a groove" form and saves each one
 * into a folder in the Drive of the account that deploys it ("Circular Grooves submissions"). It runs as that account,
 * so contributors need no Google account. See SETUP.md in this folder.
 */
const FOLDER_NAME = 'Circular Grooves submissions';
const NOTIFY_BY_EMAIL = true;   // send yourself an email for every new groove
const MAX_BYTES = 300000;       // a groove with its picture is well under 100 KB; anything bigger is refused
const MAX_PER_HOUR = 30;        // simple guard against floods

function doPost(e) {
  try {
    const body = (e && e.postData && e.postData.contents) || '';
    if (!body || body.length > MAX_BYTES) return reply({ ok: false, error: 'too_big' });
    const msg = JSON.parse(body);
    if (msg.hp) return reply({ ok: true });            // hidden field filled in: a bot; pretend it worked
    const g = msg.data;
    if (!g || g.format !== 'cgroove' || !g.groove || !g.groove.w1 || !g.info) return reply({ ok: false, error: 'not_a_groove' });

    const cache = CacheService.getScriptCache();
    const key = 'n' + Utilities.formatDate(new Date(), 'UTC', 'yyyyMMddHH');
    const n = Number(cache.get(key) || 0);
    if (n >= MAX_PER_HOUR) return reply({ ok: false, error: 'busy' });
    cache.put(key, String(n + 1), 3700);

    const base = Utilities.formatDate(new Date(), 'UTC', 'yyyy-MM-dd HHmm') + ' ' + clean(g.info.name || 'groove');
    const dir = folder();
    const file = dir.createFile(base + '.cgroove', JSON.stringify(g, null, 1), 'application/json');

    // the picture of the wheel(s) the app attaches: saved next to the file and attached to the email
    let icon = null;
    if (typeof g.icon === 'string' && /^data:image\/png;base64,[A-Za-z0-9+\/=]+$/.test(g.icon)) {
      icon = Utilities.newBlob(Utilities.base64Decode(g.icon.split(',')[1]), 'image/png', base + '.png');
      dir.createFile(icon);
    }

    if (NOTIFY_BY_EMAIL) {
      MailApp.sendEmail({
        to: Session.getEffectiveUser().getEmail(),
        subject: 'New groove: ' + clean(g.info.name),
        body: 'A new groove arrived for Circular Grooves.\n\n' +
          'Name: ' + clean(g.info.name) + '\nRegion: ' + clean(g.info.region) + '\nFrom: ' + clean(g.info.credit) +
          '\n\nFile in Drive: ' + file.getUrl() +
          '\n\nTo review it, download the file and drop it into the app opened with #review at the end of its address.',
        attachments: icon ? [icon] : []
      });
    }
    return reply({ ok: true });
  } catch (err) {
    return reply({ ok: false, error: 'bad_request' });
  }
}

/** Opening the web app address in a browser just says that it works. */
function doGet() {
  return reply({ ok: true, service: 'Circular Grooves submissions' });
}

/** Run this once from the editor: it asks for permission and creates the folder. */
function setup() {
  const f = folder();
  Logger.log('Submissions will be saved in: ' + f.getUrl());
}

function folder() {
  const it = DriveApp.getFoldersByName(FOLDER_NAME);
  return it.hasNext() ? it.next() : DriveApp.createFolder(FOLDER_NAME);
}

function clean(s) {
  return String(s == null ? '' : s).replace(/[\\\/:*?"<>|\r\n\t]+/g, ' ').trim().slice(0, 60);
}

function reply(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
