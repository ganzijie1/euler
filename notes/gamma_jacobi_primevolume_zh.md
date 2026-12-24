# 同余非零所需的最小长度与超平面体积

使用[素数阶相邻列](gamma_jacobi_primeframe_zh.md)。在 \(\mathbb Z^{p-2h}\) 中令 \(\Lambda\) 为精确消对数且 \(A\) 为整数的格，\(E\) 为实张成空间，\(d=\dim E\)。令 \(\chi=A\bmod p\)，模秩定理说明 \(\chi\) 满射。定义
\[
 R=\min_{\chi(z)\ne0,\ z\in\Lambda}\|z\|_2,
 \qquad
 D=\min_H\frac{\operatorname{covol}(\Lambda\cap H)}
                    {\operatorname{covol}(\Lambda)}.
\]
其中 \(H\) 遍历 \(E\) 中相对 \(\Lambda\) 有理的线性超平面，要求 \(\Lambda\cap H\subseteq\ker\chi\)，各体积在各自实张成空间内计算。则
\[
 1\le RD\le 4pd.
\]
因此若无穷多次 \(D\ge e^{-0.49p}\)，则欧拉常数无理。

## 证明

有理超平面是本原对偶向量 \(v\in\Lambda^*\) 的核，体积比是 \(\|v\|\)，由沿法向相邻两层的间距 \(1/\|v\|\) 即得。因 \(v\) 本原，其核模 \(p\) 的像恰为余维一，故所需条件等价于 \(v\bmod p\) 是 \(\chi\) 的非零倍数。任意这样的 \(v\) 在 \(\chi(z)\ne0\) 时有 \(|v(z)|\ge1\)，得下界。

令 \(a\in\Lambda^*\) 代表 \(A\)，\(\delta=\operatorname{dist}(a/p,\Lambda^*)\)。把最短的 \(a-pu\) 除去公因子后仍为合格的本原向量，故 \(D\le p\delta\)。由[高斯和论证](gamma_jacobi_log_zh.md)得 \(R\delta\le4d\)。最后 \(4pd e^{0.49p}=o(\binom ph)\)，由[混合方向界](gamma_jacobi_primeshort_zh.md)得结论。

## 哪些超平面可能达到最小值

记 \(\Lambda_0=\Lambda\cap\ker S\cap\ker A\)。若 \(H\) 不包含 \(\Lambda_0\)，则 \(v\) 在 \(\Lambda_0\) 上非零且取值均为 \(p\) 的倍数。设 \(L_0\) 为 \(\Lambda_0\) 最后一个逐次极小值，则
\[
 \|v\|\ge p/L_0 .
\]
若 \(H\) 包含 \(\Lambda_0\)，则 \(v\) 来自二维输出格的对偶，具体为 \(v=x S/p+y A\)，要求在输出格上取整数，且 \(x\equiv0,\ y\not\equiv0\bmod p\)。这里 \(x,y\) 的分母与 \(p\) 互素，由输出模 \(p\) 满射可知。算出二维格的短对偶方向只控制第二种情形。要在第一种情形获得同一强度的下界，仍需估计 \(L_0\) 或直接控制限制向量。
