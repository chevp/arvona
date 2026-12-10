// ADR-001: the one delegation policy. INV-1: a finding always wins.

export type Delegation = "fix the world first" | "agent alone" | "agent with review" | "agent pairs with a person" | "no agent";

export const EXPLAINED: Record<Delegation, string> = {
  "fix the world first": "a check is red - make the world hold again before any agent works here",
  "agent alone": "the gates decide; a person reads the change requests, not every diff",
  "agent with review": "a person reviews every change before it goes in",
  "agent pairs with a person": "the agent proposes, a person decides each step",
  "no agent": "write the requirements first",
};

const BY_LEVEL: Delegation[] = ["no agent", "agent pairs with a person", "agent with review", "agent with review", "agent alone", "agent alone"];

export function delegation(level: number, findings: number): Delegation {
  if (findings > 0) return "fix the world first"; // INV-1
  return BY_LEVEL[Math.max(0, Math.min(level, BY_LEVEL.length - 1))];
}
