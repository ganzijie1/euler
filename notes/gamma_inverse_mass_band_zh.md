# 平移网格上质量的精确主项

取 \(d=4^h,\ I=[d^2,16d^2]\cap\mathbb Z\)。在所有
\[
 w_{di}=i^d c_i,\quad i\in I,\quad c_i\in\mathbb Z,\qquad
 \sum c_i i^j=0\ (0\le j<d),\qquad
 \sum i^d c_i\log(di)=0
\]
中，正质量 \(b=\sum i^d c_i\) 的最小值满足
\[
 d!\mid b_{\min},\qquad b_{\min}\mid d!\,2^d\operatorname{lcm}(1,\ldots,2d+2)^2 .
\]
特别地 \(\log b_{\min}=d\log d+O(d)\)。第一条直接用首一降阶乘 \(i(i-1)\cdots(i-d+1)\) 代换 \(i^d\)。

## 素数对偶

令 \(p\) 为任意素数。考虑有理 \(p\) 进系数 \(u_0,\ldots,u_d\) 和完全可加函数 \(\lambda\)，即 \(\lambda(mn)=\lambda(m)+\lambda(n)\)，使
\[
 g(i)=\sum_{j=0}^d u_j i^j+i^d\lambda(di)\in\mathbb Z_p\qquad(i\in I).
\]
对数条件写成各素数的赋值条件后，由 Smith 标准形，只需证明 \(d!2^d\operatorname{lcm}(1,\ldots,2d+2)^2 u_d\) 总为 \(p\) 进整数。若目标坐标不在有理列空间，对偶系数可任意放大，故此论证也证明正质量存在。

若 \(a,b\) 为正整数，\(a/b\in[1/3,3]\)，且 \(\max(a,b)\le 2d+2\)，则有至少 \(d+1\) 个连续整数 \(i\) 使 \(ai,bi\in I\)。在这些点
\[
 b^d g(ai)-a^d g(bi)
 =\sum_{j<d}(b^da^j-a^db^j)u_j i^j+(ab)^d i^d(\lambda(a)-\lambda(b)).
\]
故右侧每个系数乘 \(d!\) 后为 \(p\) 进整数，因任意连续 \(d+1\) 个整数上的插值分母都整除 \(d!\)。

## 控制次数低于 d 的系数

置 \(J=\operatorname{lcm}(1,\ldots,2d+2)\)。在 \(1,\ldots,2d+2\) 中取与 \(p\) 互素的数按升序排列，相邻两数比至多为 3。对 \(r=d-j>0\)，由上一节和沿相邻点求和，任意入选的 \(a\) 满足
\[
 d!(a^r-1)u_j\in\mathbb Z_p.
\]
若 \(p>d+1\)，有超过 \(d\) 个不同的非零模 \(p\) 剩余类可用，至少一个不满足 \(a^r=1\bmod p\)。若 \(3\le p\le d+1\)，取 \(a=1+p\)，则 \(v_p(a^r-1)=1+v_p(r)\le2v_p(J)\)。对 2 取 \(a=3\)，有 \(v_2(3^r-1)\le2+v_2(r)\le2v_2(J)\)。所以在全部情形下 \(d!J^2u_j\) 为 \(p\) 进整数。

## 最高次项

若 \(p\ne2\)，由比值 \(2/1\) 的最高次系数有 \(d!\lambda(2)\in\mathbb Z_p\)。取 \(i=d^2\) 代入 \(g\) 即得 \(d!J^2u_d\) 为 \(p\) 进整数。若 \(p=2\)，用 \(2/1\) 和 \(3/1\) 得 \(d!2^d\lambda(2),d!\lambda(3)\in\mathbb Z_2\)。取区间内的 3 的幂代入 \(g\) 即得 \(d!2^dJ^2u_d\in\mathbb Z_2\)，证毕。

这里只求质量的最小正值。与[光滑下标构造](gamma_inverse_smooth_zh.md)相比，尚未对达到上述整除上界的解控制误差或系数。


