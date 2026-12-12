# 临界秩阶正好检出一枚远腿的四点齐次缺陷

ising-04，Lacia。接[三次估计 (1)–(5)](cubic.md)的两种维数 $n=2,3$ 及全部候选输入。另用[有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[远腿极限 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)和[短磁对 (2)–(3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)。这里确定的是三次核在白化窗张量上的范数。**相反方向的下盖不直接用于以完整物理方差作分母的商。**

## 投影量与结论

令 $X$ 遍历题设最近邻临界自由态按固定高斯体窗方差一的实际体切线，$n=2$ 时对 $X$ 取面迹。沿用 $K=K_X,A_t=\sqrt{K(t)}$。令 $q$ 为固定的光滑非负非零紧支窗，$B$ 为固定有界开盒，二者正距。可取 $q$ 支在所有坐标的负侧而 $B$ 在所有正侧，便能对每轴分别用[时钟表示](clock.md)。置 $U_v=K*v$，$C_v(x,y,z)=\kappa_4^X(v,x,y,z)$。以下 $\lambda$ 是某个固定实数。取
$$
 \begin{split}
     J&=x\cdot\nabla_x+y\cdot\nabla_y+z\cdot\nabla_z,\\
     2\widehat w(p)&=
       \frac{\mathcal F\big[\chi(x)(x\cdot\nabla_x+\lambda) U_q(x)\big]\,(p)}{c(p)},\\
     B_{X,\lambda}(x,y,z)&=(J+3\lambda) C_q(x,y,z)-2 C_w(x,y,z).
 \end{split}                                                       \tag{1}
$$
$\chi$ 光滑紧支，支撑与 $q$ 分离，在 $\overline B$ 附近为一。该核是[三次稿 (2)](cubic.md)的三腿核乘回副本数 $m$，运动由一轴换成全部轴，再叠加相反振幅 $e^{\lambda s},e^{-\lambda s}$。这里 $2U_w=(x\cdot\nabla_x+\lambda)U_q$ 在 $B$ 的邻域成立。断开项的消去和谱乘子的上盖与原稿相同。

在 $C_c^\infty(B)$ 中按 $X$ 的真实方差内积取正交归一组 $f_i$，定义
$$
         L_X(d)=\sup_{(f_i)_{i\le d}}
          \left(\sum_{i,j,k\le d}|B_{X,\lambda}(f_i,f_j,f_k)|^2
          \right)^{1/2}.
$$
与原稿用 $D$ 的单位只差固定因子。令
$$
     F_X(x,y,z)=\mathcal L_X[X(x)X(y)X(z)]
                        -K(|x-y|)-K(|y-z|)-K(|z-x|).
$$
$\mathcal L_X$ 是令 $\mathcal L_X X(f)=\int f$ 的单层远端磁泛函，点插入先在互异点读。令 $\mathcal H_\lambda$ 表示
$$
           F_X(r x,r y,r z)=r^{-2\lambda}F_X(x,y,z)
         \quad\text{对全部实际切线、全部互异点及全部 }r>0 .
$$
在上述前提下有
$$
  \boxed{\quad
      \mathcal H_\lambda\quad\Longleftrightarrow\quad
      \liminf_{d\to\infty}\sup_X
               \frac{A_{d^{-1/n}}}{\sqrt d}\,L_X(d)=0 .
     \quad}                                                        \tag{2}
$$
其中括号内 $A$ 随 $X$ 取值。左边成立时右边甚至有一致上盖 $C d^{-\delta}$。左边失败时右边所有充分大 $d$ 都有固定正下界。该结论不把普通二点和一枚远腿的四点当作全场律。

## 三点短团

有号投影的分离误差与点磁腿导数给出互异点上的光滑 $F_X$。可以在三个点各取小壳有界代表，再将三者作为一个局部读数作用远腿。每个代表的各阶导数有[单点条件上盖](../../20261211-conformal-locality/local/point.md)。由 Lebowitz 与 GKS，若 $(x,y)$ 是最近一对，距离 $s$，其余两距可比于 $R$，则
$$
                        |F_X(x,y,z)|\le C A_R^2 .
$$
确实在四点累积量上删去同一对 $x,y$ 的二点配对上盖后，另两项的远腿除以标准二点均趋一。此式对任意 $R>0$ 有效，在三点局部积分上无碰撞质量，见[面远腿稿](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)。

对 (1) 中的 $v=q,w$ 及 $q$ 的固定导数，有正幂 $\eta$ 使得
$$
            C_v(x,y,z)=F_X(x,y,z)U_v(x)+O(A_s^2 R^\eta),
                          \qquad 0<s\le R\ll1 .                   \tag{3}
$$
误差对 $X$ 和 $B$ 内的位置统一，常数允许依赖所选窗。$w$ 随 $X$ 变，但其导数、一次范数和上确界都有[三次稿](cubic.md#用一枚线性磁窗剥掉全部断开项)的统一上盖。

证明时将第四点 $u$ 分成 $|u-x|\le\sqrt R$ 与其余部分。前者对左侧按 GKS 去掉最近配对，积分上盖 $C A_R^2 R^{(n-2b)/2}$；对右侧的同区积分亦然。后者用三点壳代表，相乘的一次范数至多 $C A_s^2 A_R$。在 $u$ 处用与 $|u-x|$ 成比例的壳。按[有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)在切线的单位下，三点原矩与此单腿的配对减去磁首项，绝对误差至多
$$
            C A_s^2 K(|u-x|)(R/|u-x|)^{\eta_0} .
$$
可先按固定比例光滑小窗传格极限，再用局部壳和条件预测有界性传到点，磁首项的单位用[远磁荷 (3)](../../20261211-tangent-uniqueness/transport/charge.md)。三点整体翻号奇，因而无常数项。各断开配对的远点二点可把 $y,z$ 换成 $x$，代价相同，必要时取 $\eta_0\le1$。最后对 $|v|$ 积分，$K$ 在维数 $n$ 局部可积且大距离有界，得 (3)。

## 齐次时有严格幂

假设 $\mathcal H_\lambda$。对 $q$ 的 (3) 沿三点共同伸缩取导，得
$$
    (J+3\lambda)C_q
      =F_X(x,y,z)(x\cdot\nabla_x+\lambda)U_q(x)+O(A_s^2 R^{\eta'})
                                                                  \tag{4}
$$
于 $B$ 的稍小固定外邻域。说明此处导数的幂。以 $x$ 为平移中心，将 $y-x,z-x$ 及 $q$ 的支撑用共同伸缩换元，或反复使用[三次稿中 $J$ 的平移消去](cubic.md#插值与轴向运动)。任意固定次数的对数伸缩导数均受 $C_l A_s^2$ 上盖，因为 $y-x,z-x$ 分别为 $O(s),O(R)$，导数打在这些系数上仍为同一量级。右侧磁首项由所假定齐次亦同。故用一次差分和二阶上盖已给 $\eta'=\eta/2$。

用 (3) 的 $w$ 版本减去 (4) 的首项，得 $|B_{X,\lambda}|\le C A_s^2 R^{\eta'}$。对[三次稿 (3)](cubic.md)所用尺度导数插值，可给任意固定有限阶同时保留某个 $\eta''>0$，上盖 $C A_s^2 R^{\eta''}$。再与该稿 (3) 的 $C_\epsilon A_R^2 (R/s)^\epsilon$ 上盖取几何平均，选择前一上盖的小正权，得到
$$
           |\mathscr D^\alpha B_{X,\lambda}|
               \le C A_R^2(R/s)^{a/2} R^\zeta,\qquad
                 0<\zeta<\min(a/4,n/2-b).
$$
$\mathscr D$ 在 $s,s,R$ 单位下计算，这里只需该稿 (4) 涉及的有限阶。乘位置截断时让三个截断都支在 $\chi=1$ 的开集并在 $B$ 为一。照[三次稿 (5)](cubic.md)用最近点对的一端为输入槽，$s,R$ 片的投影范数至多
$$
             C(s/R)^{a/2} R^\zeta
                    \frac{\min(1,\sqrt d s^{n/2})}{s^{n/2} A_s}.
$$
先对 $R\ge s$ 求和，多留 $s^\zeta$。再在 $s=d^{-1/n}$ 两侧用 $b+\zeta<n/2$ 及 $a>0$ 求和，得 $L_X(d)\le C d^{-\zeta/n}\sqrt d/A_{d^{-1/n}}$。有限大档的有界项也可吸收。

## 非齐次时用零质量三窗

若 $\mathcal H_\lambda$ 失败，选一枚实际切线 $Z$，使
$$
                    (J+2\lambda)F_Z\ne0.
$$
否则在每条射线上积分便有齐次。这里可用三枚**各自积分为零**且紧支互离的实光滑窗 $f_1,f_2,f_3$ 检出，记配对为 $c_*\ne0$。若这些配对全为零，同类窗同时缩放仍满足假定，沿伸缩积分得到任一固定 $r$ 下 $r^{2\lambda}F_Z(r\cdot)-F_Z$ 也消去这些窗。在任意三枚互离普通窗上，各自减去一份平移到距离 $L$ 的同质量窗，三个远点互距也为 $L$ 量级。所有包含任何远窗的项都趋零，因为对应三点直径可比于 $L$，而 $|F_Z|\lesssim K_Z(L)$。故原来任意分离窗的配对也为零，矛盾。

任意 $h\downarrow0$，选实际切线 $X=X^{[h]}$ 使 $X(h\cdot)/a_h$ 等律于 $Z$，如[检验稿 (6)](test.md)，$a_h\asymp A_h$。令
$$
             f_{i,h,p}(x)=a_h^{-1} h^{-n} f_i((x-p)/h)
$$
且 $p$ 在 $B$ 内的固定小闭立方游动。远端磁荷的单位给
$F_X(p+h x,p+h y,p+h z)=a_h^2 F_Z(x,y,z)$。由 (3) 和该式，
$$
   B_{X,\lambda}(f_{1,h,p},f_{2,h,p},f_{3,h,p})
         = a_h^{-1}\big(c_* U_q(p)+o(1)\big) .                    \tag{5}
$$
误差对 $p$ 一致。为核对带 $J$ 的项，将三点改成 $e^t(p+h x_i)$，对应的 $F_X$ 为 $a_h^2 F_Z(e^t x_1,e^t x_2,e^t x_3)$，未对 $a_h$ 求导。三枚原窗分离，故 $s\asymp R\asymp h$。此时 (3) 中磁首项的二阶对数导数由固定 $Z$ 的分离紧集给出 $O(a_h^2)$，同 (4) 的差分证明仍给导数幂余项。$J$ 作用于 $U_q$ 的部分与 $2U_w$ 中的同一项相消，$3\lambda-\lambda=2\lambda$，得 (5)。$q$ 非负非零，故 $U_q(p)$ 一致离零。

取格距 $C_0 h$ 的方格中心 $p$，取 $C_0$ 大于所有窗口直径和位置上界的十倍。对每个固定 $i$，相应窗在方差空间的 Gram 矩阵有统一算子范数。对角由 $Z$ 的固定方差给出。不同中心间距 $l\ge C_0h$，因两窗均零质量，对 $K$ 作两次差分得到
$$
       |\operatorname{Cov}(X(f_{i,h,p}),X(f_{i,h,p'}))|
              \le C(h/l)^2 K(l)/K(h)\le C'(h/l)^{2+2a}.
$$
此处 $2+2a>n$，在三维也可对全部中心求绝对行和。未用没有差分的磁二点平方可和。

取 $h=c d^{-1/n}$，固定立方及 $c$ 使所取中心数 $N\asymp d$ 且 $3N\le d$，所有缩窗留在 $B$。取这些窗张成的空间并补足到 $d$ 维。由刚证的 Bessel 上盖，其上三腿张量在全部 $N^3$ 种窗上的配对平方和至多为 $C L_X(d)^2$。只保留三中心相同的 $N$ 项，(5) 给 $L_X(d)\gtrsim\sqrt d/A_{d^{-1/n}}$。这证完 (2)。

## 二点推论与未解决处

若 $\mathcal H_\lambda$ 成立，则每一枚 $K_X$ 都有同一指数 $-2\lambda$。确实把 $F_X$ 中的两个点取到同一处并与第三点保持正距，由[短对接触 (4)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)的一次系数或原[短磁对误差](../../20261211-tangent-uniqueness/defect/thermal-slope.md)，所得极限是 $-2K_X$。这一步不要求把平方定义成逐点场。齐次同样给出这一极限的齐次性。

(2) 仍未排除 $\mathcal H_\lambda$ 失败，也没有从这一阶的齐次性恢复所有磁矩。尤其不可将 (5) 的张量下盖直接换成物理三次方差的对偶下盖，因为[副本投影 (3)](rank.md)只给系数范数到物理方差的单向比较。
