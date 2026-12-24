# 双变量正积分、一次矩区间与整系数矩条件

接续[紧群与正表示](gamma_progress_20261224h_zh.md)。设 \(a_j=g_j/j=\int t^{j-1}d\nu\)，\(I(f)=\int f d\nu\)，则 \(I(1/(1-t))=\gamma\)。

## 正积分

两个独立变量允许在正方形边界固定时[保持积分的整数逼近](gamma_gregory_productcone_zh.md)。令 \(x=1-t\)，用 \(d\nu/(1-t)^2\) 得到质量为 1、一次矩为 \(\gamma\)、其余矩均有理的测度。只在形式上把一次矩替换为 T，有[平方正表示](gamma_gregory_squarecone_zh.md)与[有限矩区间](gamma_gregory_momentwidth_zh.md)。前 n 阶矩允许的一次矩[向下偏移渐近于 \(1/(n^2\log^2 n)\)，向上渐近于 \(2/(n^2\log^{3/2}n)\)](gamma_gregory_widthconstants_zh.md)。有限矩方法仍需排除每一有理候选。

## 整数矩条件

[矩阵全体子式](gamma_gregory_minors_zh.md)的共同分母对数为 \(N^2\log N+O(N^2)\)。同一主项适用于特选的微小扰动 Hankel 行列式。若非零整系数多项式 P 的次数至多为 N 的固定幂，且 \(I(t^iP)\) 对 \(0\le i<N\) 都是整数，其[首项系数](gamma_gregory_hankelheight_zh.md)的绝对值至少为 \(\exp(N\log N-O(N))\)。用到圆环留数。最初的局部推导曾对 V 的系数重复计入半径，已改成随次数变化的估计。

[指定矩构造](gamma_gregory_surject_zh.md)能用次数 \(O(N)\) 的整数多项式同时实现前 N 个零矩、\(P(1)=q\) 和 \(I(P/(1-t))=q\gamma-p\)。若 P 仅变号 N 次可推出严格正性，但首项系数下界迫使固定 p,q 时的这类构造最终变号更多。上述研究推导仍未证明欧拉常数无理。
