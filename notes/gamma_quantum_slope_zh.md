# 局部一阶项的归一化

对 \(p\ge7\)，令 \(D,L,G\) 为[局部微分域](gamma_quantum_diffgerm_zh.md)中的函数。记
\[
 K_p=\frac{p^2}{6}\sum_{j=1}^{p-1}\frac1{j^2}.
\]
则在闭单位圆盘的整系数收敛幂级数环内有
\[
 L(x)\equiv G(x)-1\equiv K_p(x^3-x)\pmod{p^4},\qquad K_p\in p^3\mathbb Z_p .
\]
特别是 \(G'(0)\equiv-K_p\bmod p^4\)。

设 \(S_j=\sum_{a=1}^{p-1}a^{-j}\)。模 p 有 \(S_2=S_3=0\)，且由 \(a\mapsto p-a\) 得 \(2S_1\equiv-pS_2\bmod p^3\)。在[幂和展开](gamma_quantum_singleray_zh.md)中第 \(\nu\ge4\) 项系数的赋值下界是
\(\nu-v_p(\nu)-\lfloor\log_p(\nu+1)\rfloor\ge4\)。第三项因 \(S_3\in p\mathbb Z_p\) 也消失。故
\[
 D(x)\equiv pS_1\frac{x(x-1)}2
 -\frac{p^2S_2}2\frac{x(x-1)(2x-1)}6
 \equiv-K_p(x^3-x)\pmod{p^4}.
\]
由 \(L(x)=-\sum_{j\ge0}D(p^jx)\) 即得结论。

## 一个能固定一阶项的附加条件

在所有与 G 有相同平衡商且常数项为 1 的局部解析芽中，只须保持
\[
 L(p)-L(1)=0
\]
即可唯一确定 L，这里要求对数级数在闭单位圆盘收敛。事实上 \(D(1)=0\)，所以原 L 满足条件。两种对数之差 M 满足 \(M(2x)=2M(x)\)，比较幂级数即有 \(M(x)=cx\)，代入即得 \(c=0\)。

实端的 \(\log\Gamma(1+x)\) 则有 \(\log\Gamma(1+p)-\log\Gamma(2)=\log(p!)\)。即使改用同样的归一化，实端一阶项也变成
\(-\gamma-\log(p!)/(p-1)\)。所以要比较规范化的两端斜率，必须同时处理这项素数对数。
