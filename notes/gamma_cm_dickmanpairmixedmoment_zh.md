# 对整个阶乘矩提出整除条件

取 \(q(x)=\sum_{j=0}^N q_j x^j\)，系数有理。[不同幂次](gamma_cm_dickmanpairmixedcollision_zh.md)在无穷远的负次系数为
\[
 M_{m,l}(q)=\sum_{\substack{0\le j\le N\\m\mid l+j}}
 (-1)^{(l+j)/m}((l+j)/m)!\,q_j,\quad l\ge1 .
\]
为使单位根论证成立，只需要所有 \(M_{m,l}\) 属于 \(s!\mathbb Z\)。这允许更广的分母。

## 一个幂次的精确解

按 \(j=r+mi\) 分组，写 \(Q_r(t)=\sum_i q_{r+mi}t^i\)，\(0\le r<m\)。令
\[
 P_j(t)=\sum_{i=0}^j \binom ji\frac{(j+1)!}{(i+1)!}t^i.
\]
这组首一整数多项式对配对
\[
 \langle t^i,t^h\rangle=(-1)^{i+h}(i+h+1)!
\]
正交，平方范数为 \(j!(j+1)!\)。直接代入可知对单项式的内积是对 \((i+2)\cdots(i+h+1)\) 作 j 阶差分再乘带符号的 \((j+1)!\)。当 \(h<j\) 时为零，\(h=j\) 时得到所述平方范数。

在 \(l=m-r+mh\) 时，\(M_{m,l}=-\langle Q_r,t^h\rangle\)。因为两套基的转换是整可逆的，若 \(Q_r=\sum v_{rj}P_j\)，则
\[
 M_{m,l}\in s!\mathbb Z\ \text{对所有 l 成立}
 \quad\Longleftrightarrow\quad
 j!(j+1)!\,v_{rj}\in s!\mathbb Z\ \text{对所有 r,j 成立}.
\]
只需检查每组 \(0\le h\le\deg_{\rm max}Q_r=\lfloor(N-r)/m\rfloor\)。若另要求 \(l\le n_m\) 时矩为零，则额外令 \(m-r+mj\le n_m\) 的 \(v_{rj}\) 为零即可。

## 两个幂次的体积

令 \(\Gamma\) 为 \(m=d,e\) 的全部矩行生成的整数格，\(1\le d<e\)。每组取上述有限行即足够。记 \(I=[\mathbb Z^{N+1}:\Gamma]\)，则所有矩为 \(s!\) 倍数的有理多项式格余体积为 \((s!)^{N+1}/I\)。有
\[
 \left(\frac1e-\frac{d}{4e^2}\right)N^2\log N-O(N^2)
 \le\log I\le \frac1e N^2\log N+O(N^2).
\]
上界由单独的 e 组取整组行列式给出。

下界对每个满阶子式逐素数证明。若有 t 行来自 d，在展开的非零项中，各行的 l 互异于同组其他下标，故 \(\sum l/m\) 至少为 \(t^2/(2d)+(N+1-t)^2/(2e)\)。列指标 j 各出现一次，把最小的 t 个 j 分给 d 得 \(\sum j/m\) 下界 \(N(N+1)/(2e)+(1/d-1/e)t(t-1)/2\)。总和至少
\[
 N^2/e-Nt/e+t^2/d-O(N)\ge N^2/e-dN^2/(4e^2)-O(N).
\]
对 \(p\le N\) 用 \(v_p(k!)\ge k/(p-1)-O(1+\log N/\log p)\)，各项共同整除的因子也整除子式及它们的最大公因数 I。乘 \(\log p\) 求和，阶乘公式与素数计数的初等上界给出上述下界。

