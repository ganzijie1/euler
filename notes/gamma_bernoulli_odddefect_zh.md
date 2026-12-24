# 圆分与指数周期之间的平移代价

在[奇数窗口](gamma_bernoulli_oddrational_zh.md)的逐素数赋值为零的空间上，记质量、调和项为 \(s,a\)，二次型范数为 \(\|w\|\)。对复数 \(z\) 令
\[
 C_N(z)=\sup_{w\ne0}\frac{|zs-a|}{\|w\|}.
\]
则
\[
 C_N(z)\asymp 1+\frac{N^2}{\log N}|z-\gamma|
\]
一致成立。证明为将 \(T_N(s,a)\asymp(s\gamma-a)^2+s^2(\log N/N^2)^2\) 取对偶。下界单独取 \((s,a)=(0,1),(1,\gamma)\)，上界用三角不等式。限制到有理列或整数列，因齐次性和有理核稠密性，上确界不变。

## 对平移论证的影响

若有理线性映射 \(\lambda\) 固定 1，并在本问题所用的数域上有定义，则在这些有理列上
\[
 \lambda\left(\sum_nw_n(\gamma+\log n-f_n)\right)
 =s\lambda(\gamma)-a.
\]
所以若要求相应的算子范数为 \(o(N^2/\log N)\)，必有 \(\lambda(\gamma)=\gamma\)。若允许 \(O(N^2/\log N)\)，对任意固定形式参数 \(z\) 都得到这个增长上界，但参数能否定义在真实数值关系的商空间上仍是独立问题。具体地，在 \(\mathbb Q+\mathbb Q\gamma\) 上允许 \(z\ne\gamma\) 的有理线性映射存在，当且仅当 \(\gamma\) 无理。

这给出了以此二次型为控制量时的定量限制。其证明没有排除其他比较结构。
