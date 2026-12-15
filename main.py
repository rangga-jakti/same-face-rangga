#!/usr/bin/env python3
"""One Formula, Same Face: writes the reusable image formula."""

import os

ENTRY = """Verbatim,never reword:
FACE="Mara Voss,31,oval face,wide-set amber eyes,straight brows,narrow nose,full lower lip,mole left cheek,tan skin,fine pores,black chin bob,center part,gold star clip right"
LOOK="gouache editorial,dry-brush grain,only #0F5E5C #D9A441 #F3E9D2 #B5502E;soft key upper-left45,3200K warm face,teal rim right,gentle contrast"
TEMPLATE [FACE]+[LOOK]+[scene=rainy tram stop][pose=3/4 camera][wardrobe=teal coat][camera=50mm].Slots only change.Negative:new face/age,moved mole/clip,new colors,harsh noon,photoreal,extra fingers,text.Same seed+ref,ref.75-.9,one slot/retry.
MARA x3,locks fixed:1 dawn bakery,cream sweater,50mm.2 night train,rust scarf,3/4 profile,85mm.3 rooftop garden,teal overalls,35mm.Mole left,clip right,key upper-left,4 colors.
CHECK reject any fail:thumbnail same Mara?mole/clip sides,eyes,brow,nose,lip=ref?key upper-left+teal rim?palette/grain exact,5 fingers,no text?Fix:raise ref,restate locks,one slot;never keep prettier stranger.Swap FACE for new hero."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
