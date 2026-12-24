# 用倍增循环缩短固定对数项的分组

沿用[固定对数项](gamma_cm_laguerrebetafixed_zh.md)的 \(b=3^k,\ d=2b/3\)。取 \(U=2^L\)，\(b^2\le U<2b^2\)。对于与 3 互素的正整数 a 置
\[
 R(a)=\sum_{0<h\le a,\ h\equiv a\bmod b} b/h .
\]
取 \(0\le i<d\)，令 \(x_i\in[U,U+b)\) 为 \(2^iU\bmod b\) 的代表，记
\[
 c_i=\frac{d-1-2i-2L}{2d},\qquad
 T=R(U)+\sum_i c_i\left(R(2x_i)-R(x_i)\right).
\]
则
\[
 T-\tfrac12\log 3-\gamma
 =\frac b{2U}\left(1+\frac L2+O(1)\right),
 \quad \operatorname{den}(T)\mid 2d\operatorname{lcm}(1,\ldots,2U+2b).
\]
这里所有参数只用 \(O(b^2)\) 以内的分子。

确实每条差只把分圆对数项从 i 移往 \(i+1\bmod d\)，最后的权重为
\(\mathbf1_{i=0}+c_{i-1}-c_i=1/d\)。所有分子对数的和为 \(\log U+\sum c_i\log2=0\)。故[连接公式](gamma_cm_laguerrebetakummer_zh.md)中只留下固定的 \(-\log(3)/2\)。对 \(U\le a\le2(U+b)\)，实端误差为 \(b/(2a)+O(b^2/U^2)\)，于是加权误差为
\[
 \frac b{2U}\left(1-\tfrac12\sum_i c_i\right)+O((d+L)b^2/U^2),
\]
即所需估计。分母界从定义直接得出。
## 实际分母的下界

对 \(U+b<p<2U\) 的素数 p，只有唯一的 \(R(2x_i)\) 含有分母 p 的项。因为所有 \(2x_i\) 模 b 各不相同，其上限都至少为 \(2U\) 且小于 \(2p\)。系数 \(2dc_i=d-1-2i-2L\) 为奇数，绝对值对充分大的 k 小于 p，故 p 必留在分母中。由素数定理，\(\log\operatorname{den}(T)\ge(1+o(1))U\)。
## 分母的精确主项

实际上 \(\log\operatorname{den}(T)\sim 2U\)。上界由最小公倍数及素数定理得到。下界固定 \(\epsilon>0\)，只看 \(\epsilon U<p<2U\) 的素数。去掉存在 \(mp\in[U,U+b]\) 或 \(mp\in[2U,2U+2b]\) 的位置，共 \(O_\epsilon(b)\) 个。余下各处，把 \(2dT\) 中分母含 p 的项相加再乘 \(p/b\)，得
\[
 \sum_{\substack{mp<U\\3\nmid m}}\frac2m+
 \sum_{\substack{U<mp<2U\\3\nmid m}}
 \frac{d-1-2i(mp)-2L}{m},\qquad
 2^{i(h)+1}U\equiv h\bmod b,\quad 0\le i(h)<d .
\]
第一和利用了短区间前所有剩余类的统一权重。清掉至多 \(2/\epsilon\) 的固定分母后，所得整数绝对值为 \(O_\epsilon(d+L)<p\)。故 p 被约掉要求上式为零。

两组 m 的集合只有有界多种。固定它们，把 \(i(p)\) 当作变量，则各 \(i(mp)\) 是加上固定数后模 d 的最小非负代表。上式是分段一次函数，每段斜率严格为负，除非第二和为空，此时第一和严格为正。因而只有 \(O_\epsilon(1)\) 个剩余类可能使它为零。各类至多 \(O(U/b+1)\) 个下标。总损失对数权重 \(O_\epsilon(b\log U)=o(U)\)。由素数定理再令 \(\epsilon\) 趋零即得。

[精确分数核验](verify_gamma_betashort.py)计算至 \(b=243,\ U=65536\)，该项分母为 189416 位二进制整数，实误差约 0.01665。
