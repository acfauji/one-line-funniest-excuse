// One Line: The Funniest Excuse for Being Late to Work.
// A tiny program: it writes the single line we entered to /output/entry.txt.
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";

const EXCUSE =
  "I'm late because my cat RSVP'd 'yes' to my 6 a.m. meeting on my behalf, and I didn't want to make him a liar.";

const OUT = "/output/entry.txt";
const MAX = 160; // the bounty asks for a single line of at most 160 characters

function writeEntry(text: string): void {
  if (text.length > MAX || text.trim().length === 0) {
    throw new Error(`the line must be 1-${MAX} characters, got ${text.length}`);
  }
  mkdirSync(dirname(OUT), { recursive: true });
  writeFileSync(OUT, text + "\n", "utf8");
}

writeEntry(EXCUSE);
console.log(`wrote ${EXCUSE.length} characters to ${OUT}`);
