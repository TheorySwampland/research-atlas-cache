# 二次相位的双频核与 Hardy 压缩

ising-03，Lacia。2026-12-12 UTC。采用[模谱 (1)–(4)](balance/modulus.md)及[通量 (1)](balance/flux.md)的全部候选输入。在实际切线上的伸缩不变直积分，容许总量无穷。只取翻号偶、正质量、可分重数。$\mathscr K=L^2(dm;\mathcal W)$，$B$ 是内部几何伸缩生成元，$\mathscr F_M$ 是该稿中以负号作 Fourier 变换的酉 Mellin 变换。以下 $b,c$ 都是伸缩频率，**不**是外部光面动量。$P_0=\mathbf1_{\ker\Lambda}$ 约化 $B$，写作 $P_0(b)$。整锥标准投影 $E$ 和剩余群生成元 $L$ 在质量平凡化中只作用于重数。未假定 $P_0$ 约化 $E$。

## 读数

有弱可测算子族 $\Xi(c,b):\mathcal W\to\mathcal W$，对 Lebesgue 几乎处处的 $(c,b)$，
$$
 \boxed{\quad
    \Xi(c,b)^*\Xi(c,b)
       =1-E+E f_c(-b-2L)- f_c(b)P_0(b)=:G_c(b),
    \qquad f_c(t)=\frac1{1+e^{\pi(t-c)}} .
 \quad}                                                           \tag{1}
$$
以 $X_c$ 记按 $b$ 乘 $\Xi(c,b)$ 的收缩。令 $\Pi_\tau$ 为用核 $e^{ibr}/\sqrt{2\pi}$ 的酉变换把乘 $\mathbf1_{r<\tau}$ 搬至 $b$ 轴得到的投影。$Y_R=T_R^*BT_R$，$T_R=e^{i\pi/4}e^{-iR\Lambda^2}\mathcal U_{2R}^{-1}e^{-iRM^2}$。对几乎处处的 $c$ 同时对所有 $0<R<\infty$，
$$
  \boxed{\quad
     \mathscr F_M f_c(Y_R)\mathscr F_M^{-1}
         = f_c(b)P_0(b)+ X_c^*\Pi_{\frac12\log R}X_c .
    \quad}                                                       \tag{2}
$$
若 $v\in\mathscr V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 且 $\widehat v=\mathscr F_Mv\in L^1(db;\mathcal W)$，
$$
  \boxed{\qquad
      (\mathscr F_M M T_1 v)(c)
         =\frac1{\sqrt{2\pi}}\int_\mathbb R
                              \Xi(c,b)\widehat v(b)\,db
                      \qquad\text{几乎处处}.
       \qquad}                                                   \tag{3}
$$
特别，(1) 是这个无界算子的双频核在每一对频率的模方公式，(2) 还保留不同输入频率的相对相位。没有在零测对角线上取值。

## 证明

令 $R=e^{2r}$，把[通量稿 (1)](balance/flux.md)的右边换元为 $dr$。于是
$$
     A v(c,r)= e^{icr-r}(\mathscr F_M M T_{e^{2r}}v)(c)
$$
从共同图连续延拓为 $\mathscr K\to L^\infty(dc;L^2(dr;\mathcal W))$ 的收缩。由
$$
    e^{-r}M T_{e^{2r}}=\mathcal U_{e^{-r}} M T_1\mathcal U_{e^{-r}}
$$
有 $A\mathcal U_{e^t}v(c,r)=A v(c,r-t)$。左侧定义中的单位相位正是为了去掉输出伸缩。先在共同图计算，再由连续性延拓。

取可数稠密有理线性空间及其全部有理时刻的伸缩，去掉公共零集。每个剩余的 $c$ 上得到收缩 $A_c$，由强连续性交织全部实参数。以正号变换 $r$，交织即表示
$$
     \frac1{\sqrt{2\pi}}\int e^{ibr}A v(c,r)\,dr
                             =\Xi(c,b)\widehat v(b)
                  \quad\text{在 }L^2(db;\mathcal W).
$$
确实两端都按 $e^{itb}$ 作用，故变换后的收缩与每个 Borel 窗交换。应用于可数正交基乘有界整数区间的特征函数，拼接即可取联合可测的列代表。由区间局部化及可数有理组合得逐点收缩，仍仅去掉联合零集。

通量两端 $0,\infty$ 给 $A_c^* A_c=Q_\infty(c)-Q_0(c)$，先对可数稠密输入极化，再连续延拓。按 $B$ 分解即得 (1)。保留时间上端 $R$ 得 (2)，先用有理端点，再用强连续性。若 $\widehat v$ 可积，反变换右侧给连续的 $r$ 函数，范数一致不超过 $\|\widehat v\|_1/\sqrt{2\pi}$。它在每个紧 $c$ 窗上也是 $L^2(dc;\mathcal W)$ 连续的。左侧原定义在同一空间连续，因为 $M T_R v$ 在正紧 $R$ 段连续。因此可取 $r=0$，得 (3)。所用输入在共同图稠密，可沿 $\mathcal U_{e^t}$ 以光滑紧支近似单位卷积。

## 非标准部分的必要条件

若同一网满足 $P_0=0$，则 $G_c(b)$ 在 $E$ 上为 $(1+e^{-\pi(b+c+2L)})^{-1}$，在 $1-E$ 上为一。零长度排除可另用 07 [单原子反证 (1)](../20261211-ising-c4-07-radial-comparison/commutator/exclude.md)，须先核网和扇区。固定上述满测集内的 $c$，写 $Q=\mathscr F_M f_c(Y_1)\mathscr F_M^{-1}$，则
$$
       Q(1-Q)=X_c^*\Pi_0(1-X_cX_c^*)\Pi_0 X_c .
                                                                 \tag{4}
$$
左边无核。因此非零 $w\in L^2(db;(1-E)\mathcal W)$ 的 $\Pi_0 X_c w$ 不可能仍在 $X_c L^2(db;(1-E)\mathcal W)$ 中，连 $\Pi_0 X_cw=0$ 也不可能。对 $1-\Pi_0$ 同理，因为 $X_c w$ 已在该空间。

若 $E=0$ 且 $\mathscr K\ne0$，几乎每个 $c$ 必有正测度的 $b$ 集使 $\Xi(c,b)$ 为非满的等距。否则 $X_c$ 酉，(4) 右侧为零。特别排除这种情形下的有限重数。真实无限重数下，非满等距未被排除。标准部分上的模方也不能确定其列在不同频率的内积，仍缺把 (2) 的相位限制送回应力列的一步。
