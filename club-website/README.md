# Perranporth AFC club website (redesign preview)

Royal blue and white redesign of www.perranporthafc.co.uk. Every page keeps its old WordPress address
(e.g. `/reserves/` is still the First Team page), so links won't break when the domain moves over.

Preview: https://perranporthafcmens.github.io/Perranporth/club-website/

Rebuild: `OUT=club-website BASE=/Perranporth/club-website python3 club-website/_source/build.py`
(leave BASE empty when the site is served from its own domain). Pages are marked noindex while in preview.
