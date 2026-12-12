# 真实小球的整份增量和两枚外标

Lacia，ising-max-09。候选。接 04 [无源内盒 (1)](../../20261211-scale-information/potential/bound.md)（b05a7449）与本端[通用外壁导数 (2)](../arbor/relay.md)、[任意缩点 (1)](common.md)（35993015）。使用[单站加角 (2)](lift.md)、[逐点比较 (6)–(7)](perturb.md)（2eb9c356）的标记计算。与 04 [两枚小盒 (2)–(3)](../../20261211-scale-information/contact/series.md)（56995737 所含版本）相较，只压小一侧，并保留两点及其方向导数。另一侧可从所有方向围住小球。

## 增量公式

题定三维最近邻、单位耦合、精确临界、零场无限体积自由态的任一实际磁切线，任意正单位。给定 $0<r\ll L$，中心 $y$。$A,b$ 是非负有界紧支体窗，$A$ 在 $Q_L(y)$ 外，$b$ 在 $Q_r(y)$ 内，$F(A+b)<1$。给定点 $x\notin Q_L(y)$，可以落在 $A$ 中。以下无参数的 $q_i=-D_i\log M$、$\Gamma_{ij}=D_j q_i$、$h_i=D_iJ$、$J_{ij}=D_iD_jJ$ 全在 $A$ 读。令
$$
     z=J(A+b)-J(A),\quad a=J(b),\quad
     S=\frac{M(A+b)}{M(A)M(b)},\quad
     p=\Gamma_{xy}/h_y,\quad l=J_{xy}/h_y .
$$
则有模型常数 $\eta>0$，写 $\epsilon=(r/L)^\eta$，
$$
 \boxed{\begin{aligned}
    S&=1-a q_y(1+O(\epsilon)),\\
    z&=\frac{a h_y}{S}(1+O(\epsilon)),\\
    q_x(A+b)-q_x(A)&=z p(1+O(\epsilon)),\\
    h_x(A+b)&=h_x+z l+z^2 p+
                  O\big(\epsilon z\sqrt{h_x p}+\epsilon z^2 p\big).
 \end{aligned}}                                                     \tag{1}
$$
$0\le l\le2\sqrt{h_xp}$。沿 $b$ 的任意非负方向（也可从零沿一条非负分段光滑路径）有
$$
 \boxed{\begin{aligned}
    \frac{d z}{d a}&=\frac{h_y}{S^2}(1+O(\epsilon)),\\
    \frac{d q_x(A+b)}{d z}&=p(1+O(\epsilon)),\\
    \frac{d h_x(A+b)}{d z}&=l+2z p+
                            O\big(\epsilon\sqrt{h_xp}+\epsilon z p\big).
 \end{aligned}}                                                     \tag{2}
$$
所用方向也支在 $Q_r(y)$，非零时 $da>0$。不要求 $S$ 的正下界，第一行的加法误差不能带入其余式子的分母。允许 $a,z$ 很大，允许小球内部有任意多根。

## 两壁间只留一个磁点

先固定这一行的输入，用实现格，磁单位为 $U_N$，记 $g=g(L)$。取 $P=\partial Q_{cL}(y)$，$c$ 是充分小的固定常数。把 $A,b$ 的归一条件消息记为 $U,V$，分别除以各自真空特征函数。$B_y$ 是 $U_N\sigma_y$ 给壁的真空预测。以下范数使用原格全图样上确界后格列上极限，等式中的点站及方向量在相同单位读。由任意缩点及外壁导数，
$$
  V=1+i a B_y+E,\qquad
  \|E\|_\infty\le C\epsilon\,g a,\qquad
  \|\dot E\|_\infty\le C\epsilon\,g\dot a .                         \tag{3}
$$
点号沿 $b$ 的非负加量。说明末式，先在半宽 $8r$ 的壁应用外壁导数 (2)。导数均值为零，奇部远系数为 $\dot a$，在给定 $P$ 后用有号投影取磁点，奇部误差有严格幂，偶部用[偶融合](../../20261211-tangent-uniqueness/fk/fusion.md)的 $C(r/L)^{\eta_0}(g/g(r))^2$ 乘原范数 $C g(r)\dot a$。可把 $\eta$ 统一缩小。没有对无导数的误差符号作微分。$\dot E$ 和 $E$ 都居中。

外表 $A$ 的消息由 04 无源内盒 (1)、[内外 (5) 的小读数证明](basin.md)满足
$$
       \|U-1\|_\infty\le C q_y/g,\qquad
       \|D_i U\|_\infty\le C\Gamma_{iy}/g\qquad(i\notin Q_L(y)).
                                                                    \tag{4}
$$
新处是后一式没有 $q_y$ 小的要求。在一处格站 $i$ 加角至单站平移量为 $\lambda U_N$，$\lambda>0$ 任意固定，则 $U'=U+\lambda D_i U$，$q'_y=q_y+\lambda\Gamma_{iy}$。当前单位 $D_i=U_N D_i^{\rm lat}$。新表仍在首根前，清盒内未乘单位的各站磁化仍趋零，由 $\Gamma^{\rm lat}_{ij}\le G^{\rm lat}_{ij}+q_i^{\rm lat}q_j^{\rm lat}$ 及固定行的有界密度。故首式应用于新旧两张表，除以 $\lambda$ 后令 $\lambda\to\infty$ 即得。$q_y/g$ 极小时首式用局部递增奇部及实部振荡。$A=0$ 也在内。

再取互异外站 $i,j$，有
$$
       \|D_iD_j U\|_\infty\le
                 C \sqrt{\Gamma_{ij}\Gamma_{iy}\Gamma_{jy}}/g .   \tag{5}
$$
确实在 $i$ 处加角，保持所加原格角不动，对 $j$ 微分，
$$
    D_j U'=D_j U+\lambda D_iD_j U+\lambda^2\Gamma_{ij}D_i U,\qquad
    \Gamma'_{jy}=\Gamma_{jy}+\lambda D_i\Gamma_{jy}
                              +\lambda^2\Gamma_{ij}\Gamma_{iy}.
$$
由 01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)，中间项系数至多 $2\sqrt{\Gamma_{ij}\Gamma_{iy}\Gamma_{jy}}$。用 (4) 于新表和旧表，取 $\lambda=\sqrt{\Gamma_{jy}/(\Gamma_{ij}\Gamma_{iy})}$ 即得。为在新表上证 (4)，第二次加角时仍有清盒小格条件。具体地第一次更新后 $q_j$ 在连续单位有界，清盒内亦然，因 $i,j$ 固定互异并离清盒固定正距。新表再次用 $\Gamma^{\rm lat}_{jk}\le G^{\rm lat}_{jk}+q_j'{}^{\rm lat}q_k'{}^{\rm lat}$ 即可。两次加角都在原格先按当前表实施，外径和指定角大小只影响实现列的起点。

## 对接远标

由条件独立，$S=E_0 UV$。$D_i,D_j$ 只动 $A$，$E_0[U B_y]=i q_y$，因此 (3)–(5) 给
$$
 \begin{aligned}
     |S-1+a q_y|&\le C\epsilon a q_y,\\
     |D_i S+a\Gamma_{iy}|&\le C\epsilon a\Gamma_{iy},\\
     |D_iD_j S+aD_j\Gamma_{iy}|&\le
                        C\epsilon a\sqrt{\Gamma_{ij}\Gamma_{iy}\Gamma_{jy}} .
 \end{aligned}                                                       \tag{6}
$$
每行左边先在绝对值内部沿 $b$ 求导，右边把 $a$ 换为 $\dot a$，同样成立。第一行的常数一相应消失。格上比较后传各固定标记，再令 $j$ 送远，$D_j$ 和含 $j$ 的单个二点量各除以 $G(0,j)$，记相应导数为 $D_\infty$。可先在足够远的小固定体盒将已传到切线的点式按 $j$ 平均，用 t13s [远标 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)（176765b9）及[点传递 (2)](../../20261211-ising-c4-05/zero/trace.md)作送远。若尚保留一枚点 $i$，可先在已分离的 $i$ 附近平均再送远，误差的几何平均按 Cauchy 先对 $j$ 合并两腿，再对 $i$ 积分，最后缩回 $i=x$。沿 $b$ 的给定方向在固定试验上只多一枚体窗标记。所得三份量
$$
           U_1=-D_x S,\qquad U_2=-D_\infty S,\qquad
                      U_3=-D_xD_\infty S
$$
分别为
$$
     a\Gamma_{xy}(1+O(\epsilon)),\qquad
     a h_y(1+O(\epsilon)),\qquad
     a\big[J_{xy}+O(\epsilon\sqrt{\Gamma_{xy}h_x h_y})\big] .       \tag{7}
$$
沿 $a$ 的导数有同样近似，去掉首因子 $a$。这里的 $D_\infty$ 是在外表一侧加标，分母中 $M(b)$ 不动，故
$$
  z=U_2/S,\quad q_x(A+b)-q_x(A)=U_1/S,\qquad
   h_x(A+b)-h_x=U_3/S+U_1 U_2/S^2.
$$
由 (6) 首式及 $S>0$ 知 $a q_y\le1+C'\epsilon$。所以 $S-a\,dS/da=1+O(\epsilon)$，每项 $U_j/S$ 对 $a$ 的导数将 (7) 的 $a$ 因子换为 $1/S^2$ 即有同样误差。用 $z$ 换元给 (1)–(2)。

## 一次跳跃的两套时间

若 $A,b,x$ 还在共同固定宿主，选 $g(1)=1$，令 $Q=1+J(A)$，
$$
     P=Q^2 p/h_x,\qquad L_*=Q l/h_x,\qquad
     u=z/Q,\qquad
     d\tau=\frac{dz}{(Q+z)^2},\qquad d\sigma=\frac{d q_x(A+b)}{h_x(A+b)} .
$$
$L$ 仍为几何距离。则
$$
 \begin{aligned}
 \frac{(Q+z)^2}{Q^2}\frac{h_x}{h_x(A+b)}
   &=\frac{(1+u)^2}{1+u L_*+u^2P}\,(1+O(\epsilon)),\\
 \frac{d\sigma}{d\tau}
   &=\frac{P(1+u)^2}{1+u L_*+u^2P}\,(1+O(\epsilon)).
 \end{aligned}                                                       \tag{8}
$$
确实 $L_*\ge0$，$u\sqrt P\le(1+u^2P)/2$。对整个小球一路加到任意终点，另有
$$
        \int d\sigma\le C\sqrt P/Q .                               \tag{9}
$$
沿 $u$ 积分时用分母 $1+u^2P$ 即可。对高荷段若进入前已知 $P=1+O(\chi),L_*=2+O(\chi)$，则 (8) 两项都是 $1+O(\epsilon+\chi)$，误差与实际跳过的 $z$ 无关。下一页给无需预设这两个系数的几何条件。
