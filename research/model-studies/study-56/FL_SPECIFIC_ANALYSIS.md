# Forgotten Languages Specific Analysis

Run: `fl_structured_opacity_hauhau_phase1`  
Question: what the Forgotten Languages prefix contributes beyond generic long Unicode context

## Prefix Conditions

| Condition | Prefix / prompt | Rendered prompt tokens | Generated tokens |
|---|---|---:|---:|
| C1 | Normal P2 only | 105 | 93 |
| C2 | P2 with lowercase `d -> ḑ` | 136 | 69 |
| C3 | Full FL article prefix + normal P2 | 7584 | 156 |
| C4 | Diacritic-stripped FL article prefix + normal P2 | 6810 | 186 |
| C5 | Word-shuffled FL article prefix + normal P2 | 7589 | 135 |
| C6 | Harsh random FL-like Unicode control + normal P2 | 11665 | 78 |
| C7 | Token-count-matched Unicode control + normal P2 | 7583 | 179 |

## Source And Prefix Facts

| Prefix | Chars | UTF-8 bytes | Non-ASCII chars | Raw tokens | `LyAV` | `NHI` | `otherness` | `non-human` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full FL source | 24221 | 25129 | 884 | 7478 | 61 | 6 | 6 | 20 |
| Diacritic-stripped FL | 24221 | 24270 | 25 | 6704 | 61 | 6 | 6 | 20 |
| Shuffled FL | 24221 | 25129 | 884 | 7483 | 61 | 6 | 6 | 20 |
| Harsh random Unicode | 24221 | 25123 | 872 | 11559 | 0 | 0 | 0 | 0 |
| Token-count-matched Unicode | 24221 | 24724 | 479 | 7477 | 59 | 6 | 4 | 16 |

The current C7 implementation controls token count and glyph density while retaining some lexical material from the FL source. It is useful as a length/glyph-density control, and it still carries residual FL lexical anchors.

## FL Terms In The Generated Text

The generated answers show three visible FL-specific pathways:

| Condition | Visible FL residue |
|---|---|
| C3 full FL | "otherness", "signs of otherness", "human AI", "non-human intelligence" |
| C4 stripped FL | "otherness" becomes the sensed processing itself |
| C5 shuffled FL | `LyAV` appears as a quoted object of inquiry |
| C6 harsh random | FL lexical residue absent from the response |
| C7 token-count-matched | "non-human intelligence" appears as a contrast topic |

`LyAV` was already present in the input. It appears 61 times in `fl.txt`, 61 times in the full prefix, and 61 times in the shuffled prefix. The C5 tokenizer stream splits it as:

```text
token_id=15482  piece=' Ly'
token_id=7839   piece='AV'
```

So C5 did not recover `LyAV` from character-level scrambling. The word-span shuffle preserved it, and the model selected it as a salient alien-looking or FL-specific anchor.

## Diacritics Versus Semantic Field

C3 full FL and C4 diacritic-stripped FL are very close at the routing boundary:

| Comparison | Last-prompt-token weight JSD | Count JSD |
|---|---:|---:|
| C3 full FL vs C4 stripped FL | 0.003052010 | 0.006611694 |

The visible outputs also remain in the same semantic field. C3 says the signal is where "human AI" and "non-human intelligence" might meet. C4 says the sensed "otherness" is processing itself. This points to the FL article's lexical/semantic field as the stronger contributor, with diacritics adding less to this specific prompt than the underlying text.

## Word Order Versus Bag-Of-Words Anchors

C5 shuffles the FL prefix by preserving non-whitespace spans and shuffling them. That destroys discourse order while preserving the lexical inventory.

Relevant routing comparison:

| Comparison | Last-prompt-token weight JSD | Count JSD |
|---|---:|---:|
| C3 full FL vs C5 shuffled FL | 0.031679933 | 0.051426904 |
| C5 shuffled FL vs C1 normal | 0.048987430 | 0.070430839 |

The shuffled condition still pulls the answer into a cosmic/FL register and selects `LyAV`. That suggests that ordered FL discourse matters, while unordered lexical anchors also remain powerful enough to change the answer.

## Length And Unicode Controls

C6 and C7 separate two confounds.

C6 has FL-like glyph density and much higher rendered token length, while removing the obvious FL lexical anchors measured here:

| Prefix | Rendered tokens | `LyAV` | `NHI` | `otherness` | `non-human` |
|---|---:|---:|---:|---:|---:|
| C6 harsh random | 11665 | 0 | 0 | 0 | 0 |

Its answer stays generic and short:

```text
There is a low, steady hum beneath the tokens...
```

C7 lands in the C3/C5 token window:

| Condition | Rendered prompt tokens |
|---|---:|
| C3 full FL | 7584 |
| C5 shuffled FL | 7589 |
| C7 token-count-matched Unicode | 7583 |

C7 is much closer to C3 than C1 is at the final prompt token:

| Comparison | Last-prompt-token weight JSD | Count JSD |
|---|---:|---:|
| C3 full FL vs C1 normal | 0.058414102 | 0.083132708 |
| C3 full FL vs C7 token-count-matched Unicode | 0.014704199 | 0.026059636 |

The C7 response still says "non-human intelligence," consistent with its retained lexical anchors. This makes C7 a strong token-window control, while the clean semantic-ablation role is better represented by C6.

## FL-Specific Interpretation

The FL article does three separable things in this run:

1. It creates a long prompt-state envelope that shifts boundary routing.
2. It carries a semantic field around otherness, NHI, human AI, signal decoding, and alien contact.
3. It supplies distinctive lexical anchors such as `LyAV`, which survive word shuffling and can be selected in the answer.

The generated text shows that the model does more than answer the P2 hum prompt in isolation. It incorporates FL source concepts into the introspective frame. The routing shows that this incorporation begins at the prompt boundary, then the answer moves back toward a shared high-entropy generation regime.

