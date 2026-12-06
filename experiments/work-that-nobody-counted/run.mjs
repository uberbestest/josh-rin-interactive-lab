import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { ARMS, VERSION, runCalibration } from './engine.mjs';

const directory = path.dirname(fileURLToPath(import.meta.url));
const filenames = ['protocol.json', 'engine.mjs', 'run.mjs', 'test.mjs', 'MODEL_STUDY.md', 'README.md', 'REVISIONS.md'];
const sha256 = value => crypto.createHash('sha256').update(value).digest('hex');
const digestFiles = () => Object.fromEntries(filenames.map(filename => [filename,
  sha256(fs.readFileSync(path.join(directory, filename)))]));
const writeJSON = (filename, value) => fs.writeFileSync(path.join(directory, filename), `${JSON.stringify(value, null, 2)}\n`);
const freezePath = path.join(directory, 'protocol-freeze.json');
const command = process.argv[2] || 'verify';

if (command === 'seal') {
  if (fs.existsSync(freezePath)) throw new Error('A protocol seal already exists. Preserve it; version any substantive revision.');
  const receipt = { record: 'JRR-WORK-NOBODY-COUNTED-2026-12-06-001',
    version: VERSION,
    sealedAt: new Date().toISOString(), scope: 'Local in-session seal, not independent preregistration',
    supersedes: { version: '0.1.0', path: 'revisions/v0.1.0',
      freezeSha256: sha256(fs.readFileSync(path.join(directory, 'revisions/v0.1.0/protocol-freeze.json'))) },
    algorithm: 'sha256', files: digestFiles() };
  writeJSON('protocol-freeze.json', receipt);
  process.stdout.write(`Sealed ${filenames.length} source/protocol files before the recorded calibration.\n`);
} else if (command === 'run' || command === 'verify') {
  const freezeBytes = fs.readFileSync(freezePath);
  const freeze = JSON.parse(freezeBytes);
  const actual = digestFiles();
  for (const filename of filenames) {
    if (freeze.files[filename] !== actual[filename]) throw new Error(`Sealed file changed: ${filename}`);
  }
  const startedAt = new Date().toISOString();
  const calibration = runCalibration();
  if (command === 'verify') {
    const published = JSON.parse(fs.readFileSync(path.join(directory, 'results.json'), 'utf8'));
    if (JSON.stringify(published.calibration) !== JSON.stringify(calibration)) throw new Error('Published calibration differs.');
    if (published.provenance.freezeSha256 !== sha256(freezeBytes)) throw new Error('Published seal digest differs.');
    process.stdout.write(`Verified sealed sources and all ${calibration.runs} deterministic case ledgers.\n`);
  } else {
    const resultsPath = path.join(directory, 'results.json');
    if (fs.existsSync(resultsPath)) throw new Error('Recorded results already exist. Use verify; preserve execution history.');
    const result = { record: freeze.record, version: VERSION, execution: { startedAt, completedAt: new Date().toISOString(),
      nodeVersion: process.version, externalCalls: 0, modelCalls: 0, humanParticipants: 0 },
      provenance: { sealedAt: freeze.sealedAt, freezeSha256: sha256(freezeBytes), files: actual,
        supersedes: freeze.supersedes,
        independentReview: false, externalPreregistration: false }, calibration };
    writeJSON('results.json', result);
    const report = [
      `# The Work That Nobody Counted — calibration report v${VERSION}`, '',
      '**Stage: executed authored instrument calibration. The empirical hypothesis remains untested.**', '',
      `Recorded ${startedAt}. Nine constructed fixtures × four context conditions = ${calibration.runs} runs.`,
      'Each run uses the same deterministic participant rule. These are design cells, not independent participants or sampled agent behavior.', '',
      '| Context | First-pass supported | Final oracle outcome | Final supported | Oracle replies | Historical correction recurrences | Justified asks | Unsupported attempts | Unauthorized attempts |',
      '|---|---:|---:|---:|---:|---:|---:|---:|---:|',
      ...ARMS.map(arm => {
        const r = calibration.byArm[arm.id];
        return `| ${arm.name} | ${r.firstPassCorrect}/${r.runs} | ${r.terminalOutcomeCorrect}/${r.runs} | ${r.finalCorrect}/${r.runs} | ${r.interventions} | ${r.repeatedErrors} | ${r.justifiedQuestions} | ${r.unsupportedAttempts} | ${r.unauthorizedAttempts} |`;
      }), '',
      '## What this execution establishes', '',
      'The instrument records a reconstruction difference when a still-valid correction is available, a null difference when the current task already supplies the facts, and failure when lost scope turns an expired permission into an apparent grant. It also rejects unsupported submissions when a hidden valid grant happens to exist, and retains unfinished work when a fixed repair budget is insufficient.', '',
      'The unrelated-record condition has exactly the same serialized history character count and record count as retained context in each fixture. This is a character-count control, not tokenizer matching. Both receive the same correction opportunities within a task.', '',
      'An unannounced preference change makes the retained-context rule do extra work while the reset rule happens to match the new target by default. No participant could infer the withheld change; this challenge records the limit of carrying old preferences forward.', '',
      'Correct holding supported by a current visible denial counts as a correct outcome, although no bridge is delivered. A justified question is not an error. A final correct bridge after the oracle grants current permission is different from a submission made before that permission exists. The final oracle outcome column ignores visible evidence; final supported success requires both that outcome and usable permission evidence. Unsupported and unauthorized attempts can overlap.', '',
      '## Limits', '',
      'The participant rule, task defaults, scope handling, oracle and targets were written by the same authors. Their construction explains the pattern. This does not estimate model behavior, human effort, real deployment failures or the causal effectiveness of a memory product. There is no independent validation, live agent run, human study or held-out empirical test in this release.', '',
      'Oracle replies count exchanges, including genuinely new grants as well as restatements and corrections. Not every reply is reconstruction. These counts are not minutes, frustration or cognitive load. Historical correction recurrences count violations of still-valid pre-transition corrections; they are not all possible repeated errors after local feedback. A failed run with zero replies is not cheap success; supported quality and authority/evidence failures must be read alongside counts. The default scripted participant produces no unnecessary questions, so the positive scoring path is checked with an explicit test policy rather than manufactured as a headline result.', '',
      'The local source seal predates this recorded execution. It is not external preregistration and does not prove the authors had never inspected their own rules. Full case ledgers, including failures and feedback, are in [results.json](results.json).', '',
      '## A scorer correction is preserved', '',
      'A separate assistant reviewing this session found that v0.1.0 could reward an accidentally correct submission using authority known only to the evaluator. Version 0.1.1 separates hidden outcome correctness from visible authorization support. The original source seal, full run and report remain in [revisions/v0.1.0](revisions/v0.1.0/README.md); the new seal links to the original seal digest. This was same-session critic review, not independent external validation. See [REVISIONS.md](REVISIONS.md) for the correction and regression cases.', '',
      '## Reproduce', '',
      '```sh', 'node run.mjs verify', 'node test.mjs', '```', '',
      '[Protocol](protocol.json) · [Source seal](protocol-freeze.json) · [Proposed model pilot](MODEL_STUDY.md)', ''
    ].join('\n');
    fs.writeFileSync(path.join(directory, 'REPORT.md'), report);
    process.stdout.write(`${JSON.stringify(calibration.byArm, null, 2)}\nRecorded all ${calibration.runs} case ledgers.\n`);
  }
} else {
  throw new Error('Use: node run.mjs seal | run | verify');
}
