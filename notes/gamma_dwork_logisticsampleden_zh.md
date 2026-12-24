# 平方格点和有限个附加点的有理分母

沿用[平方格点的极限](gamma_dwork_logisticsampling_zh.md)。在有限阶情形，令 X 的特征函数为 \(t/\sinh t\)，要求有理权重在 \(j=n^2,\ n\ge0\) 以及至多 d 个任意非负整数点上满足
\[
 \sum_j w_j P(j)=\mathbb E P(X^2)=\mathcal B(P(-(2x+1)^2)),\qquad \deg P\le N.
\]
取有限支撑，记最小可能的公共分母为 \(H_N\)。则对固定 d，
\[
 \log H_N=N\log N+O_d(N).
\]
特别地，虽然补一个格点可以解极限中的对数方程，保留有限阶矩条件时仍有超指数分母。

## 平方点插值

令 \(F_k(y)=\prod_{i=0}^{k-1}(y-i^2)\)，\(B_k(y)=2F_k(y)/(2k)!\) 对 \(k>0\)，\(B_0=1\)。则
\[
 B_k(n^2)=\binom{n+k}{2k}+\binom{n+k-1}{2k}.
\]
因此矩阵在 \(0\le k,n\le N\) 上整三角且对角为 1。仅用平方格点时所需公分母恰为全部 \(\mathbb E B_k(X^2)\) 分母的最小公倍数。

若 \(p\equiv1\bmod4\)，在 p 进整数中取 \(i^2=-1\)，\(B_k(-(2x+1)^2)\) 对任意 p 进整数 x 取整值，因二项式多项式在 p 进整数上取整。故其二项式基系数在 p 处整。用 \(\mathcal B\binom{x}j=(-1)^j/(j+1)\)，仅需最小公倍数 \(\operatorname{lcm}(1,\ldots,2N+1)\) 的 p 部分。其余素数至多再乘 \((2N)!\) 的相应部分。2 的总代价对数为 \(O(N)\)。

## 保留非平方点后的下界

记附加点的首一消去多项式为 A，次数取 d，不足时可补任意整数根。考虑 \(p\equiv3\bmod4,\ 4d+7<p\le N/(d+4)\)，令 \(h=(p-1)/2\)。在 \(\lfloor N/p\rfloor-1\) 起向下选 q，使 \(-q\bmod h\) 在 \(1,\ldots,h\) 中的代表 l 大于 d。至多后退 d 步即可。令 \(r=l-d,\ k=qp+r\)。则 \(r\ge1,\ k+d\le N,\ k\ge N-(d+2)p\)。

模 p，\(y=-(2x+1)^2\) 取零和所有非平方单位。每个非零值出现两次，且
\[
 F_p(y)=y(y^h-1)^2=4y
\]
在这些值上成立。于是 \(A(y)F_k(y)=4^qy^q A(y)F_r(y)\) 在这些值上成立。右边只含 \(q+1,\ldots,q+l\) 次的幂，恰有最高项次数被 h 整除。故对全部 x 求和非零。由[伯努利模素数公式](gamma_dwork_logisticindex_zh.md)，
\[
 v_p(\mathbb E A(X^2)F_k(X^2))=-1 .
\]
另一方面 \(A B_k\) 在允许的全部格点上取整数。所以任意权重的公分母 H 都满足
\(v_p(H)\ge1+v_p((2k)!)\)。与 \(v_p((2N)!)\) 相差至多 \(O_d(1+\log N/\log p)\) 的损失，求和后的对数损失为 \(O_d(N)\)。被删掉的有限小素数及大于 \(N/(d+4)\) 的素数同样只损失 \(O_d(N)\)。

## 合计

所需的估计为 \(\sum_{p\le x,\ p\equiv3(4)}\log p/p=\tfrac12\log x+O(1)\)。一个初等推导是令 \(\chi\) 为模 4 非主特征。利用其部分和有界及 \(\sum\chi(n)/n=\pi/4\)，
\[
 O(1)=\sum_{n\le x}\frac{\chi(n)\log n}{n}
 =\frac\pi4\sum_{j\le x}\frac{\chi(j)\Lambda(j)}j+
 O\left(\frac1x\sum_{j\le x}\Lambda(j)\right).
\]
误差有界，去掉素数幂的代价有界。再用 \(\log(\lfloor x\rfloor!)\) 的素因数展开得到无特征的和为 \(\log x+O(1)\)。代入阶乘赋值即得结论。

[精确检查](verify_gamma_dwork_logisticsampleden.py)在纯平方格点上检查了六组参数，\(N=400\) 的公共分母有 1334 位。这里的公共分母约束作用于各权重，尚不能直接推出对数合并后的代数次数。
