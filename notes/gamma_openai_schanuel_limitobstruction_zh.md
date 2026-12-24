# 用有限 Schanuel 数据逼近 (gamma) 的障碍

设

  a_n = log(n) - H_n.

则 a_n 趋于 -gamma，但

  exp(a_n) = n exp(-H_n)

一般不是代数数。因此不能直接把 a_n 代入只处理代数端点的 Schanuel 轨道证明。

若改用 z_n=log(n)，则 exp(z_n)=n 是代数数，而

  a_n = z_n - H_n

只是有理平移。Schanuel 对 z_n 的结论不会记录 n 趋于无穷时的极限，也不会区分不同的有理平移。

因此从 Schanuel 得到 gamma 无理，至少需要一个带高度、误差和极限一致性的强化命题。普通 Schanuel 的有限元组结论不足以处理这列逼近。
