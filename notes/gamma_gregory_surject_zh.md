# 整系数多项式同时指定有限个 Gregory 矩

令 \(a_j=\int t^{j-1}d\nu=g_j/j\)，记前 N 项的共同分母为 \(J_N\)。存在绝对常数 C，对每个 \(y\in J_N^{-1}\mathbb Z^N\)，存在次数小于 \(CN\) 的整系数多项式 P，使得
\[
 \int t^i P(t)\,d\nu(t)=y_i,\qquad 0\le i<N .
\]
证明用局部整格对偶。令 \(M=CN\)，\(H=(a_{i+j+1})_{0\le i<N,0\le j<M}\)。H 的前 N 列正定，目标是证明 \(H\mathbb Z^M\supseteq J_N^{-1}\mathbb Z^N\)。等价于每个素数 p 上
\[
 u\in\mathbb Q_p^N,\quad H^\top u\in\mathbb Z_p^M\quad\Longrightarrow\quad
 u\in J_N\mathbb Z_p^N .
\]

## 小素数

设 \(p\le8N\)。将[首项系数估计](gamma_gregory_hankelheight_zh.md)用于系数向量经缩放为本原整向量的情形。为避免缩放破坏假设，先设 u 有非整系数，乘以 p 的某个正次幂得到整向量且至少一项为单位。对这个新向量，所有 M 个矩仍整。若原向量整，直接使用原向量。依前文对所有系数的局部界，得到新向量各坐标的赋值下界
\[
 \frac{M-N+1}{p-1}-\log_p(C_0 M N).
\]
这里前文求和前的局部证明仅要求系数为 p 进整数。由 \(v_p(J_N)\le N/(p-1)+\log_p N\)，可选充分大绝对常数 C 使上式同时大于 0 和 \(v_p(J_N)\)。确实 \((p-1)/\log p\) 在范围内最大为 \(O(N/\log(2N))\)。这排除了非整情形并给出所需整除。

## 大素数

设 \(p>8N\)。只用前 \(5N\) 列，所有条目 p 整。若其模 p 行相关，则存在 \(\mathbb F_p\) 上次数小于 N 的非零多项式 E，使
\[
 EV=U+O(z^{6N}),\qquad \deg U<N.
\]
这是把行关系按反序写作 E。V 的系数用至 \(6N-1\) 次，在此范围模 p 有定义。求导并用 \(V'=1/z-1/L,\ L=-\log(1-z)\)，得到
\[
 L A=B+O(z^{6N+1}),\qquad A=E^2-z(U'E-UE'),\quad B=zE^2.
\]
A,B 次数分别至多 \(2N-2,2N-1\)，且 A 非零。再求导消去 L 得
\[
 A^2-(1-z)(B'A-BA')=O(z^{6N}).
\]
左侧次数小于 \(6N\)，所以 \((B/A)'=1/(1-z)\)。这与有理函数导数在 1 的留数为零矛盾，正特征下同样成立。因此前 \(5N\) 列模 p 满秩，且 \(p\nmid J_N\)。局部条件证毕。

## 端点和变号

[整格核验](verify_gamma_gregory_surject.py)检查 \(1\le N\le12\) 时最小列数依次为
\(1,3,5,6,8,10,10,14,16,18,20,22\)。程序以精确矩阵乘法核对了全部目标基向量。

给定整数 p 和正整数 q，令 \(G_i=\sum_{j=1}^i a_j\)。取整系数 R 使
\[
 I(t^iR)=-p+qG_i,\qquad 0\le i\le N,\qquad I(f)=\int f\,d\nu .
\]
由上文可取 \(\deg R=O(N)\)。令 \(P=q+(1-t)R\)，则
\[
 P(1)=q,\qquad I(t^iP)=0\quad(0\le i<N),\qquad
 I(P/(1-t))=q\gamma-p.
\]
如 \(N=1,\ q=21,\ p=12\) 时可取 \(R=-20-48t\)，此时 \(P=1-28t+48t^2\)，有两个内点变号。

正交性迫使至少 N 次变号。若恰有 N 次，令 S 为以所有变号点为根的首一 N 次多项式，则 \(PS\ge0\)，且
\[
 S(1)(q\gamma-p)=I(PS/(1-t))>0
\]
因为 \((S(1)-S(t))/(1-t)\) 的次数至多为 \(N-1\)。如果 \(q\gamma=p\)，P 一定至少有 \(N+1\) 次变号。

实际上在上述线性次数范围内，固定 p,q 而让 N 充分大时，必有至少 \(N+1\) 次变号，无需有理性假设。否则 \(I(PS/(1-t))\le|q\gamma-p|\)。另一方面 PS 的首项系数等于 P 的首项系数，按[整矩高度下界](gamma_gregory_hankelheight_zh.md)其绝对值至少为 \(\exp(N\log N-O(N))\)。在 \([1/4,3/4]\) 上由 Chebyshev 极值性质及 Markov 不等式，其绝对积分至少为 \(\exp(N\log N-O(N))\)，产生矛盾。
