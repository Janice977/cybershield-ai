"""Experimental local sensitivity, not causal attribution or attack probability.

See docs/XAI_PROTOCOL.md. The original anomaly model is reused without changes.
Only the three specified blocks are replaced, independently, by a fixed reference.
"""
from collections.abc import Mapping
from functools import lru_cache
from numbers import Integral

import numpy as np

from src.anomaly import FEATURE_NAMES, alert_features, demo_model

SCHEMA_VERSION = '1.0.0'
METHOD = 'reference_block_perturbation_v1'
REFERENCE = (2.0, 0.0, 1.0, 0.0, 0.0)
TOLERANCE = 1e-12
RULES = ('CSAI-001', 'CSAI-002', 'CSAI-003', 'CSAI-004')
BLOCKS = (
    ('evidence_count', (0,)),
    ('severity_high', (1,)),
    ('rule_category', (2, 3, 4)),
)
LIMITATIONS = (
    'Sensibilidade local a uma referência sintética fixa; não é SHAP, LIME ou atribuição causal.',
    'Os deltas não formam uma decomposição aditiva da pontuação.',
    'Contrastes são intervenções matemáticas, não eventos observados nem recomendações operacionais.',
    'Coincidência com a amostra sintética não demonstra plausibilidade operacional.',
    'Horário, identidade, conteúdo das evidências, histórico e contexto operacional não são avaliados pelo modelo.',
    'A pontuação não é probabilidade de ataque; nenhuma classificação confirma ou exclui atividade maliciosa.',
    'Proximidade de zero é distância ao limiar matemático, não incerteza probabilística calibrada.',
    'A explicação não melhora por si só a precisão nem autoriza alteração automática da prioridade.',
    'O identificador do alerta pode ser associável a dados pessoais; não equivale a anonimização.',
)


@lru_cache(maxsize=1)
def reference_support():
    """Reconstruct the original 500 draws, without fitting or mutating a model."""
    rng = np.random.default_rng(42)
    n = 500
    evidence = np.clip(rng.poisson(2, n), 0, 100)
    high = rng.binomial(1, .15, n)
    categories = rng.choice(3, n, p=[.75, .15, .10])
    rows = np.column_stack((evidence, high, categories == 0,
                            categories == 1, categories == 2)).astype(float)
    return frozenset(tuple(row) for row in rows)


def valid_vector(vector):
    """Check the domain of the five model inputs, including categorical one-hot."""
    x = np.asarray(vector, dtype=float)
    return bool(x.shape == (5,) and np.isfinite(x).all()
                and 0 <= x[0] <= 100 and x[0].is_integer()
                and np.isin(x[1:], (0, 1)).all()
                and x[2:].sum() == 1)


def feature_dict(vector):
    return {name: float(value) for name, value in zip(FEATURE_NAMES, vector)}


def _base(alert_id=None):
    return {
        'schema_version': SCHEMA_VERSION,
        'method': METHOD,
        'alert_id': alert_id,
        'status': 'unavailable',
        'reason': None,
        'features': None,
        'reference_features': feature_dict(REFERENCE),
        'decision_score': None,
        'demo_anomaly': None,
        'reference_score': None,
        'reference_demo_anomaly': None,
        'reference_in_training_support': None,
        'observed_in_training_support': None,
        'evidence_count_clipped': None,
        'contrasts': [],
        'limitations': list(LIMITATIONS),
        'human_review_required': True,
    }


def _validate_alert(alert):
    """Validate before calling the more permissive original feature extractor."""
    if not isinstance(alert, Mapping):
        return None, 'invalid_alert'
    alert_id = alert.get('id')
    if not isinstance(alert_id, str) or not alert_id.strip():
        return None, 'missing_or_invalid_alert_id'
    if alert.get('rule_id') not in RULES:
        return alert_id, 'unknown_rule'
    # Current rule engine emits medium or high. Do not infer severity if absent.
    if alert.get('severity') not in ('medium', 'high'):
        return alert_id, 'missing_or_invalid_severity'
    count = alert.get('evidence_count')
    if isinstance(count, (bool, np.bool_)) or not isinstance(count, Integral) or count < 0:
        return alert_id, 'missing_or_invalid_evidence_count'
    return alert_id, None


def _direction(delta):
    if abs(delta) <= TOLERANCE:
        return 'no_detectable_change'
    return 'less_atypical' if delta > 0 else 'more_atypical'


def explain_alert(alert):
    """Return a versioned explanation of a single existing rule alert.

    Unavailable input produces an explicit reason with null scores. Model errors
    propagate rather than being hidden as successful or fabricated explanations.
    No raw event data or entity field is returned. The caller must supply the
    original stable engine alert ID (id), not an entity identifier.
    """
    alert_id, reason = _validate_alert(alert)
    result = _base(alert_id)
    if reason is not None:
        result['reason'] = reason
        return result

    observed = alert_features(alert)
    if not valid_vector(observed):
        result['reason'] = 'invalid_feature_vector'
        return result

    hypothetical = []
    for _, indices in BLOCKS:
        row = observed.copy()
        row[list(indices)] = np.asarray(REFERENCE)[list(indices)]
        if not valid_vector(row):
            raise ValueError('Invalid hypothetical feature vector')
        hypothetical.append(row)

    # Order: observed, fixed reference, and three independent contrasts.
    matrix = np.vstack([observed, REFERENCE, *hypothetical])
    model = demo_model()
    scores = np.asarray(model.decision_function(matrix), dtype=float)
    predictions = np.asarray(model.predict(matrix))
    if (scores.shape != (5,) or not np.isfinite(scores).all()
            or predictions.shape != (5,) or not np.isin(predictions, (-1, 1)).all()):
        raise ValueError('Invalid model output')

    support = reference_support()
    original_score = float(scores[0])
    original_prediction = bool(predictions[0] == -1)
    contrasts = []
    for i, ((block, indices), row) in enumerate(zip(BLOCKS, hypothetical), start=2):
        score = float(scores[i])
        delta = score - original_score
        if not np.isfinite(delta):
            raise ValueError('Non-finite contrast delta')
        prediction = bool(predictions[i] == -1)
        contrasts.append({
            'block': block,
            'block_features': [FEATURE_NAMES[j] for j in indices],
            'hypothetical_features': feature_dict(row),
            'decision_score': score,
            'delta': delta,
            'direction': _direction(delta),
            'demo_anomaly': prediction,
            'prediction_changed': prediction != original_prediction,
            'in_training_support': tuple(row) in support,
            'hypothetical': True,
        })

    result.update(status='available', features=feature_dict(observed),
                  decision_score=original_score, demo_anomaly=original_prediction,
                  reference_score=float(scores[1]),
                  reference_demo_anomaly=bool(predictions[1] == -1),
                  reference_in_training_support=REFERENCE in support,
                  observed_in_training_support=tuple(observed) in support,
                  evidence_count_clipped=bool(alert['evidence_count'] > 100),
                  contrasts=contrasts)
    if result['evidence_count_clipped']:
        result['limitations'].append('Contagem original superior a 100; o extrator limitou o valor a 100.')
    if not result['observed_in_training_support']:
        result['limitations'].append('Vetor observado sem coincidência exata na amostra sintética.')
    if not result['reference_in_training_support']:
        result['limitations'].append('Referência sem coincidência exata na amostra sintética.')
    if any(not contrast['in_training_support'] for contrast in contrasts):
        result['limitations'].append('Um ou mais vetores hipotéticos não coincidem com a amostra sintética.')
    return result


def explain_alerts(alerts):
    """Return explanations in input order; no alerts or model are modified."""
    return [explain_alert(alert) for alert in alerts]
