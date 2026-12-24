# 素数长度下超过 \(2^{-p}\) 的修正精度

存在正常数 \(c\)，使相对下密度为正的素数长度 \(p\) 允许消去对数且 \(L=0\) 的整数多项式，满足
\[
 2^{-p}e^{-p/10}\le |S_p|\le \|H_p\|_\infty
 \le 2^{-p}e^{-cp},\qquad H_p=t^{p-2}C(1-1/t).
\]
还可指定任意 \(\epsilon>0\)，取依赖于 \(\epsilon\) 的 \(c>0\)，使所占相对下密度至少为 \(1-\epsilon\)。

## 缩短出现的素数列表

固定充分小的 \(\beta>0\)，令 \(N\to\infty\)。取 \(b\) 为最接近 \(\beta N\) 的偶数，
\(m=\lceil A\beta N/\log N\rceil,\ a=\lfloor(N-3-m-b)/2\rfloor\)，其中 \(A\) 为稍后选定的绝对常数。设
\[
 V(t)=[t(1-t)]^a(2t-1)^b,\qquad
 H_N(t)=V(t)R(t),\quad \deg R\le m .
\]
由 \(t=1/(1-X)\) 变回 \(C\)，可见它含因子 \(X^a\)，次数至多 \(N-2-a\)，且 \(C(1)=0\)。其余因子来自 \((1+X)^b\) 和 \(1-X\) 的至多 \(m+2\) 次幂。系数对 \(R\) 各坐标的绝对值放大至多 \(2^{b+m+2}\)。

可能涉及的素数只有在 \(N/2\pm\beta N\) 内有倍数的那些。小于 \(\beta N\) 的直接计数，其余仅需考虑倍数指标 \(h\le1/\beta\)。由固定比例区间的素数定理，每个 \(h\) 对应 \(O(\beta N/(h\log N))\) 个素数。总行数至多 \(C_0\beta\log(1/\beta) N/\log N\)，\(C_0\) 为绝对常数。

令 \(\delta=\beta\log(1/\beta)/10\)。对 \(R\) 的系数取 \(0,\ldots,\lfloor e^{\delta N}\rfloor\)。每行的可能输出数对数至多 \(\delta N+O(\beta N)\)。因而只要 \(A>C_1\log(1/\beta)\)，盒中即有两点给出相同输出。以下取 \(A=2C_1\log(1/\beta)\)，其中 \(C_1\) 为充分大的绝对常数。相减得到非零整数 \(R\)，使 \(C\) 精确消去对数。

## 整段范数

取 \(0\le j\le J=\lfloor\sqrt\beta N\rfloor\)，记 \(M=N+j,\ u=|2t-1|\)。则
\[
 2^M|H_M(t)|
 \le 2^{N-2a}(m+1)e^{\delta N}
       (1-u^2)^a u^b(1+u)^j .
\]
在对数中，\(-au^2/2+ju\le j^2/(2a)=O(\beta N)\)，其余部分
\(-au^2/2+b\log u\) 的最大值为 \(-\beta N\log(1/\beta)/2+O(\beta N)+o(N)\)。故 \(\|H_M\|_\infty\le2^{-M}e^{-cM}\)，例如取 \(c=\beta\log(1/\beta)/5\)，并使 \(\beta\) 充分小。

## 例外长度

用[变号与稀疏多项式](gamma_cm_gregorydensity_zh.md)的证明，将 \(W^{2k}\) 换成 \(V\)。取 \(I\) 为 \(\sqrt\beta\le 2t-1\le 2\sqrt\beta\) 的区间。其上
\[
 V(t)\ge2^{-N}e^{-O(\beta\log(1/\beta)N)},\quad
 \log(\max I/\min I)=O(\sqrt\beta).
\]
对 \(U\) 与 \(R\) 用同一 Lagrange 估计。因次数都不超过 \(J\)，区间长度为 \(\sqrt\beta/2\)，两者的绝对值均至少为
\(\exp(-C_2\sqrt\beta\log(1/\beta)N)\)，各自例外长度小于 \(|I|/8\)。代入前文单调区间估计，在最小的 \(m+1\) 个截断值中至少有一个达到
\(2^{-N}\exp(-C_3\sqrt\beta\log(1/\beta)N)\)。
取 \(\beta\) 充分小即得所需下界，至多例外 \(m\) 个长度。

按固定比例区间的素数定理，该段有 \((1+o(1))\sqrt\beta N/\log N\) 个素数，故例外比例为 \(O(\sqrt\beta\log(1/\beta))\)。将区间首尾相接得到所述下密度，最后一个未完区间可用整段例外数控制。这里所有素数长度都满足 \(c_p=0\)，由[素数同余](gamma_cm_gregoryprime_zh.md)可知 \(v_p(S_p)\ge1\)，但其他素数处的分母仍未控制。
