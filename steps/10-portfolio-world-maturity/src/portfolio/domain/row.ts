// One row of the report (REQ-1), with its delegation (REQ-2) and its rung (CR-1, REQ-4).
import { type Delegation, delegation } from "./delegation.ts";

export type World = { folder: string; stack: string; level: number; levelName: string; findings: string[]; next: string[] };

export type Row = World & { delegation: Delegation };

export function row(world: World): Row {
  return { ...world, delegation: delegation(world.level, world.findings.length) };
}
