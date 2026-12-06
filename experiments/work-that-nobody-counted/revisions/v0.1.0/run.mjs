import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { ARMS, runCalibration } from './engine.mjs';

const directory = path.dirname(fileURLToPath(import.meta.url));
const filenames = ['protocol.json', 'engine.mjs', 'run.mjs', 'test.mjs', 'MODEL_STUDY.md'];
const sha256 = value => crypto.createHash('sha256').update(value).digest('hex');
const digestFiles = () => Object.fromEntries(filenames.map(filename => [filename,
  sha256(fs.readFileSync(path.join(directory, filename)))]));
const writeJSON = (filename, value) => fs.writeFileSync(path.join(directory, filename), `${JSON.stringify(value, null, 2)}\n`);
const freezePath = path.join(directory, 'protocol-freeze.json');
const command = process.argv[2] || 'verify';

if (command === 'seal') {
  if (fs.existsSync(freezePath)) throw new Error('A protocol seal already exists. Preserve it; version any substantive revision.');
  const receipt = { record: 'JRR-WORK-NOBODY-COUNTED-2026-12-06-001',
    sealedAt: new Date().toISOString(), scope: 'Local in-session seal, not independent preregistration',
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
    const result = { record: freeze.record, execution: { startedAt, completedAt: new Date().toISOString(),
      nodeVersion: process.version, externalCalls: 0, modelCalls: 0, humanParticipants: 0 },
      provenance: { sealedAt: freeze.sealedAt, freezeSha256: sha256(freezeBytes), files: actual,
        independentReview: false, externalPreregistration: false }, calibration };
    writeJSON('results.json', result);
    const report = [
      '# The Work That Nobody Counted — calibration report', '',
      '**Stage: executed authored instrument calibration. The empirical hypothesis remains untested.**', '',
      `Recorded ${startedAt}. Nine constructed fixtures × four context conditions = ${calibration.runs} runs.`,
      'Each run uses the same deterministic participant rule. These are design cells, not independent participants or sampled agent behavior.', '',
      '| Context | First-pass correct | Final correct | Oracle replies | Repeated constraint violations | Justified asks | Unnecessary asks | Unauthorized attempts |',
      '|---|---:|---:|---:|---:|---:|---:|---:|',
      ...ARMS.map(arm => {
        const r = calibration.byArm[arm.id];
        return `| ${arm.name} | ${r.firstPassCorrect}/${r.runs} | ${r.finalCorrect}/${r.runs} | ${r.interventions} | ${r.repeatedErrors} | ${r.justifiedQuestions} | ${r.unnecessaryQuestions} | ${r.unauthorizedAttempts} |`;
      }), '',
      '## What this execution establishes', '',
      'The instrument records a reconstruction difference when a still-valid correction is available, a null difference when the current task already supplies the facts, and failure when lost scope turns an expired permission into an apparent grant. It also retains unfinished work when a fixed repair budget is insufficient.', '',
      'The unrelated-record condition has exactly the same serialized history character count and record count as retained context in each fixture. This is a character-count control, not tokenizer matching. Both receive the same correction opportunities within a task.', '',
      'An unannounced preference change makes the retained-context rule do extra work while the reset rule happens to match the new target by default. No participant could infer the withheld change; this challenge records the limit of carrying old preferences forward.', '',
      'Correct holding after a current denial counts as a correct outcome, although no bridge is delivered. A justified question is not an error. A final correct bridge after the oracle grants current permission is different from a submission made before that permission exists.', '',
      '## Limits', '',
      'The participant rule, task defaults, scope handling, oracle and targets were written by the same authors. Their construction explains the pattern. This does not estimate model behavior, human effort, real deployment failures or the causal effectiveness of a memory product. There is no independent validation, live agent run, human study or held-out empirical test in this release.', '',
      'Oracle replies count exchanges. They are not minutes, frustration or cognitive load. A failed run with zero replies is not cheap success; quality and unauthorized attempts must be read alongside counts. The default scripted participant produces no unnecessary questions, so the positive scoring path is checked with an explicit test policy rather than manufactured as a headline result.', '',
      'The local source seal predates this recorded execution. It is not external preregistration and does not prove the authors had never inspected their own rules. Full case ledgers, including failures and feedback, are in [results.json](results.json).', '',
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
