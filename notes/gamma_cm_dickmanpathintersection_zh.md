# 两条路径的域交

取[单路径定理](gamma_cm_dickmanpathexcept_zh.md)中 \(d=1\) 的两个不同非例外指标 \(j,k\)。记
\[
 W=X_{j,0}^+,\qquad Z=\frac{kX_{j,1}^+-jX_{k,1}^+}{k-j},\qquad
 K=\mathbb Q(W,Z).
\]
二者在包含 \(\pi,\gamma,i\) 的常数域 \(\overline{\mathbb Q}(e,\pi,\gamma,\log b)\) 上代数独立，且
\[
 W-\bar W=2\pi i,\qquad Z-\bar Z=2\pi i\gamma .
\]
这里 \(\bar K\) 表示复共轭像域。由此
\[
 K\cap\bar K=K\cap\mathbb R=
 \begin{cases}
 \mathbb Q&\gamma\notin\mathbb Q,\\
 \mathbb Q(Z-\gamma W)&\gamma\in\mathbb Q .
 \end{cases}
\]

若 \(P(W,Z)=Q(\bar W,\bar Z)\)，其中 P、Q 是有理系数的有理函数。由代数独立性，对 \(X=(x,y),\ v=2\pi i(1,\gamma)\) 有恒等式 \(P(X)=Q(X-v)\)。对系数取复共轭又得 \(P(X)=Q(X+v)\)。所以 Q 以 \(2v\) 为周期，继而对沿 v 的所有平移不变。最后一步因为把平移参数当变量，差在无穷多个整数处为零。故 \(P=Q\)，原值是实数。

等价的微分条件是 \(Q_x+\gamma Q_y=0\)。若 \(\gamma\) 无理，把分母乘掉后比较有理系数即得两偏导均零。若有理，改坐标为 \(x,y-\gamma x\) 即得第二种情况。这里使用任意有理函数，因此提高多项式次数并不会额外产生新的实元素生成元。

作为定量版本，可以用任意五个不同指标。由于例外数至多三个，至少有一对满足上述等式。在 \(\gamma\) 有理时每一对都有实元素 \(Z-\gamma W\)，但只对非例外对断言其超越性。
