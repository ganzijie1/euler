# 高阶导数的整数值代价

沿用[平移算子](gamma_orbit_harmonic_derivative_zh.md)。令 \(C(n,b)\) 是使得
\[
 C(n,b)D^bW(E)I_n\subset I_{n-b}
\]
的最小正整数。对 \(1\le b\le\sqrt n,\ p_r\le n/b\) 有
\[
 \log C(n,b)=n\log b+O(n).
\]
因此，前篇逐次清分母给出的 \(O(bn)\) 可以改进。对增长的 \(b\)，该格上的代价仍超过任意固定指数 \(e^{cn}\)。

## 上界

由二项式基的生成函数，\(C(n,b)\) 正好是
\[
 [x^j]W(1+x)\log^b(1+x),\quad b\le j\le n
\]
的最小正公分母。必要性由在零处取值得到，充分性由再乘 \((1+x)^T\) 得到。每个乘积分母由 \(b\) 个正整数 \(l_i\) 相乘得到，其中 \(\sum l_i\le n\)。由算术几何平均不等式和 \(v_p(l)\le(l-1)/(p-1)\)，有
\[
 v_p(C(n,b))\le\min\left(b\frac{\log(n/b)}{\log p},\frac{n-b}{p-1}\right).
\]
在 \(p\le n/b\) 求和，使用 \(\pi(y)=O(y/\log y)\)，得到 \(O(n)\)。其余 \(n/b<p\le n\) 的贡献至多 \(n\log b+O(n)\)。

## 大素数的精确值

对 \(n/b<p\le n\)，有 \(p>b\) 且 \(p\nmid W(1)\)。置
\[
 j=\left\lfloor\frac{n-b}{p-1}\right\rfloor<b .
\]
考察 \(x^{b+j(p-1)}\) 的系数。达到赋值 \(-j\) 需要每项都在 \(v_p(l)\le(l-1)/(p-1)\) 中取等号，且 \(W(1+x)\) 只能贡献常数项。因此恰好 \(j\) 个因子取 \(l=p\)，其余取 \(l=1\)。乘 \(p^j\) 后模 \(p\) 得
\[
 W(1)(-1)^{j(p-1)}\binom bj\ne0\pmod p .
\]
所以 \(v_p(C(n,b))=j\)。利用 \(\sum_{p\le y}\log p/(p-1)=\log y+O(1)\) 和 \(\sum_{p\le n}\log p=O(n)\)，这些素数的贡献已达 \((n-b)\log b+O(n)\)，即得下界。

## 推广到任意阶数

实际上，对全部 \(1\le b\le n\) 和任意 \(r\) 都有
\[
 \log C(n,b)=(n-b)\log b+O(n).
\]
上界仍按前面的方法，若 \(n/b<2\) 则直接对全部素数使用第二个上界。下界只需考虑 \(n/b<p\le n\)。记 \(d=n-b,\ A(x)=\log(1+x)/x,\ y=(1+x)^p-1\)，则
\[
 A(x)=B(x)A(y),\qquad B(x)=y/(px)=U(x)+x^{p-1}/p
\]
其中 \(U\) 是常数项为 1 的 \(p\) 整多项式。设 \(\epsilon=1\) 当 \(p\le p_r\)，否则取零。因各基素数互异，
\[
 W(1+x)A(x)^b=p^\epsilon J(x)B(x)^{b+\epsilon}A(y)^b
\]
其中 \(J\) 为 \(p\) 整单位级数。

对任意常数项非零的级数 \(F\)，记 \(w_d(F)\) 为前 \(d+1\) 个系数的最小 \(p\) 赋值。它在乘 \(p\) 整单位级数和作线性项可逆的零常数 \(p\) 整换元时不变，因为逆操作也保持整性。置 \(z=xU(x)^{-1/(p-1)}\)，幂级数是 \(p\) 整的，可按系数逐次开 \(p-1\) 次方得到。于是
\[
 w_d(B^{b+\epsilon})=w_d((1+z^{p-1}/p)^{b+\epsilon})
 \le -j+v_p\binom{b+\epsilon}j,\qquad
 j=\lfloor d/(p-1)\rfloor<b.
\]

再看 \(A(y)^{-b}\)。\(y\) 中每个 \(x^i\) 系数的赋值至少 \(1-i/p\)，故 \(y^l\) 的 \(x^i\) 系数赋值至少 \(\max(0,l-i/p)\)。除以 \(l+1\) 后的下界为
\[
 \max(0,l-i/p)-l/(p-1)\ge-i/(p(p-1)).
\]
所以 \(A(y)\) 的系数满足此界，取逆及任意正整数次幂仍满足此界。由 \(w_d(FG)\ge w_d(F)+w_d(G)\)，在原级数上乘 \(J^{-1}A(y)^{-b}\) 得
\[
 v_p(C(n,b))\ge j-\epsilon-v_p\binom{b+\epsilon}j-\frac d{p(p-1)}.
\]
各损失乘 \(\log p\) 后之和为 \(O(n)\)。其中二项式系数由阶乘赋值公式至多损失 \(\log(n+1)/\log p\) 层，最后一项用 \(\sum_p\log p/(p(p-1))<\infty\)。对 \(j\) 求和即得结论。

这里计算的是覆盖全部 \(I_n\) 的统一乘子。若只需一个有额外消失性质的 \(R\)，还要单独研究其分母。
