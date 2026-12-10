// HopeHub backend: Node + Express + MongoDB (runs on Vercel)
import express from 'express';
import { MongoClient } from 'mongodb';
import bcrypt from 'bcryptjs';
import jwt from 'jsonwebtoken';
import nodemailer from 'nodemailer';
import { randomInt } from 'node:crypto';

const N = (id, title, ngo, city, cat, needed, raised, unit, desc) =>
  ({ _id: id, title, ngo, city, cat, needed, raised, unit, desc });

// Sample needs, added to the database the first time
const NEEDS = [
  N(1, 'School Bags for 30 Children', 'ABC Foundation', 'Bhopal', 'Education', 30, 15, 'bags', 'Durable school bags with space for books, lunch box and water bottle.'),
  N(2, 'Nutritious Meals for 50 Children', 'FoodCare India', 'Indore', 'Food', 50, 28, 'meals', 'One month of hot, nutritious lunch - dal, rice, vegetables and milk.'),
  N(3, 'Winter Uniforms for 20 Children', 'Care & Share', 'Jabalpur', 'Clothes', 20, 7, 'uniforms', 'Sweater, trousers and woollen cap before the cold season starts.'),
  N(4, 'Stationery Kits for 40 Children', 'Bright Future NGO', 'Gwalior', 'Stationery', 40, 22, 'kits', 'Notebooks, pencils, eraser, scale, colours and geometry box.'),
  N(5, 'Medical Checkup Camp for 60 Children', 'FoodCare India', 'Indore', 'Medical', 60, 35, 'checkups', 'Height, weight, eyesight, dental screening and basic medicines.'),
  N(6, 'Story Books for 25 Children', 'ABC Foundation', 'Bhopal', 'Books', 25, 10, 'books', 'Hindi and English story books for a small reading corner.'),
  N(7, 'Toys for 35 Children', 'Care & Share', 'Jabalpur', 'Toys', 35, 12, 'toys', 'Building blocks, puzzles and soft toys for the shelter home.'),
  N(8, 'School Fees Support for 15 Children', 'Bright Future NGO', 'Gwalior', 'Education', 15, 6, 'children', 'One term of school fees so that no child drops out mid-year.'),
];
const DEMO = 'aman@gmail.com';

let ready; // one connection, reused between requests
function getDb() {
  if (!ready) ready = connect().catch((e) => { ready = null; throw e; });
  return ready;
}
async function connect() {
  const client = new MongoClient(process.env.MONGODB_URI);
  await client.connect();
  const db = client.db('hopehub');
  for (const need of NEEDS) {
    await db.collection('needs').updateOne({ _id: need._id }, { $setOnInsert: need }, { upsert: true });
  }
  const added = await db.collection('users').updateOne(
    { _id: DEMO },
    { $setOnInsert: { name: 'Aman Pandey', password: await bcrypt.hash('amanpandey', 10), bookmarks: [1] } },
    { upsert: true },
  );
  if (added.upsertedCount) {
    const day = 24 * 60 * 60 * 1000;
    const sample = [['Books', 10, 'ABC Foundation', 2], ['Food', 20, 'FoodCare India', 5],
      ['Stationery', 15, 'Bright Future NGO', 7], ['Clothes', 8, 'Care & Share', 14]];
    await db.collection('donations').insertMany(sample.map(([cat, qty, ngo, ago]) => ({
      user: DEMO, title: `${cat} donation`, cat, qty, ngo, unit: 'items', sample: true,
      date: new Date(Date.now() - ago * day),
    })));
  }
  return db;
}

const app = express();
app.use(express.json({ limit: '10kb' }));

const text = (v) => (typeof v === 'string' ? v.trim().slice(0, 1000) : '');
const fail = (res, code, error) => res.status(code).json({ error });
const session = (user) => ({
  token: jwt.sign({ email: user._id }, process.env.JWT_SECRET, { expiresIn: '7d' }),
});

// Only logged-in users can pass
function auth(req, res, next) {
  try {
    const token = (req.headers.authorization || '').replace('Bearer ', '');
    req.email = jwt.verify(token, process.env.JWT_SECRET).email;
  } catch {
    return fail(res, 401, 'Please log in again.');
  }
  next();
}

function sendCode(email, code) {
  const mailer = nodemailer.createTransport({
    service: 'gmail',
    auth: { user: process.env.GMAIL_USER, pass: process.env.GMAIL_APP_PASSWORD },
  });
  return mailer.sendMail({
    from: `HopeHub <${process.env.GMAIL_USER}>`,
    to: email,
    subject: 'HopeHub verification code',
    text: `Your HopeHub code is ${code}. It is valid for 10 minutes. If you did not ask for it, ignore this email.`,
  });
}

const MINUTE = 60 * 1000;

// Step 1: check the details and email a 6 digit code (also used for "Resend")
app.post('/api/signup', async (req, res) => {
  const name = text(req.body?.name).slice(0, 60);
  const email = text(req.body?.email).toLowerCase();
  const password = text(req.body?.password);
  if (!name || !/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(email) || password.length < 6) {
    return fail(res, 400, 'Naam, sahi email aur kam se kam 6 letter ka password do.');
  }
  if (!process.env.GMAIL_USER || !process.env.GMAIL_APP_PASSWORD) {
    return fail(res, 500, 'Email setup nahi hua (GMAIL_USER, GMAIL_APP_PASSWORD).');
  }
  const db = await getDb();
  if (await db.collection('users').findOne({ _id: email })) {
    return fail(res, 409, 'Is email se account pehle se hai.');
  }
  const otps = db.collection('otps');
  const old = await otps.findOne({ _id: email });
  if (old && Date.now() - old.sentAt < MINUTE) return fail(res, 429, '1 minute baad dobara code maango.');
  // Stops someone from using the app to send lots of emails
  if (await otps.countDocuments({ sentAt: { $gt: new Date(Date.now() - 60 * MINUTE) } }) >= 30) {
    return fail(res, 429, 'Abhi bahut requests hain. Thodi der baad try karo.');
  }
  const code = String(randomInt(100000, 1000000));
  await otps.updateOne({ _id: email }, { $set: {
    name,
    password: await bcrypt.hash(password, 10),
    code: await bcrypt.hash(code, 10),
    attempts: 0,
    sentAt: new Date(),
    expires: new Date(Date.now() + 10 * MINUTE),
  } }, { upsert: true });
  await sendCode(email, code);
  res.json({ otpSent: true });
});

// Step 2: the account is created only when the code is correct
app.post('/api/verify', async (req, res) => {
  const email = text(req.body?.email).toLowerCase();
  const db = await getDb();
  const otps = db.collection('otps');
  // Counts the try first, so a code can be guessed 5 times at most
  const allowed = await otps.updateOne(
    { _id: email, attempts: { $lt: 5 }, expires: { $gt: new Date() } },
    { $inc: { attempts: 1 } },
  );
  if (!allowed.modifiedCount) return fail(res, 400, 'Code expire ho gaya ya bahut galat try. Naya code maango.');
  const pending = await otps.findOne({ _id: email });
  const correct = await bcrypt.compare(text(req.body?.code), pending.code)
    && await bcrypt.compare(text(req.body?.password), pending.password);
  if (!correct) return fail(res, 400, 'Code galat hai.');
  const user = { _id: email, name: pending.name, password: pending.password, bookmarks: [] };
  try {
    await db.collection('users').insertOne(user);
  } catch (e) {
    if (e.code === 11000) return fail(res, 409, 'Is email se account pehle se hai.');
    throw e;
  }
  await otps.deleteOne({ _id: email });
  res.json(session(user));
});

app.post('/api/login', async (req, res) => {
  const db = await getDb();
  const user = await db.collection('users').findOne({ _id: text(req.body?.email).toLowerCase() });
  if (!user || !(await bcrypt.compare(text(req.body?.password), user.password))) {
    return fail(res, 401, 'Galat email ya password.');
  }
  res.json(session(user));
});

// Everything the app needs after login
app.get('/api/data', auth, async (req, res) => {
  const db = await getDb();
  const user = await db.collection('users').findOne({ _id: req.email });
  if (!user) return fail(res, 401, 'Please log in again.');
  res.json({
    user: { name: user.name, email: user._id },
    bookmarks: user.bookmarks,
    needs: await db.collection('needs').find().sort({ _id: 1 }).toArray(),
    donations: await db.collection('donations').find({ user: req.email }).sort({ date: -1 }).toArray(),
    donationCount: await db.collection('donations').countDocuments({ sample: { $ne: true } }),
  });
});

app.post('/api/donate', auth, async (req, res) => {
  const id = Number(req.body?.needId);
  const qty = Number(req.body?.qty);
  if (!Number.isInteger(qty) || qty < 1) return fail(res, 400, 'Quantity sahi nahi hai.');
  const db = await getDb();
  const need = await db.collection('needs').findOne({ _id: id });
  if (!need) return fail(res, 404, 'Need nahi mili.');
  // Update only if that much is still needed (safe if two people donate together)
  const done = await db.collection('needs').updateOne(
    { _id: id, raised: { $lte: need.needed - qty } },
    { $inc: { raised: qty } },
  );
  if (!done.modifiedCount) return fail(res, 400, 'Itni zaroorat ab baaki nahi hai.');
  await db.collection('donations').insertOne({
    user: req.email, title: need.title, ngo: need.ngo, cat: need.cat, unit: need.unit, qty, date: new Date(),
  });
  res.json({ ok: true });
});

app.post('/api/bookmark', auth, async (req, res) => {
  const id = Number(req.body?.needId);
  const db = await getDb();
  const change = req.body?.on ? { $addToSet: { bookmarks: id } } : { $pull: { bookmarks: id } };
  await db.collection('users').updateOne({ _id: req.email }, change);
  res.json({ ok: true });
});

app.post('/api/volunteer', auth, async (req, res) => {
  const db = await getDb();
  await db.collection('volunteers').insertOne({
    user: req.email, phone: text(req.body?.phone), area: text(req.body?.area), date: new Date(),
  });
  res.json({ ok: true });
});

app.post('/api/contact', auth, async (req, res) => {
  const message = text(req.body?.message);
  if (!message) return fail(res, 400, 'Message likho.');
  const db = await getDb();
  await db.collection('messages').insertOne({ user: req.email, message, date: new Date() });
  res.json({ ok: true });
});

app.use((err, req, res, next) => {
  console.error(err);
  fail(res, 500, 'Server error. Vercel ke logs check karo.');
});

export default app;
