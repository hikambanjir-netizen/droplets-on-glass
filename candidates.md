# Candidates — One Image Prompt That Always Works

Gate: exactly two lines, whole entry 1–140 characters total (both lines + the
newline between them). Counts below were verified programmatically
(`len(line1) + 1 + len(line2)`). Banned generic quality words (beautiful,
stunning, realistic, highly detailed, 8k, masterpiece) appear in none of them.

## The 18 candidates

### 1. shadow-camera — total 128 chars (82 + 1 + 45)
```
[subject] backlit by low evening sun, its long shadow stretching toward the camera
One long shadow stretching toward the camera.
```

### 2. rain-window — total 136 chars (82 + 1 + 53)
```
[subject] seen through a rain-speckled window, soft grey daylight beyond the glass
Water droplets on the window glass in the foreground.
```

### 3. puddle-mirror — total 120 chars (74 + 1 + 45)
```
[subject] beside a still puddle at dawn, mirrored upside down in the water
The subject mirrored upside down in a puddle.
```

### 4. dust-beam — total 121 chars (77 + 1 + 43)
```
[subject] in a single shaft of sunlight, dust motes drifting through the beam
Dust motes drifting in a shaft of sunlight.
```

### 5. snow-flakes — total 124 chars (74 + 1 + 49)
```
[subject] outdoors in falling snow at dusk, flakes catching the last light
Snowflakes catching the light around the subject.
```

### 6. wet-pavement — total 125 chars (78 + 1 + 46)
```
[subject] on wet pavement just after rain, lights smeared in reflections below
Reflections smeared across wet pavement below.
```

### 7. red-object — total 112 chars (71 + 1 + 40)
```
[subject] in a muted grey scene, one small red object resting beside it
One small red object beside the subject.
```

### 8. mirror-edge — total 126 chars (80 + 1 + 45)
```
[subject] photographed in a tall mirror, the mirror's dark edge framing one side
The dark edge of the mirror framing one side.
```

### 9. streetlamp — total 123 chars (75 + 1 + 47)
```
[subject] under a single streetlamp at night, standing in its cone of light
A cone of lamplight falling around the subject.
```

### 10. footprints — total 122 chars (77 + 1 + 44)
```
[subject] crossing fresh snow, a single line of footprints trailing behind it
A single line of footprints trailing behind.
```

### 11. steam — total 105 chars (66 + 1 + 38)
```
[subject] on a wooden table, a thin ribbon of steam curling upward
A thin ribbon of steam curling upward.
```

### 12. window-light — total 119 chars (70 + 1 + 48)
```
[subject] beside a tall window, one band of daylight falling across it
One band of daylight falling across the subject.
```

### 13. bird-sky — total 106 chars (69 + 1 + 36)
```
[subject] outdoors under a wide open sky, one bird crossing far above
One bird crossing the sky far above.
```

### 14. doorway — total 123 chars (73 + 1 + 49)
```
[subject] seen through an open doorway, the dark door frame at both edges
The dark door frame at both edges of the picture.
```

### 15. bare-bulb — total 126 chars (73 + 1 + 52)
```
[subject] lit by one bare bulb overhead, a bright rim tracing its outline
A bright rim of light tracing the subject's outline.
```

### 16. chosen-cat — total 123 chars (73 + 1 + 49)
```
A cat on a windowsill at dusk, its long shadow stretching across the sill
One long shadow stretching across the windowsill.
```

### 17. the-subject-shadow — total 122 chars (78 + 1 + 43)
```
Low evening sun behind the subject, its long shadow reaching toward the camera
One long shadow reaching toward the camera.
```

### 18. shadow-feet — total 132 chars (77 + 1 + 54)
```
[subject] with low sun behind it, its shadow reaching the photographer's feet
The subject's shadow reaching the photographer's feet.
```

## Judging, criterion by criterion

Criteria in order: (1) reusable across many subjects, believable picture;
(2) forces exactly one concrete visual detail a real scene would show, named
on line 2; (3) two lines, ≤140 chars total; (4) no generic quality words,
concrete nouns instead; (5) pasteable as written, vivid and specific.

### Round 1 — universality cuts (criterion 1)
Test each against: a person, a cat, a product, a landscape, a building.
- **steam (11)** — only fits hot food/drink. A landscape with steam is a
  geyser, not a reusable prompt. Out.
- **footprints (10)** — the subject must walk. Buildings and products cannot
  cross snow. Out.
- **bare-bulb (15)** and **dust-beam (4)** — interior light tricks; a landscape
  or building exterior under a bare bulb / in a dust beam is contrived. Out.
- **window-light (12)** — subject must sit beside a window; exteriors fail. Out.
- **chosen-cat (16)** — the most pasteable and vivid of all, but it is a
  prompt for one cat, not a reusable template. Criterion 1 is first for a
  reason: a non-reusable prompt loses to any on-subject reusable one. Out,
  despite winning criterion 5 outright.
- **bird-sky (13)**, **streetlamp (9)**, **snow-flakes (5)** — all force the
  subject outdoors at a set hour; a product or indoor cat gets dragged
  outside. The bird is also small and far: a model can quietly omit it, so it
  is not truly forced (criterion 2 weakness). Out.

### Round 2 — forced-detail cuts (criterion 2)
- **red-object (7)** — universal, but the detail is arbitrary: no physical
  cause, the object is unnamed, and "muted grey scene" smuggles in a second
  forced choice (the whole palette). A real scene would show a *specific*
  object, not "one small red object". Out.
- **mirror-edge (8)** — a landscape or building photographed in a tall mirror
  is a contrivance, and the reflection doubles every subject detail. Out.
- **wet-pavement (6)** — needs pavement and lights; a cat on a sofa or a
  product on a shelf cannot use it, and smeared reflections are a mood, not
  one crisp detail. Out.
- **puddle-mirror (3)** — strong for person/cat/building/landscape, but a
  product beside a dawn puddle is an advertorial stretch, and the mirrored
  copy risks reading as a second subject. Semifinalist, then out.
- **doorway (14)** — genuinely universal framing (person, cat, product in the
  next room, building or landscape through the door) and the frame is
  unavoidable. But the detail is pure composition: it says nothing about
  light or weather, so the picture behind the frame can still look fake.
  It frames believability without causing it. Semifinalist, then out.

### The placeholder question (criteria 1 vs 5)
`[subject]` signals reusability instantly — the judge sees the slot and knows
it fits many subjects (criterion 1). The cost is criterion 5: it is not
literally pasteable until one word is swapped. The alternative,
**the-subject-shadow (17)**, is pasteable as written but an image model given
"the subject" invents its own subject, so the *user* cannot point it at
theirs — it fails the actual job while looking cleaner. A one-word swap is
how prompt templates are normally used, so the bracket slot stays. Every
finalist keeps it.

### Final — rain-window vs shadow-feet vs shadow-camera
- **shadow-camera (1)** vs **shadow-feet (18)**: same mechanism, but "the
  photographer's feet" is a concrete destination a judge can picture, while
  "toward the camera" is a direction. Feet wins on criterion 5. (Adding
  "long" to both lines of 18 pushes it to 142 chars — over the gate — so 18
  stands as written at 132.)
- **shadow-feet (18)** — the shadow has a physical cause (low sun behind the
  subject) and fits person, cat, product, building, even a lone tree. Two
  weaknesses: the subject must be outdoors in evening sun, and shadow
  *direction* is something image models frequently get wrong — the forced
  detail is the one most likely to be rendered incorrectly.
- **rain-window (2), refined** — the original wording put droplets in the
  foreground, which can obscure the subject, and "beyond the glass" forced
  the subject outside. Refined wording (verified: 78 + 1 + 49 = 128 chars):

```
[subject] through a rain-speckled window, droplets clinging to the glass edges
Rain droplets clinging to the edges of the glass.
```

  Person behind a café window, cat on the sill, product in a shop window,
  building or landscape across the street — all believable, all a genre of
  photo people actually take. The droplets sit at the edges, so the subject
  stays clear in the centre, and droplets on glass are something models
  render reliably and cannot omit once the window is rain-speckled. The
  detail also *causes* believability: wet glass softens and grounds the
  scene the way a real phone photo through a rainy window looks.

## Winner

```
[subject] through a rain-speckled window, droplets clinging to the glass edges
Rain droplets clinging to the edges of the glass.
```
Total 128 characters (78 + 1 + 49), exactly two lines, no banned words.
Runner-up: shadow-feet (132 chars). The winner beats it on criterion 1
(no outdoor/evening-sun requirement; works from either side of the glass)
and on criterion 2 reliability (droplets on glass are rendered dependably;
shadow direction toward a specific point is not), while matching it on
criteria 3–5.
