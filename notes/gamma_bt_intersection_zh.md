# 两个端点域的交

沿用[指数积分尾列](gamma_bt_tailorbit_zh.md)的 \(Y_k,T_k,K\)，其中 \(Y_k=T_k+\gamma\)。对任意非空下标集 \(I\subset\{K,K+1,\ldots\}\)，取 \(j\in I\)，写
\[
 D=\mathbb Q(Y_i-Y_j:i\in I),\quad
 F=\mathbb Q(Y_i:i\in I),\quad G=\mathbb Q(T_i:i\in I).
\]
若 \(\gamma\) 有理，则 \(F=G=D(Y_j)\)。若 \(\gamma\) 无理，则 \(F\cap G=D\)。

证明如下。\(Y_j\) 和各非零差 \(Y_i-Y_j\) 在 \(\mathbb Q(\gamma)\) 上代数独立。任意公共元素可写成
\[
 f(Y_j)=g(Y_j-\gamma),\qquad f,g\in D(X).
\]
于是有形式恒等式 \(f(X)=g(X-\gamma)\)。若 \(\gamma\) 无理，存在固定 \(D\) 且移动 \(\gamma\) 的自同构。代数情形取不同共轭，超越情形取 \(\gamma+1\)，两种延拓都利用差值的独立性。故 \(g\) 有非零加性周期。有限极点集合不容许这种平移，所以 \(g\) 为多项式，再比较次高项知它是常数。反向包含来自差值相等。

事实上无需选择未知的 \(K\) 即可把目标写成两组检验。对每个 \(k\ge1\)，令
\[
 F_k=\mathbb Q(Y_k),\quad G_k=\mathbb Q(T_k).
\]
则 \(\gamma\) 无理当且仅当 \(F_k\cap G_k=\mathbb Q\) 对至少一个 \(k\) 成立。若无理，则至多一个 \(k\) 例外。因为若 \(Y_k\) 在 \(\mathbb Q(\gamma)\) 上代数，而另一个 \(Y_l\) 也如此，它们生成域的超越次数至多为 1，与两者独立矛盾。故只需看 \(k=1,2\) 两组，只要有一组交为 \(\mathbb Q\) 即可。

这个检验尚需独立排除所有非常数有理函数等式。另一个等价条件只涉及两个域的包含关系，即至少一组满足 \(T_k\notin\mathbb Q(Y_k)\)。若两组均包含，则 \(\gamma\in\mathbb Q(Y_1)\cap\mathbb Q(Y_2)=\mathbb Q\)。
