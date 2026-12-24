# 行列式的全阶对数展开与 Gamma 商

沿用[行列式](gamma_ein_horizontal_det_zh.md)的记号。写 \(L=\log n,\ A=D-K-LI\)。对任意固定正整数 m，
\[
 \frac1n\log\frac{\det T_n(c)}{\det U_n}
 =\log L+\sum_{j=1}^m\frac{(-1)^{j-1}}{j L^j}\mu_j(c)
 +O_{c,m}(L^{-m-1}),
\]
其中
\[
 \sum_{j\ge0}\mu_j(c)\frac{z^j}{j!}
 =e^{(\gamma-c)z}
 \frac{2^z\sqrt\pi}{2\Gamma(1-z/2)\Gamma((3+z)/2)} .
\]
从而各阶系数中的 c 依赖完全由一个指数因子给出。以下取固定实数 \(c<\log 2\)。

## 迹的极限

固定 j，有
\[
 n^{-1}\operatorname{Tr}A^j=
 \int_0^1\int_{-\pi}^{\pi}
 \left(\gamma-c+\log\frac{1-u^2}{u}+iv\right)^j
 \frac{dv}{2\pi}\,du+O_{c,j}(n^{-1/10}).
\]
具体地，把 K 截到上下 \(M=\lfloor n^{1/4}\rfloor\) 条对角线。差的 Frobenius 范数为 \(O(\sqrt{n/M})\)，两矩阵及 A 的算子范数由行列绝对值和至多为 \(O_c(\log n)\)。伸缩求差后用迹的 Cauchy 不等式，归一化迹的改变量为 \(O_{c,j}(M^{-1/2}(1+\log n)^j)\)。

去掉两端各 \(\lceil\sqrt n\rceil\) 个起点，总代价为 \(O_{c,j}(n^{-1/2}(1+\log n)^j)\)。从其余 i 出发的 j 步只访问距离至多 jM 的位置，可把沿途对角元素全换成 \(d(i/n)=\gamma-c+\log((1-(i/n)^2)/(i/n))\)，每步的误差为 \(O_j(M/\sqrt n)\)，用绝对行和控制乘积即可。闭路和等于
\[
 \int_0^{2\pi}\left(d(i/n)-\sum_{0<|k|\le M} e^{ik\theta}/k\right)^j
 \frac{d\theta}{2\pi}.
\]
有限和在 \(L^2\) 距 \(i(\pi-\theta)\) 为 \(O(M^{-1/2})\)（这里 i 为虚数单位），两者绝对值皆为 \(O(1+\log M)\)。最后将网格平均换成积分，去掉的端点区间用对数幂积分估计，内部用 \(|d'|\ll\sqrt n\)。以上误差均为所述阶。

对这些矩求指数生成函数，得到
\[
 e^{(\gamma-c)z}\frac{\sin\pi z}{\pi z}
 \frac12 B((1-z)/2,1+z).
\]
在 \(|\Re z|<1\) 可直接积分，反射和倍乘公式给出开头的整函数延拓。

## 对数余项

对 \(0\le t\le1\)，矩阵 \(I+tA/L\) 的实部下界为
\(1-t+t(\log2-c)/L\)。其行列式正，逆的算子范数至多 \(O_c(L)\)。此外 \(n^{-1}\operatorname{Tr}|A|^q=O_{q,c}(1)\) 对任意固定正整数 q 成立。对角部分由对数幂积分控制，K 是乘子 \(i(\pi-\theta)\) 的有限压缩，算子范数至多 \(\pi\)，再用 Schatten 范数三角不等式。

对归一化的 \(\log\det(I+tA/L)\) 求导，把逆展开到 \(m+1\) 项后积分。余项由 \(L^{-m-2}\) 乘逆的范数及 \(|A|\) 的归一化 \(m+2\) 次矩控制。舍去第 \(m+1\) 项并代入迹公式即得。
