"""Check the pilot's paragraph-level rationale links. Clinical review is still required."""
import json
import re
from pathlib import Path
import sys

ROLES = {'driver', 'support', 'tradeoff', 'limitation', 'context', 'evidence_gap', 'conclusion'}
MEASURES = {'hazard_ratio': 'HR', 'risk_ratio': 'RR',
            'adjusted_mean_difference_in_change': 'adjusted difference'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def resolve(doc, ptr, index):
    require(isinstance(ptr, str) and ptr.startswith('/'), 'invalid JSON pointer')
    parts = [p.replace('~1', '/').replace('~0', '~') for p in ptr[1:].split('/')]
    group = doc['patient_groups'][index]
    obj = doc
    for depth, part in enumerate(parts):
        if isinstance(obj, list):
            require(part.isdigit(), f'invalid list index in {ptr}')
            obj = obj[int(part)]
        else:
            obj = obj[part]
        if parts[0] == 'patient_groups' and depth == 1:
            require(obj is group, f'wrong patient group in {ptr}')
        if parts[0] == 'trials' and depth == 1:
            require(obj['trial_id'] in group['trial_ids'], f'wrong trial in {ptr}')
        if isinstance(obj, dict):
            if 'group_id' in obj:
                require(obj['group_id'] == group['group_id'], f'wrong patient group in {ptr}')
            if 'group_ids' in obj:
                require(group['group_id'] in obj['group_ids'], f'group excluded from {ptr}')
    return obj


def verify_effects(paragraph, objects):
    # Match each quoted HR or RR to its own CI, including when multiple endpoints
    # occur together. The agency's interpretation still needs a human reviewer.
    effects = []
    rates = []
    arms = []
    # For an absolute result, verify both its denominators and treatment order.
    def rate_token(arm):
        return f"{arm['events']}/{arm['denominator']} ({arm['percent']:g}%)"
    for obj in objects:
        if not isinstance(obj, dict):
            continue
        if all(k in obj for k in ('events','denominator','percent')):
            arms.append(rate_token(obj))
        if all(isinstance(obj.get(k),dict) and 'events' in obj[k] and 'percent' in obj[k]
               for k in ('intervention','control')):
            pair = [rate_token(obj[k]) for k in ('intervention','control')]
            if any(term in paragraph for term in pair):
                require(paragraph.find(pair[0]) >= 0 and paragraph.find(pair[1]) > paragraph.find(pair[0]),
                        f'check intervention and comparator counts {pair}')
        for key in ('effect', 'time_to_first_event', 'event_risk_ratio'):
            if obj.get(key):
                effects.append(obj[key])
        if obj.get('measure') in MEASURES:
            effects.append(obj)
        if 'responders' in obj and 'ci95_percent' in obj:
            rates.append(obj)
    offset = 0
    for arm in arms:
        pos = paragraph.find(arm, offset)
        require(pos >= 0, f'missing or misplaced arm result {arm}')
        offset = pos + len(arm)
    for effect in effects:
        measure = MEASURES.get(effect['measure'])
        if not measure or effect.get('estimate') is None:
            continue
        prefix = f"{measure} {effect['estimate']:.2f}"
        lo, hi = effect.get('ci95') or (None, None)
        if None not in (lo, hi):
            prefix += f", 95% CI {lo:.2f} to {hi:.2f}"
        if effect.get('p_value') is not None:
            prefix += f", p {effect['p_operator']} {effect['p_value']}"
        require(prefix in paragraph.replace('–', ' to '), f'expected linked effect {prefix}')
    for obj in rates:
        fraction = f"{obj['responders']}/{obj['denominator']} ({obj['percent']}%"
        require(fraction in paragraph, f'expected cohort result {fraction}')
    for token in re.findall(r'\b(?:HR|RR) \d+(?:\.\d+)?', paragraph):
        require(any(f"{MEASURES.get(e['measure'])} {e['estimate']:.2f}" == token for e in effects
                    if e.get('estimate') is not None), f'unlinked estimate {token}')


def validate(doc):
    count = 0
    require(doc.get('patient_groups'), 'missing groups')
    for idx, group in enumerate(doc['patient_groups']):
        critique = group['agency_critique']
        text = critique.get('decision_rationale')
        require(critique.get('decision_drivers') and isinstance(text, str) and text.strip(),
                'keep both decision drivers and narrative')
        paragraphs = text.split('\n\n')
        links = critique.get('rationale_evidence') or []
        require(len(links) == len(paragraphs), 'each paragraph needs evidence')
        applicable = critique['accepted_for_comparative_benefit']
        roles = {link['role'] for link in links}
        require('conclusion' in roles, 'missing group conclusion')
        if applicable:
            require(roles & {'driver','support','tradeoff','limitation'}, 'missing comparative evidence')
        else:
            require('evidence_gap' in roles and not roles & {'driver','support','tradeoff'},
                    'explain the missing comparison without assigning comparative effects')
        for n, (para, link) in enumerate(zip(paragraphs, links), 1):
            try:
                require(para.strip() and link['paragraph'] == n and link['topic'].strip()
                        and link['role'] in ROLES, 'invalid paragraph label, role or order')
                refs = link['references']
                require(any(r['source'] in ('decision', 'reasons') for r in refs), 'missing agency citation')
                for ref in refs:
                    require(ref['source'] in doc['sources'], 'unknown source')
                    pages = ref.get('pdf_pages', [])
                    require(ref.get('section') or (pages and all(isinstance(p,int) and p>0 for p in pages)),
                            'missing source locator')
                paths = link['evidence_paths']
                require(paths, 'missing evidence paths')
                values = [resolve(doc, path, idx) for path in paths]
                if link['role'] == 'conclusion':
                    require(any(p.startswith(f'/patient_groups/{idx}/hta_conclusion') for p in paths),
                            'link to the official group finding')
                if not applicable:
                    require(not re.search(r'\b(HR|RR|OR)\s+\d', para), 'comparative estimate in an evidence gap')
                if link['role'] in {'driver','support','tradeoff'}:
                    require(any(p.startswith(('/trials/', '/economic_evidence/', '/additional_evidence/'))
                                for p in paths), 'missing outcome link')
                verify_effects(para, values)
            except (KeyError, IndexError, ValueError, TypeError) as err:
                raise ValueError(f"{group['group_id']} paragraph {n} - {err}") from err
            count += 1
    return count


def main(args):
    paths = list(map(Path, args)) or sorted(Path('data').glob('*/assessments/*.json'))
    if not paths:
        raise SystemExit('No assessment JSON files found. Run from the project root or pass file paths.')
    errors = []
    for path in paths:
        try:
            doc = json.loads(path.read_text(encoding='utf-8'))
            n = validate(doc)
            print(f"{path.name} - {len(doc['patient_groups'])} group(s), {n} linked paragraphs")
        except (KeyError, IndexError, OSError, TypeError, ValueError) as e:
            errors.append(f'{path} - {e}')
    if errors:
        raise SystemExit('\n'.join(errors))


if __name__ == '__main__':
    main(sys.argv[1:])
