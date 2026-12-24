# 双重节点两尺度分数的统一分母下界

令 \(k\) 为正整数，\(x=2^k\)，[变分近似](gamma_bessel_green_zh.md)中每个节点 \(1,\ldots,n\) 重复两次。定义
\[
 Q_{n,k}=(k+1)L_n(x^2)-kL_n(4x^2)=a/q
\]
为既约分数。存在绝对常数 \(c>0\)，使充分大 \(k\) 下对所有 \(n\ge3x\) 有
\[
 \log q\ge c x\log x .
\]
结合[统一实数误差](gamma_bessel_beta_zh.md)，有 \(q(Q_{n,k}-\gamma)\to+\infty\)，对上述下标一致。只依赖这一族有理数的约分分母乘误差趋零的证明方案因此无法成立。

## 两个范围

当 \(3x\le n\le x^{21}\)，由[2 进行列式](gamma_bessel_roots_zh.md)和[阶乘归一化](gamma_bessel_factorial_zh.md)直接得到。

当 \(n>x^{21}\)，沿用阶乘归一化证明中的微分系统与行列式，改取 \(m=x^{20}\)。设 \(0<\delta<1/2\) 为稍后固定的小常数。仍取 \(L=\lfloor(d-\delta)m\rfloor\)。由同一秩论证，可取非零整数行列式 \(J\)，首行 \(B(x)\) 与 \(qG-aF\) 对应，其余 \(d-1\) 行为 \(R_j(x)\)，\(j\le\delta m+O(1)\)。

记 \(A_*=m\log m\)，且 \(\log x=(\log m)/20\)。以下常数 \(C\) 可取仅依赖固定系统的值。由递推中每步的代价 \(O(m+x^D)\)，有
\[
 \log\|R_j(x)\|_\infty\le(1+C\delta)A_*+O_\delta(m).
\]
由 \(\partial^j S\) 至少从第 \(L\) 阶开始，且 \(S=pY\) 的第 \(l\) 个导数在零点绝对值至多 \(e^{O_\delta(m+l)}\)，有
\[
 |R_j(x)Y(x)|\le m!e^{O_\delta(m)}
 \sum_{l\ge L}\frac{l^j(C_1x)^l}{l!}.
\]
其中 \(C_1\) 固定。相邻比至多 \(e^{j/L}C_1x/(L+1)=o(1)\)，由 Stirling 公式得
\[
 \log|R_j(x)Y(x)|\le
 (1-19d/20+C\delta)A_*+O_\delta(m).
\]
对数估计在取值为零时按负无穷解释。

## 沿实数解列展开

由[正积分](gamma_bessel_beta_zh.md)，
\[
 |B(x)Y(x)|\ll q F(x) k x^2 c_n(2x)^2,\quad
 c_n(2x)=(2x)^{2n}(n!)^2/((2n)!)^2.
\]
因 \(F(x)\le e^{6x}\) 且 \(c_n(2x)\le(2x/n)^{2n}\)，上界至多为 \(q\exp(-x^{21})\) 对充分大 \(k\) 成立。选取 \(Y_i(x)\) 实绝对值最大的分量，用 \(Y(x)\) 替换单位矩阵第 \(i\) 列，右乘到行列式。由于 \(F(x)\ge1\) 且 \(V=TY\)，有 \(|Y_i(x)|\gg x^{-\deg T}\)。沿该列展开，来自首行的项至多为 \(q\exp(-x^{21}+O_\delta(A_*))\)。其余每项绝对值至多
\[
 q\exp\left((d/20-1+C'\delta)A_*+O_\delta(m)\right).
\]
这里使用了首行系数界 \(O(q(k+1)x^{\deg T})\) 及 \(d-2\) 个普通递推行的系数界。由于 \(d\le16\)，固定充分小的 \(\delta\) 后，指数主项系数小于 \(-1/10\)。由非零整数 \(|J|\ge1\) 得 \(\log q\gg m\log m\)，完成剩余范围。

这是对特定近似的限制。它没有给出 \(\gamma\) 自身有理或无理的判定。
