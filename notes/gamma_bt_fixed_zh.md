# 固定四倍范围的典型分母

在[平均分母](gamma_bt_average_zh.md)的同一模型中，从 \(1,\ldots,4n\) 均匀选 \(n\) 个整数节点，以 \(M\) 为严格超过 \(4n\) 的最小二次幂。则
\[
 \mathbb E\left|n^{-2}\log\operatorname{den} S_I-3\log(4)/\pi^2\right|
 =O(1/\log n).
\]
由正余项的上下界，将分母换成分母乘 \(\gamma-S_I\) 后结论相同。

## 前 \(n-1\) 点的例外

取 \(p>8n\) 整除 \(Q_n\)，写 \(d=\operatorname{ord}_p4\)。对[泛函](gamma_bt_subset_zh.md) \(\mathcal L\)，有
\(\mathcal L(1)=\cdots=\mathcal L(z^{d-1})=0,\ \mathcal L(z^d)=1\)。
若 \(n-1\) 个节点组成的 \(J\) 满足 \(\mathcal L(P_J)=0\)，其中 \(P_J=\prod_{x\in J}(z-x)\)，则在次数小于 \(n\) 的多项式上
\[
 \mathcal L(F)=\sum_{x\in J}w_x F(x).
\]
这是因为在 \(J\) 上取值的核由 \(P_J\) 张成。由前 \(d\) 个矩消失和 Vandermonde 可逆性，至少 \(d+1\) 个权重非零。删去任一这样的 \(x\)，有 \(\mathcal L(P_{J\setminus\{x\}})\ne0\)。每个如此得到的 \(n-2\) 点集至多补回一个使泛函消失的点，因为补点条件是一次方程。故
\[
 \Pr(\mathcal L(P_J)=0)\le
 \frac{\binom{4n}{n-2}}{(d+1)\binom{4n}{n-1}}\le\frac1{3(d+1)} .
\]

## 插值多项式在额外节点上的吻合数

令 \(F=R_I\bmod p\)，\(A(F)\) 为在整个候选范围吻合的整数集合。已知 \(|A(F)|\le3n-1\)。取 \(k=\lceil 10\log n\rceil\)，\(h=\lceil 4\sqrt{nk}\rceil\)，以下取 \(n\) 足够大。先仅固定前 \(n-k\) 点。在剩下 \(N=3n+k\) 个候选点中，考虑所有通过已定点且额外吻合至少 \(h\) 点的次数小于 \(n\) 的多项式。两个不同的多项式在剩下的点中共同吻合至多 \(k-1\) 点。

设共有 \(b\) 个这样的多项式，各取恰好 \(h\) 个额外吻合点。将每个候选点被选的次数平方后求和，由 Cauchy 不等式及交集上界有
\[
 b^2h^2/N\le bh+b(b-1)(k-1).
\]
因 \(h^2/N\ge4k\)，故 \(b\le 2N/h\)。对其中每一个，后 \(k\) 点全部吻合的概率至多 \(((2n+k-1)/(3n+k))^k\le(3/4)^k\)。所以
\[
 \Pr(|A(F)|\ge n-k+h)\le(2N/h)(3/4)^k=O(n^{-2}).
\]

## 最后一点与求和

若前 \(n-1\) 点没有发生泛函例外，损失 \(p\) 的唯一可能是最后一点落在通过前 \(n-1\) 点且 \(\mathcal L(F)=0\) 的唯一插值候选上。若该候选的总吻合数小于 \(n-k+h\)，剩下可选点至多 \(h\) 个。若吻合数更大且最后一点也吻合，则实际的 \(R_I\bmod p\) 属于上一节估计的事件。因此
\[
 \Pr(v_p(\operatorname{den} S_I)<v_p(Q_n))
 \le \frac1{3(d+1)}+O(\sqrt{\log n/n}).
\]
因 \(p\mid4^d-1\)，有 \(d>\log_4(8n)\)。乘以各素数权重 \(v_p(Q_n)\log p\) 求和，结合[平均分母](gamma_bt_average_zh.md)中的小素数和额外分母估计，即得结论。

[有理数抽样](verify_gamma_bt_average.py)在 \(n=8,9,12\) 分别取 1000 组。\(p=127\) 分别保留 993、990、996 次。抽样只检查局部现象，证明依靠上面的计数。
