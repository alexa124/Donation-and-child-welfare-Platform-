// HopeHub frontend: React
import { useEffect, useState } from 'react';
import heroImg from './assets/hero-girl.jpg';
import bagsImg from './assets/need-bags.jpg';
import mealsImg from './assets/need-meals.jpg';
import uniformsImg from './assets/need-uniforms.jpg';
import { NgoMap, RiderMap } from './Maps.jsx';

const PHOTO = { 1: bagsImg, 2: mealsImg, 3: uniformsImg, 6: heroImg, 8: heroImg };

const PATHS = {
  menu: 'M4 6h16M4 12h16M4 18h16', search: 'M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM21 21l-5-5',
  bell: 'M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0', down: 'm6 9 6 6 6-6',
  home: 'M3 10 12 3l9 7v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z',
  gift: 'M20 12v10H4V12M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z',
  heart: 'M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21.2l8.8-8.8a5.5 5.5 0 0 0 0-7.8z',
  mark: 'M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z',
  users: 'M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8M9 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8z',
  hand: 'M18 11V6a2 2 0 0 0-4 0v5-7a2 2 0 0 0-4 0v7-5a2 2 0 0 0-4 0v8l-2-2a2 2 0 0 0-3 3l5 6c1 1 3 2 5 2h2a7 7 0 0 0 7-7V9a2 2 0 0 0-2-1',
  chart: 'M3 3v18h18M8 17v-6M13 17V7M18 17v-3', info: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 16v-5M12 8h.01',
  mail: 'M3 5h18v14H3zM3 6l9 7 9-7', out: 'M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9',
  check: 'M20 6 9 17l-5-5',
  Food: 'M3 11h18M5 11c0 4.4 3.1 7 7 7s7-2.6 7-7M9 7V5M15 7V5',
  Books: 'M4 19.5A2.5 2.5 0 0 1 6.5 17H20M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z',
  Clothes: 'M20.4 3.5 16 2a4 4 0 0 1-8 0L3.6 3.5a2 2 0 0 0-1.3 2.2l.6 3.5a1 1 0 0 0 1 .8H6v10a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2V10h2.1a1 1 0 0 0 1-.8l.6-3.5a2 2 0 0 0-1.3-2.2z',
  Stationery: 'M17 3a2.8 2.8 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5z',
  Education: 'M22 10 12 5 2 10l10 5zM6 12v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5',
  Medical: 'M3 7h18v13H3zM12 11v5M9.5 13.5h5M8 7V4h8v3',
  Toys: 'M12 8a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM7 5a2 2 0 1 0 0 4M17 5a2 2 0 1 1 0 4M9 17l-2 4M15 17l2 4',
  Other: 'M5 12h.01M12 12h.01M19 12h.01',
};
const CAT = {
  Food: ['#e8762d', '#fff1e4'], Books: ['#3d7bff', '#e8f0ff'], Clothes: ['#8b46e8', '#f2e8ff'],
  Stationery: ['#e8437c', '#ffe9f1'], Education: ['#159a6c', '#e2f6ec'], Medical: ['#e5484d', '#ffecec'],
  Toys: ['#d9930d', '#fff3d6'], Other: ['#6b6880', '#eeeef4'],
};
const NGOS = [
  ['ABC Foundation', 'Bhopal, MP', 4.8, 120, 'Education & Nutrition', 1250, 86, '#7c3aed'],
  ['FoodCare India', 'Indore, MP', 4.6, 98, 'Food & Health', 980, 64, '#f97316'],
  ['Bright Future NGO', 'Gwalior, MP', 4.7, 75, 'Education & Skill Development', 860, 52, '#10b981'],
  ['Care & Share', 'Jabalpur, MP', 4.5, 63, 'Clothing & Shelter', 720, 41, '#ec4899'],
];
const PAGES = [['Dashboard', 'home'], ['Donate', 'gift'], ['Needs', 'heart'], ['My Donations', 'gift'],
  ['My Bookmarks', 'mark'], ['NGOs', 'users'], ['Volunteer', 'hand'], ['Impact', 'chart'],
  ['About Us', 'info'], ['Contact Us', 'mail']];

const getToken = () => { try { return localStorage.getItem('token') || ''; } catch { return ''; } };
const putToken = (t) => { try { localStorage.setItem('token', t); } catch { /* private mode */ } };

async function api(path, token, body) {
  const res = await fetch('/api/' + path, {
    method: body ? 'POST' : 'GET',
    headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + token },
    body: body && JSON.stringify(body),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw Object.assign(new Error(data.error || 'Unable to reach the server. Please try again.'), { status: res.status });
  return data;
}

const Icon = ({ n }) => (
  <svg viewBox="0 0 24 24" style={n === 'Other' ? { strokeWidth: 4 } : null}><path d={PATHS[n]} /></svg>
);
const colors = (c) => ({ color: CAT[c][0], background: CAT[c][1] });
const Tile = ({ c }) => <span className="tile" style={colors(c)}><Icon n={c} /></span>;
const Section = ({ title, onAll, children }) => (
  <div className="card">
    <div className="head"><h2>{title}</h2>{onAll && <button className="link" onClick={onAll}>View All</button>}</div>
    {children}
  </div>
);
const matches = (n, q) => `${n.title} ${n.ngo} ${n.city} ${n.cat}`.toLowerCase().includes(q.trim().toLowerCase());
const when = (d) => {
  const days = Math.floor((Date.now() - new Date(d)) / 86400000);
  return days < 1 ? 'Today' : days === 1 ? 'Yesterday' : `${days} days ago`;
};

function NeedRow({ need, onOpen }) {
  const warm = need.cat === 'Food' || need._id === 1;
  return (
    <button className="need" onClick={onOpen}>
      {PHOTO[need._id]
        ? <img className="thumb" src={PHOTO[need._id]} alt="" />
        : <span className="thumb" style={colors(need.cat)}><Icon n={need.cat} /></span>}
      <span className="mid">
        <div className="cut">{need.title}</div>
        <div className="cut muted small">{need.ngo}, {need.city}</div>
        <span className="pill" style={colors(need.cat)}>{need.cat}</span>
      </span>
      <span className="num">
        <b>{need.raised} / {need.needed}</b>
        <div className="bar"><i style={{ width: `${(need.raised / need.needed) * 100}%`, background: `linear-gradient(90deg,${warm ? '#f59e0b,#fbbf4d' : '#9b7bff,#ff7aa8'})` }} /></div>
        <div className="small muted">{need.needed - need.raised} still needed</div>
      </span>
    </button>
  );
}

function Auth({ onToken }) {
  const [signup, setSignup] = useState(false);
  const [pending, setPending] = useState(null); // signup details while waiting for the code
  const [error, setError] = useState('');
  const [info, setInfo] = useState('');
  const [busy, setBusy] = useState(false);

  async function call(path, body, onDone) {
    setBusy(true); setError(''); setInfo('');
    try { onDone(await api(path, '', body)); }
    catch (err) { setError(err.message); }
    setBusy(false);
  }
  function submit(e) {
    e.preventDefault();
    const form = Object.fromEntries(new FormData(e.target));
    if (pending) return call('verify', { ...pending, code: form.code }, (d) => onToken(d.token));
    if (!signup) return call('login', form, (d) => onToken(d.token));
    if (form.password !== form.confirm) return setError('Passwords do not match.');
    call('signup', form, () => setPending(form));
  }
  const restart = () => { setPending(null); setError(''); setInfo(''); };

  return (
    <div className="wrap">
      <div className="auth-brand"><div className="auth-mark">H</div><div><h1>Hope<span>Hub</span></h1><p>Make a difference. Create lasting impact.</p></div></div>
      <form className="card auth-card" onSubmit={submit} key={pending ? 'code' : signup ? 'signup' : 'login'}>
        <h2>{pending ? 'Verify your email' : signup ? 'Create your account' : 'Welcome back'}</h2>
        {pending ? (
          <>
            <p className="auth-copy">We’ve sent a 6-digit verification code to <strong>{pending.email}</strong>. Enter the code below to verify your email address.</p>
            <label>Verification code<input className="f" name="code" inputMode="numeric" autoComplete="one-time-code" maxLength="6" pattern="[0-9]{6}" required /></label>
          </>
        ) : (
          <>
            {signup && <label>Full name<input className="f" name="name" placeholder="Enter your full name" autoComplete="name" required /></label>}
            <label>Email address<input className="f" name="email" type="email" placeholder="you@example.com" autoComplete="email" required /></label>
            <label>Password<input className="f" name="password" type="password" placeholder={signup ? 'At least 6 characters' : 'Enter your password'} autoComplete={signup ? 'new-password' : 'current-password'} minLength={signup ? 6 : undefined} required /></label>
            {signup && <label>Confirm password<input className="f" name="confirm" type="password" placeholder="Re-enter your password" autoComplete="new-password" required /></label>}
          </>
        )}
        {error && <div className="err">{error}</div>}
        {info && <p className="muted">{info}</p>}
        <div className="row"><button className="btn full" disabled={busy}>{busy ? 'Please wait…' : pending ? 'Verify email' : signup ? 'Send verification code' : 'Sign in'}</button></div>
        {pending && (
          <div className="row">
            <button type="button" className="btn alt" disabled={busy} onClick={() => call('signup', pending, () => setInfo('A new verification code has been sent.'))}>Resend code</button>
            <button type="button" className="btn alt" onClick={restart}>Change email</button>
          </div>
        )}
      </form>
      {!pending && (
        <>
          <button className="link" onClick={() => { setSignup(!signup); setError(''); }}>
            {signup ? 'Already have an account? Sign in' : 'New to HopeHub? Create an account'}
          </button>
        </>
      )}
    </div>
  );
}

export default function App() {
  const [token, setToken] = useState(getToken);
  const [data, setData] = useState(null);
  const [view, setView] = useState({ page: 'Dashboard' });
  const [open, setOpen] = useState('');
  const [query, setQuery] = useState('');
  const [cat, setCat] = useState('All');
  const [donating, setDonating] = useState(null);
  const [qty, setQty] = useState(1);
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);
  const [seen, setSeen] = useState(false);

  const login = (t) => { putToken(t); setToken(t); setData(null); setMsg(''); };
  const logout = () => { login(''); setView({ page: 'Dashboard' }); setOpen(''); setQuery(''); };

  async function load() {
    try { setData(await api('data', token)); }
    catch (e) { if (e.status === 401) logout(); else setMsg(e.message); }
  }
  useEffect(() => { if (token) load(); }, [token]);

  if (!token) return <Auth onToken={login} />;
  if (!data) {
    return (
      <div className="wrap">
        <div className="card">{msg || 'Loading…'}
          <div className="row"><button className="btn alt" onClick={() => { setMsg(''); load(); }}>Retry</button><button className="btn alt" onClick={logout}>Log out</button></div>
        </div>
      </div>
    );
  }

  const { user, needs, donations, bookmarks } = data;
  const go = (page, extra = {}) => {
    setView({ page, ...extra }); setOpen(''); setMsg(''); setQuery(''); setCat(extra.cat || 'All');
    window.scrollTo(0, 0);
  };
  const openNeed = (n) => go('Needs', { need: n._id });

  // Send to the server, then reload fresh data
  async function send(path, body, success) {
    setBusy(true);
    try { await api(path, token, body); await load(); setMsg(success); return true; }
    catch (e) { if (e.status === 401) logout(); else setMsg(e.message); return false; }
    finally { setBusy(false); }
  }

  const needCard = (n) => (
    <div className="card" key={n._id}>
      <NeedRow need={n} onOpen={() => openNeed(n)} />
      <div className="row">
        <button className="btn" disabled={n.raised >= n.needed} onClick={() => { setDonating(n); setQty(1); }}>Donate</button>
        <button className="btn alt" disabled={busy} onClick={() => send('bookmark', { needId: n._id, on: !bookmarks.includes(n._id) }, '')}>
          <Icon n="mark" />{bookmarks.includes(n._id) ? 'Bookmarked' : 'Bookmark'}
        </button>
      </div>
    </div>
  );
  const ngoRow = (g) => (
    <button className="item" key={g[0]} onClick={() => go('NGOs', { ngo: g[0] })}>
      <span className="tile" style={{ background: g[7], fontWeight: 700 }}>{g[0].split(' ').filter((w) => w !== '&').map((w) => w[0]).slice(0, 2).join('')}</span>
      <div className="mid"><b>{g[0]}</b><div className="muted small">{g[1]}</div></div>
      <span className="small" style={{ color: '#f5a623' }}>★ {g[2]} ({g[3]})</span>
    </button>
  );
  const categories = (page, three) => (
    <div className={three ? 'cats three' : 'cats'}>
      {Object.keys(CAT).map((c) => <button className="cat" key={c} onClick={() => go(page, { cat: c })}><Tile c={c} />{c}</button>)}
    </div>
  );
  const stats = (
    <div className="stats">
      {[[1248 + data.donationCount, 'Total Donations', 'users', '#f0eaff'], [320, 'Happy Donors', 'heart', '#e8f0ff'],
        [560, 'Completed Drives', 'check', '#fff1e4'], [4250, 'Children Impacted', 'users', '#ffe9f1']].map(([num, label, icon, bg]) => (
        <div className="stat" key={label}>
          <span className="tile" style={{ background: bg, color: '#a396cc' }}><Icon n={icon} /></span>
          <div><b>{num.toLocaleString('en-IN')}</b><span>{label}</span></div>
        </div>
      ))}
    </div>
  );
  const activity = (list) => list.length ? list.map((d) => (
    <div className="item" key={d._id}>
      <Tile c={d.cat} />
      <div className="mid"><b>You donated {d.cat} ({d.qty})</b><div className="muted small">to {d.ngo}</div></div>
      <span className="small muted">{when(d.date)}</span>
    </div>
  )) : <p className="muted">No donations yet.</p>;

  function needList(title) {
    const list = needs.filter((n) => (cat === 'All' || n.cat === cat) && matches(n, query));
    return (
      <>
        <h1>{title}</h1>
        <select className="f" style={{ margin: '0 0 14px' }} value={cat} onChange={(e) => setCat(e.target.value)}>
          {['All', ...Object.keys(CAT)].map((c) => <option key={c}>{c}</option>)}
        </select>
        {list.length ? list.map(needCard) : <div className="card">No results found.</div>}
      </>
    );
  }

  async function formSend(e, path, success) {
    e.preventDefault();
    const form = e.target;
    if (await send(path, Object.fromEntries(new FormData(form)), success)) form.reset();
    window.scrollTo(0, 0);
  }

  function page() {
    switch (view.page) {
      case 'Donate': return needList('Donate');
      case 'Needs': {
        const n = needs.find((x) => x._id === view.need);
        if (!n) return needList('Needs');
        return <><button className="link" onClick={() => go('Needs')}>← Back to all needs</button><h1>{n.title}</h1><p className="muted">{n.desc}</p><br />{needCard(n)}</>;
      }
      case 'My Donations': {
        const trip = donations.find((d) => d._id === view.track);
        if (trip) {
          return <><button className="link" onClick={() => go('My Donations')}>← Back to donations</button><h1>Pickup tracking</h1><p className="muted">{trip.title}</p><br /><RiderMap key={trip._id} ngo={trip.ngo} /></>;
        }
        return (
        <><h1>My Donations</h1>
          {donations.map((d) => <div className="card" key={d._id}><h3>{d.title}</h3><div className="muted">{d.ngo} · {d.qty} {d.unit} · ₹{d.qty * 100} · {new Date(d.date).toLocaleDateString('en-IN')}</div>
            {!d.sample && <div className="row"><button className="btn alt" onClick={() => go('My Donations', { track: d._id })}>Track pickup</button></div>}</div>)}
          {!donations.length && <div className="card">You have not made any donations yet.</div>}
        </>
        );
      }
      case 'My Bookmarks': {
        const saved = needs.filter((n) => bookmarks.includes(n._id));
        return <><h1>My Bookmarks</h1>{saved.length ? saved.map(needCard) : <div className="card">You have not saved any items yet.</div>}</>;
      }
      case 'NGOs': {
        const g = NGOS.find((x) => x[0] === view.ngo);
        if (!g) return <><h1>NGOs</h1><NgoMap ngos={NGOS} onProfile={(ngo) => go('NGOs', { ngo })} /><div className="card">{NGOS.map(ngoRow)}</div></>;
        return (
          <><button className="link" onClick={() => go('NGOs')}>← Back to all NGOs</button><h1>{g[0]}</h1>
            <div className="card"><p>{g[1]} · ★ {g[2]} ({g[3]} reviews)</p><p><b>Focus:</b> {g[4]}</p><p>{g[5]} children helped · {g[6]} drives completed</p></div>
            {needs.filter((n) => n.ngo === g[0]).map(needCard)}</>
        );
      }
      case 'Volunteer': return (
        <><h1>Volunteer</h1>
          <form className="card" onSubmit={(e) => formSend(e, 'volunteer', 'Thank you for volunteering. Your registration has been received.')}>
            <label>Phone<input className="f" name="phone" type="tel" required /></label>
            <label>I want to help with<select className="f" name="area">{['Teaching', 'Food Distribution', 'Event Organisation', 'Fundraising', 'Medical Camps', 'Other'].map((a) => <option key={a}>{a}</option>)}</select></label>
            <div className="row"><button className="btn full" disabled={busy}>Join as Volunteer</button></div>
          </form></>
      );
      case 'Impact': return (
        <><h1>Impact</h1>{stats}
          <Section title="Monthly donations">
            <div className="chart">{[['Jun', 92], ['Jul', 118], ['Aug', 105], ['Sep', 142], ['Oct', 167], ['Nov', 189], ['Dec', 154]].map(([m, v]) => <div key={m}>{v}<i style={{ height: `${v / 2}%` }} />{m}</div>)}</div>
          </Section>
          <p className="muted small">Sample data for college demo.</p></>
      );
      case 'About Us': return (
        <><h1>About Us</h1>
          <div className="card"><p><b>HopeHub</b> brings donors, NGOs, and volunteers together on one platform to ensure that every child receives the support they need.</p></div>
          <Section title="Team — Minor Project-1"><p>Aman Pandey (0820CS241003)<br />Avni Pal (0820CS241010)</p><p className="muted">LNCT Indore · B.Tech CSE, V Semester · 2026–27</p></Section>
          <Section title="Tech Stack"><p>React · Node.js · Express · MongoDB · Vercel</p></Section>
          <Section title="Demo limitations"><p>No real payment. NGO and need data is sample data.</p></Section></>
      );
      case 'Contact Us': return (
        <><h1>Contact Us</h1>
          <div className="card"><p>support@hopehub.in<br />+91 98765 43210<br />LNCT Campus, Indore</p></div>
          <form className="card" onSubmit={(e) => formSend(e, 'contact', 'Your message has been sent successfully.')}>
            <label>Message<textarea className="f" name="message" rows="4" required /></label>
            <div className="row"><button className="btn full" disabled={busy}>Send Message</button></div>
          </form></>
      );
      default: return (
        <>
          <div className="hero"><img src={heroImg} alt="" /><div><h1>Small Act,<br /><span>Big Impact.</span></h1><p>Your little contribution can bring a big change in a child's life.</p><button className="btn" onClick={() => go('Needs')}>Explore Needs →</button></div></div>
          {stats}
          <Section title="Recent Needs" onAll={() => go('Needs')}>{needs.slice(0, 3).map((n) => <NeedRow key={n._id} need={n} onOpen={() => openNeed(n)} />)}</Section>
          <Section title="Explore by Category" onAll={() => go('Needs')}>{categories('Needs')}</Section>
          <Section title="Quick Donate" onAll={() => go('Donate')}>{categories('Donate', true)}</Section>
          <Section title="Recent Donation Activity" onAll={() => go('My Donations')}>{activity(donations.slice(0, 4))}</Section>
          <Section title="Top NGOs" onAll={() => go('NGOs')}>{NGOS.slice(0, 3).map(ngoRow)}</Section>
        </>
      );
    }
  }

  const onList = view.page === 'Donate' || (view.page === 'Needs' && !view.need);
  const found = needs.filter((n) => matches(n, query));
  const toggle = (name) => { setOpen(open === name ? '' : name); if (name === 'bell') setSeen(true); };

  return (
    <div className="wrap">
      <div className="top">
        <button className="sq" onClick={() => toggle('menu')} aria-label="Menu"><Icon n="menu" /></button>
        <div className="search"><Icon n="search" /><input placeholder="Search for needs, NGOs…" value={query} onChange={(e) => { setQuery(e.target.value); setOpen(''); }} /></div>
        <button className="bell" onClick={() => toggle('bell')} aria-label="Notifications"><Icon n="bell" />{!seen && <span className="dot" />}</button>
        <button className="avatar" onClick={() => toggle('user')} aria-label="Account"><b>{user.name.split(/\s+/).map((w) => w[0]).slice(0, 2).join('').toUpperCase()}</b><Icon n="down" /></button>
        {query.trim() && !onList && !open && (
          <div className="pop wide">
            {found.slice(0, 5).map((n) => <button key={n._id} onClick={() => openNeed(n)}><Icon n={n.cat} /><span className="mid"><div className="cut">{n.title}</div><div className="small muted">{n.ngo}, {n.city}</div></span></button>)}
            {!found.length && <div>No needs match "{query}"</div>}
          </div>
        )}
        {open === 'bell' && (
          <div className="pop"><div><b>Notifications</b></div>
            {donations.slice(0, 5).map((d) => <div key={d._id}>You donated {d.cat} ({d.qty}) to {d.ngo}<div className="small muted">{when(d.date)}</div></div>)}
            {!donations.length && <div className="muted">No new notifications.</div>}
          </div>
        )}
        {open === 'user' && (
          <div className="pop"><div><b>{user.name}</b><div className="small muted">{user.email} · Donor</div></div>
            <button onClick={() => go('My Donations')}><Icon n="gift" />My Donations</button>
            <button onClick={() => go('My Bookmarks')}><Icon n="mark" />My Bookmarks</button>
            <button onClick={logout}><Icon n="out" />Log out</button>
          </div>
        )}
      </div>

      {msg && <div className="msg">{msg}</div>}
      {page()}

      {(open === 'bell' || open === 'user') && <div style={{ position: 'fixed', inset: 0, zIndex: 10 }} onClick={() => setOpen('')} />}
      {open === 'menu' && (
        <>
          <div className="shade" onClick={() => setOpen('')} />
          <nav className="drawer">
            <div className="item"><span className="tile" style={{ background: 'linear-gradient(135deg,#9b7bff,#ff7aa8)' }}><Icon n="heart" /></span><div><h2>HopeHub</h2><div className="small muted">Share Today, Change Tomorrow</div></div></div>
            {PAGES.map(([p, icon]) => <button key={p} className={p === view.page ? 'nav on' : 'nav'} onClick={() => go(p)}><Icon n={icon} />{p}</button>)}
            <div className="card" style={{ textAlign: 'center', marginTop: 14 }}><b>Be the reason<br />someone smiles today.</b><div className="row"><button className="btn full" onClick={() => go('Donate')}>Donate Now</button></div></div>
          </nav>
        </>
      )}
      {donating && (
        <>
          <div className="shade" onClick={() => setDonating(null)} />
          <form className="card modal" onSubmit={async (e) => {
            e.preventDefault();
            await send('donate', { needId: donating._id, qty: Number(qty) }, 'Thank you. Your donation has been recorded.');
            setDonating(null); setSeen(false); window.scrollTo(0, 0);
          }}>
            <h2>Donate</h2><p>{donating.title}</p>
            <p className="muted">Still needed: {donating.needed - donating.raised} {donating.unit} · ₹100 per item (demo)</p>
            <label>Quantity<input className="f" type="number" min="1" max={donating.needed - donating.raised} value={qty} onChange={(e) => setQty(e.target.value)} required /></label>
            <p>Total: <b>₹{(Number(qty) || 0) * 100}</b></p>
            <div className="row"><button className="btn" disabled={busy}>Confirm Donation</button><button type="button" className="btn alt" onClick={() => setDonating(null)}>Cancel</button></div>
          </form>
        </>
      )}
    </div>
  );
}
