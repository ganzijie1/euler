# 混合矩的低阶排除证书

对[整数闭路判据](gamma_cm_dickmanpairwalk_zh.md)中的 q，记
\[
 D_k=H_{k+2}-q-\frac1{k+c}.
\]
若 \(q=\gamma\)，[尺度分布](gamma_cm_dickmanpairdensity_zh.md)的普通矩为 \(M_k\)，且 \(\int x^k\log x\,d\mu=M_kD_k\)，由矩公式关于 k 求导得到。一般情况下右侧应再加 \(M_k(q-\gamma)\)。

给定 \(d\ge1,b>0\)，写
\[
 B_k=(d-k)\binom dk^2 b^{d-k},\qquad
 C_k=2H_k-2H_{d-1-k}-\frac1{d-k}.
\]
则
\[
 U=M_d+\sum_{k=0}^{d-1}B_kM_k(C_k-D_k),\qquad V=\sum_{k=0}^{d-1}B_kM_k,
 \qquad
 \gamma>q-U/V-\log b .
\]
事实上对正 x，
\[
 x^d+\sum_{k<d}B_k x^k(C_k-\log(x/b))\ge0.
\]
左边是函数 \(t\mapsto (x/b)^t\) 在节点 \(0,0,\ldots,d-1,d-1,d\) 上的 \(2d\) 次差商乘 \((d!)^2b^d\)。系数由对 \(1/((t-d)\prod_{k<d}(t-k)^2)\) 的部分分式直接得到。由差商中值定理，除 \(x=b\) 外严格为正。对尺度分布积分即可。

取 \(q=577/1000\) 用[有理数复算](verify_gamma_dickmanpairmixed.py)，\(d=8,b=1\) 已得 \(\gamma>0.577066\)；取 \(d=5,b=2\)，用 \(\log2\) 的有理级数上界即得 \(\gamma>0.577031\)。所以加入四阶及以下混合矩和五阶普通矩，就足以排除这个候选值。此前的 12 阶闭路正例只匹配普通矩与零阶对数均值，故没有矛盾。
