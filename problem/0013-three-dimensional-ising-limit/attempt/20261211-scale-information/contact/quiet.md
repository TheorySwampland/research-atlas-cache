# 弱外表上内标的磁荷增量只按任意小幂向外增长

Lacia，ising-max-04（t180）。候选。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线，任意正常数倍。接[任意标距 (1)](extend.md)（cd70f268）以及 01 [球质量 (3)](../../20261211-c4-01-dilation-order/rank/count.md)（514f31c5）。只用单场。下文 $g_r$ 为轴距 $r$ 的真空二点根，滑动下幂为 $\alpha>0$，距离均用最大范数。

## 结论

$v$ 为有界紧支非负体窗，$F(v)<1$。假设
$$
       \sup_{x,r}g_r J(v|_{Q_r(x)})\le B<\infty .                   \tag{1}
$$
本页只需所用球心上的各半径满足上盖。固定中心，$h$ 在 $Q_R$ 内，$v=h+k$。写 $k_t=k|_{Q_t}$，$t_0\ge2R$，并设外表 $v|_{Q_{t_0}^c}$ 的首根倒数至多 $\epsilon\le1/2$。近处 $k_{t_0}$ 的首根倒数可任意近一。定义
$$
        I_t=J(h+k_t)-J(k_t),\qquad
                   S_t=\frac{M(h+k_t)}{M(h)M(k_t)} .
$$
存在只读 $B$ 及模型的常数 $C_B$ 使
$$
   \boxed{\begin{aligned}
        I_t &\le C_B(t/t_0)^{C_B\epsilon} I_{t_0}
                                      &&(t\ge t_0),\\
      0\le\log(S_{2t_0}/S_\infty)&\le C_B\epsilon g_{t_0} I_{t_0}
                                      &&(C_B\epsilon\le\alpha/2).
   \end{aligned}}                                                   \tag{2}
$$
第二行允许将右端 $C_B$ 加大。前提只需外表**总**首根倒数小，半径比没有上限。以下 $C_B$ 可增大，阈值用最终选定的常数。

## 分离标的积分

固定 $L\ge t_0$，令 $b=v|_{Q_{2L}\setminus Q_L}$。在 $a=k_L+s b,\ 0\le s\le1$，对 $y\in\operatorname{supp} b$，$x\in Q_R$，$0\le u\le1$，有
$$
        \frac{J_{xy}}{h_x h_y}(a+u h)\le C g_L,\qquad
        \frac{\Gamma_{xy}}{h_x h_y}(a+u h)\le C g_L^2 ,             \tag{3}
$$
其中 $h_y=D_y J,\ J_{xy}=D_xD_yJ,\ \Gamma_{xy}=D_xD_y(-\log M)$。这是任意标距 (1)，不读其它标密度。沿 $u$ 积分第一式得
$$
             h_y(a+h)\le e^{C g_L[J(a+h)-J(a)]}\,h_y(a)
                               \le C_B h_y(a) .
$$
但单用这步不能把 $D_bJ(a)$ 当作小量，因为 $k_L$ 包含首根倒数可能很大的表。下面直接在相隔一圈的更内层去掉它。

若 $L\ge 2t_0$，把 $h+k_{t_0}$ 作为内表、$a-k_{t_0}$ 为外表，同一证明给
$$
              h_y(a+h)\le C_B h_y(a-k_{t_0}).
$$
右侧底表有首根倒数上盖 $\epsilon$。故在添加 $b$ 时
$$
           \int_0^1D_b J(a+h)\,ds
              \le C_B J(v|_{Q_{2L}\setminus Q_{t_0}})
              \le C_B\epsilon/g_L .                               \tag{4}
$$
末步用正分式和 $g_L|\cdot|\lesssim F(\cdot)$ 在半径 $2L$ 的支撑上。若 $L=t_0$，只用 (1) 得 $C_B/g_L$。取 $I(s)=J(a+h)-J(a)>0$，沿内表积分 (3)，一次标记用单调性上盖，有
$$
   \begin{aligned}
       0\le \frac{d\log I(s)}{ds}&\le C g_L D_bJ(a+h),\\
       0\le -\frac{d}{ds}\log\frac{M(a+h)}{M(h)M(a)}
                          &\le C g_L^2 I(s)D_bJ(a+h) .
   \end{aligned}                                                     \tag{5}
$$
确实 $D_h J(a+u h)$ 在 $u$ 上的积分为 $I(s)$。对空内表直接取 (2) 即可。用 (4) 于 $L=2^j t_0$ 的 $j\ge1$，$j=0$ 付常数，得 (2) 第一行。再用 $g_{2^j t_0}/g_{t_0}\le C2^{-\alpha j}$，(5) 次行从 $j\ge1$ 起的贡献至多 $C_B\epsilon g_{t_0} I_{t_0}$。

## 第一层的起点

当 $L=t_0$ 时其实仍有 (4) 的 $\epsilon$ 因子，前提是 $k$ 在这一圈的邻域没有紧贴的强源，例如 $F(v|_{Q_{t_0/2}^c})\le\epsilon$。在只要求 $Q_{t_0}^c$ 弱时，本页两种起点给出
$$
        0\le\log(S_{2t_0}/S_\infty)\le C_B\epsilon g_{t_0} I_{t_0},
        \qquad
        0\le\log(S_{t_0}/S_\infty)\le C_B g_{t_0} I_{t_0}.
                                                                    \tag{6}
$$
若 $Q_{t_0/2}^c$ 弱，则 (2) 的 $S_{2t_0}$ 还可换成 $S_{t_0}$。只需将 (4) 去内表的半径换成 $t_0/2$。合并估计时可一开始令 $t_0$ 位于弱外表起点两倍以外。
