# 整数方盒内的一条同余与欧拉常数

取 \(M=2^k\)，记
\[
 A_n=H_n-\frac{3}{4n}-\frac12-\frac n2 H_{n-1}^{(2)},\quad
 D_k=2k A_M+(2-3k)A_{2M}+(k-1)A_{4M},\quad
 h_n=\frac{2}{n^2(n+1)(n+2)^2}.
\]
这些数都是有理数。下面的有限条件对无穷多个 \(k\) 成立，当且仅当 \(\gamma\) 无理。

取正整数 \(S\) 与整数 \(c_n\)，满足
\[
 10\le S\sqrt{k}/M^2\le150,\qquad
 Sk/100\le c_n\le3Sk/100\quad(M\le n\le4M),
 \qquad S D_k+\sum_{n=M}^{4M} c_n h_n\in\mathbb Z.
\]
平方后可以去掉根号，清分母后最后一式只是一条整数同余。

## 充分性

由[正积分](gamma_double_prefix_zh.md)的展开，记 \(E_k=\gamma-D_k\)，则
\[
 E_k=2kF(M)+(2-3k)F(2M)+(k-1)F(4M)
 \sim \frac{31k}{2048M^4}.
\]
又 \(H=\sum_{n=M}^{4M}h_n\sim255/(512 M^4)\)。所以 \(E_k/(kH)\to31/1020>3/100\)。令上述整数为 \(A\)，则最终必有
\[
 0<S\gamma-A\le S E_k\ll\sqrt k/M^2\longrightarrow0 .
\]
这与有理数的固定分母不相容。

## 必要性

若 \(\gamma\) 无理，取从下逼近的连分数收敛分数 \(a/b\)。令 \(t=b(b\gamma-a)\in(0,1)\)，取 \(j=\lceil1/\sqrt t\rceil,\ S=jb,\ A=ja\)，有 \(1\le S(S\gamma-A)<4\)。记 \(\delta=S\gamma-A\)。从使 \(E_k\) 恒正且递减的固定起点出发，取首个使 \(\delta/(S E_k)\ge1/64\) 的 \(k\)。当 \(S\to\infty\) 时 \(k\to\infty\)，且 \(E_{k-1}/E_k\to16\)，所以
\[
 1/64\le\delta/(S E_k)\le1/3 .
\]
代入渐近式可得 \(10\le S\sqrt k/M^2\le150\)。

令 \(c_*=(A-S D_k)/H\)。则
\[
 \frac{c_*}{Sk}=\frac{E_k}{kH}\left(1-\frac\delta{SE_k}\right).
\]
其下极限至少为 \(31/1530\)，上极限至多为 \(31\cdot63/(1020\cdot64)<0.03\)。有理数 \(A-SD_k\) 的分母整除 \(2\operatorname{lcm}(1,\ldots,4M+2)^2\)，直接看 \(A_n\) 的式子即可。由[二次取整](gamma_double_quadratic_zh.md)，存在整数解 \(c_n=c_*+O(M^2)\)，满足 \(\sum c_n h_n=A-SD_k\)。由于 \(M^2=o(Sk)\)，全部坐标最终都在所需范围内。

该等价判据把难点放在无穷多次可解性上。必要性中用到了无理假设，不能再把这一步当成无条件存在性证明。
