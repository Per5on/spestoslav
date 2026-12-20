export function localSyncDay(date: Date) {
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, "0");
  const day = String(date.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

export function shouldRunDailySync(lastSuccessfulDay: string | null, now: Date) {
  return now.getHours() >= 7 && lastSuccessfulDay !== localSyncDay(now);
}
