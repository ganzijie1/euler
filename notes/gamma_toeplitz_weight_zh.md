# 奇数层阈值的 Dedekind 和与全部奇特征

沿用[正定阈值](gamma_toeplitz_zh.md)，取奇数 \(q\ge3\)。记 \(\psi(x)=\{x\}-1/2\) 于非整数点，在整数点为零。定义
\[
 s(v,q)=\sum_{a=1}^{q-1}\psi(a/q)\psi(va/q).
\]
则
\[
 W_q(v)=4q\sum_{1\le a<q/2}\psi(2va/q)
 =4q(s(v,q)-2s(2v,q)).
\]
第一式把偶数项 \(j=2a\) 与 \(j=q-2a\) 配对，用 \(\{x+1/2\}=\{2x\}-\{x\}+1/2\)。第二式利用 \(\psi(2a/q)-2\psi(a/q)\) 在前半段为 \(1/2\)，后半段为 \(-1/2\)，再对第一项换元。由原始公式还得到
\[
 W_q(v)\equiv(q-1)v\bmod 4q
\]
其中 \(v\) 取奇代表。在 \(q=p^m\) 的层上，\(W_q(v)\) 一致地 \(p\) 进趋于 \(-v\)。

## 全部奇特征非零

对模 \(q\) 奇特征 \(\chi\)，记其导子为 \(f\)，模 \(d\) 的诱导为 \(\chi_d\)，其中 \(f\mid d\mid q\)。按 \(a/q\) 约分后的分母分组，再改变单位下标得到
\[
 \sum_{v\in(\mathbb Z/q)^\times}\chi(v)s(v,q)=
 \sum_{f\mid d\mid q}\frac{\varphi(q)}{\varphi(d)}
 \left|\sum_{a\in(\mathbb Z/d)^\times}\chi_d(a)\psi(a/d)\right|^2 .
\]
不被 \(f\) 整除的分母在单位群投影的核上平均为零。右端 \(d=f\) 项由[本原奇特征的广义 Bernoulli 数非零性](https://www.impan.pl/shop/publication/transaction/download/product/82820#page=1)严格为正。转到 \(W_q\) 时只须再乘 \(4q(1-2\overline{\chi(2)})\)，仍非零。故 \(W_q\) 的平移张成全部奇函数空间，维数为 \(\varphi(q)/2\)。

## 所有奇数层

每个奇数 \(q>1\) 都有导子恰为 \(q\) 的奇特征。对奇素数幂 \(p^r\) 用循环单位群的生成特征可取本原奇特征。除模 3 以外，还可以取其平方为本原偶特征。按各素数幂相乘，若出现单独的模 3 因子就令其承担奇性。因而对任意有限组不同奇数，挑取最大的下标 \(q\) 和对应本原奇特征。其余各层都因导子限制而在该方向上消失。由递降得到所有 \(W_q\) 在公共层上线性无关。

由此在[Long 与 Le Blanc 定理 9.2](https://hexagonmath.org/pdf/2612.01535v1#page=25)的全部假设下，所有奇数 \(q\ge3\) 的 \(\beta_q\) 联合指数代数独立，也可同时加入奇数阶 ζ 值。在每个固定层，所有单位平移的 Gamma 单项式可取到 \(\varphi(q)/2\) 个独立方向。
