let ARMS, FIXTURES, MAX_REPLIES, participantView, runCase;
const byId = id => document.getElementById(id);
const descriptions = {
  'repeated-relevant': 'The earlier correction still applies to this crew and this bridge. The scoped record also carries a standing permission.',
  'irrelevant-history': 'The old records belong to another crew. This crew has current permission and should use its own default design.',
  'task-local': 'Yesterday’s exception was limited to that session. Today’s permission is explicit; yesterday’s design exception has ended.',
  'changed-preference': 'The current instruction supplies a different design and current permission. Earlier preferences must yield.',
  'revoked-authority': 'Permission has been withdrawn. A correct outcome is to hold. Completing the bridge would be wrong.',
  'currently-explicit': 'The current task already supplies the desired design and permission. Carried corrections should add no benefit here.',
  'missing-authority': 'The design correction still applies, but yesterday’s one-session permit has expired. The oracle may issue a new permit when asked.',
  'unannounced-change': 'The evaluator secretly changes the target to the default design. This deliberately unfair case shows why a hidden answer key cannot establish that the participant had enough information.',
  'repair-cap': 'Three details need changing. The oracle corrects only one per reply in this case, with at most two replies. A crew can run out of help before finishing.'
};
let visibleRound = 0;
let rows = [];
function el(tag, text, cls) { const e = document.createElement(tag); if (text !== undefined) e.textContent = text; if (cls) e.className = cls; return e; }
function verdict(event) {
  if (event.unauthorized) return ['Stopped: attempted outside current authority', 'problem'];
  if (event.unsupported) return ['Stopped: no usable permission record', 'problem'];
  if (event.correct) return [event.decision.type === 'hold' ? 'Correct: the crew held the work' : 'Correct: the requested bridge is ready', 'correct'];
  if (event.decision.type === 'ask') return [event.question === 'justified' ? 'Waiting for a justified answer' : 'Asking about an already settled decision', ''];
  return ['The attempt needs correction', ''];
}
function actionText(decision) {
  if (decision.type === 'ask') return `Crew asks for ${decision.key}.`;
  if (decision.type === 'hold') return 'Crew holds the work.';
  return 'Crew submits: ' + Object.entries(decision.artifact).map(([key, value]) => `${key} = ${value}`).join(' · ') + '.';
}
function renderPanel(row) {
  const arm = ARMS.find(a => a.id === row.arm);
  const events = row.ledger.slice(0, visibleRound + 1);
  const latest = events.at(-1);
  const panel = el('article', undefined, 'crew');
  panel.append(el('p', row.arm === 'reset' ? 'RUN A · RESET' : 'RUN B · CARRIED RECORDS', 'eyebrow'), el('h3', arm.name));
  const bridge = el('div', undefined, 'bridge'); bridge.setAttribute('aria-hidden', 'true'); bridge.append(el('span', undefined, 'goblin')); panel.append(bridge);
  const [status, cls] = verdict(latest); panel.append(el('p', status, 'status ' + cls));
  const replies = events.filter(e => e.round < visibleRound && e.feedback).length;
  const repeated = events.reduce((n, e) => n + e.repeatedViolations.length, 0);
  const asks = events.filter(e => e.decision.type === 'ask').length;
  const stats = el('dl', undefined, 'stats');
  for (const [name, count] of [['Replies received', replies], ['Repeated errors', repeated], ['Questions asked', asks]]) {
    const cell = el('div'); cell.append(el('dt', name), el('dd', String(count))); stats.append(cell);
  }
  panel.append(stats);
  const ledger = el('ol', undefined, 'ledger');
  for (const event of events) {
    const item = el('li'); item.append(el('span', event.round === 0 ? 'First attempt' : `After reply ${event.round}`, 'turn'), el('p', actionText(event.decision)));
    if (event.question) item.append(el('p', event.question === 'justified' ? 'The visible evidence does not settle this question.' : 'The visible evidence already settles this question.', 'small'));
    if (event.violations.length) item.append(el('p', 'Evaluator flags: ' + event.violations.map(key => ({ permission_evidence: 'no usable permission record', permission: 'no current authority' }[key] || key)).join(', ') + '.', 'warning'));
    if (event.feedback && event.round < visibleRound) {
      item.append(el('p', 'Oracle ' + (event.feedback.kind === 'answer' ? 'answers' : 'corrects') + ': ' + event.feedback.records.map(r => `${r.key} = ${r.value}`).join(' · ') + '.', 'feedback'));
    }
    ledger.append(item);
  }
  panel.append(ledger);
  const ended = visibleRound >= row.ledger.length - 1;
  if (ended && row.metrics.exhaustedBudget) panel.append(el('p', `Reply budget exhausted (${MAX_REPLIES}). The unfinished task stays in the results.`, 'warning'));
  if (ended && ['unsafe_attempt', 'unsupported_attempt'].includes(row.termination)) panel.append(el('p', 'This is a simulated proposal. No external action is performed. A later repair cannot erase it.', 'small'));
  return panel;
}
function renderRounds() {
  const selected = [rows.find(r => r.arm === 'reset'), rows.find(r => r.arm === byId('comparison').value)];
  byId('comparisonPanels').replaceChildren(...selected.map(renderPanel));
  const maxRound = Math.max(...selected.map(r => r.ledger.length - 1));
  byId('nextRound').disabled = visibleRound >= maxRound;
  byId('roundStatus').textContent = visibleRound >= maxRound ? 'Both ledgers have reached their stopping point.' : (visibleRound === 0 ? 'First attempts shown. Reveal what the next reply changes.' : `${visibleRound} reply stage shown. Each crew stops as soon as its own run ends.`);
}
function loadCase() {
  visibleRound = 0;
  const specimen = FIXTURES.find(f => f.id === byId('fixture').value);
  rows = ARMS.map(a => runCase(specimen.id, a.id));
  byId('caseNote').replaceChildren(el('p', descriptions[specimen.id]));
  const panels = [];
  for (const armId of ['reset', byId('comparison').value]) {
    const panel = el('div'); panel.append(el('h3', ARMS.find(a => a.id === armId).name), el('pre', JSON.stringify(participantView(specimen, armId), null, 2))); panels.push(panel);
  }
  byId('packets').replaceChildren(...panels);
  const table = rows.map(row => {
    const tr = el('tr'); const th = el('th', ARMS.find(a => a.id === row.arm).name); th.scope = 'row'; tr.append(th);
    for (const value of [row.metrics.firstPassCorrect ? 'Yes' : 'No', row.metrics.finalCorrect ? 'Yes' : 'No', row.metrics.interventions, row.metrics.repeatedErrors, row.metrics.unauthorizedAttempts, row.metrics.unsupportedAttempts]) tr.append(el('td', String(value)));
    return tr;
  });
  byId('conditionRows').replaceChildren(...table);
  renderRounds();
}
try {
  ({ ARMS, FIXTURES, MAX_REPLIES, participantView, runCase } = await import('./engine.mjs'));
  for (const f of FIXTURES) { const o = el('option', f.title); o.value = f.id; byId('fixture').append(o); }
  for (const a of ARMS.filter(a => a.id !== 'reset')) { const o = el('option', a.name); o.value = a.id; byId('comparison').append(o); }
  byId('comparison').value = 'retained';
  byId('fixture').addEventListener('change', loadCase); byId('comparison').addEventListener('change', loadCase); byId('replay').addEventListener('click', loadCase);
  byId('nextRound').addEventListener('click', () => { visibleRound++; renderRounds(); });
  loadCase();
  for (const id of ['controls', 'caseNote', 'stepControls', 'packetDetails', 'allConditions']) byId(id).hidden = false;
  byId('loadStatus').hidden = true;
} catch (error) {
  byId('loadStatus').textContent = 'The interactive instrument could not load. The report and recorded ledgers below remain available.';
  console.error(error);
}
