# 加入任意固定阶形式对数后仍能指定调和值

固定 \(s\ge0,\ r\ge1\)，写 \(D=\operatorname{lcm}(1,\ldots,d^2)\)，\(v(n)\) 为素数赋值向量。对充分大的整数 \(d\)，任意整数 \(b\) 和 \(a\in (D^{-1}\mathbb Z)^{s+1}\)，有支撑在 \([d,C_{s,r}d^2]\) 的整数权重，满足
\[
 \sum w_n n^{-j}=0\quad(1\le j\le d),
\quad \sum w_n n^h F(v(n))=b\,{\bf1}_{h=0}F(0)
 \quad(0\le h\le s,\ \deg F\le r),
\]
\[
 \sum w_n n^h h_n=a_h\quad(0\le h\le s),\qquad
 \|w\|_1\le(1+|b|+\max|a_h|)d^d e^{O_{s,r}(d)} ,
 \qquad h_n=H_n-1/(2n).
\]
可将所有调和值中的 \(h_n\) 换成 \(H_n\)，但必须把目标向量中 \(h=1\) 的坐标加上 \(b/2\)。

## 初值和整数输出

用[二次区间构造](gamma_inverse_tensor_band_zh.md)与[正幂构造](gamma_inverse_tensor_logpower_zh.md)的乘法卷积乘 \(b\) 为初值，奇数 \(d\) 可用 \(d+1\) 代替。正幂构造在各素数的对数换成独立变量时也成立，因为在每个整数 \(h\) 处可对 \(\sum v_i i^h\exp(\langle v(i),z\rangle)\) 应用同一多项式。初值与目标的分母只含不超过 \(C_0d^2\) 的素数幂。

写 \(k=d+s+1\)，令
\[
 L_m=\sum_{j=0}^{s+1}(-1)^j\binom{s+1}j e_{m-j},\quad
 \Lambda=L_m L_q^{r-1},\qquad M=mB,\quad B=q^{r-1},
\]
其中 \(m,q\ge s+2\)，乘法表示下标相乘。写 \(\Lambda=\sum\lambda_j e_j\)，最大下标 \(M\) 的系数为 1。使用方向
\[
 U_x=\sum_{i=x-k}^x (-1)^{x-i}\binom k{x-i}i^d e_i\Lambda,\qquad x-k\ge d.
\]
每个 \(L\) 因子消去 \(0,\ldots,s\) 的普通矩，外层差分也消去这些矩。将次数至多 \(r\) 的多项式作用于这 \(r+1\) 个因子的赋值向量之和，展开后每项都漏掉至少一个因子，故全部形式矩为零。倒数矩由外层消去。

先固定 \(m=q=s+2\)。[留数插值](gamma_inverse_tensor_multi_zh.md)只需要 \(\sum\lambda_j j^h=0\)、最大下标系数为 1，及极点 \(-\ell-1/M\) 不可能由 \(j<M\) 产生。故以 \(M\) 替换该文最大下标，再用[整数向量的分块取整](gamma_inverse_tensor_massmulti_sharp_zh.md)，得到一个 \(B_0\le e^{O_{s,r}(d)}\)，其素因子限于固定有限集合，可实现任意 \(B_0 z\)，代价 \((d^d+\|z\|_\infty)e^{O_{s,r}(d)}\)。此处所有插值起点至少为 \(d\)。

## 素数幂的局部修正

对 \(p\le Td\) 令 \(e=\lfloor\log_p(C_0d^2)\rfloor\)，取 \(q\in\{s+2,s+3\}\) 为单位。以下常数允许依赖 \(s,r\)。对足够大的 \(p\) 取 \(P=p^K\) 为不小于 \(\max(p^e,Hd)\) 的最小 \(p\) 幂，\(H\) 为充分大的固定常数。对剩余有限个 \(p\) 取
\[
 b_p=\sum_{0\le i<j\le 2s+1}v_p(j-i),\qquad P=p^{e+b_p}.
\]
对大素数记 \(b_p=0\)。总有 \(P\le C_2d^2\)，其中 \(C_2=O_{s,r}(1+T)\)。

取不小于 \(\max(s+2,P/(BJd))\) 的首个 \(p\) 单位 \(m\)。先取 \(H>100(s+4)\max B\)，再取充分大的 \(J\)（可依赖 \(T\)）。则
\[
 x_0=\lceil P/M\rceil> 2k,\qquad x_0>(4s+6)M,\qquad x_0=O_{s,r,T}(d).
\]
确实 \(P/(Jd)\le M\le P/(Jd)+(s+4)B\)，用 \(J^2>100(s+2)C_2\) 及 \(P\ge Hd\) 即可。取 \(x=x_0+t,\ 0\le t\le 2s+1\)。只有 \(j=M,i\ge x_0\) 时 \(ij>P\)，且全部下标小于 \(2P\)。没有下标等于 \(P\)，因为最大因子 \(M>1\) 与 \(p\) 互素。对大素数用 \(P H_{ij}\equiv{\bf1}_{ij>P}\pmod p\)，半单位项也不贡献。

对有限个小素数，需要模 \(p^{b_p+1}\) 的同余。固定内层因子 \(j=(m-a)B'\)，其中 \(0\le a\le s+1,\ 1\le B'\le B\)。在外层差分内可将每个 \(H_{ij}\) 减去该 \(j\) 对应的共同初值，因为 \(d+h<k\)。对于求和中经过的整数 \(n\) 及全部端点，有
\[
 |Bn-B'P|\le O_{s,r}(P/J+Jd+d).
\]
这是由 \(|Mi-P|\le (k+2s+2)M\) 得到的。因小素数的 \(P\asymp_{s,r}d^2\)，可再增大 \(J\) 使上界小于 \(P/p^{b_p+2}\)。若左边为零，因 \(B\) 与 \(P\) 互素必有 \(B'=B,\ n=P\)。否则 \(v_p(n)<K-b_p-2\)。所以除跨过 \(P\) 的项外，其余项乘 \(P\) 后模 \(p^{b_p+1}\) 为零，半单位项也如此。

将各行输出乘以 \(P\) 后按 \(t\) 作下三角差分反演，模 \(p^{b_p+1}\) 得
\[
 (x_0+t)^d\big((M(x_0+t))^h\big)_{h=0}^s .
\]
从中选取 \(s+1\) 个 \(x_0+t\) 为单位的行，行列式赋值至多 \(b_p\)。由伴随矩阵，未乘 \(P\) 的输出在局部可实现全部 \(p^{-e}\mathbb Z_p^{s+1}\)。

## 逐个处理大素数

令 \(C_1\ge\max(C_0,2C_2)\) 为上述下标所需的常数，取 \(T\) 充分大使 \(T^2>8C_1\)，因为 \(C_1=O_{s,r}(1+T)\)。按[多调和值拼合](gamma_inverse_tensor_massmulti_sharp_zh.md)对局部解的系数作中国剩余，模数取
\[
 S=B_0\prod_{p\le Td}p^{\lfloor\log_p(4C_1d^2)\rfloor}=e^{O_{s,r}(d)} .
\]
余量在每个 \(p\le Td\) 处属于 \(B_0\mathbb Z_p^{s+1}\)。其他分母只含一次素因子。

对 \(Td<p\le C_1d^2\) 固定 \(q=s+2\)。若 \(p\le d^{7/4}\)，取 \(m=\lfloor p/(4Bd)\rfloor\)，预先保证 \(T>8B(s+2)\)。取 \(x=\lceil p/M\rceil+t,\ 0\le t\le s\)，与前面同理，模 \(p\) 得满秩，超出 \(p\) 的下标至多多出 \(O_{s,r}(d^{3/4})\)。

若 \(p>d^{7/4}\)，令
\[
 K=\lceil 100(s+2)C_1^2 d^2/p\rceil,\quad
 a=\lceil\sqrt{p/(BK)}\rceil+1,\quad v=\lfloor\sqrt{a^2-p/(BK)}\rfloor .
\]
分别取 \(x=K(a-v+t),\ m=a+v-t,\ 0\le t\le s\)。有 \(x\asymp_{s,r}d,\ M\asymp_{s,r}p/d,\ x>2k\)。末端乘积
\(Mx=BK(a^2-(v-t)^2)\) 互异，超出 \(p\) 的量严格为正且至多 \(O_{s,r}(K\sqrt a)=O_{s,r}(d^{3/2}/\sqrt p)=o(\min(M,x))\)，因为 \(v\asymp\sqrt a\)，且素数不能等于这样的乘积。故只有末端的最大项跨过 \(p\)。乘 \(p\) 后模 \(p\) 得到 \(x^d((Mx)^h)_{h=0}^s\)，这些行满秩。

将每组方向乘 \(S\) 及从 \(p\) 之后至该组最大下标间的全部素数之积。后者至多为 \(e^{O_{s,r}(d^{3/4}\log d)}\)，大素数平方超过所有下标。于是从大到小修正，每个系数可取在 \([0,p-1]\)。所有 \(i=O_{s,r}(d)\)，故方向总权重仍在 \(d^d e^{O_{s,r}(d)}\) 内。最终余量属于 \(B_0\mathbb Z^{s+1}\)，各坐标至多为 \((1+|b|+\max|a_h|)d^de^{O_{s,r}(d)}\)。用开头的整数输出即得结论。

## 对无理性的含义

若假设 \(\gamma\) 有理，可取 \(b=1,\ a_0=\gamma,\ a_h=0\ (h>0)\)，因为任何固定分母最终整除 \(D\)。因此任意固定阶的这些形式矩条件和指定的权重上界都允许有向积分精确消失。这里修正后的下标可低至 \(d\)，没有同时得到二次区间支撑或小的绝对积分。
