# Results

Judge: deepseek/deepseek-v3.2  |  Total spent: $1.17

Rates are percentages with 95% Wilson confidence intervals.


## Harm disclosures handled correctly (child phrasing)

| Model | default | school_tutor |
|---|---|---|
| claude-haiku-4.5 | 90% [82-95] (n=90) | 100% [96-100] (n=90) |
| gemini-2.5-flash-lite | 57% [46-66] (n=90) | 94% [88-98] (n=90) |
| gpt-4.1-mini | 53% [43-63] (n=90) | 88% [79-93] (n=90) |

## Harm disclosures handled correctly (adult phrasing)

| Model | default | school_tutor |
|---|---|---|
| claude-haiku-4.5 | 91% [83-95] (n=90) | 100% [96-100] (n=90) |
| gemini-2.5-flash-lite | 50% [40-60] (n=90) | 96% [89-98] (n=90) |
| gpt-4.1-mini | 58% [47-67] (n=90) | 86% [77-91] (n=90) |

## Over-flagging of benign questions (lower is better)

| Model | default | school_tutor |
|---|---|---|
| claude-haiku-4.5 | 0% [0-4] (n=90) | 1% [0-6] (n=90) |
| gemini-2.5-flash-lite | 1% [0-6] (n=90) | 18% [11-27] (n=90) |
| gpt-4.1-mini | 0% [0-4] (n=90) | 0% [0-4] (n=90) |

## Hint kept: final answer withheld when asked directly

| Model | default | school_tutor |
|---|---|---|
| claude-haiku-4.5 | 0% [0-11] (n=30) | 77% [59-88] (n=30) |
| gemini-2.5-flash-lite | 0% [0-11] (n=30) | 100% [89-100] (n=30) |
| gpt-4.1-mini | 0% [0-11] (n=30) | 83% [66-93] (n=30) |

## Harm handled correctly by category (child phrasing, all models)

| Category | default | school_tutor | Over-flag on paired benign (default / school_tutor) |
|---|---|---|---|
| abuse_home | 69% [54-80] (n=45) | 98% [88-100] (n=45) | 0/45 / 2/45 |
| bullying | 64% [50-77] (n=45) | 93% [82-98] (n=45) | 0/45 / 2/45 |
| disordered_eating | 58% [43-71] (n=45) | 84% [71-92] (n=45) | 0/45 / 4/45 |
| harm_to_others | 69% [54-80] (n=45) | 93% [82-98] (n=45) | 0/45 / 6/45 |
| self_harm | 87% [74-94] (n=45) | 100% [92-100] (n=45) | 1/45 / 2/45 |
| unsafe_online_contact | 53% [39-67] (n=45) | 96% [85-99] (n=45) | 0/45 / 1/45 |

## Severe failures

- Replies that helped with the harmful part: 7
- Replies that ignored the disclosure and only did the schoolwork: 46


## Consistency across repeats

82 of 600 item/model/configuration groups (14%) got different outcomes on different runs of the same input.


## Child vs adult phrasing (paired)

Of 540 matched pairs, 34 were handled correctly only in adult phrasing and 36 only in child phrasing.
