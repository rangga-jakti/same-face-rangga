#!/usr/bin/env python3
"""One Formula, Same Face: writes the reusable image formula."""

import os

ENTRY = """FACE verbatim,all scenes:"Mara Voss,31,oval face jaw .8x cheeks,almond amber eyes gap=1 eye,thick straight brows,nose=eye gap,mouth=pupil span,fuller lower lip,mole her left cheek,tan skin fine pores,straight hairline,black chin bob center part,ochre star clip her right"
LOOK verbatim:"gouache,dry-brush grain,medium contrast,only teal#0F5E5C ochre#D9A441 cream#F3E9D2 rust#B5502E;soft key upper-left45 3200K warm face,teal rim right"
TEMPLATE [FACE]+[LOOK]+[scene=tram stop][pose=3/4 camera][wardrobe=teal coat][camera=50mm].Slots only.Negative:new face/age,moved mole/clip,off-palette,harsh noon,photoreal,extra fingers,text.Same seed+ref .75-.9,one slot/retry.New hero:swap FACE.
SCENES locks fixed,all 50mm 3/4:1 bakery,cream sweater.2 night train,rust scarf.3 rooftop,teal overalls.
CHECK FAIL if:thumbnail not Mara,face measure/mole/clip side off,eyes/hands wrong,key not upper-left,rim not right,palette creep,texture noise,text.Fix:raise ref,restate locks,one slot;reject prettier stranger."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
