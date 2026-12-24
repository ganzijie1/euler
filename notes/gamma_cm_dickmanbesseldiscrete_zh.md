# 以阶梯函数恢复一次项

把[正核](gamma_cm_dickmanbesselkernel_zh.md)中的指数截断换成硬截断。令
\[
 B(t)=H_{\lfloor1/t\rfloor},\quad
 D(t)=B(t/(pl))-B(t/p)-B(t/l)+B(t),\qquad H_0=0.
\]
这里 p、l 为不同素数，记 \(P=\log p,L=\log l\)。由调和数估计 \(D(t)=O(t)\) 当 \(t\to0\)，且 \(t>pl\) 时为零。对 \(\Re s>0\) 逐项积分得
\[
 \int_0^\infty D(t)t^{s-1}dt
 =\frac{\zeta(1+s)}s(p^s-1)(l^s-1).
\]
故
\[
 \int_0^\infty D(t)\frac{dt}t=PL,\qquad
 \int_0^\infty D(t)\log t\,\frac{dt}t
 =PL(\gamma+(P+L)/2).
\]
两种核的对数矩之差正是 \(PL\gamma\)。从指数平滑的关系
\[
 G(t)=\int_0^\infty e^{-u}D(t/u)\,du
\]
也可看出原因。对每个阶梯指示函数应用右侧积分得到 \(e^{-nt}\)，而 \(\int e^{-u}\log u\,du=-\gamma\)。

## 有限截断的精确表达式

取整数 N，\(J_N=\int_{1/N}^\infty D(t)\log t\,dt/t\)。对 \(b=1,p,l,pl\)，取符号 \(c_b=1,-1,-1,1\)，则
\[
 2J_N=\sum_b c_b\sum_{j=1}^{bN}
 \frac{\log^2(b/j)-\log^2 N}{j}.
\]
直接估计余项为 \(O(\log N/N)\)。这些截断只涉及素数对数的二次式，归一化后的候选还需减去 \((P+L)/2\)。对任何有理数 a，检验 \(\gamma=a\) 时相应有限表达式
\(2J_N-PL(P+L)-2aPL\)
的三次齐次部分恒不为零。若采用 [Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 的结论，它在每个有限 N 处超越。要把这点传给极限，还缺足够强的大小下界。
