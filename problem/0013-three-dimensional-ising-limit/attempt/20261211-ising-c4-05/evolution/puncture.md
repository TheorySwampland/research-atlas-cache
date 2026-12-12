# 逆质量梯度对远处窄条的条件波动

**ising-c4-05 子研究，Lacia 的条件证明。** 接[两端分解 (1)–(7)](endpoint.md)及其候选输入，另用[远表补全](../energy/profile.md)、t16x 的[单环估计 (2)](../../20261211-ising-kac-fold/generator/offset.md)、[位置偏移 (6)](../../20261211-ising-kac-fold/generator/loss.md)及 03 的[曲线标记 (3)](../../20261211-ising-c4-03-even-channel/curve.md)。本页把给定穿孔平面的估计放在**磁窗振幅**的平方空间中，给定的是测试端以外的一切面资料。未得所需小量。

## 条件波动

取前稿的左、中央、右三枚小矩形。$O_-$ 可取为左窗稍大的矩形，同右窗有正间隔。$J_+$ 是固定有界开区间，内含右窗第一坐标投影的正厚邻域。对左侧位置 $x\in O_-$、$0<d<1$，令
$$
   T_{x,d}=J_+\times(x_2-d,x_2+d),\qquad
   \Pi_{x,d}=E[\,\cdot\,\mid \xi_{\mathbb R^2\setminus T_{x,d}}] .
$$
$J_+$ 与 $O_-$ 的第一坐标投影隔正距。这样 $\Pi_{x,d}$ 是原面概率 $\pi$ 下的条件期望。它在 $L^2(O_-\times\pi)$ 上按 $x$ 逐个作用，记为 $\Pi_d$。可由第二坐标平移酉搬运零高度中心的固定投影，故可测。

对正高度预测 $u=u_F$ 定义
$$
    W_l u(x,\xi)=\sqrt{d_2(l)}\,\Gamma_\xi(A_l^x,F),\qquad
    \mathcal V_d(Du;O_-)=
          \limsup_{l\downarrow0}\|(1-\Pi_d)W_l u\|_{L^2(O_-\times\pi)} .
$$
这里 $d_2(l)\asymp l^{-3}$，采用[平方标定](../energy/square.md)的常数。$W_l$ 在固定正高度和固定 $l$ 的值允许依赖 $F$ 的实现。其极限范数为 $\|{\bf1}_{O_-}Du\|_{\mathscr E}$，由平方标定及紧片上逐点的一致界。对两份预测相减，立得
$$
       |\mathcal V_d(Du;O_-)-\mathcal V_d(Dv;O_-)|
                            \le \|{\bf1}_{O_-}D(u-v)\|_{\mathscr E}.
                                                                    \tag{1}
$$
故极限上确界给出只依赖梯度的半范数，并唯一延到闭梯度空间。特别可用在 $D q_{c/N}(f_N)$ 上。下文只用此延拓，不直接对 $q$ 写给定底面的正高度协方差。

## 结论

取
$$
                 0<\gamma<\frac{3/2-\beta}{1+\beta},\qquad
                    t=c/N,\quad d=t^\gamma,\quad c>0 .
$$
若 $\Lambda_a$ 在某条实际切线的线段内部非零，则在该条切线上可取三个固定小矩形和实的中央窗 $\chi$，使 $f_N=\chi e^{iNx_2}$ 满足
$$
    \boxed{\qquad
           \mathcal V_{t^\gamma}(D q_t(f_N);O_-)
                        \ge c_* t^{\,2\beta-1}
                     \qquad(N\ge N_*).
           \qquad}                                                  \tag{2}
$$
可交换左右端。几何和 $\chi$ 不需随 $\gamma,c$ 变化，常数允许变化。若每条切线在这类几何上均能对某个允许的 $\gamma,c$ 及趋于无穷的子列给 $o(t^{2\beta-1})$，则按 t13t [内段选择 (1)](../../20261211-conformal-locality/light/selection.md)及其上游即得完整 Comparator C。与[穿孔真面 (3)](hole.md)相比，此处只要求控制一枚远端条带产生的条件波动，代价是需有指定幂次。

## 窄条与全消矩

采用前稿记号，但窄条窗 $b$ 取实偶 Schwartz 函数，
$$
    C(v)=\int b(s)e^{ivs}ds,\qquad
    C\in C_c^\infty((-1,0)\cup(0,1)),\quad C\ge0 .
$$
选在所需 $\ell/r$ 附近严格正。此时 $\int s^j b(s)ds=0$ 对全部 $j\ge0$。前稿及[正高度稿](strip.md)的结论不变。在横距展开中 $e\cdot e_1$ 由几何有正下界，因而令 $s=Nr(e\cdot e_2)$ 后，光滑振幅及相位关于 $r,\ell$ 的任意固定有限阶导数只多出 $1+|s|$ 的固定幂。用 $b$ 的迅降支配。平面窄条的二次矩上盖按宽度 $2^j t$ 作二幂分解，每档只有固定次数的 $2^j$ 代价。频率上盖中对 $s$ 的分部积分同样成立。取三枚窗使 $\mathcal L[w_-]\ne0$。

记 $Y_y=X(y,t)$、$u_z=E[X(z,t)\mid\xi]$，$\phi_y=\int H_N(y,z)u_z\,d^2z$。写
$$
   B_{l,y}(x)=\sqrt{d_2(l)}\,\Gamma_\xi(A_l^x,Y_y),\qquad
   U_l(x)=\int B_{l,y}(x)\phi_y\,d^2y .
$$
则在任意这样的 $O_-$，
$$
 \begin{aligned}
   \|U_l\|_{L^2(O_-\times\pi)}
        &\longrightarrow\|{\bf1}_{O_-}U_-\|_{\mathscr E}
                           \le C_c t^{2-2\beta},\\
  \int_{O_-} E[(W_l u) U_l]\,d^2x
        &\longrightarrow\int_{x\in O_-} D u\,U_-\,d\mu              \tag{3}
 \end{aligned}
$$
对每个正高度预测成立，配对为双线性。这里及以下先固定 $N,t$，最后再送 $N$ 到无穷。由[相对梯度 (1)](../energy/rank.md)，$B_{l,y}$ 可换为
$\sqrt{d_2(l)}\,\Gamma_\xi(A_l^x,H) B_y(x)$，$B_y=D u_y$。误差在这个平方空间趋零，因给定 $t$ 后点壳的上界在 $y$ 所取紧片上一致。对 $W_lu$ 同样换元。固定 $t$ 时所乘各随机系数有确定上界，位置有连续版本，故按标记收敛和二次上盖或有限块逼近即得 (3)。上盖用[两端分解 (2)](endpoint.md)及[正高度稿 (2)](strip.md)。

下证
$$
   \boxed{\qquad
    \limsup_{l\downarrow0}\|\Pi_d U_l\|_{L^2(O_-\times\pi)}
       \le C_{\epsilon,c}\big[t^{3-2\beta-\epsilon}
                              +t^{3-\beta}d^{-1}g(d)\big]+O_j(t^j),
       \qquad}                                                      \tag{4}
$$
末项对任意固定 $j$，常数可依赖 $\gamma$。取 $\epsilon>0$ 足够小，右边为 $o(t^{3/2})$。

## 把左端振幅换成局部振幅

令 $D_-$ 为固定闭矩形，含 $O_-$ 及左窗的正厚邻域，与 $J_+\times\mathbb R$ 隔正距。写 $B^0_{l,y}=E[B_{l,y}\mid \xi_{D_-}]$，$r=t\vee|x-y|$。在 $l\ll t$，有
$$
              |B_{l,y}-B^0_{l,y}|\le C r B_{l,y}.                   \tag{5}
$$
说明逐底面比较。$r$ 充分小时，在原格取 $x,y$ 附近两个互隔半盒。$|x-y|\gg t$ 时各取半宽 $r$ 的小固定倍。否则 $x$ 端取半宽 $c_0t$，另一端取高度 $t$ 的清洁内盒。第一端侧顶预测减去其最小值，第二端同样中心化，两者的振幅积与原协方差双向可比，用[贴壁比较](../wall.md)和 07 [近端首档](../../20261211-ising-c4-07-radial-comparison/shell/entrance.md#近端的有限尺度估计)的逐壁 Harnack 论证。两内预测不随固定大底片以外的改动而变。包住两处的半宽 $C_0 r$ 侧顶面，在远处补表前后相对密度为 $1+O(r^{1+\kappa})$。这是[远表补全](../energy/profile.md#远表补全)以 $r$ 为单位，远端尺度为常数倍 $1/r$。给定这层壁和内部底面，外部改变不再影响内表。因此两份协方差之差至多 $C r^{1+\kappa}$ 乘两振幅之积。$r$ 有固定下界时仍只需固定倍比较，由相同的两处振幅均只读 $D_-$ 内部得到，可再缩小半盒以留余量。对改动的底面作条件平均，先固定 $l,t$ 传整面和片迹极限，再去点窗宽，得 (5)。对于较远的 $x,y$，常数可依赖本页固定几何。

以 $B^0$ 替换 $U_l$ 中的 $B$，记结果为 $U_l^0$。有
$$
     \limsup_l\|U_l-U_l^0\|_2\le C_{\epsilon,c} t^{3-2\beta-\epsilon}.
                                                                    \tag{6}
$$
这里取 $l\downarrow0$。先不乘 $\phi_y$，令
$$
         R_l(x)=\int_{I_-}(t+|x-y|)B_{l,y}(x)\,d^2y .
$$
标记极限及 t16x 的位置偏移上盖给 $\limsup_l\|R_l\|_2\le C t^{3/2}g(t)$。具体地，绝对位移部分用[位置偏移 (6)](../../20261211-ising-kac-fold/generator/loss.md)的绝对值证明，面窗取覆盖 $I_-$ 的固定光滑权。$t$ 部分在 $|x-y|\ge t$ 由位移支付，首档在[单环 (2)](../../20261211-ising-kac-fold/generator/offset.md)证明中可将圆盘位移直接换成 $t$，因为该处上界仅用位移不超过 $C_0t$。又
$$
              \limsup_l\left\|\int_{O_-}R_l(x)^2d^2x\right\|_2
                                              \le C t^{-C_0'} .
$$
确实在固定紧几何内 $B_{l,y}\le C t^{-C_1}\sqrt{d_2(l)}\Gamma_\xi(A_l^x,H)$，由 (5) 所用的两处振幅分解及[点标记 (5)–(6)](../../20261211-ising-c4-03-even-channel/mark.md)在 $t$ 到一之间的多项式下界。参考振幅平方积分二次范数由标记上盖控制。

而 $\|\sup_{y\in I_-}|\phi_y|\|_p\le C_{\epsilon,p}t^{3/2-\beta-\epsilon}$ 对任意固定 $p<\infty$。逐点任意矩见前稿 (7) 后，$y$ 导数由 $H_N$ 的一阶导和点壳上确界有固定多项式上盖，故取网距为 $t$ 的足够高固定幂的网，再取充分高矩即可。用 (5) 后作 Hölder，把 $R_l$ 的积分平方在一次和二次界间插值，取 $p$ 充分大并预留一半 $\epsilon$ 即得 (6)。

## 左端离标记较远的环

在 $r_0\le |x-y|<2r_0$ 的一档，$r_0\ge d/8\gg t$，令 $V_{l,r_0}$ 为 $U_l^0$ 的这一项。则
$$
            \limsup_l\|V_{l,r_0}\|_2
                        \le C_c t^{3-\beta} r_0^{-1} g(r_0).         \tag{7}
$$
为保留有号积分，先对 $t$ 层磁窗
$$
                 \Phi_y=\int H_N(y,z)X(z,t)\,d^2z
$$
做估计。对任意 $n$，
$$
          |E[\overline{\Phi_y}\Phi_{y'}]|
                 \le C_{n,c} t^{3-2\beta}
                         (1+|y_2-y_2'|/t)^{-n}.                    \tag{8}
$$
$|y_2-y_2'|\le C t$ 时用条带二次界。否则记 $s=|y_2-y_2'|$。在 $|z_2-y_2|,|z_2'-y_2'|\le s/4$ 附近，二点核乘两份振幅 $a$ 对 $z_2$ 的 $j$ 阶导数关于 $z_1,z'_1$ 的绝对积分至多 $C_j s^{1-2\beta-j}$，因 $2\beta>1$ 和分离二点导数界。先以 $z_2=y_2$ 为中心 Taylor 展开，对多项式用 $b$ 的全消矩，余项任意获得 $t/s$ 的幂。将截断的多项式补回时，其尾由迅降的任意阶支付。原积分的任一远尾可先将相应条带按宽度 $2^k t\gtrsim s$ 分档，再用二次条带界、迅降和 Cauchy，即得 (8)。

现在 $B^0$ 只读左片。把 $u_z$ 换成 $X(z,t)$ 后给定真面，平方范数只增不减。再按分离组相对密度上盖，把左片和右侧的整份正高度磁窗换成独立边际，费用为固定倍。因而对任一固定 $x$，平方上盖为常数倍
$$
       \iint_{\text{本档}} E[B^0_{l,y}(x) B^0_{l,y'}(x)]\,
                     |E[\overline{\Phi_y}\Phi_{y'}]|\,d^2y\,d^2y'.
$$
由 (5)、非负性和单环稿 (2) 证明中的两点上盖，第一份期望的 $l\downarrow0$ 上极限为
$$
       \le C r_0^{-3}g(r_0)^2(t/r_0)^2
                           (1+(|y-y'|/r_0)^{-\rho}),\qquad \rho<1 .
$$
在固定 $t$ 也有与 $l$ 无关的有限常数上盖，可按上一节的参考振幅比较取积分上极限。配 (8)，两份面积积分给 $C r_0^4(t/r_0)$，因为先对 $y'_1$ 积分的奇性幂严格小于一。乘回常数，得 (7)。这里若仅取逐个磁窗的三角不等式，就会丢失平方中的 $t/r_0$。按滑动幂求和，所有这些环的代价至多 $C_c t^{3-\beta}d^{-1}g(d)$。条件投影后仍成立。

## 标记近处与外表条件化

最后在 $|x-y|<d/8$ 中，$\Pi_{x,d}$ 不改 $B^0_{l,y}$。有
$$
        \sup_{|x-y|<d/8}
                      \|\Pi_{x,d}\phi_y\|_\infty = O_j(t^j)
                                \qquad\text{任意固定 }j.            \tag{9}
$$
塔式性质把 $\Pi_{x,d}u_z$ 换为正高度点给定条带外面记录后的预测。对 $|z_2-y_2|<d/4$ 及 $z_1$ 在右窗内，用[点壳导数](../../20261211-conformal-locality/local/point.md)给 $z_2$ 的各 $n$ 阶导数一致上盖 $C_n d^{-n-\beta}$。因 $t/d=t^{1-\gamma}$，与 (8) 相同的消矩证明给 (9)，其余用 $|u_z|\le C g(t)$ 和 $b$ 的迅降。$\int_{I_-} B^0_{l,y}d^2y$ 的二次范数有固定多项式上盖，已见 (5)–(6) 的证明。代入后连同远环与局部替换费用即得 (4)。

由 (3)–(4) 及正交投影，将两槽同时拆成 $\Pi_d$ 与 $1-\Pi_d$ 两项，得
$$
 \left|\int_{x\in O_-} D u\,U_-\,d\mu\right|
   \le o(t^{3/2})\|{\bf1}_{O_-}D u\|_{\mathscr E}
                  + C_c t^{2-2\beta}\mathcal V_d(Du;O_-).
$$
小量与 $u$ 无关，故以 (1) 延至 $u=q_t(f_N)$。前项为 $o(t)$，而左侧由[两端分解 (1)–(2)](endpoint.md)为 $t$ 的严格非零倍加 $o(t)$。得 (2)。

**复核界限。** 此处的条件化在近端振幅和另一端条带被给定的原面律上操作，未把 $\pi$ 的条件期望当作 $M$ 重权下的条件期望。保留 $\limsup_{l\downarrow0}$，未交换近端标记、条带宽和频率三种极限。若逆波的外区梯度具有所需的条带稳定性，就足以排除缺陷。现有论证只证了与它配对的双磁波的条带外投影小。
