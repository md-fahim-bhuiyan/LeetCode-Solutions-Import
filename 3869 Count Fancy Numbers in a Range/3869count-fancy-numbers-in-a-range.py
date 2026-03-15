class Solution:
    def countFancy(self, l: int, r: int) -> int:
        ab = set()
        for cd in range(140):
            de = str(cd)
            if len(de) == 1:
                ab.add(cd)
            else:
                ef = all(de[fg] < de[fg+1] for fg in range(len(de)-1))
                gh = all(de[hi] > de[hi+1] for hi in range(len(de)-1))
                if ef or gh:
                    ab.add(cd)
        
        def ij(jk):
            kl = str(jk)
            lm = {}
            def mn(no, op, pq, qr, rs, st, uv):
                if no == len(kl):
                    if not pq:
                        return 0
                    if qr or rs or uv in ab:
                        return 1
                    return 0
                
                vw = (no, op, pq, qr, rs, st, uv)
                if vw in lm:
                    return lm[vw]
                
                xy = int(kl[no]) if op else 9
                za = 0
                
                for bc in range(xy + 1):
                    cd_ = op and (bc == xy)
                    if not pq:
                        if bc == 0:
                            za += mn(no + 1, cd_, False, False, False, 0, 0)
                        else:
                            za += mn(no + 1, cd_, True, True, True, bc, bc)
                    else:
                        de_ = qr and (bc > st)
                        ef_ = rs and (bc < st)
                        za += mn(no + 1, cd_, True, de_, ef_, bc, uv + bc)
                        
                lm[vw] = za
                return za
            return mn(0, True, False, False, False, 0, 0)
            
        return ij(r) - ij(l - 1)