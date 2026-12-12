# 无穷远法向通量的谱有逐频正下盖

**条件证明，ising-c4-05。** 用[无穷远型 (1)–(5)](infinity.md)、[频率正则性 (1)–(2)](frequency.md)及其上游。另用[单片刚体位移 (3)](../energy/normal.md)、[局部通量 (2)](../energy/block.md)、[贴壁比较](../wall.md)、[两段相乘与平方](../second.md)。任一实际切线按单位轴距磁二点为一归一，写 $g_X(R)$ 为轴距 $R$ 的磁二点平方根。下文对面二点只须滑动幂上指数 $b<1$，原输入更强。

**结论。** 上述候选输入下，存在与切线、频率都无关的 $c,C>0$ 使
$$
 \boxed{\qquad
       c\lambda\le\psi_X(\lambda)\le C\lambda\quad(\lambda>0),
       \qquad Q_X(f,f)\asymp\|f\|_{\dot H^{1/2}(\mathbb R^2)}^2 .
 \qquad}                                                          \tag{1}
$$
核心是先用外底面权得到 $Q_X(f,f)\ge c R^{-1}\int |f|^2$，对支撑半径 $R$ 内的任意实面权成立。没有断言 $\psi_X(\lambda)/\lambda$ 为常数或 $J_X$ 在物理空间逐点非负。

## 外底面测试

沿用[无穷远稿](infinity.md)的 $A_N,u_N,e_N$。设 $N\gg R>0$，$\mathcal F_{2R}$ 为给定水平半宽 $2R$ 方片之外的真面记录。置
$$
        V_0=\Gamma_\xi(A_{16R},A_N),\qquad
        V=E[V_0\mid\mathcal F_{2R}] .
$$
这是有界非负的面读数，在平面中央不读任何资料。对实光滑 $\varphi$ 支在原点半径 $R$ 的圆盘，令 $B=X_P(\varphi)$ 为面磁窗，$B^t$ 是同一磁窗平移至高度 $t$。有
$$
 \begin{split}
  \|VB\|_2^2&\le C(R/N)^3 E[B^2]
              \le C(R/N)^3 R^2 g_X(R)^2\|\varphi\|_{L^2(dy)}^2,\\
  E[V A_N(B^t-B^{-t})]
    &=E[V\Gamma_\xi(B^t,A_N)]
       \ge c\,\frac{t\,g_X(R)}R\,(R/N)^3\int\varphi ,
                   \qquad \varphi\ge0,\quad 0<t<R/8 .
 \end{split}                                                       \tag{2}
$$
第二式的等号仅用给定面后上下的条件独立和反射。也可把 $\varphi$ 的支撑放大至半径 $5R/4$。

核对 (2) 时先用原格放大固定的 $N,R,t$。设放大倍数为 $m$，在磁二点单位 $g_m$ 下计算，$m\to\infty$ 取给定切线。$A_{16R}$ 与 $A_N$ 各按其原格半径的 $g$ 归一。取 $s=8Rm$，忽略整数取整。给定零层图样，记 $V_*$ 为 $A_N$ 的条件预测在 $\Sigma_s$ 上的全振幅。它只读距原点至少 $s$ 的底面。由[两段比较 (7)](../second.md)和清洁 Harnack，
$$
 V_*\asymp V_0,\qquad E V_*^2\asymp (R/N)^3 .
$$
确实 $A_N$ 中各点的侧顶极端差与中心点可比，可在 $A_N$ 处按[有号清洁投影](../relay.md)对有序壁图样的差作固定步数 Harnack。$A_{16R}$ 端同理。故 $V\asymp V_*$ 逐图样成立，无须传递极端预测本身。第一式由 $B^2$ 和 $V^2$ 两组远隔非负真面读数的相对混合得到。第二个不等式按真面磁二点的行和上盖 $C R^2g_X(R)^2$，这里用 $2b<2$。

取 $x=(y,tm)$，$|y|\le5Rm/4$。用 $z_s$ 处的[清洁中转 (1)](../relay.md)，再用[贴壁 (1)](../wall.md)及固定倍 Harnack，有
$$
        \Gamma_\xi(\sigma_x,A_N)\ge c\,a_x^\xi(c'Rm)\,V_* .
$$
$c'$ 足够小固定。振幅只读距原点小于 $3Rm/2$ 的底面，平均至少 $c(t/R)g_{Rm}$。这是把振幅和距墙 $C Rm$ 的同轴清洁点协方差除以 $g_{Rm}$ 比较，再用镜像差 $q_{C Rm-tm}-q_{C Rm+tm}$ 及轴向割线。比较振幅时若高度大于所取半盒半宽但仍小于 $Rm/8$，可先换成 $Rm/5$ 的半宽，保留振幅下盖及同样的底面余量。于是由两个非负因子的相对混合，
$$
       E[V\Gamma_\xi(\sigma_x,A_N)]\ge
             c\, (t/R)g_{Rm}\,(R/N)^3 .
$$
按非负窗求和并除 $g_m$。由[真面](../../20261211-tangent-uniqueness/fk/sharp.md)和[挖孔片迹](../../20261211-tangent-uniqueness/fk/subplane.md)的强收敛，可在固定几何下同时传 $V_0,V$ 和窗乘积。条件预测的乘积先用有界清洁壳或高矩截断，片迹投影用二次收缩与面柱函数逼近。$B^t$ 和 $B$ 只读一张水平面，可用面迹或薄层逼近，原格误差由二点和局部可积控制。最后 $g_{Rm}/g_m\to g_X(R)$。证明 (2)。这里先取每个 $t>0$ 的格极限，未把格点单步导数换成场导数。

## 让面窗与速度一致

若 $f$ 是支在半径 $R$ 内的实光滑面权，则
$$
        \langle V X_P(f),L_f u_N\rangle
                \ge c\,\frac{g_X(R)}R(R/N)^3\int f(y)^2\,dy .       \tag{3}
$$
先取非负窗 $\varphi$ 支在小片，速度 $a$ 在窗的邻域恒为一，在 $\mathcal F_{2R}$ 所读区的邻域恒为零。由[单片法向移动 (3)](../energy/normal.md)得
$$
        \langle VB,L_a u_N\rangle
           =\lim_{t\downarrow0}
                    \frac{E[V A_N(B^t-B^{-t})]}{2t}.
$$
该式允许 $B$ 这个未截断面磁窗。具体可先将 $B$ 在两端截断，以有界面函数用移动公式。对当前固定支撑，在内片附近为一、其余两支撑附近为零的平移速度可在一条固定小平移区间共用分离的应变支撑。由[分离应变壳的平移证明](../../20261211-conformal-locality/local/translation.md)，每个截断差的期望导数用壳上的有界应力测试该差、$V$ 与 $A_N$ 的乘积。$V$ 有界，$A_N$ 也可先换为分离的有界壳预测，因此代价至多为固定几何常数乘截断差的一次范数，在这条区间一致。由均值定理可去截断。也可先把 $V$ 用外部有界柱函数逼近。故 (2) 给上式右端以正的下盖。对速度在小片恒为任意常数，只须乘该常数。

对一般 $f$，取宽 $l$ 的光滑非负分割 $\varphi_j$，各支在一枚小片内且有界重数。只用到与 $\operatorname{supp} f$ 相交的 $O_R(l^{-2})$ 片，$l$ 充分小时都在半径 $5R/4$ 内。每片取 $y_j$ 在其支撑中，$f_j=f(y_j)$。则 $\sum_j f_j X_P(\varphi_j)\to X_P(f)$ 于二阶范数。对第 $j$ 项取 $\chi_j$ 为在该片邻域为一、在其余固定倍小片外为零的光滑截断。将 $L_f$ 改为 $L_{f-(f-f_j)\chi_j}$，对 $X_P(\varphi_j)$ 的位移速度就是 $f_j$。改动的配对绝对值至多
$$
       |f_j|\|V\|_\infty\,\|X_P(\varphi_j)\|_2\,
                       \|L_{(f-f_j)\chi_j}u_N\|_2
              \le C_{N,R,f}\,l^{2-b} l^{3/2}.
$$
面二点上盖给第一幂，第二幂由[局部通量 (2)](../energy/block.md)及权在片尺度的 $C^1$ 范数为 $O_f(l)$。固定 $N,R,f$ 求和送 $l\downarrow0$，总费用消失。两处 $f_j$ 相乘给 $f_j^2$，可在每片对非负窗用同一正下盖。最后 $\sum_j f_j^2\int\varphi_j\to\int f^2$，证明 (3)。

在 (2) 首行取 $\varphi=f$，再用 (3) 和 Cauchy，$\|L_f u_N\|_2^2$ 至少为 $c N^{-3} R^{-1}\int f^2$。除以 $e_N\asymp N^{-3}$ 送 $N\to\infty$ 即得
$$
             \boxed{\qquad Q_X(f,f)\ge c\,R^{-1}\int f^2 .\qquad} \tag{4}
$$
外记录 $V$ 的作用在于让 Cauchy 中的位移代价仅依赖面权半径。对于给定的非零实 $f$，(2) 的第一个上盖也给 $Q_X(f,f)\gtrsim Rg_X(R)^2(\int f^2)^2/E[X_P(f)^2]$。

## 截断平面波

记 $\psi=\psi_X$。非负性与[频率正则性 (2)](frequency.md)给
$$
            \psi(t)\le 2\psi(1)+C |t-1|^{3/2}
                       \qquad (1/2\le t\le3/2).
$$
确实 $\psi(t)+\psi(2-t)-2\psi(1)$ 的两项一次导数消去，余项为 $O(|t-1|^{3/2})$。更远处用 $C t$ 上盖即可将常数放大至全正半轴。

令 $f_R(y)=\chi(y/R)\cos(y_1)$，固定光滑 $\chi$ 支在单位盘且在半径 $1/2$ 内为一。$R$ 充分大时 $\int f_R^2\asymp R^2$。其 Fourier 变换是 $R^2\widehat\chi(R(k-e_1))$ 和 $R^2\widehat\chi(R(k+e_1))$ 的半和。用 $||k|-1|\le |k\mp e_1|$，由 (4)、频率表示及快速衰减得
$$
          c R\le Q_X(f_R,f_R)
                           \le C\{R^2\psi_X(1)+R^{1/2}\}.
$$
选充分大的**固定** $R$ 吞掉 $R^{1/2}$，得到 $\psi_X(1)\ge c_*>0$ 对所有切线一致。按[频率缩放式](frequency.md)换到 $X_{1/\lambda}$ 即证 (1)。
