# 远距磁窗的边际微分与同一单腿常数

用[未给定字母微分 (1)](response.md)的同一核和单位。$\sigma$ 表固定场的磁插入，二点为 $|x-y|^{-2\Delta}$。对 $v\in E$ 使用[三点式 (1)][three]的符号
$$
 \langle O_v(z)\sigma(x)\sigma(y)\rangle
      = c(v)\,\frac{|x-y|^{3-2\Delta}}{|z-x|^3|z-y|^3}.            \tag{1}
$$
这里只用三点式的定义段，不用那篇对峰列的重数限制。对互异点组 $\mathbf x=(x_1,\ldots,x_n)$ 写 $S(\mathbf x)=\langle\prod_i\sigma(x_i)\rangle$。取
$$
 \mathcal I_v(\mathbf x)=
 \lim_{\delta\downarrow0}\left[
     \int_{\min_i|z-x_i|>\delta}
             \left\langle O_v(z)\prod_i\sigma(x_i)\right\rangle d^3z
                     -4\pi n c(v)\log(1/\delta)\,S(\mathbf x)\right].
                                                                        \tag{2}
$$
以两两分离的光滑紧支窗列 $\mathbf h$ 积分时同写 $S(\mathbf h)$、$\mathcal I_v(\mathbf h)$。

## 分离窗公式

取[精确报告][K]保留的局部奇字母读数 $H_i$。给定 $Q$ 后期望为 $\overline H_i$。设 $\mathfrak a$ 是其在单位磁态上的远距系数。它非零，由[单磁腿 (1)][leg]的固定倍数下界及径向谱。读数的号选到 $\mathfrak a>0$。设
$$
     Z_L(h)=\mathfrak a^{-1}L^{\Delta-3}\sum_i h(i/L)H_i ,
              \qquad Z_L(\mathbf h)=\prod_s Z_L(h_s) .
$$
格胞中心的有界偏移可统一放进 $i$。存在 $\zeta>0$ 和一份实线性泛函 $B(v)$，使
$$
 \begin{aligned}
    \nu_* Z_L(\mathbf h)&=S(\mathbf h)+O_{\mathbf h}(L^{-\zeta}),\\
    D\omega(0)[v]Z_L(\mathbf h)
      &=n\,[4\pi c(v)\log L+B(v)]\, S(\mathbf h)
                                      +\mathcal I_v(\mathbf h)+o(1).
 \end{aligned}                                                        \tag{3}
$$
$B(v)$ 不依赖窗或磁腿数。$L$ 不是必须走完的分块层数，它表示在已经冻结的字母律内把磁窗读到多远。

## 球面投影与单腿碰撞

用[径向量子化][radial]、[奇磁投影][odd]及[球面相容][K]的候选结论。将局部奇读数 $Y$ 支撑取在半径 $s$ 内，$d\gg s$。若它在半径 $2s$ 的球面外有范数至多 $M$ 的代表，取二次范数即可，则在 $d$ 球外可写
$$
     Y=\mathfrak m(Y)\sigma(0)+
                    O_\infty\big(M(s/d)^{\Delta+\zeta}\big),
       \qquad |\mathfrak m(Y)|\le C M s^\Delta .                    \tag{4}
$$
这里等号只指对外读数的配对，主项取同一外侧的代表。用固定倍率核平滑，把首个单重磁能级和有隙余谱分开即得。等价地 $\mathfrak m(Y)=\langle \sigma(\infty)Y\rangle$，故平移整个读数不变。磁点先用定比分离球壳作局部代表。对 $Y=\overline H_i$ 用 (4)，各腿留固定比例互离缓冲并逐个替换，得 (3) 第一行。分离点核光滑，求和换成积分只需通常 Riemann 误差。

对 $O_v(z)\sigma(0)$，$s=|z|$，两腿分别用半径 $s/8$ 的代表，故 $M\le C s^{-3-\Delta}$，(1) 给 $\mathfrak m=c(v)s^{-3}$。由 (4) 得去掉此项的近端余量 $O(s^{-3+\zeta})$，其余点距零统一有正下界。无穷远尾为 $O(|z|^{-6})$，如[未给定微分](response.md)的反演估计。故 (2) 存在，且在点组的分离紧集上一致收敛。


在字母单位中固定
$$
               b_v(z)=\mathfrak m(O_{v,r}(z)\,\overline H_0).
$$
原点选在本胞的磁腿位置。$z$ 在有界集时 $b_v$ 有界。$s=|z|\gg1$ 时，先用 (4) 将 $\overline H_0$ 在 $s/4$ 球外换为 $\mathfrak a\sigma(0)$，误差 $O(s^{-\Delta-\zeta})$。在 $z$ 附近把代表半径换成 $s/8$，用 (4) 的系数上盖得
$$
        b_v(z)=\mathfrak a c(v)s^{-3}+O(s^{-3-\zeta}).
$$
故 $\mathfrak a^{-1}\int_{|z|\le l} b_v(z)\,d^3z
=4\pi c(v)\log l+B_0(v)+O(l^{-\zeta})$。对同一对插入，向距 $d\gg 1+s$ 的外部预测，(4) 给首项 $b_v(z)\sigma(0)$ 及上盖为
$$
                   C (1+s)^{-3} d^{-\Delta}
                                ((1+s)/d)^\zeta                    \tag{5}
$$
的余项。小 $s$ 时用固定 $r$ 的上盖。上述估计可先在磁腿缩窗前做，再对外球面取代表。不需要把相碰的磁场当作普通随机点值。

## 逐腿相加

在[未给定微分 (1)](response.md)中，$L_v$ 项对每腿给一个固定磁系数 $\mathfrak m(\partial_{L_v}\overline H_0)/\mathfrak a$，由 (4)。对体积分，固定一组格点，宏观位置 $\mathbf x$ 在分离紧集。取小 $\delta>0$，各格腿的 $\delta L$ 球互离。球内以 $d=c_{\mathbf h}L$ 应用 (5)，其余腿照常替换。乘上磁单位后，每腿得
$$
     [4\pi c(v)\log(\delta L)+B_0(v)]S(\mathbf x)
        +O(\delta^\zeta)+O_\delta((1+\log L)L^{-\zeta}).
$$
球外在任意固定的宏观紧集内可用 (4) 及 $O_v$ 的尺度律，得到 (2) 内相应的挖孔积分。宏观远尾也一致。确实各 $H_i$ 先取半径 $c_{\mathbf h}L$ 的代表，乘 $L^\Delta$ 后一致有界，在远端用同一反演估计。故可对格点组取 Riemann 和，先 $L\to\infty$ 再 $\delta\downarrow0$，得到 (3) 第二行，其中 $B(v)=B_0(v)+\mathfrak m(\partial_{L_v}\overline H_0)/\mathfrak a$。

## 去掉单位后的单射

固定非负非零分离双窗 $\mathbf p$。对 $n$ 腿定义
$$
  \mathcal L_v(\mathbf h)=S(\mathbf p)^{-n/2}
       \left(\mathcal I_v(\mathbf h)
           -\frac n2\frac{S(\mathbf h)}{S(\mathbf p)}
                                      \mathcal I_v(\mathbf p)\right). \tag{6}
$$
(3) 给出双窗归一后的冻结微分趋于 (6)。取 $\mathbf p^\lambda$ 为每窗按 $h^\lambda(x)=\lambda^{-3}h(x/\lambda)$ 稀释，则
$$
             \mathcal L_v(\mathbf p^\lambda)
                  =8\pi c(v)\lambda^{-2\Delta}\log\lambda .        \tag{7}
$$
这是因为 (2) 的挖孔尺度除以 $\lambda$。若所有 (6) 为零，先得 $c(v)=0$，从而由 (1) 得 $\mathcal I_v(\mathbf p)=0$。此时 (2) 是绝对收敛的积分，由[整体检出 (2)][detect]得 $v=0$。故可以选固定有限张 $\mathbf h$ 使它们的 (6) 张成 $E^*$。这一步包含与所有磁二点正交的方向，单独使用 (7) 一般做不到。

[three]: ../../20261211-conformal-locality/choice/drift/coefficient.md
[detect]: ../../20261211-conformal-locality/choice/variation/injective.md
[K]: ../../20261211-ising-c4-07-radial-comparison/spectrum/lift.md
[leg]: ../../20261211-ising-c4-02-entropy/balance/leg.md
[radial]: ../../20261211-conformal-locality/radial/space.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
