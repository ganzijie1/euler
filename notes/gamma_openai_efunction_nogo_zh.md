# E-function 旁路为什么不能单独分离 Gamma

有

  A(1) = integral from 0 to 1 integral from 0 to 1 of exp(-xy) dx dy
       = sum over n of (-1)^n divided by n! (n+1)^2
       = gamma + E_1(1).

左侧是一个 E-function 在 1 的特殊值，因此可以使用 Siegel--Shidlovsky 型结果研究 A(1) 与 exp(-1) 的关系。

但 E_1(1) = A(1) - gamma。若把 gamma 假设为有理数，只是说明 E_1(1) 与 E-function 特殊值相差一个代数数，并不会产生矛盾。Siegel--Shidlovsky 定理控制的是同一 E-function 系统的值，不能把这个差值中的 gamma 单独识别出来。

因此 E-function 理论可以支持指数动机的周期计算，却不能替代 M(gamma) 上的指数周期猜想。
