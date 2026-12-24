# 适用于任意有理数的移动参数估计

令 \(y=2^k,\ x=y^2,\ R(z)=S(z)/I(z)\)，在 2 进数域中设
\[
 \eta_k=(k+1)R(x)-kR(4x).
\]
对 \(k\ge2\) 级数收敛，分母为单位。设整数 \(a,q\) 不全为零，
\(h=\log\max(|a|,|q|)\)。沿任何满足 \(h/\log x\to\infty,\ h=O(y\log x)\) 的序列有
\[
 v_2(q\eta_k-a)\log2\le(8+o(1))h .
\]
这里没有要求 \(a/q\) 来自某种特定截断。

## 证明

固定 \(0<\delta<1/2\)，取 \(N=\lceil(1+\delta)h/\log x\rceil\)，则 \(N\to\infty,\ N=O(y)\)。采用[八维系统](gamma_cm_dickmanbesseldyad_zh.md)与[消失行及秩估计](gamma_cm_dickmanbesseljointheight_zh.md)，取 \(K=8N-\lfloor\epsilon N\rfloor\)，其中 \(\epsilon\) 充分小。方程系数的整数高度含有 k 的因子，故抽屉原理所得 \(b_i\) 的对数上界为 \(O_\epsilon(N+\log(k+1))\)。

改用半径 x 的加权范数。因 \(N=O(\sqrt x)\)，
\[
 (N!/i!)^2x^i\le x^N e^{O(N)}
\]
对 \(0\le i\le N\) 均成立。每次递推的代价至多 \(O(x)\)，故所用各行在实端的对数高度至多
\((1+\epsilon+o(1))N\log x\)。取首行在 U 和 W 第一坐标为 \(-a,q\) 的非零整数行列式 J，其余七行取自递推行。则
\[
 \log|J|\le h+(7+7\epsilon+o(1))N\log x.
\]
在 2 进端用未截断的系统列替换第一列。行列式乘以单位 \(I(x)I(4x)\)。因 Y 的第 l 阶系数 2 进赋值至少为 \(-2l-O(\log(l+2))\)，递推行整系数且消失到 K 阶，新列除首项外的各项均有赋值乘 \(\log 2\) 至少 \(K\log x-O(K)\)。首项为单位乘 \(q\eta_k-a\)。于是
\[
 \min(v_2(q\eta_k-a)\log2,\ K\log x-O(K))\le\log|J|.
\]
取 \(8\epsilon<\delta/(1+\delta)\) 后第二项超过实端上界。因此第一项至多为上界，令 \(\delta\downarrow0\) 得证。

## 与实端的距离

若有逼近满足 \(|a/q-\gamma|\asymp k e^{-4y}\)，且 \(q|a/q-\gamma|\to0\)，则 \(h\le4y+O(1)\)。上式给出有限处精度上限 \((32+o(1))y\)，即使 h 太小也可直接在证明中取 \(h'=4y+O(1)\) 代替上界。故任何同时超过该有限处精度的构造都无法满足上述两个实数条件。单独的实数逼近没有理由自动获得这种有限处精度。

## 固定有理候选的实际行为

若 a 和 q 为固定非零整数，则对所有充分大 k，
\[
 v_2(q\eta_k-a)=v_2(a).
\]
更精确地 \(v_2(\eta_k)=2k+v_2(1-3k)\)。事实上 \(R(z)=z+O(z^2)\)，高次项在 \(z=4^k\) 处的赋值至少为 \(4k-O(1)\)，而一次项 \((1-3k)4^k\) 的赋值至多为 \(2k+O(\log k)\)。故假定 \(\gamma=a/q\) 时，在实端有指数逼近，在 2 进端误差赋值最终为常数。移动参数估计与此相容。
