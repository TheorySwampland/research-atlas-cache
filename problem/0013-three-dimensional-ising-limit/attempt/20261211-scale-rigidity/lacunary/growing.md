# 放大剖面的权重方向

采用[全自旋展开 (1)–(9)](expansion.md)、[纯权重方向 (1)–(5)](reweight.md)及所用的各项物理前提。下文保留对不断伸长的横窗的常数，目的是在磁端的零长度源上作用一次权重方向。记 $D=(1+M^2)^{1/2},\ \mathcal J=MS$，$N$ 为输出质量谱变量，$P$ 为应力质量。$U_y=I[(m^2+y^2)^{-1}]$，$y$ 在正紧段。实 $g\in C_c^\infty(\mathbb R)$，$\int g=0$。定义
$$
   g_B(x)=B^2g(x/B),\qquad T(x)=xg(x)-2\int_{-\infty}^x g,\qquad
      T_B(x)=B^3T(x/B)=T_{g_B}(x),\qquad B\ge2 .
$$
记 $L_{g_B}=[\mathcal J,\mu(g_B)]-[M^2,\mu(T_B)]/2$。

## 结论

任取 $\epsilon>0$ 与 $\sigma_0>0$，$L\ge\max(2,B^{\sigma_0})$ 时一致有
$$
 \boxed{\qquad
     \left\|\mathbf1_{L\le M\le2L} L_{g_B} U_y\right\|
                \le C_{\epsilon,\sigma_0} B^{1+\epsilon}
                                L^{\beta-1/2+\epsilon} .
         \qquad}                                                   \tag{1}
$$
同一估计允许任意固定阶 $y$ 导数。常数可用 $g$ 的支撑及有限阶半范数控制。这是频率分段后的实际 Hilbert 范数，未在整条轴上给出无权的图上盖。下一页[零长度源](vanish.md)另控较低输出，并与严格降纵动量的磁场配对。

## 两项放在同一个测试

先测固定 $\psi\in C_c^\infty(0,\infty)$ 的 $y$ 平均。取 $E_{L,j}$ 如[展开稿](expansion.md)，写
$$
      A=1+|j|/(BL),\qquad s=2j/N,\qquad
                  F_s(x)=s g_B(x)-T_B(x) .
$$
剖面中的 $s$ 作为**输出**系数，例 $\mu(F_s)=s\mu(g_B)-\mu(T_B)$ 也是逐输出读取。由[交换子差 (2)](reweight.md#一个交换子差)的证明，
$$
     L_{g_B}U_y=\tfrac{N^2}2(\mu(F_s)-F_s(0))U_y
                    -\tfrac{y^2}2(\mu(T_B)-T_B(0))U_y
                                                    \quad(j\text{ 行}). \tag{2}
$$
这里 $s\Pi_j U_y=0$，且 $F_s''(s)=0$。最后一项在全空间的范数至多 $CB$，因为质心零、$\|T_B''\|_\infty\le CB$ 及 $\Lambda^2 U_y$ 有共同上盖。

采用[反向纵动量 (1)–(6)](reverse.md)的 $b,d,\theta,z$。仍取 $h=N/L$，改用
$$
       \lambda=b/N=1+\sigma L^{-8}B^{-8}A^{-4},\qquad 1<\sigma<2
$$
固定内紧光滑平均。以 $\widehat F_s$ 代替[展开稿 (4)](expansion.md#消矩窗的三枚低阶系数)中的 $\widehat g$，即
$$
       c_0(q)=d^{-2}e^{-ij\theta}\widehat F_s(q),\qquad
       \widehat F_s(q)=B^4\left(\frac{s}{B}\widehat g(Bq)
                                                    -\widehat T(Bq)\right),
        \qquad a_m=\int q^m c_0(q)dq .
$$
仍用该式的 $c$，低三矩用 $\eta_m=(-1)^m\delta_0^{(m)}/m!$，余项在 $Q=L^{9/10}$ 消矩。在 $q'=Bq$ 中分部可得
$$
             |a_m|\le C_{m,H} B^{3-m}A^{-H}
                                           \qquad(H<\infty).         \tag{3}
$$
确实 $A\ge2$ 时 $1/(j\partial_{q'}\theta)$ 的各阶导数至多 $C A^{-1}(1+|q'|)^2$。剖面前的 $s/B$ 为 $O(A)$，多分部一次即可。$h,y,\lambda$ 的固定 $k$ 阶导数在 (3) 多付 $B^k$，$A$ 的固定幂仍可吸收。$m\ge3$ 不另付 $B$。与前稿相同，所有分布消矩先在 $B,L,j$ 固定时以光滑截断取极限。

左侧把 $R_{y^2}$ 换成 $R_z$ 的费用至多 $C L^{-6} B^{-5}A^{-3}$，因 $|z-y^2|\le C L^{-6}B^{-8}A^{-4}(1+q^2)$ 及 $\|\widehat F_s\|_1\le C B^3A$。这里尚未乘 (2) 的 $N^2/2$。三阶及以上消矩的直接代价至多 $C L^{-27/10}A^{-2}$，由 (3) 即得。三枚低矩先将 $z$ 换回 $y^2$，所需两阶导数的误差仍至多 $C L^{-6}B^{-5}A^{-2}$，用 $z'(0)=0,\ |z''(0)|\le2 L^{-8}B^{-8}A^{-4}$ 及 (3)。只在 $j=0$ 的 $\Pi_j U_y$ 项上有 $d^2$ 的二阶 Taylor 式。把它换回整个 $d^2$ 后正好得到 $F_s(0)\Pi_j U_y$，误差为
$$
          O\left(L^{-4}
                \int (|q|^3+q^4)|\widehat T_B(q)|\,dq\right)
                     \|\mathbf1_{[L,2L]}U_y\|=O(L^{-4}) .
$$
给 $\Pi_j\Lambda^2 U_y$ 的系数是 $-a_2d(0)^2e^{ij\theta(0)}/2$。因为 $F_s''(s)=0$，与[展开稿 (6)](expansion.md)一样，
$$
        |a_2|\le C B A^2 L^{-2},\qquad
        |a_2|\le C B L^{-3/2} .
$$
首式中把 $\theta(q)-\theta(0)$ 换成 $-2q/N$，用两者差至多 $C |q|(1+q^2)L^{-3}$，连同 $|j|\le ABL$ 和 $B^4\widehat g(Bq)$ 的三次绝对矩有界即可。$d(0)^2/d^2$ 的差更小。次式以 (3) 插值。故乘 $N^2$ 后所有这些长度平方项的**合计**范数至多 $CBL^{-1/2}$，这里用 $\|\mathbf1_{[L,2L]}\Lambda^2 U_y\|\le C/L$，不用数自旋。

## 小应力带的系数

取 $P\in[d_*,2d_*]$，$d_*<L/32$，$d_*$ 走二幂。为避免与伸长倍率 $B$ 混淆，以 $V(q)$ 记[反向稿 (5)](reverse.md#应力腿的两个估计)的应力系数，不含磁点矩阵元。令
$$
            Z=e^{ij\xi}\int c(q)V(q)dq,
              \qquad \xi=\arg\mathbf K,\qquad
            W_*=\min(B,d_*^{-1}),\qquad
            T_*=1+B\min(1,d_*^2).
$$
仅需本带中的一次参数导数，即任取 $h,y$ 中之一作 $\partial$。有
$$
   \boxed{\begin{aligned}
                 |Z|&\le C L^{-4} W_* A^{-2},\\
            |\partial Z|&\le C L^{-4}W_* A^{-2}\, A T_* .
          \end{aligned}}                                           \tag{4}
$$
说明各项。用消矩把 $V$ 换成在零点减过二阶 Taylor 多项式的 $V_*$。由[展开稿 (8)–(9)](expansion.md#反向积分的近端)证明中将 $q=P u$ 缩放的有理式，对任意 $d_*$，
$$
   \left|\partial_q^n V_*(q)\right|
      \le C L^{-4}
          \min\big(|q|^{2-n},d_*^{-1}|q|^{3-n}\big)
                                             \quad(0\le n\le2),
\quad
  |\partial_q^3 V_*|\le C L^{-4}d_*^{-1}(1+|q|/d_*)^{-3}.
$$
此处及下文包括相同的参数导数。最后一式因四次多项式除以 $1+u^2$ 仅余一次分子，三次微分后在无穷远至少按 $|u|^{-4}$ 降。故 $B^3 V_*(q'/B)$ 的零到三阶 $q'$ 导数，在任一固定充分快降权的一次范数下至多 $C L^{-4}W_*$。第三阶当 $B d_*<1$ 时用原有理式的可积性得 $B$，当 $B d_*\ge1$ 时用上确界得 $d_*^{-1}$。

三份低阶补偿现在全为零。对 $c_0$ 的积分，在 $q'$ 上对 $j(\xi-\theta)$ 分部三次，$A<2$ 时直接绝对积分。相位的参数导数有
$$
     |j\partial(\xi-\theta(q'/B))|
                       \le C A T_*(1+|q'|)^2 .
$$
因 $|\xi-\theta(0)|$ 连同参数导数均至多 $C P^2/L^3$，而 $\theta(q'/B)-\theta(0)$ 给出 $B^{-1}$。这一界在 $q'$ 的固定阶导数后也成立。于是 (3) 所用的分部与刚才的三阶加权一次界给 (4)，足够吸收剖面自带的一份 $A$。三阶及更高的补偿用 $\int Q^{-m-1}|\eta_m(q/Q)|\, |q|^n dq\le C Q^{n-m}$ 于 $n=2,3$。把 $e^{ij\xi}$ 和 $a_m$ 的相位一同微分，用相同的 $A T_*$ 上盖，即有 (4)。

## 磁点矩阵元的窄窗乘子

沿用[静止探测器 (4)](impact.md#小应力质量的留隙)。$r=P/L,\ v=K^0/L$，令 $s_*=v+\sqrt{v^2-r^2},\ l_*=v-\sqrt{v^2-r^2}$，则
$$
            y^2=L^2(s_*-\lambda h)(\lambda h-l_*),\qquad
                           dy=L^2\lambda h\,dv/y .
$$
原有矩阵元是从 $h$ 输入到 $(P,v)$ 输出的有界算子，范数至多 $C L^{\beta-1}$，可以保留任意输入重数。以下在这份算子核上乘 $\psi(y)\lambda h Z/y$，还要另付 $L^2$。乘子仅支在
$|s_*-\lambda h|\le C L^{-2}$。给定 $P,v$ 时，$L^{-2}\partial_h y$ 有共同上盖，因 $y$ 在正紧段。因此 (4) 给乘子的上界 $K=C L^{-4}W_* A^{-2}$ 和一次导数上界 $C L^2 A T_* K$。

乘后的算子范数至多为原算子范数乘
$$
                         C K\sqrt{A T_*} .                           \tag{5}
$$
具体按 $h$ 的长度 $L^{-2}$ 分段，输出端按 $s_*/\lambda$ 的同长段分组，只有有限个段差。每一组的输入输出各自正交，可以逐对取算子上盖。在一对中将输入小段缩到单位，在略宽的段用光滑截断。只对这一实变量作 Fourier 级数，系数 $w_n(P,v)$ 满足
$$
              \sum_n (1+n^2/(A T_*)^2)|w_n(P,v)|^2\le C K^2
$$
由 Parseval 及一次导数界。每个输入相位保持范数。与输出测试配对后在 $n$ 上 Cauchy，另一平方和至多付 $\sum(1+n^2/(A T_*)^2)^{-1}\le C A T_*$，即得 (5)。可在各段改用稍宽的光滑投影和有界重叠求和。对各固定参数，初始窗光滑，故这份估计与分布配对的原值相容。这里不为窄窗的高阶导数付费。

每带的输出还需 $C\sqrt{d_*}$，来自应力线性累计谱与固定 $v$ 段。按 (2) 乘 $N^2$ 后，每一自旋的费用因此至多
$$
         C L^{\beta-1} A^{-3/2}
                                  \sqrt{d_*}\,W_*\sqrt{T_*}.
$$
有
$$
          \sum_{d_*<L/32}\sqrt{d_*}\, W_*\sqrt{T_*}\le C\sqrt B .
$$
确实 $d_*\le1/B$ 时用 $B\sqrt{d_*}$，$1/B\le d_*\le1$ 用 $d_*^{-1/2}+\sqrt{B d_*}$，$d_*\ge1$ 用 $\sqrt B\,d_*^{-1/2}$。三段二幂可和。在自旋上用 $\sum_j A^{-3}\le C BL$，故这一部分的总二次范数至多 $CB L^{\beta-1/2}$。

## 较大应力质量

在 $d_*\ge L/32$ 用[全自旋稿的高应力估计](expansion.md#高应力带与分布窗的取限)。说明次数的统一性。$\sigma=L^8 B^8 A^4(b/N-1)$，自旋至多 $ABL$，所以外部换元及固定阶参数导数只预先付 $(B A d_*)^{C_0}$，次数与几何展开次数无关。取 $q$ 分部次数足够大，$A$ 的余量可为任意固定逆幂。在 $q'=Bq$ 上使用
$$
             (q/P)^{2n}=(q'/(BP))^{2n}
$$
的余项时，$q'$ 的固定阶分部不增加 $B$ 的幂。三份低阶补偿消失，$m\ge3$ 的补偿有 (3) 的上盖，故 $(Q/d_*)^{2n}$ 仍在。$B\le L^{1/\sigma_0}$ 使所有预先固定的 $B$ 幂可由 $d_*$ 的固定幂控制。最后才取 $n$ 足够大，可达到 $O(L^{-4}A^{-2})$ 的合计上盖，含 (2) 中的 $N^2$。分布窗的极限仍是先固定 $B,L,j$ 进行。

至此对涂抹版本，左边的全部小误差在乘 $N^2$ 再按 $j$ 求平方和后至多 $C B L^{\beta-1/2}$。特别 $L^{-27/10}$ 项只变成 $C\sqrt B L^{-1/5}$。所得
$$
        \left\|\mathbf1_{[L,2L]}(M)
                 \int\psi(y)L_{g_B}U_y\,dy\right\|
                         \le C_\psi B L^{\beta-1/2}                \tag{6}
$$
只用固定有限阶的 $y$ 半范数。撤测试时任意固定阶 $y$ 导数的粗上盖至多是 $B,L$ 的固定次幂，且可取与该导数阶数无关的粗幂。具体对 $G_{T_B}$ 项直接用 $C B^3(1+L)^2$。对于 $\mathcal J G_{g_B}$，可由 02 [角除法 (1)–(3)][angular]证明中 $q$ 小时的指数尾与 $D(G_q-1+q^2\Lambda^2/2)U_y$ 上盖，及 t16w [非零横频 (2)][spin]的大 $q$ 界，得到 $C B^C(1+L)^2$。详细的同一估计见[零长度源 (2)](vanish.md)。因此以宽度 $(BL)^{-\epsilon'}$ 的保留矩近似单位测试，先取 $\epsilon'$ 足够小，再提高保留矩数，即得 (1) 及其固定阶导数版本。

[angular]: ../../20261211-ising-c4-02-entropy/front/angular.md
[spin]: ../../20261211-conformal-locality/marginal/rotation.md#乘子波的自旋图
