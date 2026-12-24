# 两端同时加入后能提取的正则奇异函数

取互异正代数数 \(\lambda_i\)。在正轴上记
\[
 V_i=E_1(\lambda_i t),\qquad F_i=\operatorname{Ein}(\lambda_i t),\qquad
 Z=F_1-V_1=\log t+\gamma+\log\lambda_1.
\]
令 \(k=\overline{\mathbb Q}(\log(\lambda_i/\lambda_1):i\ge2)\)，\(K\) 取[多尺度跳跃证明](gamma_ein_jumpfield_zh.md)中的无穷远局部域。设
\[
 \mathcal L=\overline{\mathbb Q}(t,e^{\lambda_i t},F_i,V_i:1\le i\le n).
\]
则
\[
 \mathcal L\cap K=k(t,Z),\qquad
 \mathcal L\cap\mathbb C=k .
\]

事实上两两取差给出 \(F_i-V_i-Z=\log(\lambda_i/\lambda_1)\)。若 \(E_j=e^{\eta_jt}\) 由指数群的整数基定义，便有 \(\mathcal L=k(t,Z)(E_j,V_i)\)。前文的代数独立性保证这个纯超越扩张与 \(K\) 的交集只有系数域 \(k(t,Z)\)。再由 \(\log t\) 在 \(\mathbb C(t)\) 上超越即得常数域。

## 线性方程的额外限制

在 \(\mathcal L\) 中，满足无穷远正则奇异的 \(\mathbb C(t)\) 系数齐次线性方程的所有元素恰为
\[
 k(t)[Z] .
\]
必要性用上式及绕行时 \(Z\) 的非零平移。若关于 \(Z\) 的既约分母非常数，则分支的极点集合在形式变量 \(Z\) 中无限，不能张成有限维复空间。充分性来自 \((t\partial_t)^{m+1}Z^m=0\) 和正则奇异系统对有理系数乘法与求和的封闭性。

## 特化的缺口

取 \(\lambda_1=1\)，在 \(t=1\) 正则的系数环上，评价 \(Z\mapsto\gamma\)。当 \(n=1\) 时，若只问有理系数仿射式 \(aZ+b\)，其特化核非零等价于 \(\gamma\in\mathbb Q\)。单值延拓 \(Z\mapsto Z+2\pi i\) 能否使这个核仍为零值，正是需要的算术结论。前面的域交只说明函数层面没有其他独立的正则奇异方向。

若允许增加函数 \(F_2=\operatorname{Ein}(t^2), V_2=E_1(t^2)\)，则 \(2(F_1-V_1)-(F_2-V_2)=\gamma\) 在函数域内已经是常数。此时绕行对它作用平凡。因而把不同幂次引进来不能靠这一次解析延拓移动该常数。
