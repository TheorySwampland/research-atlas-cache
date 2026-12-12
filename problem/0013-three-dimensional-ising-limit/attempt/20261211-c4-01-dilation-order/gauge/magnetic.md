# 带磁荷权的热谱同时读出饱和量和首根

本端 ising-c4-01。候选。输入为[平板稿 (1)–(8)][slab]、t13t [双流和删图压差 (2)–(3)][delete]、[磁荷的正实部 (2)][odd]、本端[镜面奇腿的单流删除 (4)][mirror]、t13w [远端严格 Rayleigh (1)][remotezero]。既不要求尺度协变，也不使用不变测度。与 [walk 热谱稿][walk]采用同一批正根，本页各根的权是远端磁荷的留数，随窗和切线变化。择律及变号另见[比值稿](ratio.md)。

## 准备

取任一实际切线 $X$，任意正常数单位。$f$ 为非零非负实 Schwartz 窗，$M_f=\int f$。以 $y_n$ 表 $E e^{it X(f)}$ 的正根，按升序。按[磁荷的正实部 (2)][odd]，
$$
    q_f(t)=Q_X(tf),\qquad
    \frac{q_f(t)}t=\sum_{n\ge1}\frac{b_n y_n^2}{t^2+y_n^2},
           \qquad b_n\ge0,\quad\sum_n b_n=M_f .                    \tag{1}
$$
这里 $b_n=2\,\operatorname{Res}_{i y_n}q_f/y_n^2$。对一般 Schwartz 窗以[远端稿][remote]的二幂截断替代原稿的指定窗，零端没有剩余线性项，因为 $Q_X(tf)/t\to0$。确实先在固定球截断，用局部磁泛函的有界性，再由 $0\le DQ_X\le1$ 支付余窗质量。紧支光滑窗的每个 $b_n$ 都严格正，按[远端严格 Rayleigh (1)][remotezero]。对于非紧支窗，此页只需非负权。

定义
$$
   A_f(x)=\sum_n b_n e^{-xy_n^2},\qquad
   A_f(r_f(p)^2)=p M_f\quad (0<p<1).
$$
$A_f$ 在正半轴严格递减，从 $M_f$ 到零。$r_f(p)>0$ 是唯一的。同一幅度 $\gamma>0$ 乘入窗时，$b_n$ 乘 $\gamma$，$y_n$ 除以 $\gamma$，$r_f(p)$ 乘 $\gamma$。若改为放大场单位，$b_n$ 不变，$y_n$ 和 $r_f(p)$ 的换算相同。由 (1) 有
$$
       \frac{M_f-q_f(\sqrt v)/\sqrt v}{v}
                  =\int_0^\infty e^{-vx}A_f(x)\,dx .              \tag{2}
$$

## 轴膨胀

如[平板稿][slab]，$f$ 对第 $j$ 坐标逐纤维偶且在正半轴非增，$f_\lambda$ 是保窗质量将此轴膨胀 $\lambda\ge1$ 的推前。对所有 $v>0$，以下四个函数都完全单调，$t=\sqrt v$，
$$
 \boxed{\quad
       \frac{D_j(tf)}{t^3},\qquad
       \frac{S(tf)-D_j(tf)}{t^3},\qquad
       \frac{q_{f_\lambda}(t)-q_f(t)}{t^3},\qquad
       \frac{\lambda q_f(t/\lambda)-q_{f_\lambda}(t)}{t^3}.
        \quad}                                                      \tag{3}
$$
$S(h)=Q_X(h)-DQ_X(h)[h]$，$D_j(h)=-DQ_X(h)[\partial_j(x_j h)]$。因此
$$
     \boxed{\qquad
         A_f(\lambda^2 x)\le A_{f_\lambda}(x)\le A_f(x),\qquad
         \lambda^{-1}r_f(p)\le r_{f_\lambda}(p)\le r_f(p).
       \qquad}                                                      \tag{4}
$$
对三条轴分别有对称单调性时，整体保质量膨胀的 (4) 左侧分别换成 $\lambda^6 x$ 和 $\lambda^{-3} r_f(p)$。对每个固定 $k\ge1$，记 $P_k(f)=(-1)^k[t^{2k+1}]q_f(t)$，则
$$
          P_k(f)=\sum_n b_n y_n^{-2k},\qquad
          \lambda^{-2k}P_k(f)\le P_k(f_\lambda)\le P_k(f)
                                                                    \tag{5}
$$
为逐轴估计。后面两个不等式直接对 (4) 积 $x^{k-1}\,dx$，实 $k>0$ 的同一带权幂和也成立。

## 一条远腿的完全单调性

写 $R_h=-D^2Q_X(h)$。对非负源 $f$，有以下两种结论，
$$
                v\longmapsto t^{-1} R_{tf}[b,g]
                        \quad\text{完全单调},\qquad t=\sqrt v .      \tag{6}
$$

* 两腿 $b,g$ 均为非负窗。
* 源 $f$ 对一张坐标镜为偶，两腿 $b,g$ 均关于该镜为奇，且在开正侧均为非负。

证明在有限铁磁图上先用任一站 $y$ 的磁化代磁荷。第二种情形取镜对称图、$y$ 在镜上。令 $D$ 为自由删图，$L_{G,D}(h)=\log M_G(h)-\log M_D(h)$，$M$ 表零场归一的配分。先有
$$
        t^{-1}\partial_{h_y} L_{G,D}(tf)
                          \quad\text{完全单调于 }v .               \tag{7}
$$
注意 $\partial_{h_y}$ 表示先作一枚站磁场的导数再代 $h=tf$。由[删图稿 (3)][delete]补回孤站并逐键接回，孤站的导数除 $t$ 为零或 $\tanh(t f_y)/t$。每一键项是某个中间图的 $t^{-1}\partial_{h_y}E_h(\sigma_i\sigma_l)$ 沿键强积分。按该稿 (2) 第二式，这是若干零场正权下
$$
                 e^{-2L_{G,G\setminus K}(t f)}
                           \frac{m_{G\setminus K}(l;tf)}{t}
$$
型项的和。指数因子和余图磁化除 $t$ 均由[删图稿末节][delete]完全单调，故 (7) 成立，允许 $y$ 被删除。

第一种情形，对 $-D^2 m_y(tf)[b,g]$ 交换三次微分，成为两腿截断关联对 $h_y$ 的负导数。按[删图稿 (2)][delete]第一式，截断关联是零场正权下的 $e^{-2L_{G,G\setminus K}(h)}$ 的和。负导数除 $t$ 后就是该项乘二及 (7)，故完全单调。第二种情形在镜偶源下两腿均值为零，追加站 $y$ 的场仍为镜偶。由[镜面稿 (4)][mirror]，两腿关联是 $e^{-L_{G,D}(h)}$ 的正和，负导数除 $t$ 同理。这里用的是单流，故没有二倍系数。

先取对称自由耗尽，再将 $y$ 沿镜面送到无穷远，除以零场参考远端二点，最后取格距极限。函数在各固定正 $t$ 下的收敛用[磁荷传递 (3)][charge]和两条窗方向导数，先紧支光滑后延拓到紧支有界可测及所需的 Schwartz 窗。有限差分符号逐点保留，极限函数在正轴可微任意次，故 (6) 成立。以上论证未将任意实源下的三阶 GHS 符号直接外推到有号方向。

## 从两条腿到热谱

记 $u=x_j$，$L=u f$，$G=-\partial_j f$。对 $DQ_X(tf)[L]$ 中的两枚窗同时平移并微分，用平移不变性得
$$
                       \frac{D_j(tf)}{t^3}=\frac{R_{tf}[L,G]}{t}.
$$
两腿都镜奇且在开正侧非负，故 (6) 给 (3) 第一项。第二项用[平板稿 (8)][slab]，其平板 $h_a$、新增剂量 $b_a$、$G_a=-\partial_j h_a$ 均从原窗 $f$ 计算。得到
$$
     \frac{S(tf)-D_j(tf)}{t^3}=
        \int_0^\infty\!\iint
         b_a(x)(z_j-x_j)G_a(z)\,
                       \frac{ R_{t h_a}(x,z)}{t}\,d^3x\,d^3z\,da .
$$
右侧的窗权是四枚非负张量的和。在 $z_j>a$ 写 $z_j-x_j=(z_j-a)+(a-x_j)$，在 $z_j<-a$ 用 $x_j-z_j=(-a-z_j)+(x_j+a)$ 和 $-G_a(z)$，记住 $b_a$ 支在 $|x_j|<a$。故 (6) 第一种情形给出所需的有限差分符号。非紧支窗在 (3) 的**左侧**作对称单调截断传递即可。

第三项沿 $r\mapsto f_{e^r}$，$0\le r\le\log\lambda$ 积 (3) 第一项。末项沿
$$
            r\longmapsto \lambda e^{-r}Q_X(t e^r f_{e^r}/\lambda)
$$
积分负导数。令 $h=t e^r f_{e^r}/\lambda$，负导数恰为 $\lambda e^{-r}(S(h)-D_j(h))$。实强度的正常数换算保留完全单调性。由此得 (3)。

按 (2)，(3) 后两项分别为 $A_f(x)-A_{f_\lambda}(x)$ 与 $A_{f_\lambda}(x)-A_f(\lambda^2x)$ 的 Laplace 变换。都是可积连续函数，因为 $\int A_f=P_1(f)<\infty$。按[热谱稿中 Bernstein 多项式的论证][walk]，完全单调迫使这两个密度非负，得到 (4)。这一证明无需预设 $b_n$ 的导数有一致尾界。

## 两端的精确常数

若 $f$ 光滑紧支，记 $C(f)=\lim_{t\to\infty}q_f(t)\in(0,\infty)$，$F(f)=1/y_1$。则
$$
   \boxed{\qquad
     \lim_{p\downarrow0}\frac{r_f(p)}{\sqrt{\log(1/p)}}=F(f),
          \qquad
     \lim_{p\uparrow1}\frac{r_f(p)}{1-p}
                     =\frac{\sqrt\pi\,M_f}{2 C(f)} .
       \qquad}                                                      \tag{8}
$$
第一式由 $b_1>0$ 和离散谱。第二式设 $B(x)=M_f-A_f(x)$，由 (2)
$$
      \int_0^\infty e^{-vx} B(x)\,dx
                        =\frac{q_f(\sqrt v)}{v^{3/2}} .
$$
因而 $u\mapsto\sqrt v\, B(u/v)$ 对每个正参数 $a$ 的 Laplace 变换趋于 $C(f)a^{-3/2}$，对应密度 $2C(f)\sqrt{u/\pi}$。说明此处的逐点极限。乘 $e^{-u}$ 后作为有限测度，按 $e^{-u}$ 推到 $[0,1]$，所有非负整数阶矩收敛且总质量收敛，多项式稠密给出弱收敛。故在任一紧正区间的积分收敛。由各密度 $\sqrt v\,B(u/v)$ 单调非减，分别在目标点左右取小区间平均，即得逐点收敛。取 $u=1$，将 $B(x)\sim2 C(f)\sqrt{x/\pi}$ 代 $x=r_f(p)^2$，得 (8)。

所以首根与硬钉荷的乘积缺口可以直接表成同一条曲线两端的相对速度。给另一枚紧支正窗 $g$，对整体倍率 $\lambda>1$，
$$
 \frac{C(g_\lambda)F(f_\lambda)}{C(g)F(f)}
       =\lim_{p\downarrow0}
            \frac{r_{f_\lambda}(p)/r_f(p)}
                 {r_{g_\lambda}(1-p)/r_g(1-p)} .
$$
(4) 给两项各自的尺度上、下界，仍未给相对次序。此式出现的 $C(g)$ 是实际饱和磁荷。与 t13w 图样硬钉的衔接见[比值稿](ratio.md)。

[slab]: slab.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[mirror]: ../motion/mirror.md
[remotezero]: ../../20261211-scale-rigidity/zero/remote.md
[remote]: remote.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[walk]: ../walk/heat.md
