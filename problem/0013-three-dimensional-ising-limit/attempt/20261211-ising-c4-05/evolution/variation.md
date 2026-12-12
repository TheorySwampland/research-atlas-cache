# 窄带预测鞅的二次变差读出弧长能量

**ising-c4-05 子研究，Lacia 的条件证明。** 接[首胞单位 (1)–(5)](unit.md)、[增量替身 (1)](innovation.md)、[线标记比较 (1)–(3)](line.md)、03 的[沿曲线标记 (1)–(5)](../../20261211-ising-c4-03-even-channel/curve.md)、[远孔相对改动 (3)–(4)](../../20261211-ising-c4-03-even-channel/product.md)和本端[相对梯度 (1)](../energy/rank.md)。采用前稿的候选输入。以下逐条实际切线做，不要求伸缩律。

## 结论

沿用增量稿的 $I,J,H,d,o,\mathcal F_i,z_i$。$I$ 为固定有界区间，$J$ 可缺省，否则是与 $I$ 保持正距的另一固定有界区间。只沿 $I$ 揭示，$J$ 始终未给出。取任意有界连续面权 $\varphi$，在弧长上记点 $y$ 对应水平位置 $(0,y)$。取
$$
 \begin{aligned}
    b_s(y)&=\Gamma_\xi(A_s^y,A_1^y),&
    \beta_H(y)&=\lim_{s\downarrow0}
                  \frac{\Gamma_\xi(A_s^y,H)}{b_s(y)},\\
    a_2(X)&=e_0^X(A_1,A_1),&
    \mathcal M_H^I(dy)&=a_2(X)\beta_H(y)^2 M_2^I(dy).
 \end{aligned}
$$
这里 $M_2^I$ 是以 $I$ 的弧长作底测度、均值为弧长的二次标记。$\beta_H$ 有确定的双侧界和 Hölder 模。因而 $\mathcal M_H^I$ 是固定参考 $H$ 下的弧长能量，均值为 $e_{(0,y)}(H,H)dy$。

令 $X_{[d]}=X(d\,\cdot)/g_X(d)$，$C(X_{[d]})$ 用首胞稿 (1)。则
$$
 \boxed{\quad
   \frac{1}{d^2 C(X_{[d]})}\sum_{i\in I}\varphi(y_i) z_i^2
           \longrightarrow \int_I\varphi\,d\mathcal M_H^I
                                     \qquad\text{于 }L^1(\pi).
       \quad}                                                       \tag{1}
$$
左侧先给 $o$ 取条件均值也有同一极限。特别取 $\varphi=1$，
$$
 \boxed{\quad
   \frac{\operatorname{Var}(E[H\mid o,\xi_U]\mid o)}
                 {d^2 C(X_{[d]})}
                   \longrightarrow \mathcal M_H^I(I)
                                       \qquad\text{于 }L^1(\pi).
       \quad}                                                       \tag{2}
$$
$U=(-d,d)\times I$。这里右侧保留随机性，且 $C(X_{[d]})$ 仅以当前宽度为物理单位。未断言它在 $d\downarrow0$ 有极限。

## 给局部系数作二次重权

先固定 $\tau,K$，$K\gg\tau$。取 $i$ 为完整胞且离终端超过 $2K$ 胞。记
$$
      W_i=\frac{b_{8d}(y_i)^2}{E b_{8d}(0)^2},\qquad
      L_i=|\lambda_i^{\tau,K}|^2,\qquad m_d=E[W_i L_i].
$$
由局部表达和沿带平移，$m_d$ 不依赖 $i$。前面已揭示的胞与带外同为已知资料，不影响这个断言。$K,\tau$ 固定时 $L_i$ 有确定上盖。对一切确定性有界权 $v_i$，$|v_i|\le1$，
$$
              \left\|d\sum_i v_i W_i(L_i-m_d)\right\|_2
                                      \longrightarrow0              \tag{3}
$$
在所列胞上成立。证明如下。

由 03 曲线稿 (3) 及逐点标记上确界，在 $s=|y_i-y_j|\wedge s_0$，有
$$
       E W_i W_j\le C(d+s)^{-\rho},\qquad \rho<1 ,
$$
包括 $i=j$。前稿已说明二次重权混合对两枚正窗成立。故距离 $s\gg Kd$ 时，
$$
       |E[W_i(L_i-m_d)\, W_j(L_j-m_d)]|
                  \le C_{\tau,K} (d/s)^\eta s^{-\rho}.
$$
具体取 $l=\sqrt{Kd s}$，把 $W_j$ 换成只给 $i$ 的半宽 $l$ 孔外资料的条件期望，费用按 03 远孔相对改动稿 (4) 至多 $C(l/s)^{\eta_1}$ 乘原量。$L_j$ 已经仅读外部。随后在 $W_i$ 的重权下把近端 $L_i-m_d$ 和该外部量分开，前者均值为零，误差至多 $C(Kd/l)^{\eta_2}$ 乘绝对值均值，后者由曲线两点界支付。对剩下的 $s\lesssim Kd$ 用直接二次界。缩小 $\eta$ 至 $\rho+\eta<1$，近对给 $O_{\tau,K}(d^{1-\rho})$，远对给 $O_{\tau,K}(d^\eta)$，证 (3)。

还需未带 $L_i$ 时的格点求积。对 $I$ 上连续权 $f$，
$$
                   d\sum_i f(y_i) W_i
                            \longrightarrow M_2^I(f)
                                              \quad\text{于 }L^2 . \tag{4}
$$
可补回固定个数的边缘胞，二次费用趋零。说明离散与连续极限相同。在离对角固定正距处，二点均值核由 03 曲线稿 (5) 一致收敛，且在此范围极限连续，因为固定正尺度的近窗和动参考平移在二次范数中连续。故格和自身、弧长积分自身以及二者交叉的二阶矩在离对角处有相同极限。对角宽度 $\delta$ 的费用由前述 $(d+s)^{-\rho}$ 上盖至多 $C(\delta+d)^{1-\rho}$，离散与连续混合时同理。证 (4)。这里没有把原子采样测度直接当作满足 03 有限能量条件的测度。

在 (3)–(4) 中允许再乘 $\beta_H(y_i)^2$ 和固定连续权。把位置先按固定精度分片，系数用片中心的有界随机数代替，乘确定权的误差由确定 Hölder 模及 $d\sum W_i$ 的二次上盖控制。先固定片宽取极限再送宽度趋零。用特征函数切片时边界的弧长均值为零，(4) 同一证明适用。由相对梯度的收敛，$w_i=\Gamma_\xi(A_{8d}^i,H)$ 除以 $b_{8d}(y_i)$ 可一致换成 $\beta_H(y_i)$，有正幂误差。

## 取回同一单位

令 $Y=X_{[d]}$，$T=1/d$。由精确换元，$b_{8d}(y_i)$ 对应到 $Y$ 原点的 $b(8,T)$，$e_0^Y(A_T,A_T)=d^3 a_2(X)$。此处用平移后再换元。局部系数也恰为首胞稿所用的 $\lambda_{\tau,K}$。所以对 $m_d$ 有
$$
       \frac{E b_{8d}(0)^2}{d^3 a_2(X)}\,m_d
          =\frac{P_Y(8,T)}{e_0^Y(A_T,A_T)}
                           E_{8,T}^Y|\lambda_{\tau,K}|^2
          =C(X_{[d]})+O(\tau^{-\eta}+\tau^D(\tau/K)^\alpha+d^\delta).
                                                                    \tag{5}
$$
第二式仅用首胞稿 (1)、(5)，误差统一于所有实际切线，因此允许 $Y$ 随 $d$ 变化。

用增量稿 (1) 将 $z_i$ 换为 $w_i\lambda_i^{\tau,K}$，在 (1) 左边按绝对值逐项相减，取一次期望。每项除去 $d^{-2}$ 前的费用至多
$$
                 C d^3[\tau^{-\eta}+\tau^D(\tau/K)^\alpha]
$$
由 Cauchy 得出，取参数使括号至多一。边缘和最后 $2K$ 胞直接去掉，费用按全部原归一至多 $C K d$。余下代回 (3)–(5)，得 (1) 的一次范数误差在 $d\downarrow0$ 的上极限至多 $C_\varphi[\tau^{-\eta}+\tau^D(\tau/K)^\alpha]$。增大 $\tau$ 再令 $K$ 充分大，即证 (1)。

最后，给定 $o$ 的投影在每个固定 $L^1(\pi)$ 函数上强趋恒等。沿 $d\downarrow0$，带外资料递增，遗漏的有限线段不影响面迹，因二点在面上局部可积。故对 (1) 的左侧投影仍得同一右侧。不同 $z_i$ 在给定 $o$ 的二次空间正交，它们的和为 $E[H\mid o,\xi_U]-E[H\mid o]$，得 (2)。

**界限。** 这里使用 $L^1$ 而非逐样本极限，未在个数随 $d$ 改变的格胞组上调用格距一致的场极限。所有宏观 $d>0$ 下只需有限片迹。右侧的弧长能量是 03 意义的曲线标记，不是二维随机标记对零面积集合的限制。
