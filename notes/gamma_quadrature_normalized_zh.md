# 归一化 Gamma 函数的常数域

令
\[
 N(z)=e^{\gamma z}\Gamma(z),\qquad
 K_0=\overline{\mathbb Q}(\pi,\log p\mid p\text{ 为素数}),\qquad
 C=\sqrt{2\pi e^\gamma}.
\]
所有正实数的根均取正值。令 \(\mathcal N\) 为在 \(\overline{\mathbb Q}(z)\) 上由所有 \(N(az+b)\) 生成的微分域，其中 \(a,b\in\mathbb Q,\ a\ne0\)。只允许有限次四则运算和求导，不允许在常数点取值。则
\[
 \mathcal N\cap\mathbb C=K_0(C).
\]

## 常数的提取

由 \(N(z+1)/(zN(z))=e^\gamma\) 得到指数值。乘法公式给出
\[
 D_m(z)=\frac{N(mz)}{\prod_{k=0}^{m-1}N(z+k/m)}
       =C^{1-m}m^{mz-1/2}.
\]
于是 \(D_2(z)^2/D_2(2z)=1/(\sqrt2 C)\)，且 \(D_m'/D_m=m\log m\)。由 \(C^2/(2e^\gamma)=\pi\) 得到 \(\pi\)。故 \(K_0(C)\) 包含在常数域内。

## 上界

对所用的有限多个有理斜率换元使之成为整数。用
\[
 N(u)N(1-u)=\pi e^\gamma/\sin(\pi u),\qquad N'(u)/N(u)=f(u)
\]
及乘法、移位公式整理。以 \(t\) 为新变量，所有表达式属于
\[
 K_0(C)(t)(e^{\pi it},p^t,N(t+\alpha),f^{(j)}(t+\alpha)).
\]
其中 \(\alpha\) 为模 1 不同的有理数，所用变量只有有限个。

沿用[平移差分证明](gamma_quadrature_shiftfield_zh.md)。在 \(t\mapsto t+2\) 下，\(N(t+\alpha)\) 的乘法因子比原证明多出 \(e^{2\gamma}\)。对各条极点轨道求阶数和仍首先强制各 \(N\) 的相对幂次为零。于是这个新常数完全消去，余下素数幂的比较与原来相同。故所列变量在 \(\mathbb C(t)\) 上代数无关。比较分子分母对应的非零系数，得到常数域上界。

## 与 Schanuel 命题的联系

在 Schanuel 命题成立并且 \(\gamma\) 是代数数的假设下，\(e^\gamma\) 在 \(K_0\) 上超越。确实，先对 \(i\pi\) 和任意有限组素数的实对数用该命题。由素分解与实虚部分解，它们在有理数上独立，指数都为代数数，故它们代数独立。再加入非零代数数 \(\gamma\) 后仍有理线性独立，第二次应用即得所述结论。

此时 \(C\) 也在 \(K_0\) 上超越，故 \(K_0\) 在 \(K_0(C)\) 中相对代数闭。特别地 \(\sqrt{\pi}\notin\mathcal N\)，因为在上述代数独立性下，\(\pi\) 在 \(K_0\) 中不是平方。于是若能在规定运算内独立构造 \(\sqrt{\pi}\)，就可在 Schanuel 命题下推出 \(\gamma\) 超越。这里的运算范围是实质限制，不能将特殊点取值直接当成域运算。
