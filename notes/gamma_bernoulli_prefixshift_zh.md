# 二次幂指数允许多大的整数偏移

沿用[单列检验](gamma_bernoulli_prefixpower_zh.md)。对每个固定 \(0<\epsilon<1\)，即使将乘积条件放宽到
\[
 \prod n^{w_n}=2^{N+m},\quad N=2^j,\qquad |m|\le N^{1-\epsilon},
\]
无穷多次可行仍等价于 \(\gamma\) 无理。无理方向已由 \(m=0\) 得到。

若 \(\gamma=u/v\) 有理，必要条件为
\[
 |v(N+m)\log2-b|\ll_v \sqrt{\log N}/N,\qquad b=va-su .
\]
对整数向量 \((N,m,b)\) 在无穷处取三个线性型
\[
 N,\qquad m,\qquad v(N+m)\log2-b,
\]
在 2 处用坐标型。两处行列式均非零。由 \(|N|_2=N^{-1}\)，[曲线周期子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean)所需的乘积至多是 \(O_v(N^{-\epsilon}\sqrt{\log N})\)。若有无穷多解，则有某个固定非零有理线性关系
\[
 A N+B m+C b=0
\]
在无穷子列上成立。除以 \(N\) 后取极限给出 \(A+Cv\log2=0\)，故 \(A=C=0\)。剩下 \(m=0\)，由前篇的二维估计排除。

## 线性宽度时的差别

若允许 \(|m|\le N\)，则即使不假设 \(\gamma\) 无理，也可在无穷多个窗口中取非零指数 \(N+m\) 达到要求。取 \(\log2\) 的收敛分母 \(q\)，令 \(N\) 为不小于 \(q\) 的最小二次幂。取整数 \(s\) 最接近 \(3Q\)，其中 \(Q=N/\sqrt{\log N}\)。令 \(t=N+m\) 遍历 \(1,\ldots,q\)。所有 \(x=s/Q-t\log2/B\) 最终都在 \([2,4]\)。而 \(s\gamma+t\log2\) 模一的最大间距至多 \(3/q\)，故可取 \(300\le Q(s\gamma+t\log2-a)\le310\)。应用内部实现得到所需权重。

更一般地，对任意固定 \(\alpha>0\)，在 \(N\le t\le(1+\alpha)N\) 内也有同样的无穷次无条件命中。令 \(N\) 为不小于 \(q/\alpha\) 的最小二次幂，从 \(t=N\) 连取 \(q\) 项即可，此时 \(Q/q\to0\)。由此，线性宽度本身不能区分有理性，而任意固定幂次的缩窄都保留上述判据。

还可取 \(0\le m\le Q=N/\sqrt{\log N}\)。对同一收敛分母 \(q\)，选 \(Q\ge q\) 的最小大窗口，此时 \(Q\le2q\)。取 \(s\) 最接近 \(3Q\)，从 \(t=N\) 连取 \(q\) 项。长度 \(10/Q\) 仍超过最大间隙 \(3/q\)。这里完全使用 \(\log2\) 的收敛分母。由此无条件得到无穷多个窗口的对数尺度缩窄。要从这一结论推出无理性，还缺固定幂次的节省或更强的有理情形排除论证。
