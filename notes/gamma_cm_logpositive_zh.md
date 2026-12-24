# 指数对数矩的正核和整数系数

给定整数 \(m\ge1\) 与有限支撑的有理权重 \(c_j\ (j\ge1)\)。令
\[
 W(t)=\frac{t^{m-1}}{m!}\sum_j c_j j^{m+1} e^{-jt},\quad
 A=\int_0^\infty tW(t)dt=\sum_j c_j,\quad
 B=\int_0^\infty W(t)dt=\sum_j jc_j/m.
\]
假定 \(W\ge0\) 且非零，满足 \(\sum_j (j-m)c_j\log j=0\)。记 \(b=B-A\)，则对数矩给出
\[
 0<I=\int_0^\infty (t-1)\log t\, W(t)dt
    =a+b\gamma,\qquad a=A/m-H_{m-1}b.
\]
这是对 Gamma 积分求一次导数得到的。只取 \(j=1\) 就可消去对数。还可以让两个不同的非零对数抵消。

取 \(m>2,\ k>m\) 为 2 的幂，\(k=2^d\)。令 \(c_2=d(k-m),\ c_k=m-2\)，其余为零。则两项对数严格抵消。整体乘以 \(m^2\operatorname{lcm}(1,\ldots,m)\) 即可使 \(a,b\) 为整数。

## 实下界

令 \(h=H_{m-1}-\gamma\)。因 \(\phi(t)=(t-1)\log t\) 满足 \(\phi''=1/t+1/t^2>0\)，有
\[
 I>B\phi(A/B)=(B-A)\log(B/A).
\]
若 \(b\le0,\ m\ge2\)，则 \(I=A/m-hb\ge h|b|\)。若 \(b=0\) 且 \(a\) 整，则 \(I\ge1\)。若 \(b>0\)，且 \(I<1,\ b\) 为整数，则 \(A=m(I+hb)\le m(1+h)b\)，故
\[
 I>b\log(1+1/(m(1+h)))\ge\frac{b}{1+m(1+h)}.
\]
在 \(m=1\) 时 \(I=(1-\gamma)A+\gamma B\)，而 \(B-A\) 为非零整数即给出正的绝对下界。

## 素数约束

若 \(A,a,b\) 都是整数，则 \(m H_{m-1} b\in\mathbb Z\)。对 \(m/2<p<m\)，有 \(p\nmid m\) 且 \(v_p(H_{m-1})=-1\)。故 \(b\ne0\) 时
\[
 |b|\ge\prod_{m/2<p<m}p=\exp((1/2+o(1))m).
\]
与实下界合并可知，所有这类整数线性式的值有统一正下界。更一般地，当 \(a,b\) 为整数且 \(0<I<1\)，有
\(\log\operatorname{den}A\ge(1/2-o(1))m\) 对大 \(m\) 成立。因为上述每个素数要么整除 \(b\)，要么整除 \(A\) 的既约分母，而 \(|b|=O(m\log m)\)。

