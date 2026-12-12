# 球面线性磁迹分隔内外

**ising-05，条件证明。** 采用[倾斜半空间 (1)](inclined.md)，t16v 的[固定强度报告 (2)–(10)](../../20261211-tangent-uniqueness/fk/trace.md)、[有号接触 (1)](../../20261211-tangent-uniqueness/fk/sector.md)、[相邻切面 (1)–(6)](../../20261211-tangent-uniqueness/fk/contact.md)、[锐面分隔 (2)–(6)](../../20261211-tangent-uniqueness/fk/sharp.md)、[实场赔率 (3)–(5)](../../20261211-tangent-uniqueness/box/posterior.md)与其中的全部候选输入。以下不使用尺度律或反演正性。

## 结论

固定任一实际磁切线 $X$、任意球面 $\Sigma$。记 $\mathcal A,\mathcal B$ 为球内开集、球外开集的体场资料，$\mathcal T$ 为球面线性磁迹生成的资料，均完备化。则
$$
        \boxed{\qquad \mathcal A\perp\!\!\!\perp\mathcal B
             \mid\mathcal T,\qquad
                  \mathcal A\cap\mathcal B=\mathcal T .\qquad}       \tag{1}
$$
可以变更长度单位及平移，只须证单位球。先在格上取半径 $R\to\infty$，沿取出 $X$ 的子列作磁单位换算，暂用 $g_R$ 除自旋。内外两份微观资料距球面均至少 $\delta R$，$\delta\in(0,1/4)$ 固定。有限宿主先取充分大并有自由边界。

## 报告与线性迹

在单位球上取极大 $10/R$ 分离网 $n_i$，可按 Voronoi 胞 $D_i$ 分组，$a_i=|D_i|\asymp R^{-2}$ 为球面积，各胞直径至多 $20/R$。令 $x_i$ 为距 $Rn_i$ 最近的格站，故互异。定义
$$
 X_{\Sigma,R}(f)=g_R^{-1}\sum_i \sigma_{x_i}\int_{D_i} f(n)\,dA(n),
       \qquad Y_i=\frac{\sqrt{t a_i}}{g_R}\sigma_{x_i}+Z_i,
                                                                      \tag{2}
$$
$Z_i$ 为独立标准高斯。任意有界可测 $f$ 的迹读数有与体场的共同极限 $X_\Sigma(f)$。具体令 $x(n)$ 为 $\lfloor Rn\rfloor$，与 $n\in D_i$ 所用的 $x_i$ 距离有界。两种取整或在法向移动 $0\le h\le\varepsilon R$ 的差，均可用下节 (5) 的一次差行和估计，均方至多 $C\|f\|_\infty^2(\varepsilon+1/R)^2 q_{\max(1,\lfloor\varepsilon R\rfloor)}/q_R$。故可在任一侧用正厚度平均，再用体窗逼近。体窗只需有界、紧支，固定厚度时由光滑测试的二次逼近即可，二点核绝对行和有统一上盖。去厚度得迹。各阶矩一致可积用 Wick 与面积行和。$\mathcal T$ 可用任一组网宽趋零的嵌套有限片分割给出，取各片边界面积零。

固定 $t$ 时，若 $F_R$ 有界、只读与球面有正距的体自旋，并沿同列与所有固定片迹共同收敛于 $F,X_\Sigma$，则
$$
   E[F_R\mid Y]\longrightarrow
              E[F\mid \sqrt t X_\Sigma+W]\quad\text{于 }L^2         \tag{3}
$$
在各有限粗报告依概率收敛的共同耦合下成立，$W$ 为独立面积白噪声。给出对原[平面报告稿](../../20261211-tangent-uniqueness/fk/trace.md)的逐项修改。

* 用 $a_i^{1/2}/g_R$ 代其统一信号系数，各项与 $(R g_R)^{-1}$ 同阶。对球面网，任意半径 $l\ge1$ 的格球至多含 $Cl^2$ 站，故其 (4)–(5) 中面积行和仍为 $C l^2 q_l$。去除局部观测、干净小盒 Hölder 及小外场的估计逐项用系数绝对值上盖即可。
* 在每个固定粗片 $D$，按 $n_i\in D$ 分组，投影方向为 $(\sqrt{a_i})_{i\in D}$。梯度 $(\sqrt{a_i}c_i/g_R)$ 在其正交补的平方范数，是 $c_i/g_R$ 在片内按 $a_i$ 求和的加权离差平方，仍由同稿 (7) 前的两点差控制。粗报告为 $\sum_{n_i\in D}\sqrt{a_i}Y_i$，噪声方差趋 $|D|$，信号与 (2) 中片指标读数的差在二次中消失，因边沿所占面积趋零。
* 同稿 (8) 所用的 Hessian 上界由系数两侧乘法及行和 $C R^2 q_R$ 保证。其后小时间段归纳的实指数权仍为有界系数乘 $O((R^2g_R)^{-1})$，粗片正方差与指数可积性同样成立。故 (9)–(10) 的有限维归纳及共同耦合传递即证 (3)。

## 向内移动辅助分隔层

将距球面至少 $\delta R$ 的内、外组分别全接为 $S,T$，其余格键仍完整。以下按此收缩先验给出报告，记为 $P_*$。它与原态的中央带自旋边际双向密度一致有界，给定 $Y$ 后两端四项概率均有正下界，理由为实场赔率稿 (3)–(5)。特别原先验两端后验联合表对边际积的对数密度绝对值上确界 $D_Y$ 逐报告至多 $C\operatorname{Cov}_*(S,T\mid Y)$，且报告律间也双向可比。

令 $r=r_j=\lfloor 2^{-j}R\rfloor$，$a=2^{-j}$，$C_*\le r\le c\delta R$，$C_*$ 固定充分大。取辅助层
$$
       P_j=\{x\in\mathbb Z^3:R-r-1\le |x|\le R-r+1\}.
$$
由直径至多 $cr$ 的小片分割，$c>0$ 足够小。以报告后给 $T$ 两符号的独立样本为起点，按[有号接触](../../20261211-tangent-uniqueness/fk/sector.md)翻转触及 $T$ 的分歧实簇，得到有序耦合。记 $N_j$ 为该簇碰到的辅助片数。另一方面在每个方向 $n_i$ 取 $(R-r)n_i$ 的最近站 $x_{i,j}$，写
$$
       M_j=g_R^{-1}\sum_i a_i\sigma_{x_{i,j}},
       \qquad M_0=g_R^{-1}\sum_i a_i\sigma_{x_i} .
$$
点 $x_{i,j}$ 只作接触探测，不要求它们本身分隔，也不必和 $P_j$ 的每站相同。按有号接触 (1)，
$$
     E_*[N_j\mid Y]\le
           \frac{C R^2 g_R}{r^2 g_r}\operatorname{Cov}_*(T,M_j\mid Y).
                                                                      \tag{4}
$$
具体地，可按极大 $cr$ 分离网把辅助层分片，常数倍扩大后重叠有界。每片被一枚半径 $O(cr)$ 的轴向格盒 $J$ 覆盖，且 $LJ$ 在清洁带内。取片心附近直径 $cr$ 的球帽，把落在其中的 $x_{i,j}$ 权 $a_i$ 归一为概率，增加 $J$ 的固定倍使包含之。总权可比于 $(r/R)^2$。能量条件由网格计数、$a_i\asymp R^{-2}$ 及 $\sum_{l\le O(r)}^{\text{二幂}} l^2q_l\lesssim r^2q_r$ 得到。该片一旦有命中概率 $p_J$，探测权在实簇上的期望至少 $c g_r p_J$。乘回总权并按有序耦合把站命中概率换为与 $T$ 的协方差，即得 (4)。最后把 $T$ 的两种后验概率吸入常数。实场只在原球面网点，均在清洁带外。

## 法向增量的平方和

在原格零场令 $D_j=(M_j-M_0)g_R/(a g_r)$。有
$$
                 |E D_j D_k|\le C(r_j/r_k)^{1-b}\quad(r_j\le r_k),
              \qquad \frac{g_l}{g_s}\ge c (s/l)^b\quad(l\ge s),
                       \quad b<3/4.                                \tag{5}
$$
固定较大半径增量上的一个站 $y$，对较小增量 $r$ 的站求和。两张网任一半径 $l$ 小球中的站数至多 $Cl^2$。若 $x_i$ 或 $x_{i,j}$ 距 $y$ 至多 $C r$，两笔加起来按 $C r^2q_r$ 计。更远的二幂距离 $l$ 上，按[一阶格点差分](../../20261211-tangent-uniqueness/scale/plane.md)，每一绝对差至多 $C(r/l)q_l$，故整档至多 $C r l q_l$。沿 $l\ge r$ 求和仍为 $C r^2 q_r$，因为 $q_l/q_r\le C(r/l)^{2\alpha}$，$2\alpha>1$。计权后是 $C r^2 q_r/R^2$。较大增量两边分别取绝对权求和，除两规范，得 $C r g_r/(r_k g_{r_k})$，即 (5)。这也证明 (2) 后所用的同层误差，适用于任意有界权，移动距离只需有同一个上盖。用 $x(n)$ 时先按逐个 $n$ 的积分写行和。

由 (5) 及中央带密度比较，任意实 $u_j$ 有
$$
        E_*\left(\sum u_jD_j\right)^2\le C\sum u_j^2 .
$$
对端点残差 $T-E_*[T\mid Y]$ 作对偶，所得 $E_*\operatorname{Cov}_*(T,D_j\mid Y)$ 的平方和至多 $C$。而 $M_0$ 可由 $\sum_i\sqrt{a_i} Y_i/\sqrt t$ 在均方误差 $4\pi/t$ 下恢复。按 (4) 的系数及 $q_R/q_r\le C r/R$，得
$$
       \sum_{j=j_0}^m (2^{-j} E_* N_j)^2\le C(1+2^m/t)
                      \qquad(2^m\le R/C_*).                         \tag{6}
$$

## 接回球内

已知 $P_j$ 时，$S$ 的均值只取决于该图样及内部，$Y,T$ 均在外部。固定其余图样改变一片，内部在该片径向支撑平面向外偏移两格后的内侧半空间内。片本身也在距此平面 $O(r)$ 的邻域。因此按[倾斜半空间 (1)](inclined.md)，这次改动的影响至多 $C r/R$，常数可依 $\delta$。逐片替换上面两幅有序图样，
$$
     0\le \operatorname{Cov}_*(S,T\mid Y)\le C 2^{-j} E_*[N_j\mid Y].
$$
对 $j$ 求平方和并取 $2^m\asymp\min(t,R/C_*)$，得
$$
                          E D_Y\le
           C\,[\log(2+\min(t,R))]^{-1/2}.                           \tag{7}
$$
小时用固定上盖。对任意两端上界一的读数，这同时控制给定报告的绝对条件协方差的一阶矩。先固定 $t$ 由 (3) 传到两端体磁柱测试，再将报告改用 $t X_\Sigma+W(t)$ 的 Brownian 历史，沿整数 $t\to\infty$ 用鞅收敛，得到给定 $\mathcal T$ 的内外独立。每个片迹从任一侧可读，故由条件独立可得 (1) 中的交等式。

这里只由内向外或由外向内作预测时使用条件独立。若要把球面任意薄邻域之交或真实格球壳预测也认作同一迹，另见[切缝与强预测](germ.md)。
