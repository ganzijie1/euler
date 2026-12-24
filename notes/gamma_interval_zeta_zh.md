# 等量出现与缺失的素数计数以及奇数 ζ 值

使用[多个区间的素数分布](gamma_interval_joint_zh.md)，在 \(2m\) 个有理线性无关尺度上指定前 \(m\) 个分子出现、其余 \(m\) 个缺失的模式。其归一化素数对数权重极限为
\[
 C_m=\int_0^1 w(t)^m(1-w(t))^m\,dt,\quad w(t)=1-\{1/t\}.
\]
以 [OpenAI 的奇数 ζ 值预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex) 为前提，\(\pi,C_2,C_3,\ldots\) 代数独立。

写 \(g(x)=x^m(1-x)^m\)，\(m\ge2\)。与[四个起点](gamma_interval_joint_zh.md)相同的对称化与分部积分给出
\[
 C_m=-\int_0^1 g(x)/x^2\,dx
 -\tfrac12\int_0^1g''(x)\log(2\sin\pi x)\,dx .
\]
用 \(-\log(2\sin\pi x)=\sum_{n\ge1}\cos(2\pi n x)/n\) 的平方可积展开，再对每个余弦积分反复分部，得到
\[
 C_m=-\frac{(m-2)!\,m!}{(2m-1)!}
 +\sum_{j=1}^{m-1}\frac{(-1)^j g^{(2j+1)}(0)}{(2\pi)^{2j}}\zeta(2j+1).
\]
最高一项中 \(g^{(2m-1)}(0)=(-1)^{m-1}m(2m-1)!\)，不会消失。这给出了在 \(\mathbb Q(\pi)\) 上可逆的三角变换。

对一般有理系数对称多项式 \(P(x)=P(1-x)\)，其为 \(x(1-x)\) 的多项式，故积分落在 \(1,C_1,C_2,\ldots\) 的有理线性包中。其中 \(C_1=2-\log(2\pi)\)。欧拉常数对应的是非对称权重 \(w(t)\)，此证明不含对它的独立性结论。
