# 平方尺度短区间调和和的逐点约分损失

设 \(cN^2\le a\le CN^2\)，其中 \(0<c<C\) 固定。沿用[平均公式](gamma_interval_average_zh.md)中的记号。对每个这样的整数起点都有
\[
 0\le\log J(a,N)-\log D(a,N)\ll_{c,C} N^{6/7}\log N .
\]
以下为直接推导，仍需独立审阅。

若最高素数幂在区间内仅有一个倍数，就没有相应的约分损失。小素数 \(p\le N^{6/7}\) 的总损失至多 \(O(N^{6/7}\log N)\)，而 \(p>N\) 没有损失。对其余素数按 \(P\le p<2P\) 分段，\(N^{6/7}\le P\le N\)。可能损失时 \(p^2\) 在区间中没有倍数，写
\[
 v=\lfloor a/p\rfloor,\qquad r=\lfloor(a+N)/p\rfloor-v.
\]
则 \(1\le r\le N/P+1<p\)，由收集分母含 \(p\) 的项，必须有
\[
 \sum_{i=1}^r\prod_{1\le j\le r,\ j\ne i}(v+j)\equiv0\pmod p.
\]

## 局部直线逼近

把每段再切成长度至多 \(H=P^{3/2}/N\) 的区间，共 \(O(P/H)\) 个。令 \(x_0\) 为一个小区间的左端点，\(f(x)=a/x\)。由 Dirichlet 逼近，取整数 \(b,h\) 满足
\[
 1\le h\le\sqrt H,\qquad |hf'(x_0)-b|\le2/\sqrt H.
\]
可取 \(b\le0\)。因为 \(\sup |f''|\ll N^2/P^3=H^{-2}\)，对这个小区间的所有 \(p\)，整数
\[
 w=h\lfloor a/p\rfloor-bp
\]
都距同一个实数 \(hf(x_0)-bx_0\) 至多 \(O(\sqrt H)\)。且 \(w>0\)。故每段只有 \(O(\sqrt H)\) 个可能的 \(w\)。同时 \(N/p\) 的变化至多为 \(NH/P^2=P^{-1/2}\)，故 \(r\) 只有常数个可能值。

固定 \(w,r\)。上面的必要同余要求 \(p\) 整除正整数
\[
 B_{w,r}=\sum_{i=1}^r\prod_{1\le j\le r,\ j\ne i}(w+hj).
\]
这里 \(w,h,r\) 都是 \(N\) 的多项式大小，故 \(\log B_{w,r}\ll r\log N\)，其大于等于 \(P\) 的不同素因子至多 \(O(r)\)。因此整段可能发生损失的素数个数至多
\[
 O\left(\frac P H\sqrt H\frac N P\right)
 =O(N^{3/2}P^{-3/4}).
\]
按二倍区间求和，由 \(P\ge N^{6/7}\) 得总个数 \(O(N^{6/7})\)。每个至多损失 \(\log N\)，得到结论。
