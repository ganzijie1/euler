# 局部 Gamma 对数与分圆权重的联合取值

沿用[多项式网格](gamma_polynomial_local_zh.md)和[分圆权重](gamma_polynomial_cm_zh.md)。对每个 \(p\ge5\) 给 \(\xi_p,\eta_p\in\mathbb Z_p\)，则能在这组构造的实精度与多项式大小限制下同时实现
\[
 X_p\equiv\xi_p,\qquad Z_p\equiv\eta_p\bmod p^{\lfloor\log_p m\rfloor},\qquad 5\le p\le m
\]
的充要条件为 \(\xi_p\equiv\eta_p\bmod p\) 对每个 \(p\) 成立。这里 \(X_p\) 按乘积的具体表达式定义，\(Z_p\) 由整数权重差计算。

必要性已由分圆权重同余给出。先按原构造达到目标 \(Z_p\)。下面只调整 \(X_p\) 的高位。取原构造中的 \(P,T,C_p(X)=\sum c_jX^j\) 和 \(V(X)\)，将 \(T\) 选得足够大使 \(\deg C_p+2pP<T\)。取平移
\[
 Y_v(r)=T\sum_j c_jF_v\left(1+\frac{j+Pr}{PT}\right),\qquad 0\le r<2p.
\]
平移保持多项式矩消失和指数乘节点为整数。节点在其他受控素数处仍为整，故原文的差分估计继续有效。

## 权重对平移不变

在模 \(PT\) 取 \(u_p=1+T w\)，其中 \(Tw\equiv1\bmod P\)。令 \(y=(j+Pr)/(PT)\)。则 \(\{u_p y\}=y+\{wj/P\}\)，因为 \(0\le y<1/P\)。因此 \(Z_p\) 对平移不变，其他受控素数的权重差继续为零。

## 至少有一次平移能改变第二位

对整数 \(p\) 进点 \(x\in\mathbb Z_p\) 及 \(z\in\mathbb Z_p\)，有
\[
 F_p(1+x+pz)-F_p(1+x)\equiv z\big(\log_p((p-1)!)+pH_{[x]_p}\big)\pmod{p^2},
\]
其中 \([x]_p\) 为最小非负代表。先在非负整数上按长度 \(p\) 的块分组，再由连续性延拓。每块平移 \(p\) 的整数倍不改变模 \(p^2\) 的单位对数和，因为单位逆元之和模 \(p\) 为零。

当 \(P\nmid j\)，参数 \(y=(j+Pr)/(PT)\) 满足 \(|y|_p>1\)。将 \(y\) 改成 \(y+p/T\) 时，对数变化为 \(p/(Ty)\) 加更高阶项。代入 Diamond 展开可知主项 \(y(\log_p y-1)\) 的差模 \(p^2\) 为零，半对数项和逆幂项的差也均如此。因而只需保留 \(j=Pn\) 的项。用 \(c_{Pn}\equiv [X^n]V\bmod p\) 及 \(V(1)=0\)，得到
\[
 \frac{Y_p(r+p)-Y_p(r)}p
 \equiv \sum_n [X^n]V\ H_{[(n+r)/T]_p}\bmod p,\qquad 0\le r<p .
\]
右边不可能恒为零。设 \(S_0\) 为模 \(p\) 的循环平移，则 \((S_0-1)^p=0\)。因 \(V'(1)\not\equiv0\)，算子 \(V(S_0)\) 的核恰为常数函数。函数 \(r\mapsto H_{[r/T]_p}\bmod p\) 非常数，取 \(r=0,T\bmod p\) 即知。

因此某个平移差在 \(p\) 处赋值恰为 1。把该差乘以小于 \(p^{\lfloor\log_p m\rfloor}\) 的非负整数即可完成调整。原来的实误差估计只要相应扩大一次固定的 \(T\) 的次数就继续成立。

同样的证明可以去掉逼近 \(\gamma\) 的初始组合，仅保留修正项。于是即使实对数趋于零，也能取得上述任意相容的局部目标。此结果限制了通过这两项局部信息强制确定实端常数的可能性。
