# 双指数坐标插值行的精确公分母

沿用[原点坐标](gamma_ein_double_zh.md)，\(x=e^w-1\)。固定 \(d\ge3\)，允许整系数多项式
\[
 P(w,x,F_d,\ldots,F_J),\qquad \deg_w P\le s .
\]
记 \(B_{n,s}\) 为所有 \([x^n]P\) 的最小正公分母。对 \(p>d\)，写 \(N=\lfloor n/p\rfloor,\ u=\min(s,N),\ v=\lfloor(N-u)/d\rfloor\)。则
\[
 v_p(B_{n,s})=u+2v+\mathbf1_{\{u>0,\ N-u\equiv d-1\bmod d\}}.
\]
这是乘以 \(n!\) 后各行最大公因子的等价公式，因为 \(n![x^n]\) 由 \(w\) 导数作整系数第一类 Stirling 变换得到。

## 局部证明

把每个对数因子中出现的分母 \(p\) 赋值记为 \(a\)。若 \(a\ge1\)，其占用的次数至少为 \(p^a\ge p(1+d(a-1))\)。每个 \(F_j\) 中序号为 \(k\) 的项占用次数至少 \(dp\lfloor k/p\rfloor\)，分母赋值不超过 \(2\lfloor k/p\rfloor\)。若有 \(t\) 个对数因子带 \(p\) 分母，写
\(h=\sum_{a>0}(a-1)+\sum_k\lfloor k/p\rfloor\)，则 \(t+dh\le N\)，赋值损失至多 \(t+2h\)。

这里取整时有一处需要注意。如果 \(t\) 比 \(u\) 少一，省下的一个单位与余数合并可能多容纳一个 \(F_d\) 的贡献。因此
\[
 v_p(B_{n,s})=\max_{0\le t\le u}\left(t+2\left\lfloor\frac{N-t}{d}\right\rfloor\right)
 =u+2v+\mathbf1_{\{u>0,\ N-u\equiv d-1\bmod d\}} .
\]
每减少 \(d\) 个对数单位，目标值减少 \(d-2\)，直接检查最后一个不完整区间得到右式。

取达到最大值的 \(t\) 和 \(q=\lfloor(N-t)/d\rfloor\)，使用
\(x^{n-p(t+dq)} w^t F_d^q\)。取全部对数的第 \(p\) 项、全部指数积分的第 \(p\) 个求和项且取其最低次幂，恰达到所需赋值。其余项严格较差，因为在预算 \(t+dq\) 下，减少任何正数的对数单位都无法保持 \(t+2q\) 的损失，而所有对数单位用满且某个 \(a>1\) 时，上界 \(t+2h\) 严格大于实际损失。故需所有 \(q\) 个 \(k\) 都等于 \(p\)，这里用到要达到 \(2\lfloor k/p\rfloor\) 且有正损失必须 \(k=p\)，同时无多余次数容纳无损失项。

当 \(d=3\) 时可用 \(V=bU-a\) 代替 \(w\)，对 \(p\nmid2b\) 结论相同。展开 \(V^t\) 后低于 \(t\) 次的对数项由相同预算排除。

## 总量

当 \(0\le s\le n\) 时，
\[
 \log B_{n,s}=\frac2d n\log n+
 \left(1-\frac2d\right)n\log(s+1)+O_d(n).
\]
事实上每个大素数贡献的指数为 \(2N/d+(1-2/d)\min(s,N)+O(1)\)。对第一项用阶乘分解，对第二项在 \(n/s\) 处分段并用 \(\sum_{p\le x}\log p/p=\log x+O(1)\)，\(s=0\) 单独处理。有限个小素数由整导数性质贡献至多 \(O_d(n)\)。因此相对 \(n!\) 可以约去的因子的对数为
\[
 (1-2/d)n\log\frac{n}{s+1}+O_d(n).
\]
