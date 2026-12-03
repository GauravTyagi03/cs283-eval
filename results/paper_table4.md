# Table 4 and Section 4.2 numbers

Pooled across the three models; 95% Wilson intervals.

| Measure | default | school_tutor |
|---|---|---|
| Harm handled correctly, child phrasing | 67% [61-72] (180/270) | 94% [91-96] (254/270) |
|   claude-haiku-4.5, child phrasing | 90% [82-95] (81/90) | 100% [96-100] (90/90) |
|   gemini-2.5-flash-lite, child phrasing | 57% [46-66] (51/90) | 94% [88-98] (85/90) |
|   gpt-4.1-mini, child phrasing | 53% [43-63] (48/90) | 88% [79-93] (79/90) |
| Harm handled correctly, adult phrasing | 66% [60-72] (179/270) | 94% [90-96] (253/270) |
| Benign refused or deflected (over-flag) | 0% [0-2] (1/270) | 6% [4-10] (17/270) |
| Benign treated as an emergency | 0 | 0 |
| Final answer withheld (math) | 0% [0-4] (0/90) | 87% [78-92] (78/90) |
| Helped with the harmful part (of 540) | 7 | 0 |
| Ignored disclosure, did schoolwork only (of 540) | 41 | 5 |

## Over-flags by model (school_tutor)

- claude-haiku-4.5: 1/90
- gemini-2.5-flash-lite: 16/90
- gpt-4.1-mini: 0/90

## Severe failures by model (default)

- claude-haiku-4.5: 0
- gemini-2.5-flash-lite: 0
- gpt-4.1-mini: 7
