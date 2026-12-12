# 分离型高自旋尾强制原子权均匀

ising-c4-02，Lacia。使用 [质量联合 (1)–(2)](../review/joint.md#纯角尾) 在伸缩不变概率上的版本和 [两侧高自旋读数 (6)](../spin.md#无平均的纯角尾)。以下条件命题不依赖额外角联络的存在。$\mu$ 是光面内部测度，$\rho$ 是共同交换谱上单份位置概率，按无量纲坐标 $y=x/\Lambda$ 读为均值零、方差一。

## 分离判据

设 $B>0$，$Y=Y^\natural_1$，$E(u)=\|(1+M^2)^{1/2}u\|^2$。在正质量静止标架 $L^2(dM;\mathcal N)$ 中取一个固定向量 $d_*\in\mathcal N$。记
$$
                  L=-2MS/(1+M^2),\qquad u(M)=d_* /(1+M^2).
$$
假定对每个 $0<a<b<\infty$ 有
$$
       R E\big(\mathbf1_{\{aR<|L|\le bR\}}(Y-u)\big)\to0 .
                                                                    \tag{1}
$$
例如若 $Y$ 与 $u$ 仅相差有限多个自旋即足够。结论为 [质量联合](../review/joint.md) 中
$$
             \boxed{\displaystyle \beta(dw)=\mathbf1_{0<w<1}\,dw .} \tag{2}
$$

**证明。** 写 $d_j=\Pi_j d_*$，令
$$
       \eta_R=\sum_{j\ne0} R\|d_j\|^2\delta_{|j|/R},
       \qquad s(M)=\frac{2M}{1+M^2},\quad w(M)=\frac1{1+M^2}.
$$
在 $[1,2]$ 上 $4/5\le s(M)\le1$。因此由 $M$ 在此区间的那部分上盖，结合 (1) 和 [两侧极限 (6)](../spin.md#无平均的纯角尾)，知 $\eta_R((1,2])\le C$ 一致于所有 $R>0$。有界 $R$ 只需 $d_*$ 的范数。由尺度换元及二幂求和，
$$
                        \eta_R((x,\infty))\le C'/x .
$$
取任意模糊聚点 $\eta$。对 $g\in C_c((0,\infty))$、$\psi\in C([0,1])$，按 (1) 及质量联合极限得
$$
  \int_0^\infty \frac{\psi(w(M))}{1+M^2}
           \int g(s(M)l)\,d\eta(l)\,dM
       = \frac{2B}{\pi}\int\psi\,d\beta
                              \int_0^\infty g(x)\frac{dx}{x^2}.
                                                                    \tag{3}
$$
用 $C_g s(M)/(1+M^2)$ 支配即可去质量端点。由此也排除 $\beta$ 在零或一的原子。因为 $w$ 一一对应，任意两个 $\int g(x)dx/x^2=1$ 的测试在内积分中必给几乎处处相同的值，且对 $M>0$ 连续，故处处相同。在 $M=1$ 取值即得 $\eta=c\,dx/x^2$。再由 $s(M)dM/(1+M^2)=|dw|$，(3) 迫使 $c=2B/\pi$ 并给 (2)。

## 均匀律的刚性

按 [接触稿 (1)](../contact.md#零质量边界值) 和 [08 的长度表示](../../20261211-ising-c4-08-even-spectrum/radial.md)，在正长度谱上
$$
             Z(\lambda)=\sqrt{\pi/2}\,d/\lambda .
$$
取向量态 $\langle d,\cdot\,d\rangle/\|d\|^2$，记其共同交换概率为 $\sigma$，在每个谱点的无量纲位置概率记为 $\rho_\omega(dy)$。$B>0$ 保证 $d\ne0$。按 $\lambda$ 变换到 $x=\lambda y$ 后，[质量联合 (1)](../review/joint.md#纯角尾) 的概率 $\beta$ 正是
$$
       \frac{|y|\,\rho_\omega(dy)\sigma(d\omega)}
             {\int |y|\,d\rho_\omega(y)d\sigma(\omega)}
         \quad\text{按 }(\omega,y)\longmapsto\rho_\omega(\{y\})
                               \text{ 的推前}.                      \tag{4}
$$
故 (2) 迫使几乎每份 $\rho_\omega$ 有且仅有两个原子。具体地，若 $t>1/2$，一份概率中至多有一个质量 $w\ge t$ 的原子，若其位置为 $y\ne0$，其余全部质量均不超过 $1-t$。由质心零，
$$
    \int_{\rho_\omega(\{y\})\ge t}|y|\,d\rho_\omega(y)
        \ \le\
    \int_{\rho_\omega(\{y\})\le1-t}|y|\,d\rho_\omega(y).
$$
若无该原子，左侧为零。对所有有理 $1/2<t<1$ 同时取等号，因为按 (4) 的平均是均匀律的两个等长区间。由 $\beta(\{0,1/2\})=0$ 和方差一，每份在零外几乎只含质量不等于 $1/2$ 的原子，且存在小于 $1/2$ 的非零原子。故必有一个非零位置的 $w>1/2$ 原子。对 $t>w$ 取有理数趋于 $w$，其余每个非零原子质量均至少 $1-w$，所以必须有且仅有另一枚，质量 $1-w$，也无位置零处的剩余质量。

反射使无量纲边际为偶。两原子情形由均值及方差得每个位置的原子质量为 $w=1/(1+y^2)$。因此以 $\bar\rho=\int\rho_\omega\,d\sigma$ 记边际，由 (4) 在 $y>0$ 换元并归一化可得
$$
           \bar\rho(dy)=\frac{2}{\pi(1+y^2)^2}\,dy,\qquad
                   B=\frac{\pi}{2}\|d\|^2 .                         \tag{5}
$$
后一式由 $B=\frac{\pi^2}4\|d\|^2\int |y|\,d\bar\rho$。注意 (1) 中的 $d_*$ 是质量坐标向量，这里 $d$ 在长度坐标中，未先认同两者。

## 一个排除条件

再若 $Y=u$ 在全质量上成立，且 $\|d_*\|=\|d\|$，则
$$
           2B=E(Y)=\|d\|^2 \int_0^\infty\frac{dM}{1+M^2}
                              =\frac{\pi}{2}\|d\|^2 ,
$$
与 (5) 矛盾。因此该额外前提下 $B=0$。仅有 (1) 时，还可用 (5) 的三次绝对矩发散，与任何能独立保证该矩有限的定理联用，例如在相应额外假设下的 [08 三阶矩提升](../../20261211-ising-c4-08-even-spectrum/ward/gain.md)。

(1) 的分离尚未在实际谱上证明。在 [径向对称的应力结论](tower.md) 的较强假设下可直接用一阶和式，无须先走原子分类。
