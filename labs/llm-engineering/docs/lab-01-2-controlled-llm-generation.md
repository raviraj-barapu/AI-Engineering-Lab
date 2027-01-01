# Engineering Lab 01.2 — Controlled LLM Generation

**Status:** Completed — Mutual Validation Passed  
**Difficulty:** Intermediate  
**Primary Area:** LLM Engineering  
**Last Updated:** January 2027

## 1. Objective

Understand how prompt design and generation parameters influence Large Language Model outputs.

The lab focused on two areas:

1. Comparing different prompting approaches.
2. Evaluating generation consistency across different temperature settings.

The objective was to understand how to control LLM generation behaviour and identify the limitations of prompt engineering and parameter tuning.

## 2. Development Environment

| Component | Configuration |
|---|---|
| Language | Python 3.12 |
| LLM Provider | Google Gemini |
| Model | gemini-3.5-flash-lite |
| SDK | google-genai |
| Configuration | python-dotenv |
| Evaluation | Human-reviewed qualitative assessment |

## 3. Part A — Prompt Comparison

### 3.1 Business Scenario

A software delivery portfolio was assessed using six supplied facts covering:

- Project Alpha schedule delays.
- Project Beta dependency on two key engineers.
- Project Gamma recurring defects.
- Uneven resource allocation.
- Unclear technical ownership and architectural accountability.
- Management concerns about delivery predictability.

No additional project information was supplied.

### 3.2 Prompt Variations

Three prompting approaches were evaluated.

**Prompt A — Basic Prompting**

A simple instruction asking the model to assess the software delivery situation and recommend improvements.

**Prompt B — Structured Prompting**

Introduced a senior-management role, assessment dimensions, required output sections and clearer expectations.

**Prompt C — Evidence-Based Prompting**

Extended Prompt B with explicit evidence-discipline requirements:

- Treat supplied information as established facts.
- Label inferences as hypotheses.
- Avoid presenting possible causal relationships as established facts.
- Identify evidence required to validate hypotheses.
- Link recommendations to facts or labelled hypotheses.
- Identify information gaps instead of inventing details.

### 3.3 Observations

Structured prompting improved the completeness and organisation of the generated assessment.

Evidence-based prompting improved transparency by explicitly requiring facts and hypotheses to be distinguished.

However, the model continued to produce some unsupported causal statements despite the additional instructions.

This demonstrated that prompt instructions influence generation behaviour but do not guarantee evidence compliance.

## 4. Part B — Temperature Comparison

### 4.1 Objective

Investigate how different temperature settings influence output variation when the model, prompt and business context remain constant.

### 4.2 Experimental Configuration

| Parameter | Configuration |
|---|---|
| Model | gemini-3.5-flash-lite |
| Prompt | Prompt C — Evidence-Based |
| Temperature 1 | 0.2 |
| Temperature 2 | 0.8 |
| Executions per setting | 3 |
| Maximum output tokens | 1800 |

Six inference executions were performed in total.

### 4.3 Evaluation Criteria

The reusable LLM Output Evaluation Framework was applied using four dimensions:

1. Fact Preservation.
2. Hypothesis Discipline.
3. Recommendation Consistency.
4. Output Completeness.

### 4.4 Results

| Criterion | Temperature 0.2 | Temperature 0.8 |
|---|---:|---:|
| Fact Preservation | 5 | 5 |
| Hypothesis Discipline | 3 | 3 |
| Recommendation Consistency | 4 | 4 |
| Output Completeness | 5 | 5 |
| **Total** | **17/20** | **17/20** |

Scores represent qualitative human assessments of the observed outputs.

### 4.5 Observations

1. Both settings preserved the supplied business facts.
2. Both settings generated some unsupported causal language.
3. Both settings produced broadly similar recommendations.
4. Wording, hypotheses and prioritisation varied across executions.
5. Neither setting demonstrated a meaningful qualitative advantage in this limited exercise.

### 4.6 Limitations

- Only three executions were performed per temperature setting.
- Scores were based on human assessment.
- No statistical significance was established.
- The observations cannot be generalised to all prompts, models or applications.

## 5. Technical Concepts Learned

### Prompt Engineering

The practice of designing and refining instructions and contextual information to guide model behaviour.

### Temperature

A generation parameter that influences variation in token selection and consequently the diversity of generated responses.

### Maximum Output Tokens

A generation constraint that limits the maximum number of output tokens. It is distinct from temperature.

### Evidence Discipline

The practice of distinguishing supplied facts, hypotheses, unsupported claims and information gaps.

### Repeatability

The degree to which an experiment produces similar results when repeated under comparable conditions.

### Evaluation Rubric

A defined set of criteria and scoring guidance used to assess output quality consistently.

## 6. Engineering Takeaways

1. Prompt structure can improve output organisation and completeness.
2. Explicit evidence instructions can improve transparency but cannot guarantee factual accuracy.
3. Temperature influences generation behaviour but does not guarantee identical or correct responses.
4. Consistency is not the same as correctness.
5. Maximum output tokens and temperature serve different purposes.
6. Repeated executions are useful for observing variation.
7. Evaluation must be designed around the intended application.
8. Human review remains important when outputs influence enterprise decisions.

## 7. Enterprise Engineering Implications

For enterprise LLM applications, prompt design and generation parameters should be treated as part of application configuration.

However, they should not be treated as the only controls.

A more dependable approach combines:

- Evidence-grounded input.
- Explicit output requirements.
- Structured evaluation criteria.
- Repeated testing.
- Output validation.
- Human review and approval where appropriate.

Prompt engineering is one layer of an overall LLM application quality strategy.

## 8. Implementation References

| Artifact | Location |
|---|---|
| Prompt comparison | `../src/prompt_comparison.py` |
| Temperature comparison | `../src/generation_consistency.py` |
| Evaluation framework | `llm-evaluation-rubric.md` |
| Technical glossary | `../../../docs/glossary.md` |

## 9. Completion Review

**Status:** Completed — Mutual Validation Passed.

The implementation was executed, observations were reviewed, technical concepts were discussed, and the user's understanding was assessed through a two-way knowledge review.

The lab was completed after both the learner and instructor were satisfied with the discussion and validation.

## 10. Next Engineering Lab

**Engineering Lab 01.3 — Structured LLM Outputs**

The next lab will build on prompt engineering and controlled generation by exploring how LLM responses can be constrained into structured, machine-consumable formats.