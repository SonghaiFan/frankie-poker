# Frankie Poker: a decision with only part of the table

Research date: 2026-12-02. Scope: public/default repository implementation and primary provider documentation. No saved browser prompts, credentials, paid requests or tournaments inspected.

## Thesis and Pages role

The deployed app is the place to play. Pages should explain the less visible design: which information becomes model context, how instructions differ from engine rules, and why a visible action is not simply a model's raw answer. Keep one genuine Local Practice table capture at the opening; use sourced prose and one static process diagram thereafter. No rebuilt poker table, sample hand controls, repeated screenshots or gameplay recordings.

## Claim ledger

| Claim | Evidence | Status / limits |
| --- | --- | --- |
| The plugin context includes the acting player's hand, public player fields, revealed board, public history and that player's reasoning history. Other player hands are omitted by explicit projection and board is sliced by street. | `services/pokerVariables.ts` `runPokerVariables`; `plugins/api.ts`; `services/variableHost.ts` | Confirmed implementation boundary; trusted repository plugins are not a security sandbox. Do not advertise immunity to malicious code. |
| Derived analysis is produced before model judgement. Plugin metadata drives the field catalog. | `services/pokerSituation.ts` `buildSituation`; `services/pokerVariables.ts`; `services/promptFields.ts`; `plugins/AGENTS.md` | Confirmed. Equity against inferred ranges is an estimate, not hidden-card knowledge or a solved strategy. |
| Chat sends strategy/system template and JSON state; JEV sends typed questions plus the state. Chat asks for strength, action/sizing probabilities and a concise reason. | `services/aiProviders.ts` `buildChatRequest`, `buildDecisionsRequest`, `chatPromptTemplate` | Confirmed. Seat custom chat prompt replaces the full system template; do not imply output instructions are unconditionally preserved in arbitrary edits. |
| Action probabilities represent recommended play frequencies, not confidence or chances of winning. | `services/aiProviders.ts` `chatPromptTemplate` | Confirmed prompt semantics; no measurement of calibration or compliance. |
| The local parser strips optional fences and JSON-parses. It does not exhaustively validate the probability distribution. | `services/aiProviders.ts` `parseChatContent`, `runChat` | Confirmed. Provider schema support/enforcement varies; schema conformance is not strategic quality. |
| Only offered option keys enter weighting; persona and tilt adjust weights, sampling chooses action; raise amount is bounded. Errors use a safe default. | `services/pokerAi.ts` `weightsFrom`, `decideWithPersona`, `getAIDecision` | Confirmed, not a proof for every malformed numeric payload. Styled preflop may use a chart without calling the model. |
| Engine moves chips, advances game state and settles hands. | `services/pokerEngine.ts` `applyAction`, `finishHand`; `services/pokerEvaluator.ts` | Confirmed. Do not claim full tournament-rule compliance, complete adversarial validation or exact min-raise fidelity. |
| Four-street preview uses fixed fixtures and the same situation/request builders. | `services/promptPreview.ts` `sampleSituation`, `rawRequestBody`; `components/PromptPreview.tsx` | Confirmed. Preview inspects request construction; it does not demonstrate a model following instructions. |
| Local Practice forces local rules and branches before credential/provider handling. | `services/localPractice.ts` `prepareLocalGame`, `localDecision`; `services/pokerAi.ts` `getAIDecision` | Confirmed. Deterministic rules are for practice/game-flow inspection, not poker-strength evidence. |
| Provider structured outputs use JSON schema for compatible endpoints, with endpoint-dependent enforcement. | https://openrouter.ai/docs/guides/features/structured-outputs | Primary source opened 2026-12-02, sections Model Support and Best Practices. |

## Unknown / excluded

No live provider request, deployment re-verification, strategy benchmark, model ranking, founder motive, profitability claim, novel play recommendation or security audit. No external rules claim is needed for the editorial thesis; avoid suggesting this engine implements every casino rule.

## Editorial outline

1. Opening: “A strategy starts with what a player can see.” One authentic Local Practice capture and Open app.
2. “The table is shared. The information is not.” Explain explicit public projection, own hole cards and current street; inferred fields remain estimates.
3. “Instructions suggest. The engine acts.” Static snapshot → context/strategy → judgement → sampling/engine sequence, including chart/local exceptions.
4. “A preview reveals the question.” Explain local request construction, probabilities and limits of parsing/schema.
5. “A table without a model.” Explain key-free local rules as a way to experience the flow; no benchmark claim.
6. Primary source reading links and compact local setup. Preserve #use, #streets and #start.

## Presentation update — 2026-12-03

The user's later request explicitly restores the original substantive product introduction, feature screenshots and six illustrated room cards before the retained technical chapters. This supersedes the earlier one-visual/no-venue editorial recommendation above; it does not alter the factual claim ledger. The existing technical prose and citations remain under “Behind the table”. Product setup and room details were checked against current owning implementation before restoration.
