# 素数长度的分子同余与无理性判据

沿用[对数条件指数](gamma_cm_gregorylogindex_zh.md)。设 \(N=p\ge5\) 为素数，且 \(C\) 为整系数并消去对数。若截断和 \(S\) 为整数，则
\[
 p\mid L,\qquad S\equiv L/p\pmod p.
\]
因此若对无穷多个这样的 \(p\) 能找到 \(\|P\|_\infty=o(p^{-2})\) 且 \(p^2\nmid L\) 的解，便有 \(\gamma\) 无理。事实上若 \(\gamma=a/b\)，由[积分估计](gamma_cm_gregorysmall_zh.md)，充分大时整数 \(aL+bS=0\)，对 \(p\nmid b\) 导出 \(p\mid S\)，矛盾。

## 逆序展开

写 \(X=1-z,\ n=p-1,\ A(z)=\sum_{r\ge0}z^r/(r+1)\)，
\[
 R(z)=\frac{\sum_{r\ge0}z^r/(r+1)^2}{A(z)}
 =1-\tfrac14 z-\tfrac7{72}z^2+\cdots.
\]
在次数至多 \(p-2\) 上，
\[
 \frac{\sum_{r=0}^{p-2} z^r/(p-1-r)}{A(z)}
 \equiv-1-pR(z)\pmod{p^2}.
\]
左边的 \(p-1-j\) 次系数为 \(T_j\)（\(1\le j\le p-1\)）。故 \(V_a\equiv0\bmod p\) 对 \(1\le a<p\) 成立。消对数使 \(c_p=0\)。又 \(pT_0\equiv1\bmod p\)，因为 \(B_{p-1}\) 的极部为 \(-1/p\)，再除以 \(p-1\)。代回 \(S=LT_0+\sum c_a V_a\) 即得结论。

## 同余恰到一层

有
\[
 \min_{ab<p}v_p(V_{ab}-V_a-V_b)=1.
\]
约定零的赋值为无穷。令 \(W_a=V_a/p\bmod p\)，则
\[
 W_a=-[z^{p-1}](X^{a-1}-1)R(z).
\]
为证明断言，先推导反射公式
\(W_a-W_{p-a}=-1/(2a)\)。
由求导可验证
\(R(z/(z-1))=R(z)+(-\log(1-z))/2\)。
将系数写成 \(dz/z^p\) 的留数并作变换 \(z\mapsto z/(z-1)\)，乘子为 \(X^{p-2}\)。所以
\[
 W_a=W_{p-a}-W_{p-1}
 -\tfrac12[z^{p-1}](X^{-a-1}-X^{-2})(-\log X)
 =W_{p-a}-W_{p-1}-\tfrac12(1/a-1).
\]
这里在与零常数项因子相乘时只使用至多 \(p-2\) 次的级数。末项可由
\(\binom{u}{p-1}\equiv-(u^p-u)/(u+1)\)
在 \(u\not\equiv-1\) 处对 \(u\) 求导得到。取 \(a\) 和 \(p-a\) 相加得 \(W_{p-1}=1/2\)。

若所有差均在模 \(p^2\) 下消失，则 \(F(a)=W_a-q_p(a)/2\) 对 \(ab<p\) 满足对数加法，其中 \(q_p(a)=(a^{p-1}-1)/p\bmod p\)。它还满足 \(F(p-a)=F(a)\)。这迫使 \(F=0\)。

具体地，归纳证明对 \(1\le k<p\) 有 \(F(ka\bmod p)=F(a)\) 对所有单位成立。设对所有更小的乘子已知。由 \(0,a,\ldots,(k-1)a\) 的圆周间隙，有 \(1\le j<k\) 使 \(ja\) 或 \(-ja\) 的正代表 \(b\le p/k\)。于是
\(F(ka\bmod p)=F(kb)=F(k)+F(b)=F(k)+F(a)\)。
乘 \(k\) 的阶整除 \(p-1\)，迭代推出 \(F(k)=0\)。归纳从 \(k=1\) 开始。

最后两种取值的二次矩矛盾。由 \(\sum_{a=1}^{p-1}a^2 X^{a-1}\equiv(1+X)z^{p-3}\) 得
\[
 \sum a^2 W_a=-[z^2](2-z)R(z)=-1/18.
\]
而记 \(J=\sum a^2 q_p(a)\)，乘 2 置换单位，用 \(q_p(2a-p)\equiv q_p(2a)+1/(2a)\) 得
\(J=4J+2\sum_{p/2<a<p}a=4J+1/4\)。
故 \(J/2=-1/24\)，矛盾。

上述判据尚缺带有 \(p^2\nmid L\) 的小范数解。无高度限制时由[全部长度公式](gamma_cm_gregorylogfull_zh.md)确实可以取 \(v_p(L)=1\)。
## 用剩余类放宽范数条件

消去对数后 \(c_p=0\)，故 \(H=P/t^2\) 仍为整系数多项式。由积分式
\[
 |L\gamma+S|\le\frac{\|H\|_\infty}{p}
 \int_0^1\frac{dt}{(1-t)(\log^2((1-t)/t)+\pi^2)}
 =\frac{\|H\|_\infty}{2p}.
\]
故第一段只需 \(\|H\|_\infty=o(p)\) 及 \(p^2\nmid L\)。

还有一个容许误差增长的版本。记 \(u_p\) 为 \(L/p\bmod p\) 的任意整数代表，要求 \(S\) 整且对数消失。若某个无穷子列满足
\[
 u_p/p\longrightarrow\alpha\notin\mathbb Q,\qquad
 \|H\|_\infty=o(p^2),
\]
则 \(\gamma\) 无理。事实上假设 \(\gamma=a/b\)，则
\[
 \left\|b u_p/p\right\|_{\mathbb R/\mathbb Z}
 \le |aL+bS|/p\le b\|H\|_\infty/(2p^2),
\]
迫使 \(b\alpha\) 为整数。更一般地只要极限点集合不包含在任何固定的有限有理网格内即可。若 \(0<|u_p|=o(p)\)，只须 \(\|H\|_\infty=o(p|u_p|)\)。

[同余检验](verify_gamma_cm_gregoryprime.py)核对了 5 至 397 的全部 76 个素数。[格搜索](verify_gamma_cm_gregoryprimeshort.py)测试 \(p^2\nmid L\) 的解，输出中所用的是原始 \(P\) 的 Laurent 系数绝对值界。
