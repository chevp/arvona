// Parking fee of City Garage Nord - see world/business/requirements.md.
// Amounts are integer Rappen (1 CHF = 100 Rappen), so no rounding can creep in.

export type Ticket =
  | { kind: "valid"; entry: Date; exit: Date }
  | { kind: "lost" };

const FREE_MINUTES = 30; // REQ-1
const HOURLY_RAPPEN = 250; // REQ-2
const DAILY_CAP_RAPPEN = 1800; // REQ-3
const LOST_TICKET_RAPPEN = 3000; // REQ-4
const MINUTES_PER_DAY = 24 * 60;

export function feeInRappen(ticket: Ticket): number {
  if (ticket.kind === "lost") return LOST_TICKET_RAPPEN; // REQ-4

  const minutes = Math.ceil((ticket.exit.getTime() - ticket.entry.getTime()) / 60_000);
  if (minutes <= FREE_MINUTES) return 0; // REQ-1

  const fullDays = Math.floor(minutes / MINUTES_PER_DAY);
  const rest = minutes % MINUTES_PER_DAY;
  const restFee = Math.min(Math.ceil(rest / 60) * HOURLY_RAPPEN, DAILY_CAP_RAPPEN); // REQ-2, REQ-3
  return fullDays * DAILY_CAP_RAPPEN + restFee;
}

export function formatChf(rappen: number): string {
  return `CHF ${(rappen / 100).toFixed(2)}`;
}
