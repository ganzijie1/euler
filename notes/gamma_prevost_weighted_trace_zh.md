# 加权分支的同余类与新分母

设 \(P=\sum_{n=1}^N w_n x^{n-1}\in\mathbb Q[x]\)，\(w_N\ne0\)。记 \(S=P(1), A=\sum w_nH_{n-1}, L=\sum w_n\log n\)。把[分支实测度](gamma_prevost_trace_zh.md)中的原点质量换成 \(J(P)=S\gamma-A+L\)，其余 \(k\ne0\) 的质量换成
\[
 a_k(P)=-\int_0^\infty\frac{u e^{-u}P(e^{-u})}{u^2+4\pi^2k^2}\,du=\sum_n w_n a_{nk}.
\]
因此按同余类求和的结果为
\[
 I_{d,j}(P)=\sum_n w_n I_{nd,nj}+\mathbf1_{j=0}(L-A).
\]
在 \(j\ne0\bmod d\) 处，其对数部分为 \(S\log|1-\exp(2\pi i j/d)|\)。在原点为
\[
 I_{d,0}(P)=R_d(P)-S\log d,\qquad
 R_d(P)=\sum_n w_n(H_{nd-1}+1/(2nd))-A .
\]
这里代入 \(I_{nd,0}\) 后 \(L\) 自动抵消。故 \(S=0\) 时全部有限层只有代数数，原点的极限为 \(L-A\)，可含非零对数。

## 固定权重的精确增长率

令 \(H_0=0\)，定义
\[
 T_P(y)=\sum_n w_n H_{\lfloor n/y\rfloor},\quad
 C_P=|\{0<y<N:T_P(y)\ne0\}|
\]
其中竖线表示长度。则
\[
 \lim_{d\to\infty}\frac{\log\operatorname{den}(R_d(P))}{d}=C_P>0.
\]
若 \(N\ge2\)，\(C_P\ge1\) 因为在 \((N-1,N)\) 上只有最高下标贡献 \(w_N\)。若 \(N=1\)，有 \(C_P=1\)。
证明时固定 \(\delta>0\)。在 \(\delta d<p<Nd\) 上，排除 \(p\mid d\) 的素数和固定分母的素数。充分大时 \(p^2>Nd\)。有
\[
 p R_d(P)\equiv T_P(p/d)\pmod p.
\]
因为右边在 \([\delta,N]\) 只有有限种有理值，非零等价于充分大素数处剩余非零。各个常值区间用素数定理，排除的整除 \(d\) 的素数总对数至多 \(\log d\)。其余小素数的贡献由 \({\rm lcm}(1,\ldots,Nd)\) 乘固定整数控制，至多 \(\delta d+o(d)\)，高次幂总计 \(o(d)\)。令 \(\delta\downarrow0\) 即得结论。

## 实端误差

令 \(r\) 为第一个满足 \(\sum_n w_n/n^{2r}\ne0\) 的正整数。由 Vandermonde 行列式，\(r\le N\)。调和数的 Euler–Maclaurin 展开给出
\[
 I_{d,0}(P)-J(P)
 =-\frac{B_{2r}}{2r\,d^{2r}}\sum_n\frac{w_n}{n^{2r}}+O_P(d^{-2r-2}).
\]
所以对每个固定的非零权重，实端收敛是幂级，而有理部分分母呈指数增长。尤其当 \(S=L=0\) 时，极限已是有理数 \(-A\)，仍然出现同样的增长现象。分母增长本身无法判断极限的无理性。


