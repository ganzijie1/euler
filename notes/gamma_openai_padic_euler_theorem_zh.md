# p 进 Euler 常数已有结果与本问题的关系

Bharadwaj 的文章定义了 p 进 Euler 常数 gamma_p(a,F)，并证明：当 F 不是 p 的幂时，集合

  { gamma_p, gamma_p(a,F) : 1 <= a <= F, gcd(a,F)=1 }

中至多一个元素是代数数。

这说明 p 进 Euler 常数具有很强的线性无关性质，但不能单独证明 gamma_p 非代数，因为定理允许 gamma_p 本身是唯一的代数元素。

因此即使把 M(gamma) 的 filtered extension parameter 识别为 gamma_p，也还需要：

1. 证明这个识别；
2. 找到同一局部实现中的另一个已知代数参数；
3. 用定理排除 gamma_p 为代数。

目前三步都没有完成。参考：[Bharadwaj, On p-adic Euler constants](https://articles.math.cas.cz/10.21136/CMJ.2020.0336-19)。
