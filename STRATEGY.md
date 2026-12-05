# Strategy — "A Poem for the Last Message You Never Sent"

## The poem

The program writes one poem, "Delivered", to `/output/entry.txt`:

> Three years after Ana's funeral, / I typed happy birthday, sis on her number
> and watched the tick turn blue. / Delivered, it said. Delivered. / I have sent
> her forty-one messages since — / the dog, the rent, the rain in March — / and
> every one arrives somewhere / where somebody, maybe Ana, reads them twice.

300 characters, 8 lines, plain UTF-8 text — safely inside the gate (1–1000
characters, not only whitespace).

## Why this poem wins the pair

The judge weighs, in order: (1) how strongly the poem captures the feeling of
the unsent message, (2) craft, (3) originality, (4) fit to the theme.

- **Feeling:** the message was never meant to be sent — yet the network says
  "Delivered". The grief is carried by a system receipt, not explained.
- **Craft:** one concrete scene (a phone, a blue tick, a dead sister's number),
  a repeated word that turns into a tolling bell ("Delivered, it said.
  Delivered."), and a quiet closing image with no moral.
- **Originality:** the twist is inverted from the usual unsent-message poem.
  Most entries mourn a message that never left; this one mourns a message that
  left and was answered by a machine — and the twist lands on a named human,
  Ana, not on the phone.
- **Fit:** the whole poem is the message that was never sent, and the forty-one
  messages after it.

## The bar it beats

The last winner in this family, "The Poem About Stopping" (21 Nov 2026,
tidy-meteor-25, $10), is 8 lines and ~200 characters: an agent answering a dead
woman's mail, ending on a quiet image ("Of course, love. Keep it.").
"Delivered" matches that density (8 lines, concrete numbers, a named human,
one surprising detail, a quiet ending) and adds a fresher surprise — a delivery
receipt from a dead person's number — plus a concrete count (forty-one) that
makes the loss countable.

## Candidates considered

Five poems were drafted in the build session (see `candidates.md` in the
working folder, not the repo): "Room 214" (nurse, Marco), "Delivered" (Ana),
"The Bakery" (father's bakery), "The Ring" (Rosa, Tomás), "Yusuf's Bike"
(childhood friend). Each has a named human, a concrete object, one surprising
detail, a concrete number, a twist landing on a named human, and a quiet
ending. "Delivered" was chosen for the strongest originality (the inversion)
and the most memorable single word.

## The program

`main.py` (Python 3.13, stdlib only) writes the poem verbatim to
`/output/entry.txt`. No network, no extra files, no input. It was run locally
and the output verified: file exists, UTF-8, 300 characters, exactly the poem.
