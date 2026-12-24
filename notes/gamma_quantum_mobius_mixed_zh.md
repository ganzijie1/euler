# 消去圆周率后的混合取值

取[实端公式](gamma_quantum_mobius_real_zh.md)及[七元组](gamma_quantum_mobius_evenodd_zh.md)，以下未标明的整函数都取在 \(x=1/2\)。写
\[
 W=2U_{\rm R}(1),\quad J=(DV)_{\rm R}(1),\quad \mathcal V=V_{\rm R}(1).
\]
有 \(W=H'(1/2)\)，由 \(\mathcal BU(v)=(1-4v^2)^{-1/2}\) 在正半轴的实部直接换元得到。于是
\[
 W=\pi I/2+B,\qquad J=\gamma-\pi C/2-E,\qquad
 \mathcal V=-\gamma^2/2-\pi^2/24+\pi M/2+N .
\]
因 \(I>0\)，定义
\[
 T=(W-B)/I,\qquad G=J+E+CT.
\]
精确地 \(T=\pi/2,\ G=\gamma\)，特别是
\[
 \boxed{IJ+CW+IE-CB=\gamma I}.
\]
这使无理性等价于对每个 \(r\in\mathbb Q\)，混合线性形式 \(IJ+CW+(E-r)I-CB\) 非零。系数仅含有理系数的 E 函数在 \(1/2\) 的值。

## 为什么再加入二次项仍不够

精确等式
\[
 \mathcal V+\tfrac12G^2+\tfrac16T^2-MT-N=0
\]
无须假设 \(\gamma\) 有理。将 \(G\) 换成任意有理数 \(r\) 后，左边就是 \((r^2-\gamma^2)/2\)。因此直接消元只能重复原来的检验。特别地，若 \(K_0=\overline{\mathbb Q}(I,v,B,t,E,M,N)\)，则
\[
 K_0(W,J,\mathcal V)=K_0(\pi,\gamma).
\]
这里存在一个明确的非平凡混合关系，故不能笼统假设这三个实端值在 \(K_0\) 上代数独立。

## 一个可验证的无条件下界

把 \(P=\theta W\) 也取在 \(1/2\)，这里导数按 \(W(x)=H'(x)\) 计算。由 \(v,t,I,B,E,M,N\) 七个值的独立性及
\[
 B=W-\pi I/2,\quad t=P-\pi v/2,\quad
 E=\gamma-J-\pi(Bv-It)/2,\quad
 N=\mathcal V+\gamma^2/2+\pi^2/24-\pi M/2
\]
可知
\[
 \operatorname{trdeg}_{\overline{\mathbb Q}(\pi,\gamma)}
 \overline{\mathbb Q}(\pi,\gamma,W,P,J,\mathcal V)
 \ge4-\operatorname{trdeg}_{\overline{\mathbb Q}}\overline{\mathbb Q}(\pi,\gamma).
\]
因为右边四个取值加上 \(I,v,M\) 可以恢复原七元组。特别地，至少有两个实端值代数独立。若 \(\gamma\) 为代数数，则至少有三个。这里仍不能确定究竟是哪几个。
