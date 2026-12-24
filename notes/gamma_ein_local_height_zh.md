# 边界 Taylor 条件单独需要的高度

令 \(R=X^{0.002}\)，\(M=\lceil R\rceil,\ D=\lceil R^{34}\rceil\)，固定实数 \(0<|\delta|<0.6\) 及 \(K>0\)。对满足
\[
 A\in\mathbb Z[Z],\quad \deg A\le D,\quad A(0)\ne0,\quad
 |[u^j]A(\delta+u)|\le e^{-KD}\quad(0\le j<M)
\]
的多项式，最小对数高度的量级为 \(\Theta_{\delta,K}(M)\)。

下界由[多圆盘证明](gamma_ein_repeated_value_zh.md)的一维版本得到。若有子列 \(\log H=o(M)\)，则在以 \(\delta\) 为中心、半径 \(1/8\) 的圆盘内有 \(e^{-cM}\) 的上界。沿单位圆盘内的固定圆盘链传到 0，与 \(A(0)\) 为非零整数矛盾。

上界取 \(K'=K+|\log|\delta||+2\)，令 \(H=\lceil\exp((K'+2)M)\rceil\)。用 \(0,\ldots,H\) 作系数构造次数至多 \(D\) 的多项式。记录首 \(M\) 个归一化 Taylor 系数所在的长度 \(e^{-K'D}\) 的网格。每个系数至多为 \(H(D+1)^{M+1}\)。全部网格数的对数至多
\[
 M(K'D+\log H+O(M\log D))=(K'+o(1))MD.
\]
候选数的对数至少为 \((K'+2)MD\)。取同格两式之差 \(B\ne0\)，再令 \(A=B/Z^j\) 使 \(A(0)\ne0\)。在 \(\delta\) 处除去 \(Z^j\) 的前 \(M\) 项损失至多
\[
 \exp(D|\log|\delta||+O_\delta(M\log D)),
\]
由负二项式展开即得。这给所需的多项式。

在 \(\delta=0\) 时第零项的要求立刻与 \(A(0)\ne0\) 矛盾。取 \(\delta=\gamma-r\) 时，这说明仅就有限 Taylor 条件而言，\(O(R)\) 的对数高度已经能区分相等与不相等。取 \(A(Y_{11})\) 也满足相应的多变量局部条件。这个构造用到了待区分的中心，并未给出所需的原点高消失阶。
