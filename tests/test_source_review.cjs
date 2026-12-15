'use strict';
const {METHOD, controls, screen, evaluate} = require('../scripts/source_review.cjs');

function testReview() {
  let count = 0;
  function check(ok, message) {
    if (!ok) throw new Error(message);
    count++;
  }
  const draft = '1'.repeat(64);
  const decision = '2'.repeat(64);
  const reasons = '3'.repeat(64);
  const actual = {draft, decision, reasons};
  const doc = {
    record_id: 'test-D-9999',
    patient_groups: [{group_id: 'a'}, {group_id: 'b'}],
    sources: {decision: {sha256: decision, pages: 3}, reasons: {sha256: reasons, pages: 7}},
    trials: [], economic_evidence: [], source_inconsistencies: []
  };
  const review = {
    method: METHOD, record_id: doc.record_id, draft_sha256: draft, source_sha256: {decision, reasons},
    revision: 0, extractor: 'E', writer: 'W', source_reviewer: 'S',
    economics_reviewer: 'C', claim_reviewer: 'R',
    checks: ['a','b'].flatMap(group_id => controls.map(control => ({
      group_id, control, outcome: 'supported', note: 'Example for ' + control,
      evidence: [{source: 'decision', page: 3, anchor: 'example'}]
    })))
  };
  const init = JSON.stringify([doc, review, actual]);
  function verify(expected, change) {
    const packet = JSON.parse(init);
    change(...packet);
    const output = evaluate(...packet);
    check(output.status === expected, expected + ' for ' + change);
    check(!('approved' in output), 'Automatic approval is not a review outcome');
  }
  verify('awaiting_human_review', () => {});
  verify('incomplete', (d,r) => r.method = 'old');
  verify('incomplete', (d,r) => r.record_id = 'other');
  verify('incomplete', (d,r) => r.claim_reviewer = ' w ');
  verify('incomplete', (d,r,a) => a.draft = '4'.repeat(64));
  verify('incomplete', (d,r,a) => a.reasons = '5'.repeat(64));
  verify('incomplete', (d,r) => r.checks.pop());
  verify('incomplete', (d,r) => r.checks[0].group_id = 'b');
  verify('incomplete', (d,r) => r.checks[0].evidence[0].page = 4);
  verify('incomplete', (d,r) => r.checks[0].evidence[0].anchor = '');
  verify('incomplete', (d,r) => r.checks[0].outcome = 'approved');
  verify('hold', d => d.source_inconsistencies.push({status: 'open'}));
  verify('hold', (d,r) => r.checks[1].outcome = 'hold');
  verify('revise', (d,r) => r.checks[1].outcome = 'revise');
  verify('hold', (d,r) => { r.revision = 1; r.checks[1].outcome = 'revise'; });
  verify('revise', d => d.economic_evidence.push({basis: 'Alternatives are mutually exclusive.'}));
  check(evaluate(doc, null, actual).status === 'incomplete', 'Missing review');

  function example(number, group, trials, economic_evidence) {
    return screen({...doc, record_id: 'test-D-' + number,
      patient_groups: [group], trials, economic_evidence}).map(a => a.control);
  }
  const m = example(1321, {text: 'Excluded exercise and symptom outcomes because protocols differed.'},
    [], [{references: [{source: 'reasons', pdf_pages: [13]}]}]);
  check(m.includes('endpoint') && m.includes('pricing'), 'Endpoint and cost citation');
  const child = example(1327, {text: 'Observation differed by arm.'},
    [{safety: [{timing: 'Unequal observation by arm'}]}], []);
  check(child.length === 2 && child.every(c => c === 'observation'), 'Observation in text and data');
  const adult = example(1328, {text: 'From Step 3 assignment'},
    [{design: {treated_n: 275}, contrast: 'Stratified Cox analysis'}],
    [{unit: 'per_patient_per_year', basis: 'Alternatives are mutually exclusive.'}]);
  check(adult.filter(c => c === 'population').length === 3 &&
        adult.includes('period') && adult.includes('comparator'), 'Model, exposure, origin, period and rows');
  check(!example(1328, {text: 'Survival from randomisation'}, [{design: {treated_n: null}}],
    [{unit: 'per_patient_per_consolidation_phase'}]).length, 'Corrected adult example');
  check(!example(1327, {}, [{contrast: 'Stratified Cox analysis'}], []).length,
    'An adult-specific restriction must not leak into the paediatric record');
  check(!example(1321, {text: 'Exercise protocols differed. Borg was unavailable.'}, [],
    [{references: [{source: 'reasons', pdf_pages: [10,12,13]}],
      basis: 'Service inputs 15 September 2025 and Q3 2025.'}]).length, 'Separate dates');
  return count;
}
module.exports = testReview;
if (require.main === module) console.log(testReview() + ' checks passed');
