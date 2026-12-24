# 零点奇项的比较恰差一个留数

设 \(R\in\mathbb Q(t)\) 在正实轴上无极点，允许在 0 有极点。记
\[
 \rho=\operatorname{res}_{t=0} e^{-t}R(t)\,dt,\quad
 B_N=(N-1)![t^{N-1}]e^{-t}R(t),\quad
 C_p=\lim_{s\to\infty}(B_{p^s}+\rho/p^s).
\]
极限按 p 进取。对充分大素数它总是存在。若 \(C_p=c\in\mathbb Q\) 对所有充分大素数成立，则
\[
 \operatorname{FP}_{\epsilon\downarrow0}\int_\epsilon^\infty e^{-t}R(t)dt
 =c-\rho\gamma .
\]
这里 FP 指扣去负次幂及对数后的常数项。

## 证明

将 R 分成零点正则部分和主部。正则部分由[素数幂阶公式](gamma_cm_dickmanprimejets_zh.md)得 \(C_p=J_p\)。对 \(R=t^{-k},\ k\ge1\) 直接算得 \(\rho=(-1)^{k-1}/(k-1)!\)。对奇数 N 有
\[
 B_N=-\frac{\rho}{N}\prod_{j=1}^{k-1}(1+N/j)^{-1}.
\]
所以 \(C_p=\rho H_{k-1}\)。实端的 \(k=1\) 由 \(E_1(\epsilon)=-\gamma-\log\epsilon+\operatorname{Ein}(\epsilon)\) 得到。对 k 大于 1 分部积分
\[
 I_k(\epsilon)=\frac{e^{-\epsilon}\epsilon^{1-k}-I_{k-1}(\epsilon)}{k-1}
\]
给出有限部为 \(\rho(H_{k-1}-\gamma)\)。主部的 \(C_p\) 已经是共同有理数，因此正则部分也满足这个假设。由[共同阶乘和定理](gamma_cm_dickmanadelic_zh.md)，正则部分的实积分等于它的共同有限处数值。合并即得结论。

## 对目标的意义

在这些共同取值的有理函数上，有限处数据可用有理数对 \((c,\rho)\) 表示，实数有限部为 \(c-\rho\gamma\)。两个向量都能独立实现，分别取 \(R=1,1/t\)。所以这条二维有理空间到实数的线性映射单射，恰好等价于 \(\gamma\) 无理。

若额外要求一个实端零关系在操作 \((c,\rho)\mapsto(\rho,0)\) 下仍成立，就会排除所有非零关系。这与[原来要下降到边界的方向](gamma_cm_dec19_boundary_zh.md)相同。上面的局部计算只构造出了操作，尚未证明它保持实端的零关系。
