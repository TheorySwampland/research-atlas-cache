# 用分离磁窗的一次物理时间导数读取双标记

采用[支撑外梯度 (2)–(7)](outside.md)、[对称核 (1)–(7)](hessian.md)、[两种标记互换 (1)–(3)](swap.md)，07 [磁强入口 (1)–(3)][entrance]，03 [小片质量 (1)–(3)][mass]和 t16x [逐槽修正 (1)–(5)][velocity]、[物理短时 (1)–(2)][contact]及其候选前提。固定实际切线。用 $P_t=e^{-tA},\ \mu=\pi M_2,\ B_t[g]=D P_t\xi(g)$。取实光滑紧支面窗 $f,g,\varphi$，要求 $g$ 的支撑与前后两者各有正距，不限制 $f,\varphi$ 的相对位置。$g_X(t)$ 为磁二点平方根，与窗 $g$ 分开。

## 结论

令 $U$ 为 $g$ 支撑的有界开邻域，选到其闭包与 $f$ 的支撑互隔。则
$$
 \boxed{\quad
          \int_U B_t[g](y) D_U V(f)(y)\,M_2(dy)
                 \longrightarrow
             J(f,g):=\iint f(x)g(y) S(x,y) M_1(dx)M_1(dy)
                     \quad\text{于 }L^1(\pi).
       \quad}                                                       \tag{1}
$$
这里 $S(x,y)$ 是[对称核 (1)](hessian.md)的实对称应力迹核。特别 $J(f,g)=J(g,f)$，虽然左端两种窗的位置不同。还可直接测
$$
 \boxed{\quad
        \lim_{t\downarrow0} E[e^{i\xi(\varphi)} V(f) A P_t\xi(g)]
                          = E[e^{i\xi(\varphi)}J(f,g)] .
       \quad}                                                       \tag{2}
$$
左边亦为
$$
      \lim_{t\downarrow0}\frac1t
        E[e^{i\xi(\varphi)}V(f)(\xi(g)-P_t\xi(g))].
$$
这里 $V(f)$ 和指数权都在同一张原始真面，未对二者作条件投影。所有满足上述支撑条件的 (2) 左边等于零，当且仅当该切线有尺度律。此零值尚未证明。尤其 (2) 在交换 $f,g$ 后仍满足距离条件时，两份原始读数相等。

## 磁强入口测度在小格上的上盖

先设 $g\ge0$。在任意固定紧片上用边长 $s$ 的格，$s=t,2t,\ldots$ 到小常数，最后另取固定档。在每格 $D$ 上有
$$
       0\le B_t[g](y)
           \le C_g\sum_{s\ge t}\frac t s\,
                   Z_{s,D_s(y)}
                         \frac{M_1(D_s(y))}{M_2(D_s(y))},
                \qquad y\in D_s(y).
                                                                    \tag{3}
$$
$D_s(y)$ 表相应网格片，最后固定档面积尺度与一可比，常数允许依赖紧集。对所有固定 $n<\infty$，$Z_{s,D}\ge0$ 有一致 $n$ 次矩。若另一紧片 $E$ 离所取紧片有正距，还满足
$$
           E\left[(1+M_1(E))\sum_D M_1(D) Z_{s,D}^n\right]
                                    \le C_{n,E}.                    \tag{4}
$$
并且在距 $\operatorname{supp}g$ 至少 $c>0$ 处，包括无穷远，
$$
     \sup_{\operatorname{dist}(y,\operatorname{supp}g)\ge c} B_t[g](y)
                 \le t\,Y_{g,c},\qquad
     \sup_{t\le t_c}\|Y_{g,c}\|_{L^n(\pi)}\le C_{g,c,n}.
                                                                    \tag{5}
$$
允许 $Y_{g,c}$ 随 $t$ 改变。以上皆先在 $\mu$ 下解释。

详细地，将 $g$ 端的点 $z$ 按到 $y$ 的距离分档。$s=t$ 取 $|y-z|<C_0t$，其余取固定倍 $s$ 的环。以 $b_D$ 表[标记互换稿](swap.md)中的 $s$ 档响应。对 $y\in D$，由[磁强入口 (3) 的两端比较][entrance]，每档对 $B_t[g]$ 的贡献至多
$$
          C_g\,\frac{t}{b_D^2}\widehat M_{1,t}(D^+),\qquad
      \widehat M_{1,t}(dz)
                =\frac{1}{t}\Gamma_\xi(X(z,t),H)\,d^2z .
$$
$D^+$ 为固定倍加宽。事实上在分离档两低根条件协方差至多两份近端振幅的乘积，归一 $y$ 后消去该端的近振幅，换成 $z$ 的参考响应又付一份 $b_D^{-1}$。中心档只用 $y$ 端至 $c t$ 的振幅乘 $C g_X(t)$，此档 $\Gamma_\xi(X(z,t),H)\asymp g_X(t)b_D$。各正高度点的窄窗替换及根宽极限按[入口稿 (3)][entrance]即可。固定参考的高度可大于所用紧集尺度，此时先取小档上限充分小，最后一档统一用固定步清洁比较。对 (5) 在 $z$ 端取固定小半盒，减极值中点，近振幅受 $C_{g,c}\Gamma_\xi(X(z,t),H)$ 控制。其余向 $y$ 的条件响应与参考比较一致有界，在 $y$ 无穷远处用 07 [全局两端比较][far]的同一外壁势估计。故 (5) 可取固定倍 $\widehat M_{1,t}(\operatorname{supp}g)$，它的高矩由[小片质量][mass]和固定尺度比较得到。

写
$$
     M_1(D)=L_1 s g_X(s)b_D,\quad M_2(D)=L_2 s^{-1} b_D^2,\qquad
     \widehat M_{1,t}(D^+)=L_* s g_X(s)b_D .
$$
于是 (3) 取 $Z_{s,D}=C L_*L_2/L_1$ 即得。$L_1,L_2$ 及倒数、$L_*$ 的各阶正矩在给定大固定倍 $s$ 之外的底面后仍一致有界，见[小片质量 (1)–(2)][mass]。$\widehat M_{1,t}$ 中的点可用参考窗中心在相同高度、宽度为固定倍 $t$ 的正磁平均作上盖，按清洁 Harnack 双向比较。$t/s$ 与一可比时直接以常数控制 $L_*$。

为证 (4)，$s$ 足够小时，$b_D$ 与大固定倍 $s$ 以外的振幅可比；$M_1(E)$ 也可用只读远离 $D$ 的非负量上盖，先用有限宽度的近端振幅再取极限。由[小片质量 (2)–(3)][mass]，$E[(1+M_1(E)) b_D]\le C s/g_X(s)$，这里两片距离离零。将前述条件矩用于 $L_1 Z_{s,D}^n$，每片费用至多 $C s^2$，求和证 (4)。若要避免将上盖替身传到切线，固定宽度时也可先在原格用上述可比替身把两端振幅限制在彼此互隔的小片，给定所取内片外的背景后对比值作条件矩上盖，最后传递只含原条件磁窗的乘积。有限个较大档用普通高矩即可。由同样估计及 Jensen，
$$
        \sup_{0<t<t_0}\left\|\int B_t[g]\,dM_2\right\|_{L^n(\pi)}
                                \le C_{g,n}.                        \tag{6}
$$
确实在每档先用 $M_1(D)$ 作权，有 $\left(\sum_D M_1(D)Z_{s,D}\right)^n\le (\sum M_1(D))^{n-1}\sum M_1(D)Z_{s,D}^n$。期望用总质量的高矩及 (4) 中 $2n$ 次矩支付，再以 $\sum t/s=O(1)$ 求和；远端用 (5) 和参考总质量矩。

## 读取带记录的迹

取 $E=\operatorname{supp} f$，$F=\overline U$，再为 $F$ 取稍大固定紧邻域。按[对称核 (2)](hessian.md)，左端只需要处理双标记 $M_1(dx)B_t[g](y) M_2(dy)$。对 $S_l$ 取[标记互换稿](swap.md)中的高度截断，$0<l\le1/2$。证明
$$
       \limsup_{t\downarrow0}
         E\int_E\int_F |S-S_l|\, M_1(dx) B_t[g](y) M_2(dy)
                               \le C l(1+|\log l|).                  \tag{7}
$$
用 (3)，每档是[标记互换稿 (2)][swap]的 $\widetilde\sigma_s$，取 $i=1,j=1,q=2$，另乘 $Z_{s,D}$，再付 $t/s$。该额外乘子在 $\widetilde\sigma_s$ 下有一致二次矩，见 (4)。当 $s\le l$ 时，$S_s-S_l$ 在这份未加乘子的测度下二次范数至多 $C l(1+|\log l|)$，由[标记互换稿 (3)][swap]。对 $S-S_s$，直接以原 $\sigma_{12}$ 二次范数 $C s(1+|\log s|)$ 乘
$$
       \left(E\left[M_1(E)\sum_D
                   Z_{s,D}^2\frac{M_1(D)^2}{M_2(D)}
                              \right]\right)^{1/2}
                       \le C\sqrt s\,g_X(s) .
$$
末式代入 $L_1,L_2$，$b_D$ 的幂恰相消。故此项至多 $C s^{3/2-\beta}(1+|\log s|)$，在带 $t/s$ 的和中趋零。对 $s>l$ 各档，按同一 Cauchy 和 $S-S_l$ 的 $\sigma_{12}$ 上盖，先固定 $l$，有限档的总费用因 $t/s$ 趋零。得 (7)。

在固定 $l$ 时把 $S_l$ 截至有限半径 $R$，尾费用至多 $C R^{1-p}$ 加趋零项，$p>1$。确实在 $s\le l$ 用[互换稿 (3) 后][swap]对 $\widetilde\sigma_s$ 一致的远壳界及 (4)；在 $s>l$ 同上一段。固定 $R,l$ 后所得核在互隔紧片有确定位置连续模及确定上盖。用有限位置网格、[磁强入口 (1)][entrance]及 $M_1(E)$ 的二次矩，得 (1) 对该截断核成立。可先将 $U$ 指标改成在 $\operatorname{supp}g$ 附近为一的固定紧支光滑截断，差由 (5) 在此步消去。由 (7) 及右端的 $\sigma_{11}$ 收敛，先送 $R$ 再送 $l$，即得 (1)。

## 转成实际时间导数

在 (2) 中将 $\exp(i\xi(\varphi))$ 换为 $E_s=\exp(i P_s\xi(\varphi))$，取 $s=t^8$。误差至多
$$
      C_{f,g,\varphi} s g_X(s)\, t^{-1}g_X(t)=o(1).
$$
这里用[磁短时][contact]、$V(f)$ 的二次上盖及 $\|A P_t\xi(g)\|_\infty\le C_g t^{-1} g_X(t)$，后者将正高度磁点在其尺度的小壳替换后求高度导数，见[点插入][point]。在 $V(f)$ 中先只留 $d\ge t^3$ 的各环，所得记作 $V_*$。按[单环上盖][annulus]，
$$
        \|V(f)-V_*\|_2\le C_f t^3 g_X(t^3).
$$
由于 $\|A P_t\xi(g)\|_2\le C_g g_X(t)$（由短时界及谱演算），替换费用至多 $C t^{3-4\beta}$。$V_*$ 的梯度范数至多 $C_f t^{3/2}g_X(t^3)$，而在 $U$ 内与 $D_U V(f)$ 的差至多 $C t^{3(p-\beta)}$，用[支撑外梯度 (4)](outside.md)。

现作真面能量配对
$$
   E[E_s V_* A P_t\xi(g)]
      =E\int E_s D V_* B_t[g]\,dM_2
             +i E\left[E_s V_* \int B_s[\varphi] B_t[g]\,dM_2\right] .
                                                                    \tag{8}
$$
可先截 $V_*$ 后取极限。确实两窗互隔，用 (5)、(6) 将整面分为距 $g$ 正距的部分和距 $\varphi$ 正距的部分，有
$$
            \left\|\int |B_s[\varphi]B_t[g]|dM_2\right\|_2
                                          \le C(s+t).
$$
因此末项趋零。第一项在 $U^c$ 仅付 $C t^{5/2}g_X(t^3)=o(1)$，在 $U$ 用上述梯度误差和 $\|B_t[g]\|\le C\sqrt t\,g_X(t)$，付 $C t^{3(p-\beta)+1/2-\beta}=o(1)$。于是 (1) 及 $E_s$ 有界且按概率趋原指数权给出 (2)。有号窗用两份光滑非负窗之差，仍保留所需的分离。差商式由正时间积分及右导数极限得到。

## 去掉指数窗的位置限制

若对全部上述测试 (2) 为零，固定 $f,g$，取任意紧支光滑 $\varphi$。将 $g$ 按网格宽度 $h$ 的光滑分割写成 $O_g(h^{-2})$ 个小窗之和，记作 $g_j$，可保留 $\sum|g_j|=|g|$。对每个小窗以 $\varphi(1-\chi_j)$ 作指数测试，$\chi_j$ 在 $\operatorname{supp}g_j$ 邻域恒一，支在稍大的固定倍方片内，$0\le\chi_j\le1$。由 Wick 上盖，$\|\xi(\varphi\chi_j)\|_n\le C_{\varphi,n} h^2g_X(h)$ 对每个固定 $n$ 成立。取高阶矩后全部小窗的最大值按概率趋零。故在右端对小窗求和时，指数可改回同一 $\varphi$，所付由可积的 $\iint |f g S|\,M_1M_1$ 乘趋零的有界误差控制。于是
$$
                 E[e^{i\xi(\varphi)}J(f,g)]=0
                        \qquad(\text{任意 }\varphi).
$$
按有限维 Fourier 唯一性及可数生成，$J(f,g)=0$。对可数稠密位置测试同时成立，得 $S=0$ 于每个互隔紧片的 $\sigma_{11}$。由[标记互换 (1)][swap]、[支撑外梯度 (5)](outside.md)得到尺度律。反之若有尺度律，$V(f)=\Delta\xi(f)$，以 (2) 左边作分离磁点导数，原面反射迫使其在零处为零。可用固定支撑余量的清洁壳读出导数并与二次向量配对。本文未以无指数权的一份均值代替这些带记录的测试。

[entrance]: ../../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[mass]: ../../../20261211-ising-c4-03-even-channel/mass.md
[velocity]: ../../../20261211-ising-kac-fold/generator/velocity.md
[contact]: ../../../20261211-ising-kac-fold/generator/contact.md
[far]: ../../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性
[point]: ../../../20261211-conformal-locality/local/point.md
[annulus]: ../../../20261211-ising-kac-fold/generator/annulus.md
[swap]: swap.md
