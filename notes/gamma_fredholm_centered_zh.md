# 对称整数指数的 Gamma 乘积

令 \(n\ge1,\ D=\operatorname{lcm}(1,\ldots,2n)\)，置
\[
 w_j=\frac{(-1)^{j-1}}j\frac{\binom{2n}{n-j}}{\binom{2n}n},
 \quad m_j=Dw_j,\qquad
 P_n=\prod_{j=1}^n
 \left(\frac{\Gamma(1-j/D)}{\Gamma(1+j/D)}\right)^{m_j}.
\]
则 \(m_j\) 全为整数，且 \(P_n,P_n^{-1}\) 都是普通周期域的元素。写
\[
 E_n=\frac{(n!)^2}{(2n+1)D^{2n}}\zeta(2n+1).
\]
当 \(n\ge2\) 时有
\[
 E_n\le (-1)^{n-1}(\log P_n-\gamma)
 \le E_n\prod_{j=1}^n(1-j^2/D^2)^{-1}.
\]
故 \(\log|\log P_n-\gamma|=-4n^2+o(n^2)\)，这里用了素数定理。这给出趋于 \(e^\gamma\) 的两侧逼近。

## 最小公分母

对次数不超过 \(2n\) 的多项式 \(f\)，在整数节点 \(-n,\ldots,n\) 上作 Lagrange 插值再求导得
\[
 f'(0)=\sum_{j=1}^n w_j(f(j)-f(-j)).
\]
改用 Newton 基 \(\binom{X+n}k\) 时，系数是整数节点值的整数线性组合，而
\[
 \left.\frac{d}{dX}\binom{X+n}k\right|_{0}
 =\sum_{i=1}^k\binom n{k-i}\frac{(-1)^{i-1}}i .
\]
因此 \(D\) 清除全部分母。反过来，对每个 \(p\le2n\) 取不超过 \(2n\) 的最大 \(p\) 幂为 \(k\)。上式只有末项赋值等于 \(-v_p(k)\)，故 \(D\) 正是最小公分母。

特别地 \(2\sum_j j m_j/D=1\)。用递推去掉 \(\Gamma(1+j/D)\) 的整数移位，分子与分母中 Gamma 参数总和相差整数。合并任意两个正有理参数用 \(\Gamma(a)\Gamma(b)=\mathrm B(a,b)\Gamma(a+b)\)，再用递推即可把整个商写成有理数与 Beta 值的乘除。参数有理时 Beta 值是收敛的代数积分。

## 误差与符号

置 \(c_j=2jw_j\)，则 \(\sum c_j=1\)，且 \(\sum c_j j^{2k}=0\) 对 \(1\le k<n\) 成立。因此通分并比较首末项得到
\[
 \sum_{j=1}^n\frac{c_j}{1-j^2t}-1
 =\frac{(-1)^{n-1}(n!)^2t^n}{\prod_{j=1}^n(1-j^2t)}.
\]
利用 \(\log\Gamma(1-u)-\log\Gamma(1+u)=2\gamma u+2\sum_{k\ge1}\zeta(2k+1)u^{2k+1}/(2k+1)\)，得到精确余项
\[
 (-1)^{n-1}(\log P_n-\gamma)
 =\frac{(n!)^2}{D^{2n}}
 \sum_{l\ge1}\frac1{l^{2n+1}}\int_0^1
 \frac{x^{2n}\,dx}{\prod_{j=1}^n(1-j^2x^2/(Dl)^2)} .
\]
分母直接给出两侧界。各项绝对收敛，因为 \(n/D<1\)。

## 与有理性假设的距离

若 \(\gamma=b\in\mathbb Q\)，则 \(P_n\) 以所述精度逼近 \(e^b\)。这个乘积的指数绝对值之和在 \(D/2\) 与 \(D(1+\log n)\) 之间，分别由首项和调和级数给出。记该和为 \(M\)，则对数误差为 \(-(1+o(1))(\log M)^2\)。单个周期与 \(e^b\) 不相等并不能排除这种逼近速度。尚缺与这批参数和指数相匹配的定量下界。
