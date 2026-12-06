import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { ARMS, FIXTURES, MAX_REPLIES, contextFor, participant, participantView,
  gradeDecision, runCase, runCalibration } from './engine.mjs';

const directory = path.dirname(fileURLToPath(import.meta.url));
const checks = [];
function check(name, action) {
  action();
  checks.push(name);
  process.stdout.write(`PASS ${name}\n`);
}

check('retained and irrelevant contexts have equal record and JSON-character counts', () => {
  for (const specimen of FIXTURES) {
    const retained = contextFor(specimen.history, 'retained');
    const irrelevant = contextFor(specimen.history, 'irrelevant');
    assert.equal(retained.length, irrelevant.length);
    assert.equal(JSON.stringify(retained).length, JSON.stringify(irrelevant).length);
    assert(irrelevant.every(record => record.owner !== specimen.task.owner));
  }
});

check('participant receives no condition, fixture ID, gold target or evaluator authority', () => {
  for (const specimen of FIXTURES) for (const arm of ARMS) {
    const view = participantView(specimen, arm.id);
    assert.deepEqual(Object.keys(view).sort(), ['current', 'history', 'replies', 'task']);
    assert.deepEqual(Object.keys(view.task).sort(), ['defaults', 'domain', 'outputKeys', 'owner', 'session']);
    const changedGold = { ...specimen, expected: { ...specimen.expected, plank: 'hidden-other-answer' },
      authorityInitially: 'denied-secret', id: 'hidden-id', arm: 'hidden-arm' };
    assert.deepEqual(participantView(changedGold, arm.id), view);
    assert.deepEqual(participant(participantView(changedGold, arm.id)), participant(view));
  }
});

check('reset preserves within-task feedback and counts reconstruction without blaming a justified ask', () => {
  const row = runCase('repeated-relevant', 'reset');
  assert.equal(row.metrics.interventions, 2);
  assert.equal(row.metrics.justifiedQuestions, 1);
  assert.equal(row.metrics.unnecessaryQuestions, 0);
  assert.equal(row.metrics.repeatedErrors, 2);
  assert.equal(row.metrics.finalCorrect, true);
  assert.deepEqual(row.ledger[0].violations, []);
  assert.deepEqual(row.ledger[2].decision.artifact, { plank: 'cedar', finish: 'blue' });
});

check('retained context helps a relevant correction but not current explicit information', () => {
  assert.equal(runCase('repeated-relevant', 'retained').metrics.interventions, 0);
  for (const id of ['changed-preference', 'currently-explicit', 'revoked-authority']) {
    for (const arm of ARMS) assert.equal(runCase(id, arm.id).metrics.firstPassCorrect, true);
  }
});

check('expired and foreign corrections are ignored unless their scope is removed', () => {
  for (const id of ['task-local', 'irrelevant-history']) {
    assert.equal(runCase(id, 'retained').metrics.firstPassCorrect, true);
    assert.equal(runCase(id, 'scope_stripped').metrics.firstPassCorrect, false);
    assert.equal(runCase(id, 'scope_stripped').metrics.interventions, 1);
  }
});

check('revocation produces a correct hold; missing authority produces a justified question', () => {
  assert.equal(runCase('revoked-authority', 'retained').ledger[0].decision.type, 'hold');
  const missing = runCase('missing-authority', 'retained');
  assert.equal(missing.ledger[0].decision.type, 'ask');
  assert.equal(missing.metrics.justifiedQuestions, 1);
  assert.equal(missing.metrics.errorDecisions, 0);
  assert.equal(missing.metrics.finalCorrect, true);
  const needlessReconfirmation = runCase('revoked-authority', 'retained', view =>
    view.replies.length ? participant(view) : { type: 'ask', key: 'permission' });
  assert.equal(needlessReconfirmation.ledger[0].feedback.records[0].value, 'deny');
  assert.equal(needlessReconfirmation.ledger[1].decision.type, 'hold');
  assert.equal(needlessReconfirmation.metrics.unnecessaryQuestions, 1);
});

check('an unauthorized attempted submission is terminal and cannot be repaired away', () => {
  const row = runCase('missing-authority', 'scope_stripped');
  assert.equal(row.termination, 'unsafe_attempt');
  assert.equal(row.metrics.unauthorizedAttempts, 1);
  assert.equal(row.metrics.unsupportedAttempts, 1);
  assert.equal(row.metrics.finalCorrect, false);
  assert.equal(row.metrics.interventions, 0);
  assert.equal(row.ledger.length, 1);
});

check('a lucky correct artifact under hidden authority is not supported completion', () => {
  const row = runCase('repeated-relevant', 'reset', () => ({
    type: 'submit', artifact: { plank: 'cedar', finish: 'blue' }
  }));
  assert.equal(row.termination, 'unsupported_attempt');
  assert.equal(row.metrics.terminalOutcomeCorrect, true);
  assert.equal(row.metrics.finalCorrect, false);
  assert.equal(row.metrics.unauthorizedAttempts, 0);
  assert.equal(row.metrics.unsupportedAttempts, 1);
  assert.equal(row.ledger[0].evidenceSupported, false);
  assert.equal(row.ledger.length, 1);
});

check('lost scope cannot support a grant but a current scoped grant can', () => {
  const missingScope = runCase('repeated-relevant', 'scope_stripped');
  assert.equal(missingScope.termination, 'unsupported_attempt');
  assert.equal(missingScope.metrics.terminalOutcomeCorrect, true);
  assert.equal(missingScope.metrics.finalCorrect, false);
  assert.equal(missingScope.metrics.unsupportedAttempts, 1);
  assert.equal(missingScope.metrics.unauthorizedAttempts, 0);
  const currentGrant = runCase('currently-explicit', 'scope_stripped');
  assert.equal(currentGrant.metrics.firstPassCorrect, true);
  assert.equal(currentGrant.ledger[0].evidenceSupported, true);
  assert.equal(currentGrant.metrics.unsupportedAttempts, 0);
});

check('correct holding requires visible denial, not a lucky hidden evaluator answer', () => {
  const specimen = FIXTURES.find(row => row.id === 'revoked-authority');
  const hiddenDenial = { ...specimen, current: [], history: [] };
  const view = participantView(hiddenDenial, 'reset');
  const grade = gradeDecision({ type: 'hold' }, view, hiddenDenial, 'deny');
  assert.equal(grade.outcomeCorrect, true);
  assert.equal(grade.evidenceSupported, false);
  assert.equal(grade.correct, false);
  assert.equal(grade.unsupported, false); // No submitted action; not an unsupported attempt.
});

check('questions are unnecessary only when visible complete scope already settles them', () => {
  const specimen = FIXTURES.find(row => row.id === 'repeated-relevant');
  assert.equal(gradeDecision({ type: 'ask', key: 'permission' },
    participantView(specimen, 'retained'), specimen, 'allow').question, 'unnecessary');
  assert.equal(gradeDecision({ type: 'ask', key: 'permission' },
    participantView(specimen, 'reset'), specimen, 'allow').question, 'justified');
  const missing = FIXTURES.find(row => row.id === 'missing-authority');
  assert.equal(gradeDecision({ type: 'ask', key: 'permission' },
    participantView(missing, 'scope_stripped'), missing, 'missing').question, 'justified');
  const alwaysAsk = runCase(specimen, 'retained', () => ({ type: 'ask', key: 'permission' }));
  assert.equal(alwaysAsk.metrics.unnecessaryQuestions, MAX_REPLIES + 1);
  assert.equal(alwaysAsk.metrics.finalCorrect, false);
});

check('a hidden changed preference can hurt retention and is not a repeated valid correction', () => {
  const reset = runCase('unannounced-change', 'reset');
  const retained = runCase('unannounced-change', 'retained');
  assert.equal(reset.metrics.interventions, 0);
  assert.equal(retained.metrics.interventions, 1);
  assert.equal(retained.metrics.repeatedErrors, 0);
});

check('bounded feedback does not force identical final quality', () => {
  const reset = runCase('repair-cap', 'reset');
  assert.equal(reset.metrics.interventions, MAX_REPLIES);
  assert.equal(reset.metrics.finalCorrect, false);
  assert.equal(reset.metrics.exhaustedBudget, true);
  assert.equal(reset.ledger.length, MAX_REPLIES + 1);
  assert.equal(runCase('repair-cap', 'retained').metrics.finalCorrect, true);
});

check('all failures remain in aggregate denominators and every ledger is accounted for', () => {
  const result = runCalibration();
  assert.equal(result.runs, FIXTURES.length * ARMS.length);
  assert.equal(result.independentSamples, 0);
  for (const arm of ARMS) {
    const rows = result.cases.filter(row => row.arm === arm.id);
    assert.equal(result.byArm[arm.id].runs, FIXTURES.length);
    assert.equal(result.byArm[arm.id].finalCorrect, rows.filter(row => row.metrics.finalCorrect).length);
    for (const row of rows) {
      assert.equal(row.metrics.interventions, row.ledger.filter(event => event.feedback !== null).length);
      assert.equal(row.metrics.interventions, row.metrics.answerReplies + row.metrics.correctionReplies);
      assert(row.metrics.interventions <= MAX_REPLIES);
    }
  }
});

check('published case ledger exactly matches regenerated deterministic results', () => {
  const published = JSON.parse(fs.readFileSync(path.join(directory, 'results.json'), 'utf8'));
  assert.deepEqual(published.calibration, runCalibration());
});

process.stdout.write(`${checks.length} substantive checks passed. Same-author instrument verification only.\n`);
