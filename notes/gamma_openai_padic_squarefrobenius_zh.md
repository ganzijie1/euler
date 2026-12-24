# 方形相对链上的 Dwork Frobenius 系数

取 Frobenius 提升 phi(x,y)=(x^p,y^p)，并令

  theta(u)=sum c_n u^n = exp(pi(u-u^p)).

在标准 Dwork 比较中，二形式 dx dy 的 Frobenius 拉回为

  Phi(dx dy) = p^2 x^(p-1) y^(p-1) theta(x y) dx dy.

对复侧周期矩阵中的方形链 gamma_square，p 进对应链按同一坐标归一化时，逐项积分得到

  integral Phi(dx dy)
  = sum over n of c_n p^2
    (integral x^(p+n-1) dx)
    (integral y^(p+n-1) dy)
  = sum over n of c_n/(n+1)^2
  = I_p.

常数项 theta=1 给出 1。标准 splitting-function 展开

  theta(u) = 1 + pi u + O(pi^2)

于是

  I_p - 1 = pi/4 + O(pi^2),

故 I_p-1 非零。

这一步已经把候选非对角项具体化为 Dwork 系数提取。尚需严格确认：Fresan--Jossen 的 blow-up 后二维商中的扩张坐标，正是方形链 Frobenius 系数 I_p-1，且没有来自三角链和边界同伦的额外校正。
