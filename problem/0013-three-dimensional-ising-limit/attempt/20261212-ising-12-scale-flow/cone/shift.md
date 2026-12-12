# 任意有限复热时的压力与二点修正

ising-12，Lacia。采用[截锥压力的逐纤维等式](fiber.md)和其上游。模型为三维单位键最近邻、精确临界、零场、无限体积自由态。固定一枚实际磁切线 $X$，$K_X(1)=1$，在增广网计算。沿用 $g,l,u_z,F_s,\kappa=\Lambda^2$，特别是 $g(S)=\int e^{-m^2/(2S)}d\rho_X(m)$。写 $\mathfrak d_X(f)=\int |f'|^2d\rho_X-\|\Lambda Jf\|^2$。这里 $f'$ 对质量求导。以下为条件稿。

## 在任意实点取边导数

取任意 $S>0,\ T\in\mathbb R$，令 $s=S/(1+T^2)$，

$$
 \begin{aligned}
  f_{S,T}(m)&=\exp\!\left(-\frac{1-iT}{4S}m^2\right),\qquad
  h_T(t)=\log\frac{1+t^2}{1+T^2},\\
  C_X(S,T)&=\frac{1+T^2}{\pi}\int_{\mathbb R}
   \frac{\log g(S e^{h_T(t)})-\log g(S)-l(S)h_T(t)}{(t-T)^2}\,dt .
 \end{aligned}
$$

则有精确等式

$$
 \boxed{\quad
    \frac{2S}{g(S)}\mathfrak d_X(f_{S,T})+C_X(S,T)
       =\frac{1+T^2}{\pi}
           \int_{\mathbb R}\frac{\|F_s(t)-F_s(T)\|^2}{(t-T)^2}\,dt
       =:Z_X(S,T)\ \ge 0 .
            \quad}                                                  \tag{1}
$$

等号在**任一对** $(S,T)$ 成立就推出整场伸缩固定。反之固定点上处处取等。这里 $T$ 是虚热时与实热时的有号比，$T=0$ 时 $Z_X(S,0)=R_X(S)$。

核对 (1)。沿 $T-iy$，$y\ge0$，对 $F_s$ 的模平方取对数，在 $y=0$ 的右导数依次为

$$
   \frac{2s}{g(S)}\|\Lambda J f_{S,T}\|^2,\qquad
    \frac{1-T^2}{1+T^2}l(S),\qquad
   -\frac1\pi\operatorname{pv}\int
            \frac{\log g(s(1+t^2))-\log g(S)}{(t-T)^2}\,dt .
$$

中项来自 $g(s((1+y)^2+T^2)/(1+y))$，末项是 $o_s$ 的对数模平方。基于[逐纤维指数域](fiber.md#固定一个动量的收缩)，固定 $S,T$ 时强导数存在。Poisson 边导数与逐纤维稿相同，右侧平方积分就是总导数乘 $-(1+T^2)$。用

$$
       \frac1\pi\operatorname{pv}\int\frac{h_T(t)}{(t-T)^2}\,dt
                =\frac{2}{1+T^2},\qquad
       \frac{2S}{g(S)}\|f_{S,T}'\|_{L^2(\rho_X)}^2
                =(1+T^2)l(S)
$$

得到 (1)。首式是 $\log|1+iz|^2$ 的 Poisson 导数，亦可直接分部积分。$C_X$ 的被积式在 $T$ 已消去一次项，绝对可积。若右侧为零，整条 $F_s$ 恒定，按[单窗严格性](fiber.md#单个热窗的严格性)即得结论。

## 二点修正是尺度导数

设 $S,T$ 预先固定。在实际切线集上取连续有界量

$$
     V(X)=-\frac{1+T^2}{2\pi}\int_{\mathbb R}\!
             \frac{\int_0^{h_T(t)}
                  (\log g_X(Se^x)-\log g_X(S))\,dx}
                          {(t-T)^2}\,dt .
$$

内层按有向积分读。换单位使
$g_{\sigma_b X}(S)=g_X(e^{-2b}S)/(e^b K_X(e^b))$，故

$$
            \left.\frac d{db}V(\sigma_b X)\right|_{b=0}=C_X(S,T).
                                                                    \tag{2}
$$

积分与导数均由 $C_T h_T(t)^2/(t-T)^2$ 支配，使用 $l$ 和它的对数导数一致有界。连续性来自二点与质量 Laplace 测度的紧段收敛和共同幂。因而

$$
      \boxed{\quad
           \mathfrak d_X(f_{S,T})\le0\quad
                     \text{对每枚实际切线 }X
                 \quad\Longrightarrow\quad\text{完整 C}.
           \quad}                                                   \tag{3}
$$

确实在该假设下 $C_X(S,T)$ 非负且在非固定集上处处严格正。若 C 失败，用 02 [原格回归端点 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件) 的非零测度得矛盾，最后接 07 [排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md) 和全实格距换元输入。即使将 $\mathfrak d_X(f_{S,T})$ 改为其乘 $2S/g_X(S)$ 后对预定紧参数集上的概率平均，结论仍成立，只需把 $V$ 一同平均。严格性逐参数成立，固定切线上的参数连续性由逐纤维稿的指数域保证。不对未知的实际符号作断言。

## 与无限虚热时的换算

取 $S$ 固定，$T\to+\infty$。用 03 [高斯压力 (1)](../../20261211-ising-c4-03-even-channel/support/gaussian.md) 的 $L_X(a)$，置 $a=1/(4S)$，则

$$
       \lim_{T\to\infty}\frac{Z_X(S,T)}{T}
       =\frac{2L_X(a)}{g(S)}
          +\frac1\pi\operatorname{pv}\int_{\mathbb R}
               \frac{\log g(S r^2)-\log g(S)}{(r-1)^2}\,dr .
                                                                    \tag{4}
$$

允许正无穷。第一项用实结构下复高斯共轭不变和 $4aT=T/S$。第二项在 $C_X(S,T)$ 令 $t=Tr$，去掉 $l(S)h_T(t)$ 的贡献为 $2l(S)/T$。$r=1$ 附近先作对称差，有共同二阶界。$r=0$ 附近的对数由 $C(1+|\log|r||)$ 支付，远端有 $C(1+\log|r|)/r^2$ 上盖。由支配收敛即得 (4)。

右端恰为 03 [单高斯严格下盖 (1)](../../20261211-ising-c4-03-even-channel/support/penalty.md) 的左项减右项。令 $x=\log|r|$，两支核合并为 $\cosh x/(\pi\sinh^2x)$，上式的 $\log g(S e^{2x})$ 是该稿的 $F(\tfrac12\log(2S)+x)$。此处只从有限参数恢复无穷端非负性，严格性仍应引用该稿，不从逐项严格取极限得到。另见 03 [复高斯尾斜率 (1)–(3)](../../20261211-ising-c4-03-even-channel/support/slope.md) 的幂权修正。02 [条带压力 (1)–(2)](../../20261211-ising-c4-02-entropy/isolate/poisson.md) 使用复预解窗 $(m^2+z)^{-1}$ 与特定回归平均。本稿 (1) 取有限复高斯、逐条切线。
