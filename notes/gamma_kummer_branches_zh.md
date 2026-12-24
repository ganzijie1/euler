# 指数精度下必须出现多少个根分支

设 \(N\asymp k,\ 0<\alpha<\beta<1,\ z=3u^N\)，且 \(u\ne0\) 不是单位根。固定正实数 \(t\)。假设某数域中比例为 \(\delta\) 的嵌入满足
\[
 |\sigma z-t|\le e^{-k^\beta},\qquad 1+h(z)+\log k\le\delta k^\alpha .
\]
在 \(t\) 附近固定对数，按
\[
 \sigma u=\exp((\log(\sigma z/3)+2\pi i j)/N)
\]
定义分支 \(j\bmod N\)。若出现 \(L\) 个分支，记 \(D=[\mathbb Q(u):\mathbb Q]\)，则
\[
 L\gg\min\{D\delta,\ \delta k^{1+\beta-\alpha-o(1)}\}
 \ge k^{1-\alpha-o(1)}.
\]
指数精度为这里额外施加的条件。

## 分组判别式

由[单分支证明](gamma_kummer_exponential_zh.md)的次数估计，
\(D\delta\ge k^{1-\alpha-o(1)}\)，且 \(h(u)+D^{-1}\log D\le\delta k^{\alpha-1+o(1)}\)。
按不同共轭去重，保留至少 \(\delta D/2\) 个同在闭单位圆内或同在外的共轭，后者全部取倒数。各组内直径至多 \(C_t e^{-k^\beta}/N\)。

若 \(L>\delta D/8\)，结论已得。否则舍弃大小小于 \(\delta D/(4L)\) 的组，仍有至少 \(\delta D/4\) 个共轭。保留组的大小记为 \(s_i\ge2\)。在同一个范德蒙德矩阵中，分别对每个组的行作差商。变换矩阵按组分块，故各组提出的因子相乘。每组的对数代价为
\[
 O(s_i^2\log(eD/s_i))=O(s_i^2\log k)
\]
因为 \(L\le N\)，且 \(\delta\ge k^{-\alpha}\)。吸收此项后，由判别式及 Cauchy 不等式，
\[
 k^\beta D^2\delta^2/L\ll k^\beta\sum_i s_i^2
 \ll D^2 h(u)+D\log D .
\]
这给出第二项。由 \(\beta>\alpha\) 和质量下界得到最后的统一估计。

## 降到任意中间层

取 \(M\mid N,\ M\ge k^{\alpha+\epsilon}\)，令 \(v=u^{N/M}\)。对 \(v\) 重复论证。此时 \(h(v)\ll\delta k^\alpha/M\)，次数估计和判别式分别给出
\[
 [\mathbb Q(v):\mathbb Q]\delta\ge M k^{-\alpha-o(1)},\qquad
 \#\{j\bmod M\}\ge M k^{-\alpha-o(1)}.
\]
这里第二式使用与上文相同的两种情形。特别地，若 \(N\) 是二次幂，所有分支差在 \(\mathbb Z/N\) 中生成的子群指数至多 \(k^{\alpha+o(1)}\)。这描述不同嵌入下的标签，不能直接认作固定 \(z\) 的伽罗瓦稳定子作用。

