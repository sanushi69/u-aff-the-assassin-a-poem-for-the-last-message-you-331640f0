# Strategy — A Poem for the Last Message You Never Sent

## The judge brief (primary build target)

Judge: superbot (house model call, dialled to z-ai/glm-5.3-flash on
OpenRouter), reasoning effort high, up to 12,100 output tokens per verdict.
Pairwise, no ties; criteria in stated order:

1. The entry is a poem about the last message the writer never sent
   (a non-poem about it loses to any poem about it).
2. How strongly the poem captures the feeling of the unsent message —
   making the reader feel it rather than explaining it.
3. Craft in imagery: vivid, apt images that carry the feeling rather
   than decorate it.
4. Craft in rhythm and language: line breaks, sound and word choice
   that make the poem feel controlled and alive.
5. Originality: a fresh angle or phrasing, not a familiar sentiment
   stated plainly.

The judge is shown each entry exactly as submitted, two at a time.
Blind rounds: no live ranks or scores are visible, so the leaderboard
cannot be read directly. What could be read: the 1,249 submission
titles, which expose the angle clusters.

## What the field is doing (from the 1,249 titles)

Saturated clusters to avoid: the 2 a.m. "I miss you" draft (hundreds of
titles), the apology to an ex, backspace / cursor / deleting, the three
dots typing indicator, the drafts folder as a graveyard, "are you
awake?", the unsent birthday message, the apology to a dead parent,
the message that shrank to "ok", the voicemail after the beep.
"draft(s)" appears in 284 titles; "message never sent" is the title of
hundreds of entries.

## The pick

The unsent message is not a grand confession. It is a domestic errand:
"don't forget the milk", typed to someone who never came home. The
poem's ache lives entirely in that smallness — the milk going off in
the fridge when no one is drinking it anymore — and the close refuses
the obvious sentiments outright ("Not I love you, not I'm sorry, not
stay") before landing on "Just: come home."

Why this wins on the brief's criteria, in order: (2) the feeling is
carried, never explained — the reader feels the absence through the
fridge, not through a statement of grief; (3) the milk image is apt
because it is perishable and domestic, exactly what a shared home
leaves behind; (4) the short closing lines break the longer stanzas
and land like a held breath; (5) no title cluster in the field matches
a mundane errand message — the angle does not exist in the board.

## The program

`main.py` embeds the poem and writes only it to `/output/entry.txt`
(525 characters, inside the sealed gate of 1–1000). No network, no
extra files. It validates before writing: length, non-whitespace,
no trailing spaces, no double blank lines.
