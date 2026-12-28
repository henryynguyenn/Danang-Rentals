const fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const file = process.argv[2];
const role = process.argv[3] || 'visitor'; // visitor | member | owner
const html = fs.readFileSync(file, 'utf8');
const script = html.match(/<script type="module">([\s\S]*)<\/script>/)[1];
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => errors.push('jsdomError: ' + (e.message || e)));
vc.on('error', (...a) => errors.push('console.error: ' + a.join(' ')));
const fixtures = {
  properties: [
    { id: 'p1', title: 'Test 2BR River view', district: 'Hai Chau', address: 'Test St', type: 'apartment', price: 1000,
      bedrooms: 2, bathrooms: 2, area: 80, view: 'river', furnished: true, pets: false, lat: 16.06, lng: 108.22,
      contact: '+84 000', listerName: 'Test', listerLabel: 'Owner', photos: [], listed: true, createdAt: 1 }
  ],
  listings: [
    { id: 'memberA', items: { l1: { title: 'Member test 1BR', district: 'Thanh Khe', price: 500, bedrooms: 1, view: 'none',
      lat: 16.06, lng: 108.19, contact: '+84 111', listerName: 'Member A', listerLabel: 'Owner', listerRole: 'member', listed: true, photos: [] } } }
  ],
  settings: { phone: '+84 900 000 000', email: 'hello@example.com', address: 'Da Nang', facebook: 'https://www.facebook.com/danangrentalsservice' }
};
const snapOf = (docs) => ({ docs: docs.map(d => ({ id: d.id, data: () => { const { id, ...r } = d; return r; } })), exists: docs.length > 0 });
const colData = { properties: fixtures.properties.map(p => ({ id: p.id, ...p })), listings: fixtures.listings };
const docRef = (path) => {
  const [col, id] = path.split('/');
  return {
    onSnapshot(cb) {
      setTimeout(() => {
        if (col === 'settings') cb({ exists: true, data: () => fixtures.settings });
        else if (col === 'profiles' && role !== 'visitor') cb({ exists: true, data: () => ({ type: 'owner', name: 'Test Owner', phone: '+84 222', email: 'o@x.test' }) });
        else cb({ exists: false, data: () => undefined });
      }, 0); return () => {};
    },
    get: async () => ({ exists: false }), set: async () => {}, update: async () => {}, delete: async () => {},
  };
};
const collection = (path) => ({
  onSnapshot(cb) {
    setTimeout(() => {
      if (path === 'properties') cb(snapOf(fixtures.properties));
      else if (path === 'listings') cb(snapOf(fixtures.listings));
      else cb(snapOf([]));
    }, 0); return () => {};
  },
  get: async () => snapOf([]), add: async () => ({ id: 'x' }), doc: (id) => docRef(path + '/' + id),
});
const db = { collection, doc: (p) => docRef(p) };
const user = { isOwner: async () => role === 'owner', id: async () => (role === 'visitor' ? null : 'user-1') };
const dom = new JSDOM(html.replace(/<script type="module">[\s\S]*<\/script>/, ''), { runScripts: 'outside-only', pretendToBeVisual: true, virtualConsole: vc, url: 'https://claude.ai/artifact/test' });
const w = dom.window;
w.claude = { use: async n => (n === 'db' ? (role === 'visitor' ? null : db) : n === 'user' ? user : null) };
w.addEventListener('error', e => errors.push('error event: ' + (e.error?.stack || e.message)));
w.eval(script);
setTimeout(() => {
  const d = w.document;
  const q = s => d.querySelector(s);
  const out = {
    role,
    resultCards: d.querySelectorAll('#results .listing').length,
    resultsText: (d.getElementById('results').textContent || '').trim().slice(0, 90),
    mapPins: d.querySelectorAll('#map .pin').length,
    mapBytes: (d.getElementById('map').innerHTML || '').length,
    chips: d.querySelectorAll('#mapChips .chip').length,
    footerContact: (d.getElementById('fContact').textContent || '').trim().slice(0, 60),
    footerSocialLinks: d.querySelectorAll('#fSocials a').length,
    tabs: [...d.querySelectorAll('nav .tab')].filter(t => !t.hidden).map(t => t.textContent.trim()),
    notice: d.getElementById('notice').hidden ? '' : d.getElementById('noticeMsg').textContent,
    gStatusBox: d.getElementById('gStatusBox').textContent.trim().slice(0, 60),
    errors
  };
  const before = d.getElementById("map").getAttribute("viewBox");
  const dt = d.querySelector('#map [data-district="Hai Chau"]');
  dt.dispatchEvent(new w.MouseEvent("click", { bubbles: true }));
  setTimeout(() => {
    const after = d.getElementById("map").getAttribute("viewBox");
    const gl = d.getElementById("mapGoogle").getAttribute("href");
    const card = d.querySelector("#results .listing");
    if (card) card.dispatchEvent(new w.MouseEvent("click", { bubbles: true }));
    setTimeout(() => {
      const link = [...d.querySelectorAll("#mBody a")].map(a => a.href).find(h => h.includes("google"));
      console.log(JSON.stringify({ role, viewBefore: before, viewAfterDistrictClick: after,
        districtFilter: d.getElementById("fDistrict").value, googleAreaLink: gl, listingGoogleLink: link, errors }, null, 1));
      process.exit(0);
    }, 50);
  }, 50);
}, 900);
