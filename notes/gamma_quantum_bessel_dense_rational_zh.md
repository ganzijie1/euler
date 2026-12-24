# 把有理尺度上的例外压缩到 1

记 \(h_j=H_j-1/(2j)\)。取 \(D\ge1,\ M\ge 12D+30\)。在任意满足
\[
 \sum w_j=b\ne0,\qquad \sum w_j\log j=0,\qquad
 \sum w_j h_j=a,\qquad \sum w_j j^{-r}=c_r\quad(1\le r\le D)
\]
的有理权重 \(w_1,\dots,w_M\) 上，可通过加整数向量保留以上全部等式，并使[伸缩函数](gamma_quantum_bessel_dense_scale_zh.md)满足
\[
 E(s)-E(1)\ \text{在所有正有理数 }s\ne1\text{ 处超越}.
\]
本节使用 [OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 中的不等式对代数数对数的推论。具体地，对代数数的任意有限组对数，选出其有理线性基。由该不等式，基元素代数独立。这里实际只需要 Baker 对数线性形式定理的定性版本。

## 对数的赋值

写 \(s=u/v>0\) 既约，\(\xi=e^{2\pi i/v}\)。对正整数 \(m\) 有
\[
 \psi(m/v)+\gamma=-\log v+\sum_{k=1}^{v-1}\xi^{-km}\log(1-\xi^k)+\text{有理数}.
\]
先用递推把 \(m\) 移到 \(1,\ldots,v\)。再把 \(-\log(1-r\xi^k)\) 展成级数，对 \(k=0,\ldots,v-1\) 作离散 Fourier 求和，令 \(r\uparrow1\) 并减去 \(m=v\) 的式子即得。于是忽略有理项，
\[
 E(s)-E(1)=b\log u-\sum_{k=1}^{v-1}\sum_j w_j\xi^{-kuj}\log(1-\xi^k).
\]
若左侧为代数数，则右边对数部分中，将每个 \(\log x\) 换成任意延拓到数域的 \(v_p(x)\) 后为零。理由是有理线性关系经指数化会给出乘法关系，故赋值保持所有这些关系，而对数的有理线性基连同 1 在代数数上仍线性独立。

若 \(p\mid u\)，则 \(p\nmid v\)，各 \(1-\xi^k\) 都是该处单位，得到矛盾。故只能 \(u=1\)。若 \(p^e\parallel v\)，只有阶为 \(p^l,\ 1\le l\le e\) 的单位根产生贡献，每项赋值为 \(1/\varphi(p^l)\)，由分圆多项式在 1 的值及单位根共轭的等赋值得到。对这些单位根求和给出必要条件
\[
 \sum_j w_j T_{p,e}(j)=0,\qquad
 T_{p,e}(j)=\min(v_p(j),e)-\frac{\mathbf1_{v_p(j)<e}}{p-1}.
\]
事实上归一化的原始 \(p^l\) 次单位根和在 \(v_p(j)\ge l,\ v_p(j)=l-1,\ v_p(j)<l-1\) 时依次为 \(1,-1/(p-1),0\)。

若 \(p^e>M\)，加权和为 \(-b/(p-1)\)，用到对数约束。若 \(p^2>M\) 且 \(e=1\)，则 \(T_{p,1}\) 是 \(v_p\) 的仿射函数，同样不可能为零。因此只余有限多个 \(p^2\le M,\ p^e\le M\)。

## 在约束的核中排除有限多个超平面

每个余下的 \(T_{p,e}\) 都不在约束的有理行空间内。否则
\[
 T_{p,e}(j)=A+B h_j+\sum_{r=1}^D C_r j^{-r}+\sum_{l\le M,\ l\text{ 素}}\lambda_l v_l(j).
\]
取 \(q\in\{2,3\}\) 异于 \(p\)，将 \(j\) 与 \(qj\) 两式作差。左侧为零，右侧由常数、\(B(h_{qj}-h_j)\) 和倒数幂组成。再对 \(j\) 作一次前向差分。由[有理差分公式](gamma_quantum_bessel_dense_unit_zh.md)，所得有理函数的分母整除
\[
 j^D(j+1)^D\prod_{l=1}^{q-1}(qj+l),
\]
分子次数至多 \(2D+q-2\)。至少有 \(\lfloor M/q\rfloor-1\) 个正整数零点，故恒为零。看 \(-1/q\) 处留数得 \(B=0\)，再看 0 处各负次幂得 \(C_r=0\)。但在 \(1,p,\ldots,p^{\lfloor\log_p M\rfloor}\) 上，\(T_{p,e}\) 不可能是赋值的仿射函数。若 \(e=1\) 比较 \(0,1,2\) 三个赋值，若 \(e\ge2\) 比较 \(0,1,e\) 即可。

因此可选一个有理核向量，使所有这些有限个行在其上均非零。清分母后加上此整数向量的适当整数倍，就同时避开全部例外。此处未控制加入向量的高度。

若 \(E(1)=0\)，结论允许它是唯一的正有理零点。整个调整过程始终保持 \(E(1)=b\gamma-a\)。
