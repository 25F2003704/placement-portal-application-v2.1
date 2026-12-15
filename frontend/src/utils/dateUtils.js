export function getDeadlineUrgency(deadlineStr) {
  if (!deadlineStr) return null;
  const deadline = new Date(deadlineStr);
  if (Number.isNaN(deadline.getTime())) return null;

  const now = new Date();
  const startOfToday = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const startOfDeadline = new Date(deadline.getFullYear(), deadline.getMonth(), deadline.getDate());
  const diffDays = Math.round((startOfDeadline - startOfToday) / (1000 * 60 * 60 * 24));

  if (diffDays < 0 || diffDays > 2) return null;
  if (diffDays === 0) return { label: "Closing Today", level: "danger" };
  return { label: `Closes in ${diffDays}d`, level: "warning" };
}
