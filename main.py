#!/usr/bin/env python3
"""One Formula, Same Face: writes the reusable image formula."""

import os

ENTRY = """RANK:FACE>LIGHT>slots;slot yields,locks verbatim.
FACE:"Mara Voss,31,oval,jaw .8x cheeks,eyes mid-head,almond amber eyes gap=1 eye,thick brows,nose width=eye gap,mouth=pupil span,full lower lip,mole HER LEFT cheek,tan skin,black chin bob,ochre clip HER RIGHT"
LIGHT:"gouache dry-brush;only teal#0F5E5C ochre#D9A441 cream#F3E9D2 rust#B5502E,skin/hair exempt;key upper-left 45deg 3200K,key:fill 3:1,teal rim right 140deg,catchlight 10 o'clock"
BUILD:[FACE]+[LIGHT]+[scene=tram][pose=3/4][outfit=coat][lens=50mm].Time=sky/window only.Same seed,ref=3-view sheet .8-.9,not prior output.NEG:new face/age,flipped mole/clip,off-hex,photoreal,text.
NEW HERO:swap FACE,same fields,new values(4 ratios,2 opposite markers),run STRESS.
STRESS:1 dawn bakery,smile,cream knit,85mm.2 night train,3/4 turn,rust scarf,35mm.3 noon roof,walk,teal overalls,50mm.
TRIAGE top-down:1 not Mara 2 mole/clip side 3 ratios 4 key/rim 5 hex creep 6 hands/text.Fix first fail:ref+.05 cap .95,relock,1 slot;reject prettier stranger."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
