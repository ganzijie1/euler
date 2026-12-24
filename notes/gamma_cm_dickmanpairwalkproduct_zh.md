# 局部指数的乘积恢复欧拉常数

对[筛选闭路](gamma_cm_dickmanpairwalksieve_zh.md)中的固定 \(0<\epsilon<1\)，令
\[
 B_n=\prod_{n^\epsilon<p\le n}p^{d_p(n)}
\]
其中 \(d_p(n)\) 是[闭路局部指数](gamma_cm_dickmanpairwalkindex_zh.md)。对所有固定有理 \(1<c<2\)，
\[
 \log B_n=(1-\epsilon)n\log n+\gamma n+o(n).
\]
任何满足筛选条件的真实闭路长度都是 \(B_n\) 的倍数。线性项对 c 没有区分能力。

## 比较阶乘的素因子

写 \(s=\lfloor n/(p-1)\rfloor\)。在指定素数区间内，一致地有
\[
 d_p(n)=s+O_\epsilon(1+n/p^2).
\]
对任意固定 \(\delta>0\)，在 \(p>\delta n\) 上 s 有界，故充分大 n 时 \(d_p(n)=s+1\)。另外除有界多个靠近 \(n/j\) 的 p 外，\(s=\lfloor n/p\rfloor=v_p(n!)\)。在剩余较小素数段，和 \(v_p(n!)+1\) 的差至多 \(O_\epsilon(1+n/p^2)\)，乘 \(\log p\) 后求和至多 \(O_\epsilon(\delta n)+o(n)\)。让 \(\delta\to0\) 得
\[
 \log B_n=\log(n!)-\sum_{p\le n^\epsilon}v_p(n!)\log p+n+o(n).
\]
而被减去的和等于
\(n\sum_{p\le n^\epsilon}\log p/(p-1)+O(n^\epsilon\log n)\)。

## 常数项的来源

为直接求出所需渐近，对整数 x 写
\[
 \log(x!)=x\sum_{p\le x}\frac{\log p}{p-1}
 -\sum_{p\le x}\{x/p\}\log p+o(x).
\]
事实上来自二次及以上幂的取整误差及尾部，对 \(p\le\sqrt x\) 合计 \(O(\sqrt x\log x)\)，对更大的 p 由 \(O(x\sum_{j>\sqrt x}\log j/j^2)\) 控制。由素数定理，第二项除以 x 趋向
\[
 \int_0^1\{1/t\}\,dt=1-\gamma.
\]
只需先在 \([\delta,1]\) 取 Riemann 和，再令 \(\delta\downarrow0\)。结合 Stirling 公式得
\(\sum_{p\le x}\log p/(p-1)=\log x-\gamma+o(1)\)，回代即得结论。

同阶素数贡献的额外一层使 \(\log B_n\) 增加 \(n+o(n)\)。因此出现 \(\gamma\) 的线性项已有初等的素数求和解释。
