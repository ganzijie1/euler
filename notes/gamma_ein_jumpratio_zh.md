# 等比端点的一侧逼近和精确误差

取[等比差分](gamma_ein_jumpdifferences_zh.md)中的 \(B_h,C_h,L=\log2\)。对 \(h\ge2\) 令 \(R_h=B_h(F)/C_{h-1}(F)\)。则 \(R_h>\gamma\)，且若 \(w>0\) 满足 \(we^w=h\)，则
\[
 R_h-\gamma\sim
 \frac{h}{2L^{h-1}\sqrt{1+w}}
 \left(\frac{ew}{h}\right)^h e^{-h/w}.
\]
这些 \(R_h\) 是超越数，并在 \(\overline{\mathbb Q}(e)\) 上联合代数独立，因为各分子分母是[独立的有限端点线性式](gamma_ein_jumpdifferences_zh.md)。它们本身不提供有理分母。

## 立方体积分

记 \(\phi(x)=e^{-e^x}\)，置
\[
 I_h=\int_{[0,L]^h}\phi(\sum t_i)\,dt,\qquad
 J_h=\int_{[0,L]^{h-1}\times[0,\infty)}\phi(\sum t_i)\,dt .
\]
对 \(V_h(e^x)\) 求 \(h-1\) 阶导数得到 \(V_1(e^x)=\int_x^\infty\phi(u)\,du\)，再求一次得 \(-\phi(x)\)。把每次步长 \(L\) 的差写成导数积分，得
\[
 C_h(F)=L^h-I_h>0,\qquad
 B_h(F)=\gamma L^{h-1}+J_h+(h-1)I_h/2 .
\]
因而误差的精确分子为 \(J_h+(h-1)I_h/2+\gamma I_{h-1}\)。

## 去掉上界并估计

记 \(K_h=\int_0^\infty x^{h-1}\phi(x)\,dx/(h-1)!\)，即所有坐标都允许到无穷远的积分。由单纯形截面公式，\(I_h\le J_h\le K_h\)。固定总和 \(x\le2w\) 时，被删去的截面比例至多 \(h\exp(-(h-1)L/(2w))=o(1)\)。

在 \(K_h\) 中代入 \(x=we^u\)，剔除 \(w^h e^{-h/w}/(h-1)!\) 后的积分指数为
\[
 f(u)=hu-\exp(we^u)+h/w.
\]
唯一最大点为 0，\(f(0)=0,\ f''(0)=-h(1+w)\)。取 \(|u|\le r=h^{-2/5}/\sqrt{1+w}\)，三阶导数为 \(O(h(1+w)^2)\)，乘以 \(r^3\) 得 \(o(1)\)。由于全轴严格凹，外部两条切线控制的积分为 \(O(e^{-c h^{1/5}}/(h(1+w)r))\)。故 \(x>2w\) 的贡献可略，且
\[
 I_h\sim J_h\sim K_h\sim
 \frac{(ew/h)^h e^{-h/w}}{\sqrt{1+w}} .
\]
由相同的集中估计，\(K_h/K_{h-1}\sim w/h\)（用 \(h-1\) 的分布取 \(x\) 的均值，两尾可由同一切线乘 \(e^u\) 控制）。从而 \(I_{h-1}=o(hI_h)\)，得到所述公式。
