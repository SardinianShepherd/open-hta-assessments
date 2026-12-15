'use strict';
// Extra source-review checks. Do not write to an assessment or assign approval.
const METHOD = '2026.2';
const additionalSource = k => /^(?:amendment[0-9]*|suspension)(?:_reasons)?$/.test(k);
const controls = ['endpoint', 'observation', 'pricing', 'population', 'period', 'comparator'];
const digest = value => typeof value === 'string' && /^[a-f0-9]{64}$/.test(value);
const nonempty = value => typeof value === 'string' && value.trim().length > 0;

// These are sentinel phrases and exceptions from the German pilot. Passing this
// screen says nothing about a paraphrase, the source meaning or an unseen trial.
function screen(doc) {
  const alerts = [];
  const add = (control, path, reason) => alerts.push({control, path, reason});
  const is = number => doc.record_id.endsWith('-D-' + number);
  function visit(value, path) {
    if (value !== null && typeof value === 'object') {
      for (const [key, item] of Object.entries(value)) {
        visit(item, path + '/' + key.replace(/~/g, '~0').replace(/\//g, '~1'));
      }
      return;
    }
    if (is(1321) && /exercise and symptom outcomes because protocols/i.test(value))
      add('endpoint', path, 'Check each missing measure separately from exercise protocols.');
    if (is(1327) && /unequal observation|observation differed|8[.,]9.{0,16}5[.,]3 months/i.test(value))
      add('observation', path, 'Check paediatric observation against D-1327 alone.');
    if (is(1328) && (/stratified cox|at least one protocol dose|treated patients|from step 3 assignment|consolidation assignment to/i.test(value)
        || (path.endsWith('/treated_n') && value != null)))
      add('population', path, 'Check model, timing and safety denominator in D-1328.');
  }
  visit(doc.patient_groups, '/patient_groups');
  visit(doc.trials, '/trials');
  for (const [i, row] of doc.economic_evidence.entries()) {
    const path = '/economic_evidence/' + i;
    if (is(1321)) {
      const pages = new Set((row.references || []).filter(r => r.source === 'reasons')
        .flatMap(r => r.pdf_pages));
      if (![10, 12, 13].every(p => pages.has(p)))
        add('pricing', path + '/references', 'Trace the medicine and genotyping assumptions separately.');
      const context = JSON.stringify([row, doc.source_inconsistencies]);
      if (!/2025-09-15|15 Sept(?:ember)? 2025/i.test(context) || !/Q3 2025|2025-Q3/i.test(context))
        add('pricing', path, 'Distinguish the service inputs from the medicine price date.');
    }
    if (is(1328) && row.unit !== 'per_patient_per_consolidation_phase')
      add('period', path + '/unit', 'Verify the consolidation phase in reasons pp. 16–17.');
    if (/mutually exclusive/i.test(row.basis))
      add('comparator', path + '/basis', 'Verify eligibility constraints against the decision.');
  }
  return alerts;
}

// A review travels separately from the public record. The caller computes the
// file hashes, independently of the reviewer. Page numbers include the cover.
function evaluate(doc, review, actual) {
  const errors = [];
  const alerts = screen(doc);
  const result = status => ({record_id: doc.record_id, status, errors, alerts});
  const issue = message => errors.push(message);
  if (!review || !actual) {
    issue('Missing independent handoff or current file hashes');
    return result('incomplete');
  }
  if (review.method !== METHOD || review.record_id !== doc.record_id ||
      !digest(actual.draft) || review.draft_sha256 !== actual.draft)
    issue('Wrong procedure, method or draft version');
  const roles = ['extractor', 'source_reviewer', 'economics_reviewer', 'writer', 'claim_reviewer']
    .map(key => String(review[key] || '').trim().toLowerCase());
  if (roles.some(role => !role) || new Set(roles).size !== roles.length)
    issue('Require separate named passes for all five roles');
  const keys = new Set(['decision', 'reasons', ...Object.keys(doc.sources)
    .filter(additionalSource)]);
  for (const key of keys) {
    const file = doc.sources[key];
    if (!digest(file?.sha256) || !Number.isInteger(file.pages) || file.pages < 1 ||
        actual[key] !== file.sha256 || review.source_sha256?.[key] !== file.sha256)
      issue('Missing or stale source ' + key);
  }
  const ids = doc.patient_groups.map(g => g.group_id);
  if (!ids.length || ids.some(id => !nonempty(id)) || new Set(ids).size !== ids.length)
    issue('Missing or duplicate patient group');
  const pending = new Set(ids.flatMap(id => controls.map(c => id + '/' + c)));
  let hold = false;
  let revise = alerts.length > 0;
  if (!Array.isArray(review.checks)) issue('No check array');
  for (const check of Array.isArray(review.checks) ? review.checks : []) {
    const key = check?.group_id + '/' + check?.control;
    if (!pending.delete(key)) { issue('Unexpected or duplicate check ' + key); continue; }
    if (!nonempty(check.note) || !['supported','inapplicable','revise','hold'].includes(check.outcome))
      issue('Missing rationale or invalid outcome for ' + key);
    if (check.outcome === 'hold') hold = true;
    if (check.outcome === 'revise') revise = true;
    if (!Array.isArray(check.evidence) || !check.evidence.length ||
        check.evidence.some(e => !keys.has(e?.source) || !Number.isInteger(e.page) ||
          e.page < 1 || !(e.page <= doc.sources[e.source]?.pages) || !nonempty(e.anchor)))
      issue('Missing source anchor or invalid page for ' + key);
  }
  if (pending.size) issue('Missing checks ' + [...pending].join(', '));
  if (![0, 1].includes(review.revision)) issue('Revision must be 0 or 1');
  // Use the same validator as the catalogue. Legacy alerts may be screened
  // without a policy, but a fresh handoff must account for every discrepancy.
  if (doc.inconsistency_policy !== undefined || doc.source_inconsistencies?.length ||
      doc.extraction_errors !== undefined || doc.publication_check?.held_fields !== undefined ||
      !Array.isArray(doc.source_inconsistencies)) {
    const policy = require('node:child_process').spawnSync('python3',
      [require('node:path').join(__dirname, 'inconsistencies.py')],
      {input: JSON.stringify(doc), encoding: 'utf8'});
    if (policy.status !== 0) {
      hold = true;
      issue(policy.status === 2 ? 'Review held fields and open extraction errors' :
        (policy.stderr?.trim() || 'Inconsistency check unavailable'));
    }
  }
  if (hold || (revise && review.revision === 1)) return result('hold');
  if (errors.length) return result('incomplete');
  return result(revise ? 'revise' : 'awaiting_human_review');
}

module.exports = {METHOD, controls, screen, evaluate};

if (require.main === module) {
  const fs = require('node:fs');
  const crypto = require('node:crypto');
  const hash = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
  const args = process.argv.slice(2);
  if (args[0] === '--screen' && args.length > 1) {
    for (const file of args.slice(1)) {
      const doc = JSON.parse(fs.readFileSync(file, 'utf8'));
      const alerts = screen(doc);
      console.log(JSON.stringify({record_id: doc.record_id, alerts}));
      if (alerts.length) process.exitCode = 1;
    }
  } else if (args.length === 3) {
    const [file, handoff, dir] = args;
    const bytes = fs.readFileSync(file);
    const doc = JSON.parse(bytes.toString('utf8'));
    const review = JSON.parse(fs.readFileSync(handoff, 'utf8'));
    const actual = {draft: hash(bytes)};
    for (const k of Object.keys(doc.sources)) {
      if (['decision', 'reasons'].includes(k) || additionalSource(k)) {
        if (!/^[a-zA-Z0-9_-]+$/.test(k)) throw Error('Invalid source name');
        actual[k] = hash(fs.readFileSync(require('node:path').join(dir, k + '.pdf')));
      }
    }
    const report = evaluate(doc, review, actual);
    console.log(JSON.stringify(report, null, 2));
    if (report.status !== 'awaiting_human_review') process.exitCode = 1;
  } else {
    throw Error('Expected --screen FILE... or DRAFT.json REVIEW.json PDF_DIRECTORY');
  }
}
