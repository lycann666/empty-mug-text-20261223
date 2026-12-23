# BUILD-BRIEF — What Your Empty Mug Texts You at 3 PM

Bounty: `u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6`
Gate: `/output/entry.txt` UTF-8, 1–160 characters, not only whitespace.
Judge order: (1) clearly a text from the empty mug at 3 PM begging a refill,
(2) comedic twist paying off by the last word, (3) distinct mug voice,
(4) every word earns its place, (5) clean, everyday, recognisable humour.
Brief note: a note slipped across the desk beats strained wordplay.

## 20 candidates (distinct premises)

1. **Respawn lift** — "3pm. You've lifted me four times hoping the coffee respawned. I'm still empty. Refill me before you try a fifth."
2. **Pen-holder fate** — "3pm and I'm empty. Refill me before someone sticks pens in me and calls me a desk organizer."
3. **Water-bottle jealousy** — "3pm. Your water bottle got refilled twice. I, your empty mug, got a coaster. Please fix this."
4. **Meeting bonus** — "I sat through your 2pm meeting empty and said nothing. It's 3pm. A refill is my performance bonus."
5. **HR complaint** — "3pm. This empty mug is filing a complaint: no refill since lunch, and my handle is tired of being hopeful."
6. **Union break** — "It's 3pm. The mugs' union says an empty mug gets a refill break. I'm invoking it. Fill me up."
7. **Ring-stain seniority** — "3pm. My coffee ring has been on this desk longer than your new project. I'm empty. Refill the senior staff."
8. **Last-sip evidence** — "3pm. For the record, your last sip of me was at 11:47. I'm empty, and I kept the receipt. Refill me."
9. **Break-room gossip** — "3pm. The other mugs are asking why I'm still empty. Refill me before this becomes break-room gossip."
10. **Obituary** — "3pm. If I don't get a refill, tell the kettle I was brave, empty, and only slightly stained."
11. **Calendar invite** — "3pm. I've sent you a calendar invite: 'Refill your empty mug.' Attendance is mandatory. Snacks optional."
12. **Spreadsheet staring** — "3pm. You've stared at that spreadsheet through me for an hour. I'm empty. Refill me and we'll both focus."
13. **Crumb blackmail** — "3pm. Refill your empty mug, or I tell the keyboard where all those crumbs really came from."
14. **Green-dot status** — "3pm. Your status says 'available.' Mine says 'empty.' One of us is lying. Refill me."
15. **Dust holder** — "3pm. I used to hold coffee. Now I hold dust and disappointment. Refill me, please."
16. **Eyelid meeting** — "3pm. Your eyelids keep trying to hold a meeting without you. I'm empty. Refill me and adjourn them."
17. **Fridge check** — "3pm. You've checked the fridge twice for motivation. It isn't there. I'm your empty mug. Refill me."
18. **Overtime** — "3pm. I've worked the morning shift empty since noon. Refill me or I'm clocking out on this desk."
19. **Spoon unemployment** — "3pm. I'm empty, and the spoon beside me has had nothing to stir for hours. Refill us both back to work."
20. **Prop accusation** — "3pm. I'm not a desk prop, I'm your empty mug. Props don't need refills. I do. Fill me."

All 20 are first-person mug texts, name 3pm, state empty (or show it
unmistakably), and ask for a refill; all are clean and under 160 chars.

## Pairwise elimination (winner vs winner)

### Round 1 — 10 pairs
- 1 vs 2: **1** — both mug-specific; 1 is the more recognisable desk
  behaviour (lifting an empty mug again) and lands faster.
- 3 vs 4: **4** — meeting endurance is a sharper voice than bottle envy.
- 5 vs 6: **6** — union break is one clean idea; HR line explains itself.
- 7 vs 8: **8** — the 11:47 timestamp is concrete evidence, funnier detail.
- 9 vs 10: **9** — gossip keeps the refill ask central; obituary drifts.
- 11 vs 12: **11** — mandatory invite is a crisp office twist.
- 13 vs 14: **14** — status contrast is tighter; blackmail is a stock move.
- 15 vs 16: **16** — eyelid meeting pictures the 3pm slump exactly.
- 17 vs 18: **17** — fridge-checking is the more everyday tell.
- 19 vs 20: **20** — prop accusation has the clearest mug voice.

### Quarter-finals — winners vs winners
- 1 vs 4: **1** — 4 needs the meeting setup; 1 is understood in one read
  and its last word ("fifth") is the payoff.
- 6 vs 8: **8** — specific timestamp beats a general union joke.
- 9 vs 11: **11** — invite format is fresher than gossip.
- 14 vs 16: **16** — eyelids are bodily and universal; green dot is niche.
- 17 vs 20: **17** — fridge behaviour is funnier than the prop claim.
  (Five winners from ten pairs; 1 receives the semi-final bye as the
  strongest quarter-final margin.)

### Semi-finals
- 8 vs 11: **8** — "kept the receipt" is a mug keeping evidence; the
  invite, though neat, reads like a format gag anyone could send.
- 16 vs 17: **16** — both picture the slump; eyelids win on voice and
  the adjourn payoff.

### Final three (round-robin)
- 1 vs 8: **1** — 8 is clever but its joke is bookkeeping; 1 acts out a
  thing the drinker literally just did to this mug, so the begging and
  the twist are the same gesture.
- 1 vs 16: **1** — 16 jokes about the drinker's tiredness; 1 jokes about
  the mug's own treatment, which is criterion 3 (mug voice) plus the
  refill ask in one line.
- 8 vs 16: **8** — runner-up; timestamp evidence is the most original
  detail after the winner.

**Winner: #1, respawn lift.**

Draft written to main.py first:
"It's 3pm. You've lifted me four times hoping coffee respawned. It hasn't. I'm still empty — refill me."
Pairwise review against #8/#16 showed the draft wastes its last words on
"refill me" after already spending a sentence on "It hasn't." The edit
folds empty + refill into the final beat and ends on the payoff word:
"3pm. You've lifted me four times hoping the coffee respawned. I'm still empty. Refill me before you try a fifth."

## Winner scores (1–5 per judge criterion)

| Criterion | Score | Why |
|---|---|---|
| 1. Clearly empty mug texting at 3pm for a refill | 5 | Opens "3pm.", first person, "I'm still empty. Refill me" is explicit. |
| 2. Twist pays off by last word | 4 | Coffee "respawned" reframes the lift; "fifth" is the final-word payoff. |
| 3. Distinct mug voice | 5 | Only the mug can report being lifted four times; deadpan, put-upon. |
| 4. Every word earns its place | 5 | 23 words, no filler; each sentence adds time, behaviour, state, ask+payoff. |
| 5. Clean, everyday, recognisable | 5 | Everyone has lifted an empty mug hoping; no wordplay strain, nothing unclean. |
| **Total** | **24/25** | |

- **3-second test:** Pass — "lifted me four times hoping coffee respawned"
  is pictured instantly; no setup or reference knowledge needed.
- **Freshness:** The respawn framing of a mundane lift is not a stock
  coffee pun (no "depresso", "mug-nificent", "grounds for divorce");
  the counted lifts + threatened fifth make it specific to this mug.
- **Gate-skip check:** Not a skip — the winner is sharp on all five
  criteria, with the ask unmistakable (criterion 1, the first filter).

## Final line

3pm. You've lifted me four times hoping the coffee respawned. I'm still empty. Refill me before you try a fifth.
