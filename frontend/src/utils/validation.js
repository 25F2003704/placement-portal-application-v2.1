export function validateEmail(email) {
  const val = String(email || "").trim();
  if (!val) return "";
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val) ? "" : "Enter a valid email address.";
}

export function validateCgpa(cgpa) {
  if (cgpa === "" || cgpa === null || cgpa === undefined) return "";
  const num = Number(cgpa);
  if (Number.isNaN(num) || num < 0 || num > 10) return "CGPA must be between 0 and 10.";
  return "";
}

export function validateAge(age) {
  if (age === "" || age === null || age === undefined) return "";
  const num = Number(age);
  if (Number.isNaN(num) || num < 15 || num > 60) return "Age must be between 15 and 60.";
  return "";
}

export function validatePhone(phone) {
  const val = String(phone || "").trim();
  if (!val) return "";
  const digits = val.replace(/\D/g, "");
  return digits.length >= 10 && digits.length <= 15 ? "" : "Enter a valid 10–15 digit phone number.";
}

export function normalizeWebsiteUrl(url) {
  const val = String(url || "").trim();
  if (!val) return "";
  return /^https?:\/\//i.test(val) ? val : `https://${val}`;
}

export function validateUrl(url) {
  const val = String(url || "").trim();
  if (!val) return "";
  try {
    const normalized = /^https?:\/\//i.test(val) ? val : `https://${val}`;
    const parsed = new URL(normalized);
    return parsed.hostname.includes(".") ? "" : "Enter a valid website URL (e.g. https://company.com).";
  } catch {
    return "Enter a valid website URL (e.g. https://company.com).";
  }
}

export function getPasswordStrength(password) {
  const val = String(password || "");
  if (!val) return { score: 0, label: "", color: "#94a3b8" };
  let score = 0;
  if (val.length >= 6) score += 1;
  if (val.length >= 8 && /[A-Z]/.test(val) && /[a-z]/.test(val)) score += 1;
  if (/\d/.test(val)) score += 1;
  if (/[^A-Za-z0-9]/.test(val)) score += 1;

  const levels = [
    { label: "Too short", color: "#ef4444" },
    { label: "Weak", color: "#ef4444" },
    { label: "Fair", color: "#f59e0b" },
    { label: "Good", color: "#38bdf8" },
    { label: "Strong", color: "#10b981" },
  ];
  const meta = levels[Math.min(score, 4)];
  return { score: Math.max(1, score), label: meta.label, color: meta.color };
}
