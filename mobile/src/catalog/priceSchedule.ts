const sofiaClock = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Europe/Sofia", year: "numeric", month: "2-digit", day: "2-digit",
  hour: "2-digit", hourCycle: "h23",
});

export function publishedPriceWindow(timestamp: number): string {
  const parts = Object.fromEntries(
    sofiaClock.formatToParts(timestamp).map(({ type, value }) => [type, value]),
  );
  const hour = Number(parts.hour);
  // Before 07:00 belongs to the previous local day's daily publication window.
  if (hour < 7) {
    const previous = new Date(Date.UTC(Number(parts.year), Number(parts.month) - 1, Number(parts.day) - 1));
    return previous.toISOString().slice(0, 10) + ":07";
  }
  return `${parts.year}-${parts.month}-${parts.day}:07`;
}
