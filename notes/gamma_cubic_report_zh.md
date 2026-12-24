# 欧拉常数的有理性与整数投影

**尚未证明欧拉常数无理。** 下列推导是研究草稿，未经过同行评审，也没有作首创性判断。这里得到一个只用整数与有理数定义的判据，并分析了将它提升到张量平方时的困难。

## 七个素数与八个素数

[固定比例区间](gamma_eighth_fixed_zh.md)上可进一步[控制全部部分和](gamma_eighth_prefix_zh.md)。记 \(Y=\lfloor R/\log R\rfloor\)。固定下文同一组常数 \(A,C\)，要求权重位于 \([R,CR]\)，总和为 \(A\)，对数投影和二、四、六次逆幂矩都为零。再要求最大部分和的绝对值至多为 \((\log R)^B\)，其中 \(B\) 是固定常数。

* 对充分大的 \(R\)，[允许八个素数](gamma_eighth_places_zh.md)时，调和投影 \(U(w)\) 的既约分母可以是任意指定的八个不同素数的乘积，各在 \([Y/2,Y]\) 内。
* [恰好七个素数](gamma_eighth_seven_zh.md)的条件若能在无穷多个 \(R\) 成立，就可推出 \(\gamma\) 无理。反方向有一个利用双线性指数和的证明，起点需要假设无理性。

这里尚未独立得到七素数构造。八素数结果使用了有理数网格的间距，直接令分子被其中一个素数整除会使可选网格的间距增大约 \(Y\) 倍。

## 精确消去多个逆幂矩

[两个步长的网格构造](gamma_eighth_grid_zh.md)给出更强的约束。存在固定整数 \(A,B>0\)，取 \(R\le n\le R(\log R)^B\)，要求整数权重满足
\[
 \sum w_n=As,\quad \sum w_n U(n)=Aa,\quad
 \sum w_n\log n=\sum w_n/n^2=\sum w_n/n^4=\sum w_n/n^6=0.
\]
其中 \(U(n)=H_n-1/(2n)\)。记最小一范数为 \(C_R^{(8)}\)。对固定 \(s\ne0,a\)，有
\[
 R^8|s\gamma-a|\ll C_R^{(8)}
 \ll_s R^8|s\gamma-a|+R(\log R)^B .
\]
若能对每个固定候选独立证明无穷多个 \(R\) 满足 \(C_R^{(8)}>R^{1.1}\)，即足以证明无理性。已知下界含待证非零的 \(|s\gamma-a|\)，尚不能用于此步。

[有限行空间检验](check_gamma_grid_lanes.py)的两个整数矩阵秩均为 2383，六阶 454 个目标和八阶 442 个目标均约化为零。[跨界检验](check_gamma_grid_bridge.py)检验了 1400 个插值实例。有限检查不代替对渐近推导的审查。

## 指数周期上的比较算子

[极点格最小高度](gamma_pole_optimum_zh.md)给出另一类必要条件。若 \(c=\gamma\) 为有理数，固定共同分母 \(b\)，令 \(J=\operatorname{lcm}(1,\ldots,M,b)\)。在文中指定的格及基下，有理比较算子若关于平移参数的次数为 \(h>0\)，保持前 \(M\) 层格所需的最小高度恰为 \((cJ)^h\)。[实比较](gamma_pole_real_zh.md)仍有 \(cJ\) 的下界。[单层估计](gamma_pole_single_zh.md)和[最小扩格](gamma_pole_enlarge_zh.md)说明改变整结构怎样影响这个代价。[矩阵检验](check_gamma_pole_optimum.py)提供低阶算例。尚无独立依据迫使假想的有理关系产生更低高度的比较算子。

## 直接判据

对 \(s,a\in\mathbb Z,\ s>0\)，取整数 \(R\) 和
\[
 I_R=[R/4,1000R^{10/9}]\cap\mathbb Z,\qquad U(n)=H_n-\frac1{2n}.
\]
在全部满足下式的整数权重 \(w\) 中，令 \(C_R(s,a)\) 为 \(\sum_n|w_n|\) 的最小值。
\[
 \sum_{n\in I_R}w_n=s,\qquad
 \sum_{n\in I_R}w_n v_\ell(n)=0\ (\ell\text{ 为素数}),\qquad
 \sum_{n\in I_R}w_n U(n)=a .
\]
仅需使用不超过区间上端的素数。对每个固定候选，以下两种情况由不同幂次分开。

| 条件 | 最小系数总量 |
|---|---|
| \(s\gamma=a\) | \(C_R(s,a)\ll_s R\log R/\log\log R\) |
| \(s\gamma\ne a\) | \(C_R(s,a)/R^2\to \tfrac32|s\gamma-a|>0\) |

因此，若能对每个固定整数对证明有无穷多个 \(R\) 使 \(C_R(s,a)>R\log R\)，就能推出无理性。**这个下界正是未完成的步骤。**

## 两个估计的来源

记 \(V(n)=\log n+\gamma-U(n)\)。对数的素数赋值条件给出
\[
 s\gamma-a=\sum_n w_n V(n),\qquad
 0<V(n)<\frac1{12n^2}.
\]
由正负权重的总量可得 \(C_R\ge\tfrac32 R^2 |s\gamma-a|-s\)。[极限公式](gamma_cubic_limit_zh.md)给出相应上界。该笔记中的支撑上限较小，扩大到这里的上限时下界不变，原先的构造仍可用。

有理假设下的关键是保持每个系数为整数。取 \(u=2^k\in(R/4,R/2]\) 和
\[
 b=s((k+1)e_u-ke_{2u}),\qquad v=e_u-2e_{2u}+e_{4u}.
\]
初始误差 \(U(b)-a=O_s(R^{-2}\log R)\)，而 \(U(v)=-3/(64u^2)+O(u^{-4})\)。取最接近 \((a-U(b))/U(v)\) 的整数 \(j\)，则 \(j=O_s(\log R)\)。此时 \(r=U(b+jv)-a=O(R^{-2})\)，且 \(2L_{2R}r\) 为整数。再用
\[
 B_n=e_n-e_{n+1}-e_{2n}+e_{2n+2},\qquad
 \sum_i (B_n)_i U(i)=-\frac1{4n(n+1)(2n+1)}
\]
修正调和投影。每个 \(B_n\) 的总和与对数都为零。由[逐层取整](gamma_cubic_coarse_zh.md)可将 \(r\) 写成三次分母倒数的整组合，总成本为 \(O(R^3|r|+R\log R/\log\log R)\)。将各系数乘相应的 \(B_n\) 加到 \(b+jv\) 即得。支撑上端为 \(O(R(\log R)^3)\)，充分大时落在允许区间内。有理假设仅用于控制 \(j\)。

## 大素数条件能推出多少

[中间分解的计数](gamma_cubic_entropy_zh.md)在限定的分母集合上给出了匹配的高度上下界。该下界依赖特殊的初始向量，不能移到全部权重上。[放宽一个或两个素数](gamma_cubic_two_primes_zh.md)说明，在这个分解中允许误差分母整除两个大素数的乘积，已足以无条件达到有理假设下的高度。相关[精确检验](check_gamma_cubic_entropy.py)涵盖 1659 个局部条件和 21 个完整分解。

## 与 Schanuel 证明思路的关系

[OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)使用算术张量几何及比较方法处理对数路径。欧拉常数有一个[指数周期模型](euler-mascheroni-exponential-period.md)。从普通周期的比较结果到这个模型仍缺论证。本文的整数判据独立于该预印本。下述张量计算借用保留多个算术投影、再检验高次关系的思路。

假设 \(s\gamma=a\)，可选择上述 \(w\)，令 \(M_4=\sum w_n/n^4\) 且 \(|M_4|\gg R^{-4}\)。[平方卷积](gamma_cubic_square_zh.md)给出
\[
 Q=\sum_{i,j}w_iw_jU(ij),\qquad Q-sa=(3/400+o(1))M_4^2>0 .
\]
此误差趋零。若还可保证 \(Q\) 为整数，就会产生矛盾。然而在保留三个线性投影时，[卷积分母](gamma_cubic_square_full_zh.md)的对数可达到与最大乘积下标相同的渐近尺度。即使总和为零，也可出现同样的正误差。

[保持三个投影的矩逼近](gamma_cubic_tune_zh.md)进一步给出，对任意固定 \(K\ge6\)，可以使 \(Q-sa\) 分别为正负两种符号，绝对值均为 \(\asymp R^{-2K}\)。[两组显式零投影](gamma_cubic_tune_square_zh.md)给出正负号的无条件例子。另一方面，[原始权重放宽一个素数](gamma_cubic_one_prime_zh.md)就可以无条件地在同阶高度内满足其余素数的整性。

[多组权重的张量计算](gamma_cubic_tune_tensor_zh.md)还给出同时指定任意固定有限阶实主项的构造。在保留这些主项时，[大素数处的多项式检验](gamma_cubic_tune_rank_zh.md)允许平方投影矩阵乘 \(p\) 后模 \(p\) 满秩。这些结论也适用于全部线性投影均为零的情形，因而难以单靠该类张量的非消失区分有理候选。

[卷积与线性投影的相容性](gamma_cubic_quotient_zh.md)给出精确障碍。三个投影的共同核不含非零卷积理想，而由它生成的卷积理想恰是总和与对数投影的共同核。因而直接把下标相乘作为张量运算，会丢失调和坐标。此结论仅适用于这套离散模型。

## 复核入口

[逐层取整](check_gamma_cubic_coarse.py)、[错位插值](check_gamma_cubic_interpolate.py)、[分组构造](check_gamma_cubic_blocks.py)、[删减路径与剩余类检查](check_gamma_cubic_sieve.py)、[卷积与素数检查](check_gamma_cubic_square.py)使用精确算术。有限检验覆盖原始权重恒等式与投影。渐近结论依赖上述推导，尚待独立审查。
## 七素数与普通对数纤维的后续检验

[精确范围证明](gamma_seven_range_zh.md)覆盖所有整数 \(10^{80}\le Y\le10^{300}\) 的七素数逼近。[连续失败时的限制](gamma_seven_persistence_zh.md)说明相邻的大尺度若失败，则背后有同一个有理候选。尚未证明有无穷多个成功尺度。

[普通纤维的极限](gamma_kummer_limit_zh.md)可以得到任意实数。若要求同一根分支，普通逼近有[高度下界](gamma_kummer_packet_zh.md)与[接近该界的构造](gamma_kummer_packet_upper_zh.md)。额外要求指数精度时，[判别式](gamma_kummer_exponential_zh.md)给出[分支数下界](gamma_kummer_branches_zh.md)。放开分支，任意实数都能[沿子序列实现指数逼近](gamma_kummer_subsequence_zh.md)。对非零实代数目标，有一段参数范围允许[在每个充分大的尺度同时指定两个局部赋值](gamma_kummer_local_zh.md)，从而保证满秩平移与有限层同余。取目标 1 可知，单凭这些性质无法推出极限无理。

[移动对数的对称幂](gamma_kummer_flag_zh.md)中，假设目标为非零代数数，横截过滤的平均指数至多为 \(d/2\)。要用固定直线判据，仍缺把指数周期的指定比较与算术轨道放到同一个适用系统中的证明。

