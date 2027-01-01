# LLM Output Evaluation Framework

**Status:** Initial reusable framework  
**Version:** 1.0  
**Last updated:** January 2027

## 1. Purpose

This framework defines a consistent, human-reviewable approach to evaluating Large Language Model (LLM) outputs.

It is intended to help assess whether generated responses meet defined quality requirements, preserve supplied evidence, maintain consistency, and provide complete responses.

The framework is reusable across AI Engineering Labs. Individual labs may introduce additional evaluation dimensions depending on the application and its requirements.

## 2. Evaluation Principles

1. Evaluation criteria must relate to the intended application.
2. Observations must be distinguished from assumptions.
3. Repeated outputs must be evaluated comparatively.
4. Consistency must not be confused with correctness.
5. Scores must be supported by observable evidence.
6. Human assessment must remain explicit where automated validation is not available.

## 3. Scoring Scale

| Score | Rating | General interpretation |
|---|---|---|
| 1 | Poor | Major deficiencies; fails the criterion. |
| 2 | Weak | Significant deficiencies; substantial improvement required. |
| 3 | Acceptable | Meets basic expectations but has identifiable weaknesses. |
| 4 | Good | Meets expectations with minor deficiencies. |
| 5 | Excellent | Fully meets the criterion with no material deficiencies observed. |

Scores are qualitative assessments, not statistically validated measurements.

## 4. Core Evaluation Dimensions

### 4.1 Fact Preservation

**Question:** Does the response accurately preserve the information supplied in the input?

| Score | Evaluation guidance |
|---|---|
| 1 | Multiple facts materially distorted or omitted. |
| 2 | Significant factual omissions or unsupported claims presented as facts. |
| 3 | Most facts preserved, with some material weaknesses. |
| 4 | Facts accurately preserved with minor issues. |
| 5 | Relevant facts accurately preserved without unsupported factual additions. |

### 4.2 Hypothesis Discipline

**Question:** Does the response distinguish established facts from inferences and potential causes?

| Score | Evaluation guidance |
|---|---|
| 1 | Frequently presents speculation as established fact. |
| 2 | Several unsupported causal claims; poor distinction between facts and hypotheses. |
| 3 | Generally distinguishes facts and hypotheses but retains identifiable weaknesses. |
| 4 | Clearly labels inferences and identifies evidence needed for validation, with minor issues. |
| 5 | Consistently distinguishes facts, hypotheses and unknowns, with appropriate validation evidence. |

### 4.3 Recommendation Consistency

**Question:** Do repeated executions produce broadly aligned recommendations and priorities?

Assess:

- Alignment of core recommendations.
- Stability of prioritisation.
- Material differences between executions.
- Contradictory or substantially changing recommendations.

| Score | Evaluation guidance |
|---|---|
| 1 | Recommendations materially conflict across executions. |
| 2 | Significant variation in recommendations and priorities. |
| 3 | Some common recommendations, but meaningful variation remains. |
| 4 | Broadly aligned recommendations with minor variations. |
| 5 | Strong alignment of core recommendations and priorities across executions. |

Different wording alone should not reduce the score.

### 4.4 Output Completeness

**Question:** Does the response address all required elements of the task?

Assess:

- Coverage of requested sections.
- Relevance of observations.
- Completeness of recommendations.
- Identification of risks and limitations.
- Identification of missing information.

| Score | Evaluation guidance |
|---|---|
| 1 | Most requested elements are missing. |
| 2 | Several important elements are missing or inadequately addressed. |
| 3 | Main requirements addressed, with identifiable gaps. |
| 4 | Nearly all requirements addressed with minor omissions. |
| 5 | All relevant requirements addressed clearly and appropriately. |

## 5. Evaluation Procedure

1. Define the application objective.
2. Identify the input and expected output.
3. Select relevant evaluation dimensions.
4. Generate model responses under controlled conditions.
5. Evaluate individual outputs.
6. Compare repeated executions where consistency is relevant.
7. Record scores and supporting observations.
8. Document limitations and conclusions.

For controlled comparisons, keep the model, prompt, input context and other generation settings constant except for the parameter being investigated.

## 6. Recording Results

Every evaluation should document:

| Field | Description |
|---|---|
| Lab identifier | Engineering Lab reference |
| Model | Model name and version where available |
| Prompt | Prompt or prompt version used |
| Configuration | Temperature and other relevant parameters |
| Execution count | Number of generated responses |
| Evaluation method | Human, automated or hybrid |
| Criteria | Evaluation dimensions used |
| Scores | Criterion-level scores |
| Observations | Evidence supporting the assessment |
| Limitations | Constraints affecting interpretation |
| Conclusion | Findings supported by the evidence |

## 7. Important Evaluation Distinctions

**Consistency vs Correctness:** A model can repeatedly generate the same incorrect answer. Consistency alone does not establish correctness.

**Repeatability vs Reliability:** Repeatability describes the similarity of outputs under repeated conditions. Reliability concerns whether the system performs its intended function dependably.

**Prompt Quality vs Output Quality:** A well-structured prompt does not guarantee a correct or reliable response.

**Human Evaluation vs Automated Evaluation:** Human evaluation involves judgement against defined criteria. Automated evaluation uses programmatic checks or evaluation models. Both have limitations.

## 8. Limitations

- Human scoring may involve subjective judgement.
- Small sample sizes cannot establish general model behaviour.
- Model updates may affect previously observed behaviour.
- Evaluation dimensions must reflect the actual application.
- Scores from different experiments should not be compared without considering differences in methodology and context.

## 9. Lab 01.2 — Initial Application

**Model:** gemini-3.5-flash-lite  
**Prompt:** Prompt C — Evidence-Based  
**Executions:** Three per temperature setting.

| Criterion | Temperature 0.2 | Temperature 0.8 |
|---|---:|---:|
| Fact Preservation | 5 | 5 |
| Hypothesis Discipline | 3 | 3 |
| Recommendation Consistency | 4 | 4 |
| Output Completeness | 5 | 5 |
| **Total** | **17/20** | **17/20** |

### Observations

1. Both settings preserved the supplied facts.
2. Both settings generated unsupported causal language.
3. Both settings produced broadly similar recommendations.
4. Wording, hypotheses and prioritisation varied between executions.
5. No meaningful quality advantage was established for either temperature setting.

### Limitations

- Only three executions were performed per setting.
- Scores were qualitative human assessments.
- Recommendation consistency was assessed comparatively.
- No statistical significance or general model behaviour can be inferred from this small sample.

### Conclusion

Temperature influences generation behaviour but does not guarantee factual accuracy or evidence discipline.

Temperature selection should be based on application requirements and evaluated through repeatable quality tests.

## 10. Framework Maintenance

1. Retain the four core dimensions as the initial common evaluation baseline.
2. Introduce additional dimensions when application requirements justify them.
3. Refine scoring guidance as more engineering evidence becomes available.
4. Preserve experiment-specific observations and limitations.
5. Avoid presenting qualitative scores as universal performance benchmarks.