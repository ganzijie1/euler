# 消去对数后的两尺度截断

设 \(y=2^k,\ x=y^2\)，两个截断阶数 \(m_1,m_2\) 在 \([10y,Cy]\) 中，C 固定，\(m=\min(m_1,m_2)\)。定义
\[
 T=(k+1)r_{m_1}(x)-k r_{m_2}(4x),
 \qquad r_j=S_j/I_j .
\]
由以下推导有
\[
 T-\gamma\sim(k+1)\pi e^{-4y},\qquad
 \log\operatorname{den}(T)\ge(1/4-o(1))m\log m.
\]
从而对这组截断，\(\operatorname{den}(T)|T-\gamma|\to\infty\)。

## 实端误差

由[积分公式](gamma_cm_dickmanharmonicrec_zh.md)，
\[
 S(y^2)/I(y^2)-\log y-\gamma
 =\int_y^\infty\frac{dt}{t I(t^2)^2}.
\]
从 \(I(t^2)=\pi^{-1}\int_0^\pi e^{2t\cos u}\,du\) 在零点作高斯缩放得 \(I(t^2)\sim e^{2t}/\sqrt{4\pi t}\)，故积分渐近于 \(\pi e^{-4y}\)。两尺度的对数抵消。截断尾在两处都至多为
\(O((1+\log m)(2ey/m)^{2m})=o(e^{-4y})\)，这里使用 \(m\ge10y\) 及相邻项几何衰减。

## 八维系统

取[两尺度记号](gamma_cm_dickmanbesseltensor_zh.md)，仅保留
\[
 U=U_1\otimes U_4,\qquad
 W=(k+1)V_1\otimes U_4-kU_1\otimes V_4.
\]
八坐标线性独立，因为它们是十二个独立坐标的满行秩线性组合。方程
\[
 \theta U=BU,\quad \theta W=BW+U/2,\quad
 B=B_1\otimes 1+1\otimes B_4
\]
与 k 无关。此处 1 代表二阶单位矩阵。系数高度估计中仅新增 \(O(\log(k+1))\) 的对数代价。采用[共同高度证明](gamma_cm_dickmanbesseljointheight_zh.md)，取 \(r=8,\ N=\lfloor m/8\rfloor\)，若 \(T=a/q\) 为既约分数，则最后一行只需在 U、W 各自的首坐标取 \(-a,q\)。这给出
\(\log\max(|a|,q)\ge(2/8-o(1))m\log m\)。由实端收敛即得分母下界。

这个结论只排除依靠上述直接截断和约分使线性形式趋于零的方案。它不涉及额外的加速变换，也没有判断 \(\gamma\) 本身的有理性。
