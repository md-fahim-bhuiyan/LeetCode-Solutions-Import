function distinctPaths(n: number, parent: number[], gates: number[][], queries: number[][]): number {
    const MOD = 1000000007;
    const MODBI = BigInt(MOD);

    // compute LOG
    let LOG = 1;
    while ((1 << LOG) <= n) LOG++;

    // build children and depth
    const children: number[][] = Array.from({ length: n }, () => []);
    for (let i = 1; i < n; i++) {
        children[parent[i]].push(i);
    }
    const depth: number[] = new Array(n).fill(0);
    const stack: number[] = [0];
    while (stack.length) {
        const u = stack.pop() as number;
        for (const v of children[u]) {
            depth[v] = depth[u] + 1;
            stack.push(v);
        }
    }

    // up table
    const up: number[][] = Array.from({ length: n }, () => new Array(LOG).fill(-1));
    for (let i = 0; i < n; i++) up[i][0] = parent[i];
    for (let k = 1; k < LOG; k++) {
        for (let i = 0; i < n; i++) {
            const mid = up[i][k - 1];
            up[i][k] = mid === -1 ? -1 : up[mid][k - 1];
        }
    }

    // matrices: store as numbers, do BigInt in operations
    type Mat = [number, number, number, number];
    function mulMat(A: Mat, B: Mat): Mat {
        const a = BigInt(A[0]), b = BigInt(A[1]), c = BigInt(A[2]), d = BigInt(A[3]);
        const e = BigInt(B[0]), f = BigInt(B[1]), g = BigInt(B[2]), h = BigInt(B[3]);
        const m00 = Number((a * e + b * g) % MODBI);
        const m01 = Number((a * f + b * h) % MODBI);
        const m10 = Number((c * e + d * g) % MODBI);
        const m11 = Number((c * f + d * h) % MODBI);
        return [m00, m01, m10, m11];
    }
    function mulMatVec(M: Mat, v0: number, v1: number): [number, number] {
        const a = BigInt(M[0]), b = BigInt(M[1]), c = BigInt(M[2]), d = BigInt(M[3]);
        const x = BigInt(v0), y = BigInt(v1);
        const r0 = Number((a * x + b * y) % MODBI);
        const r1 = Number((c * x + d * y) % MODBI);
        return [r0, r1];
    }

    const upMat: Mat[][] = Array.from({ length: n }, () => Array.from({ length: LOG }, () => [1, 0, 0, 1] as Mat));
    for (let i = 0; i < n; i++) {
        const r = gates[i][0] | 0;
        const b = gates[i][1] | 0;
        const w = gates[i][2] | 0;
        upMat[i][0] = [r % MOD, w % MOD, w % MOD, b % MOD];
    }
    for (let k = 1; k < LOG; k++) {
        for (let i = 0; i < n; i++) {
            const mid = up[i][k - 1];
            const anc = mid === -1 ? -1 : up[mid][k - 1];
            if (mid !== -1 && anc !== -1) {
                upMat[i][k] = mulMat(upMat[mid][k - 1], upMat[i][k - 1]);
            } // else keep identity; it won't be used
        }
    }

    function lca(a: number, b: number): number {
        if (depth[a] < depth[b]) {
            const t = a; a = b; b = t;
        }
        let diff = depth[a] - depth[b];
        for (let k = 0; diff > 0; k++, diff >>= 1) {
            if ((diff & 1) !== 0) a = up[a][k];
        }
        if (a === b) return a;
        for (let k = LOG - 1; k >= 0; k--) {
            if (up[a][k] !== up[b][k]) {
                a = up[a][k];
                b = up[b][k];
            }
        }
        return up[a][0];
    }

    function waysToDepth(u: number, targetDepth: number, startCard: number): number {
        let v0 = startCard === 1 ? 1 : 0; // red
        let v1 = startCard === 0 ? 1 : 0; // blue
        let cur = u;
        let steps = depth[cur] - targetDepth;
        let k = 0;
        while (steps > 0) {
            if ((steps & 1) !== 0) {
                const mv = upMat[cur][k];
                const res = mulMatVec(mv, v0, v1);
                v0 = res[0];
                v1 = res[1];
                cur = up[cur][k];
            }
            steps >>= 1;
            k++;
        }
        let res = v0 + v1;
        if (res >= MOD) res -= MOD;
        return res;
    }

    let xr = 0;
    for (const q of queries) {
        const aNode = q[0] | 0, aCard = q[1] | 0, bNode = q[2] | 0, bCard = q[3] | 0;
        const L = lca(aNode, bNode);
        const aWays = waysToDepth(aNode, depth[L], aCard);
        const bWays = waysToDepth(bNode, depth[L], bCard);
        const prod = Number((BigInt(aWays) * BigInt(bWays)) % MODBI);
        xr ^= prod;
    }
    return xr;
}