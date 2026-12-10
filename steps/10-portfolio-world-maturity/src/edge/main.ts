// REQ-3: node src/edge/main.ts <dir> [--tests] - prints the table, writes out/portfolio.html.
import { mkdirSync, writeFileSync } from "node:fs";
import { report, table } from "../portfolio/application/report.ts";
import { page } from "./page.ts";
import { worldsIn } from "./worlds.ts";

const args = process.argv.slice(2);
const dir = args.find((a) => !a.startsWith("--")) ?? "..";
const r = report(worldsIn(dir, args.includes("--tests")));
console.log(table(r));
mkdirSync("out", { recursive: true });
writeFileSync("out/portfolio.html", page(r, "Portfolio - which projects may an agent change on its own?"));
console.log("\nwritten: out/portfolio.html");
