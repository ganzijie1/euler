# 参数导数的实端取值

取[奇偶截断](gamma_quantum_mobius_firstjet_zh.md)中的 \(U_1\)，按[实端公式](gamma_quantum_mobius_real_zh.md)取上侧 Borel 积分的实部。令 \(x=1/(2z)>0\)，置
\[
 S(x)=\sum_{j\ge0}H_j\frac{(x/2)^{2j}}{j!^2},\qquad
 B_1(x)=\sum_{j\ge0}\frac{(2H_{2j+2}-H_{j+1})x^{2j+1}}{((2j+1)!!)^2}.
\]
有
\[
 \frac{(U_1)_{\rm R}(z)}x=B_1(x)+\frac{\pi}2 S(x)-\pi(\gamma+\log x)I(x).
\]
特别地 \(x=1\) 时没有对数修正。

## 分支点

由系数定义，
\[
 \mathcal B G_q(v)={}_2F_1((1-q)/2,(1-q)/2;1/2;4v^2)
 =(1-4v^2)^{q-1/2}{}_2F_1(q/2,q/2;1/2;4v^2).
\]
右边的超几何因子对 \(q\) 的一次导数在零点为零。故
\[
 \mathcal B U_1(v)=\frac{\log(1-4v^2)}{\sqrt{1-4v^2}} .
\]
在实轴 \(v>1/2\) 上取上侧延拓，根号为 \(-i\sqrt{4v^2-1}\)，对数虚部为 \(-\pi\)。实部为 \(\pi/\sqrt{4v^2-1}\)，所以
\[
 (U_1)_{\rm R}(z)/x
 =\int_0^{\pi/2} e^{-x\sin u}\log(\cos^2u)\,du+\pi K_0(x).
\]

## 零点展开

由 Beta 积分的导数，\(\sin^n u\) 加权的 \(\log(\cos^2u)\) 均值为 \(\psi(1/2)-\psi((n+2)/2)\)。偶数 \(n=2j\) 时为 \(-2\log2-H_j\)，奇数 \(n=2j+1\) 时为 \(-2H_{2j+2}+H_{j+1}\)。故积分是
\[
 B_1(x)-\pi\log2\, I(x)-\tfrac\pi2 S(x).
\]
用 \(K_0(x)=S(x)-(\gamma+\log(x/2))I(x)\) 即证。对 \(x=1/2,1,2,4\) 以 40 位工作精度独立比较积分与级数，回算 \(\gamma\) 的误差小于 \(2\cdot10^{-40}\)。

另外由 \(C=Bv-It,\ C'=I,\ E'=B\)，有
\[
 \theta(E-CB/I)=C^2/I^2,\qquad
 \gamma+\log(2x)=(DV)_{\rm R}(z)+\frac{C(x)}{I(x)}H'(x)+E(x)-\frac{C(x)B(x)}{I(x)}.
\]
第一式给出混合公式修正项的正积分。上述公式是实端等式，尚未证明它们在有限处保留。
