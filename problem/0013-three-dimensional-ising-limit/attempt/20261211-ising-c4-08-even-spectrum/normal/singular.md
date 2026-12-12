# 每枚实际切线上的位置概率纯奇异

本端 ising-c2-08，Lacia。用[五分之六壳 (1)](../pencil/shell.md)、[有限窗上的局域性输入](local.md)、02 [内部速度等号](../../20261211-ising-c4-02-entropy/review/internal.md)及[有限窗换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)的候选前提。采用 03 [短集合](../../20261211-ising-c4-03-even-channel/segment/small.md)的有界原函数和[局部振荡](../../20261211-ising-c4-03-even-channel/segment/rough.md)的自身采样方法。这里横向直接用平移缩小的实窗，避免再选一段调制频率。模型为[入口](../ATTEMPT.md)中的三维临界最近邻 Ising。以下只在上述剖面速度等号及壳估计均成立的扇区使用，尤其是居中翻号偶部分。

## 结论

在每枚实际切线 $X$，位置测度 $\mu$ 的交换谱几乎处处，其居中条件概率 $p$ 满足
$$
                      \boxed{\qquad p\perp dy .\qquad}              \tag{1}
$$
这排除任意正质量的绝对连续部分，允许其它成分同时存在。结论没有排除原子或奇异连续测度。特别地，(1) 是对条件概率的断言，所有条件概率的平均仍可有光滑密度。

还有一份小尺度读数。任取实 $\psi\in C_c^\infty(\mathbb R)$，$\psi'$ 非零。对任意内部单位向量的谱分布 $P(dp)$，在
$$
                P(dp)\,p(dx)\,|\psi'(u)|^2du
$$
下，以下实随机变量的绝对值依测度趋于无穷，
$$
       \boxed{\qquad
          \frac1r\int\psi\!\left(u+\frac{x'-x}{r}\right)dp(x')
                          \qquad(r\downarrow0).
          \qquad}                                                    \tag{2}
$$
可以取 $\psi$ 零积分，或另消任意固定有限阶矩。位移 $u$ 有明确的取样权，不主张每个固定 $u$ 成立。

## 单窗的能量估计

先在每枚实际切线的一份单位对数轨道窗上，取正紧 $b$ 带 $I$。记 $\rho$ 为完整横向位置概率，即 $p$ 经 $x\mapsto Y+x$ 的平移。记 $K=K_*=(2ab)^{1/2}$，$G_f=H_f/b=\rho(f)$。由[壳估计 (1)](../pencil/shell.md)，在该稿的稠密族 $z=\mathbf1_I(b)x_0$ 的有限张成上，对固定紧片内任意光滑实 $f$ 有
$$
 \begin{aligned}
       \|\mathbf1_{\{K>S\}} K G_f z\|&\le C_z S^{-2/3}\|f''\|_2,\\
       \|\mathbf1_{\{K\le S\}}K^2 G_f z\|&\le C_z S^{1/3}\|f''\|_2
                                            \qquad(S\ge1).
 \end{aligned}                                                       \tag{3}
$$
常数允许依赖紧片与 $I$。确实 $K\asymp\sqrt a$，第一式在高带按二幂求平方和，第二式在低带求和。$a\le1$ 部分用 $\|f\|_\infty\le C\|f''\|_2$。$z$ 本身有各阶 $K$ 图。

固定有界中心区间 $J$，$y\in J$，$0<r<1$。令 $f_y(x)=\psi((x-y)/r)$，$A_y=G_{f_y}$。由 03 [短集合的链式](../../20261211-ising-c4-03-even-channel/segment/small.md#短集合)，
$$
        \Gamma_y=\tfrac12[A_y,[K^2,A_y]]
                    =r^{-2}\rho(|\psi'((\cdot-y)/r)|^2).
$$
取有界光滑实函数 $\Phi$，$\Phi(0)=0$、$0\le\Phi'\le1$，令 $B_y=r\Phi(A_y/r)$。置
$$
    X_r=r\int_J\langle z,\Phi'(A_y/r)\Gamma_y z\rangle\,dy,\qquad
    U_r=\left(\int_J\|\Phi(A_y/r)z\|^2\,dy\right)^{1/2}.
$$
直接对 $y$ 积分有 $X_r\le\|\psi'\|_2^2\|z\|^2$。按实配对的交叉型与平方型，
$$
 \begin{aligned}
   X_r
      &=r\int_J\Re\big(\langle K A_y z,K B_y z\rangle
                          -\langle K^2 z,A_yB_y z\rangle\big)\,dy,\\
   \int_J\|K B_y z\|^2\,dy
      &\le X_r/r+C_z r^2\|\Phi\|_\infty^2 .
 \end{aligned}
$$
后式用 $(\Phi')^2\le\Phi'$。在第一行取 $S=Rr^{-3/2}$，$R\ge1$。$\|f_y''\|_2=r^{-3/2}\|\psi''\|_2$，故 (3) 在低带付 $C R^{1/3}r^{-2}$，高带付 $C R^{-2/3}r^{-1/2}$。对 $y$ 用 Cauchy 不等式，得
$$
  \boxed{\quad
      X_r\le C\left(R^{1/3} U_r+
               R^{-2/3}\sqrt{X_r}
            +(r^{3/2}R^{-2/3}+r^2)\|\Phi\|_\infty\right).
         \quad}                                                      \tag{4}
$$
常数只依赖 $z,I,J,\psi$ 和所取紧片。尤其 (3) 在固定紧片上的常数不随窗宽 $r$ 恶化，这正是本处需要五分之六壳的一致版本之处。

## 短集合和奇异性

若 $D$ 是长度 $0<q\le1$ 的任意 Borel 集，则
$$
      r\int_J\langle z,\mathbf1_D(A_y/r)\Gamma_y z\rangle\,dy
                                           \le C q^{4/5}.            \tag{5}
$$
取 $D$ 的任一紧子集，用总长小于 $2q$ 的开集覆盖，取光滑 $\Phi'$ 在紧子集为一、支撑在该开集、值在 $[0,1]$，其从零积分的原函数模不超过 $2q$。在 (4) 中有 $U_r\le C q$，令 $R=q^{-3/5}$，用平方配方吸收 $\sqrt{X_r}$ 项即得。对有限测度取内正则并逼近即可，零长集合也有零读数。这里量词对每个 $r$ 保持相同的上盖。

取非零的 $\psi$ 同时满足 $\int\psi=0$，令 $D=[-q,q]$，$q<1/2$。在任一固定的概率 $\rho$ 下，Lebesgue 微分定理与奇异部分的零密度给
$$
                  A_y/r\longrightarrow0
                              \qquad(dy\text{ 几乎处处}).
$$
写 $w(y)dy$ 为 $\rho$ 的绝对连续部分。同样在几乎处处有
$$
             r\Gamma_y\longrightarrow w(y)\|\psi'\|_2^2 .
$$
上述两式仅需光滑紧支卷积核和定义分解的微分结论，在每一份谱概率上单独成立。对 $y$ 和 $z$ 的谱分布先用 Fatou，再用 (5)，令 $q\downarrow0$，得到 $\int_J w\,dy=0$ 于这份谱几乎处处。取可数区间穷尽及稠密族，正乘子 $\rho_{\rm ac}(\mathbb R)$ 为零。其可测性也可将 $w(y)$ 取为二幂球平均的下极限后对 $y$ 积分。

## 进一步的自身采样

由刚得的奇异性，现在对任意 $\psi$ 都有 $A_y/r\to0$ 于 $dy$ 几乎处处。给定 $C_0>0$，取固定有界 $\Phi$ 满足前述条件且 $\Phi'=1$ 于 $[-C_0,C_0]$。因 $\Phi(0)=0$，支配收敛给 $U_r\to0$。在 (4) 中先送 $r\downarrow0$ 再送 $R\to\infty$，得 $X_r\to0$。将 $\Gamma_y$ 展开并令 $y=x-r u$，其中 $x$ 按 $\rho$ 取样。这给 (2) 中落在 $[-C_0,C_0]$ 的事件质量趋零，先附加 $x-r u\in J$。对固定向量可扩大 $J$，因为 $\rho$ 总质量一且 $u$ 落在固定紧支。所得乘子上盖 $\|\psi'\|_2^2$ 一致，故由稠密性适用于各个向量。

最后两项都与共同横向平移无关，可以去掉 $Y$。对 (1)，02 的位置换元保留奇异性，故从单位窗几乎处处直接得到指定切线。对 (2) 要保留**全体实半径**的极限。可在第一步把所有横窗用同一实际切线的单位表达。具体地，$X_t=\sigma_tX,\ 0\le t\le1$，将位于 $X$ 的中心和半径 $(y,r)$ 分别改为 $(e^{-t}y,e^{-t}r)$，所乘函数在 $X_t$ 中取 $\psi((e^t x-y)/r)$。外部带和中心区间可先放大固定倍。上游[移频壳的证明](../pencil/shell.md)只用共同紧支、二阶导数范数上盖及统一的低频截断，因此允许这种一致的可测中心族。$K$ 的型链式沿中心逐纤维，(3)–(4) 至多多付固定常数。读数 $A_y/r$ 仍以原 $r$ 为分母。由 02 的单位换元把任意固定 $X$ 的向量作为整个窗中的同一截面，即给所述的 (2)。若只使用与中心无关的剖面，前面的 (1) 不受影响。
