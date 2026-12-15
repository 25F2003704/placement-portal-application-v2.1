function svgToDataUri(svg) {
  const clean = svg.trim();
  const base64 = btoa(unescape(encodeURIComponent(clean)));
  return `data:image/svg+xml;base64,${base64}`;
}

const COMPANY_LOGOS = {
  google: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#ffffff"/><path fill="#EA4335" d="M32 14c4.7 0 8.9 1.6 12.2 4.7l-5.2 5.2C37.1 22.1 34.7 21 32 21c-6.1 0-11.3 4.1-13.2 9.7l-6.3-4.9C15.6 18.8 23.2 14 32 14z"/><path fill="#4285F4" d="M49.5 32.4c0-1.3-.1-2.5-.4-3.7H32v7.2h9.9c-.4 2.3-1.8 4.3-3.8 5.6l6 4.7c3.5-3.3 5.4-8.1 5.4-13.8z"/><path fill="#FBBC05" d="M18.8 35.3c-.5-1.4-.7-2.8-.7-4.3s.3-2.9.7-4.3l-6.3-4.9C11 24.8 10.2 28.3 10.2 32s.8 7.2 2.3 10.2l6.3-4.9z"/><path fill="#34A853" d="M32 50c5.9 0 10.8-2 14.4-5.3l-6-4.7c-1.9 1.3-4.4 2.1-8.4 2.1-6.1 0-11.3-4.1-13.2-9.7l-6.3 4.9C15.6 44.2 23.2 50 32 50z"/></svg>`,
  microsoft: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#ffffff"/><rect x="16" y="16" width="14" height="14" fill="#F25022"/><rect x="34" y="16" width="14" height="14" fill="#7FBA00"/><rect x="16" y="34" width="14" height="14" fill="#00A4EF"/><rect x="34" y="34" width="14" height="14" fill="#FFB900"/></svg>`,
  amazon: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#131921"/><text x="32" y="36" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="24" fill="#ffffff">a</text><path d="M18 44c8 5 20 5 28 0" stroke="#FF9900" stroke-width="3.2" stroke-linecap="round" fill="none"/><path d="M42 41l5 2-2 5" stroke="#FF9900" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>`,
  flipkart: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#2874F0"/><circle cx="32" cy="32" r="18" fill="#FFE500"/><text x="32" y="40" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-size="24" fill="#2874F0">F</text></svg>`,
  razorpay: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#072654"/><path d="M22 46L34 18h10L30 46z" fill="#3395FF"/><path d="M18 46l7-16h8l-7 16z" fill="#ffffff"/></svg>`,
  zerodha: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#ffffff"/><path d="M16 44L32 18l16 26H16z" fill="#387ED1"/><path d="M25 44l7-12 7 12H25z" fill="#FF5722"/></svg>`,
  swiggy: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#FC8019"/><path d="M32 14c-8.8 0-15 6.4-15 14.5 0 9.8 15 22.5 15 22.5s15-12.7 15-22.5C47 20.4 40.8 14 32 14zm0 19a5 5 0 110-10 5 5 0 010 10z" fill="#ffffff"/></svg>`,
  zomato: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#E23744"/><text x="32" y="40" text-anchor="middle" font-family="Arial,sans-serif" font-weight="900" font-style="italic" font-size="22" fill="#ffffff">Z</text></svg>`,
  atlassian: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#0052CC"/><path d="M25 32c-1-2-3.5-1.8-4.2.3L14 48h13.5c1.5 0 2.8-.9 3.4-2.3 2.1-4.8 1-10.7-5.9-13.7z" fill="#2684FF"/><path d="M33.2 16c-3 5.2-3.5 11.7-1.1 17.4L38.6 48H50L36.8 16c-.8-1.9-2.8-1.8-3.6 0z" fill="#ffffff"/></svg>`,
  adobe: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#FF0000"/><path d="M36 16h14v32L36 16zM28 16H14v32L28 16zm4 12l8 20h-5.5l-2.3-6h-5.6L32 28z" fill="#ffffff"/></svg>`,
  salesforce: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#00A1E0"/><path d="M26 44h18a8 8 0 001.2-15.9A10 10 0 0026.5 24 9 9 0 0016 32.5 8.5 8.5 0 0026 44z" fill="#ffffff"/></svg>`,
  nvidia: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#76B900"/><path d="M16 32c4-8 12-12 20-10 6 1.5 10 6 12 10-4 7-11 11-19 10-6-.8-10-4.5-13-10zm16-4a4 4 0 100 8 4 4 0 000-8z" fill="#ffffff"/></svg>`,
  uber: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#09091A"/><circle cx="32" cy="32" r="15" fill="none" stroke="#ffffff" stroke-width="3.5"/><rect x="27" y="27" width="10" height="10" rx="2" fill="#ffffff"/></svg>`,
  airbnb: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#FF5A5F"/><path d="M32 16c-5 9-11 18-11 23a11 11 0 0022 0c0-5-6-14-11-23zm0 22a4 4 0 110-8 4 4 0 010 8z" fill="none" stroke="#ffffff" stroke-width="3.2"/></svg>`,
  stripe: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#635BFF"/><text x="32" y="42" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="30" fill="#ffffff">S</text></svg>`,
  postman: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#FF6C37"/><circle cx="32" cy="32" r="15" fill="#ffffff"/><circle cx="35" cy="29" r="5" fill="#FF6C37"/></svg>`,
  cred: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#111111"/><polygon points="32,14 48,22 48,40 32,50 16,40 16,22" fill="none" stroke="#E5C07B" stroke-width="3"/><text x="32" y="38" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="16" fill="#ffffff">C</text></svg>`,
  meesho: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#F43397"/><text x="32" y="42" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="26" fill="#ffffff">m</text></svg>`,
  phonepe: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#5F259F"/><text x="32" y="41" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="26" fill="#ffffff">पे</text></svg>`,
  paytm: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#002970"/><text x="32" y="38" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="16" fill="#00BAF2">paytm</text></svg>`,
  freshworks: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#13A86B"/><path d="M22 18h20v14a10 10 0 01-20 0V18z" fill="#ffffff"/></svg>`,
  zoho: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#ffffff"/><rect x="12" y="20" width="18" height="24" rx="4" fill="#E42527"/><rect x="34" y="20" width="18" height="24" rx="4" fill="#089949"/><text x="32" y="37" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="14" fill="#ffffff">ZO</text></svg>`,
  browserstack: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#24292F"/><circle cx="32" cy="32" r="16" fill="#F97316"/><circle cx="35" cy="29" r="9" fill="#38BDF8"/><circle cx="37" cy="27" r="4" fill="#ffffff"/></svg>`,
  nutanix: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#1A1D24"/><path d="M16 44l14-12-14-12h8l14 12-14 12h-8zm18 0l14-12-14-12h8l14 12-14 12h-8z" fill="#02B159"/></svg>`,
  cisco: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#049FD9"/><path d="M14 34v-4m6 6v-10m6 12V22m6 16V20m6 18V22m6 14v-10m6 8v-4" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round"/></svg>`,
};

const FEMALE_NAMES = new Set([
  "diya", "ananya", "saanvi", "aadhya", "pari", "myra", "navya", "kiara", "riya", "tara",
  "suji", "neha", "priya", "meera", "divya", "pooja", "sneha", "ishita", "ritu", "lavanya", "shreya", "tanya",
]);

const SKIN_TONES = ["#F8D5C2", "#F1C2A5", "#DFAA88", "#C88B68", "#A76A4B"];
const HAIR_COLORS = ["#1E1B18", "#2E231D", "#3B2820", "#14161D", "#4A3123"];
const BG_PALETTES = [
  ["#FFE4D6", "#FDE68A"],
  ["#DBEAFE", "#E0E7FF"],
  ["#D1FAE5", "#CFFAFE"],
  ["#FCE7F3", "#EDE9FE"],
  ["#FEF3C7", "#FFE4E6"],
];
const SHIRT_COLORS = ["#2D3142", "#EF8354", "#2E5AA8", "#059669", "#4F5D75", "#7C3AED"];

function hashStr(s) {
  let h = 0;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) >>> 0;
  return h;
}

export function getCompanyDemoAvatar(company) {
  const name = (company?.company_name || "").trim().toLowerCase();
  if (!name) return "";
  const key = name.replace(/[^a-z0-9]/g, "");
  if (COMPANY_LOGOS[key]) return svgToDataUri(COMPANY_LOGOS[key]);

  // Crisp monogram badge for any custom company name
  const h = hashStr(key);
  const bg = SHIRT_COLORS[h % SHIRT_COLORS.length];
  const initial = (company?.company_name || "C").trim().charAt(0).toUpperCase();
  return svgToDataUri(
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="${bg}"/><text x="32" y="41" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="28" fill="#ffffff">${initial}</text></svg>`
  );
}

export function getStudentDemoAvatar(student) {
  const rawName = (student?.name || student?.student_name || "").trim();
  if (!rawName) return "";
  const firstName = rawName.split(/\s+/)[0].toLowerCase().replace(/[^a-z]/g, "");
  const isFemale = FEMALE_NAMES.has(firstName);
  const age = Number(student?.age) || 21;
  const h = hashStr(rawName.toLowerCase());

  const skin = SKIN_TONES[(h >>> 0) % SKIN_TONES.length];
  const hair = HAIR_COLORS[(h >>> 3) % HAIR_COLORS.length];
  const [bg1, bg2] = BG_PALETTES[(h >>> 5) % BG_PALETTES.length];
  const shirt = SHIRT_COLORS[(h >>> 7) % SHIRT_COLORS.length];
  const hasGlasses = age >= 21 && (h % 3 === 0);

  const hairBack = isFemale
    ? `<path d="M16 30c0-11 7-19 16-19s16 8 16 19v16c0 4-3 7-7 7H23c-4 0-7-3-7-7V30z" fill="${hair}"/>`
    : "";

  const hairTop = isFemale
    ? `<path d="M19 28c0-9 5.5-15 13-15s13 6 13 15c-4-4-9-5-13-5s-9 1-13 5z" fill="${hair}"/>`
    : `<path d="M19 27c0-9 5.5-14 13-14s13 5 13 14c-2-3-5-5-9-5-3 0-6 2-9 2-3 0-6-1-8 3z" fill="${hair}"/>`;

  const glassesSvg = hasGlasses
    ? `<rect x="22" y="29" width="8" height="6" rx="2" fill="none" stroke="#1e293b" stroke-width="1.6"/><rect x="34" y="29" width="8" height="6" rx="2" fill="none" stroke="#1e293b" stroke-width="1.6"/><line x1="30" y1="32" x2="34" y2="32" stroke="#1e293b" stroke-width="1.6"/>`
    : "";

  return svgToDataUri(`
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
      <defs>
        <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="${bg1}"/>
          <stop offset="100%" stop-color="${bg2}"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" fill="url(#g)"/>
      ${hairBack}
      <path d="M14 64c1-11 8-17 18-17s17 6 18 17H14z" fill="${shirt}"/>
      <rect x="27" y="40" width="10" height="9" rx="4" fill="${skin}"/>
      <circle cx="32" cy="31" r="12" fill="${skin}"/>
      ${hairTop}
      <circle cx="27" cy="32" r="1.5" fill="#1e293b"/>
      <circle cx="37" cy="32" r="1.5" fill="#1e293b"/>
      ${glassesSvg}
      <path d="M28 37c2.5 2 5.5 2 8 0" stroke="#7c3f2c" stroke-width="1.6" stroke-linecap="round" fill="none"/>
    </svg>
  `);
}
