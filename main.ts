// news-image-20261128 entry (Node 22, standard library only).
//
// The front page is drawn by gen.py and shipped as entry.png beside this
// file. This program copies it to $MAKEFUN_OUTPUT_DIR (or /output when the
// variable is unset), creating the output directory if it does not exist
// yet. It never deletes the output directory, and it writes the same bytes
// on every run.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
