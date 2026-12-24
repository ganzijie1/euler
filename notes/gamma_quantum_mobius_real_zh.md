# 同一组阶乘级数在实端的两个常数

采用[四个形式级数](gamma_quantum_mobius_independence_zh.md)。在实端先对系数除以 \(n!\)，再沿正实轴取上侧延拓的实部，最后对 \(zt\) 代入并以 \(e^{-t}dt\) 积分。以下用下标 \({\rm R}\) 记这个取值，设 \(z>0,\ x=1/(2z)\)。定义
\[
 H(x)=\int_0^{\pi/2}\frac{1-e^{-x\sin u}}{\sin u}\,du,\qquad
 K(x)=\int_0^x H(y)\frac{dy}{y}.
\]
则有
\[
 \begin{aligned}
 (DV)_{\rm R}(z)&=\gamma-\log z-H(x),\\
 V_{\rm R}(z)&=-\tfrac12(\gamma-\log z)^2-\tfrac{\pi^2}{24}+K(x).
 \end{aligned}
\]

## 第一次积分

因 \(c_j/(2j)!=\binom{2j}j\)，\(U\) 的 Borel 变换为 \((1-4v^2)^{-1/2}\)。由 \(D^2V=U-1\)，对 \(DV\) 有
\[
 \mathcal B(DV)(v)=\log\frac{2}{1+\sqrt{1-4v^2}}.
\]
其上侧实部为 \(-\log v-{\bf1}_{2v<1}\operatorname{arcosh}(1/(2v))\)。代入积分并用 \(\int_0^\infty e^{-t}\log t\,dt=-\gamma\)，得到第一式，因为
\[
 \int_0^x e^{-t}\operatorname{arcosh}(x/t)\,dt
 =\int_0^x(1-e^{-t})\frac{x\,dt}{t\sqrt{x^2-t^2}}=H(x).
\]

## 第二次积分

对 \(v\ge1/2\)，有 \(\Re\mathcal B V(v)=C-\tfrac12\log^2v\)。常数由 \(v=1/2\) 决定。令 \(s=(1-\sqrt{1-4v^2})/(1+\sqrt{1-4v^2})\)，则 \(v=\sqrt s/(1+s)\)，所以
\[
 \mathcal B V(1/2)=
 \int_0^1\log(1+s)\left(\frac1{2s}-\frac1{1+s}\right)ds
 =\frac{\pi^2}{24}-\tfrac12\log^22 .
\]
故 \(C=\pi^2/24\)。在 \(0<v<1/2\) 时需额外加 \(\int_v^{1/2}\operatorname{arcosh}(1/(2w))\,dw/w\)。代入实端积分，由非负积分换序可知额外项为 \(K(x)\)。最后用 \(\int_0^\infty e^{-t}\log^2 t\,dt=\gamma^2+\pi^2/6\) 得第二式。

## 仍然缺少的比较

取 \(z=1\)，第一式给出 \(\gamma=(DV)_{\rm R}(1)+H(1/2)\)。第二式消去 \(\gamma^2\) 后得到
\[
 V_{\rm R}(1)+\tfrac12((DV)_{\rm R}(1)+H(1/2))^2
 =K(1/2)-\pi^2/24 .
\]
这里的 \(H,K\) 是额外的收敛积分。前篇的全局关系定理处理有限处同一形式级数的取值。它本身没有把实端等式传给有限处，也没有给 \(H(1/2),K(1/2)\) 指定兼容的有限处值。
