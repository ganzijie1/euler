# 频率有公因子时的精确交换

在[两次测试](gamma_cm_kubertcommute_zh.md)中可以取 \(Q=D\)。定义
\[
 a_m(q)=\frac1q\sum_{j\bmod q} f(j/q)e^{-2\pi i mj/q}.
\]
分布公式给出 \(a_m(q)=a_{m/d}(q/d)/d\) 对每个 \(d\mid\gcd(m,q)\) 成立。对任意 \(k,l\mid Q\)，取
\(h=kl/\gcd(kl,Q)\)。有 \(h\mid k,\ h\mid l\)，而 \(k/h\mid Q/l,\ l/h\mid Q/k\)。故
\[
 \boxed{\frac1l a_k(Q/l)=\frac{h}{kl}a_h(Qh/(kl))=\frac1k a_l(Q/k).}
\]
这样不再要求 \(kl\mid Q\)。

具体地，记 \(G_k=\widehat g_T(-k)-\widehat g_T(k)\)，\(H_l\) 对应另一测试函数。对 \(k,l\le X,\ k,l\mid Q\) 考察
\[
 \sum_{k,l} G_k H_l\,a_k(Q/l)/l .
\]
先对 \(k\) 求和，因 \(A(Q/l)\le lA(Q)\)，原文滤波后的统一误差至多 \(O(XA(Q)e^{-cX})\)，且 \(Q/X\to\infty\)。于是内和趋于 \(\int gF\)。由方框恒等式可交换 \(k,l\) 和两函数，得到相同的极限比例结论。

故只需 \(A(\operatorname{lcm}(1,\ldots,T))\) 在某个无穷子列有多项式上界。[限制素数幂](gamma_cm_kubertthin_zh.md)的结论相应只需在 \(D_T\) 而非 \(D_T^2\) 上检查。即大于固定 \(P\) 的素数只需出现一次。
