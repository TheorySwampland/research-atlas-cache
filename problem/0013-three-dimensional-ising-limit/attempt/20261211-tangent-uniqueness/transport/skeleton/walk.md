# 用整数标签合并分支后的历史上盖

采用[历史分解 (1)–(8)](history.md)、[规则中心的联合极限](fisher.md#同一规则表上的历史分解)及[远端微分同翻 (1)–(4)](infinitesimal.md)。固定倍率 $k$、实际共同聚点 $(X,Y)$ 与 $\lambda=\lim b_{kR}/b_R>0$。上下文为三维单位最近邻零场无限自由精确临界 Ising。只在 $X\ne Y$ 的假设下证明上盖。先选择足够大的固定立方，$Z_X,Z_Y$ 表 $X,Y$ 在该立方上拉回至 $D=(0,1)^3$ 的场。拉回后不另改场单位。所有实际状态都只读 $i\leftrightarrow ki$ 的真站和。

## 结论

取终深 $j$，全部复制步的强度比取 $q=1+\delta$，$0<\delta\le\delta_0$。每次按[平移分数稿 (2)](score.md)用规则点复制，首步 $b_{\rm old}=1$，此后为上一步的真实 $b_R$。有固定正数 $c,C$ 和正整数 $m$，可选择原格表 $E_j$ 使
$$
           \boxed{\quad\mathcal J_*(E_j)
                          \le C\exp(-c j\delta^{2m}) .\quad}        \tag{1}
$$
若两点核不同，则可取 $m=1$。更一般地，$2m+1$ 是[历史稿 (5)](history.md)中足以对所有非负振幅比区分归一磁荷的奇数阶上盖。这里 $m$ 不表示站数。$\delta$ 及 $j$ 先固定后选所有半径，允许每张终表重新选择。与[下盖 (4)](infinitesimal.md)的选表可同时进行，尤其在两点不同时，沿 $\delta\downarrow0,\ j\delta^2\to\infty$，所得同一批表满足
$$
    c\le\liminf\frac{-\log\mathcal J_*}{j\delta^2}
       \le\limsup\frac{-\log\mathcal J_*}{j\delta^2}
       \le \frac{\kappa_X}{4d_X^2}+\frac{\kappa_Y}{4d_Y^2}.         \tag{2}
$$
$c$ 允许依赖失配的场对，尚无使此式矛盾的常数比较。

分支用一个整数作标签。每步从每标分去左右，随即合并所有落在同一新标的读数。两份远端磁荷作相反偏置的游走。用宽度约为偏置倒数的初始标签，避免开端各格只有极少入流。对一个标签的两份来流，可把它们在复制时各自的高斯噪声补到同一强度，再按递增性让这两份补好的噪声完全相同来上盖二阶矩。这样每次合并中正负非线性抵消，不再要求每支扰动的振幅为 $O(\sqrt\delta)$。

## 一对处处递增的移动规则

取有限多个非负光滑权 $w_s$，紧支于 $D$，并加 $w_0=1$。写 $u\in[0,1],v=1-u$。对任一 $w_s$ 取[历史稿 (5)](history.md)所用的
$$
 \begin{aligned}
 B_{X,s}(r;u)
     &=\frac{\mathcal L_X(\sin(r u Z_X(w_s)))}{r u}
                         E\cos(r v Z_Y(w_s)),\\
 B_{Y,s}(r;u)
     &=\frac{\mathcal L_Y(\sin(r v Z_Y(w_s)))}{r v}
                         E\cos(r u Z_X(w_s)).
 \end{aligned}
$$
$\mathcal L_X,\mathcal L_Y$ 表相应磁荷系数，零分母处连续延拓。与原稿只差用 $u+v=1$，紧性和同一判别都有效。记
$$
  H_{s l}(u)=[r^{2l}]\,(B_{X,s}-B_{Y,s})(r;u),\qquad 1\le l\le m .
$$
可令 $\sum_{s,l}H_{s l}(u)^2\ge c>0$ 在整个闭区间成立。确实，所有系数均相同先给 $Q_{u Z_X}=Q_{v Z_Y}$，再对可选的全部物理窗用[磁荷恢复](../charge.md)，或在一振幅为零时用三次缺口，即得矛盾。取有限覆盖后把立方选得足够大，并按平移和拉回变成 $D$ 内的上述固定权。两点不同只用三次是[历史稿 (5) 后的短点论证](history.md)。

取常数 $K\ge1$，稍后定大。置
$$
            D_*^2=\frac K{q\delta},\qquad
            \omega=\sqrt{\delta/K},\qquad \gamma=\epsilon\omega^{2m},
$$
$\epsilon>0$ 固定小量。下面各界可先对 $K\ge1$ 一致。给出空间读数 $z=(z_s)_{s\ge0}$，只在所选有限权上取值。定义
$$
    R_u(z)=\sum_{s\ne0}\sum_{l=1}^m c_{s l}(u)
                                  \frac{\sin(l\omega z_s)}{l\omega}.
$$
系数选成关于 $u$ 的一致有界 Lipschitz 函数，允许依赖 $\delta,K$。令
$$
       B_i^*(u)=\sum_{s,l} c_{s l}(u)
               e^{-D_*^2 l^2\omega^2\int_D w_s^2/2}
                  B_{i,s}(l\omega;u),\qquad i=X,Y
$$
且 $s$ 不取零。可令
$$
                    B_X^*(u)-B_Y^*(u)=2\omega^{2m}.                \tag{3}
$$
具体地，取实数矩阵 $v_{a l}$ 使 $\sum_l v_{a l}l^{2b}=\mathbf1_{a=b}$，$1\le a,b\le m$。则
$$
     H_{s a}^{\omega}(u)=\omega^{-2a}
             \sum_l v_{a l}(B_{X,s}-B_{Y,s})(l\omega;u)
                    =H_{s a}(u)+O(\omega^2)
$$
在 $C^1([0,1])$ 内成立。用 Wick 与磁荷一次范数界可对固定小复邻域求幂级数，或直接逐项求导，余项一致。于是可取
$$
     c_{s l}(u)=
       \frac{2\exp(D_*^2l^2\omega^2\int_D w_s^2/2)}
                     {\sum_{r,a}(H_{r a}^{\omega}(u))^2}
                  \sum_a H_{s a}^{\omega}(u)\,\omega^{2m-2a}v_{a l}.
$$
分母一致有正下盖，$D_*^2\omega^2=1/q$。这证明 (3) 及所需系数界。

设 $C_u=(B_X^*(u)+B_Y^*(u))/2$，用下面两份输出，
$$
          F^\pm_u(z)=\tfrac12 z_0\pm
                       \epsilon\big(R_u(z)-C_u z_0\big).
$$
二者相加为 $z_0$，均为奇函数。取充分小 $\epsilon$，任意位置 $x\in D$ 及实输入上都有
$$
              \tfrac14\le\sum_s w_s(x)\partial_sF^\pm_u(z)
                                                   \le\tfrac34 .
                                                                    \tag{4}
$$
这里 $\partial_s$ 表第 $s$ 个坐标的偏导，这是按原始标做正向移动的导数。另有
$$
 \begin{gathered}
    |F^\pm_u(z)|\le C|z|,\qquad
       |F^\pm_u(z)-F^\pm_u(z')|\le C|z-z'|,\\
             |F^\pm_u(z)-F^\pm_{u'}(z)|\le C|u-u'|\,|z|.          \tag{5}
 \end{gathered}
$$
这些界的常数与 $K,\delta$ 无关。还可令 $0<\gamma<1/8$。

## 每一标签的分支与磁荷

先按逐步极限写递推，真实表的选择在最后说明。某一步的每一标签 $l$ 有奇递增读数 $V_l$，读上一表的 $x+y$。设两层原自旋单位的磁荷是 $a_l,b_l>0$，且
$$
       H_l=a_l+\lambda b_l,\quad u_l=a_l/H_l,\qquad
      \frac{\|V_l\|_2^2}{b_{\rm old}^2 H_l^2}\le K/\delta .        \tag{6}
$$
在 $N$ 个规则位置 $z_i$ 平移，形成
$$
      Z_{l,s}=\frac1{N b_R H_l}\sum_i w_s(z_i)T_i V_l .
$$
位置坐标按 $D$，$T_i$ 是两层同步平移。由[规则中心的联合极限](fisher.md#同一规则表上的历史分解)，在本次 $R\to\infty$ 极限下
$$
     Z_{l,s}\ \Rightarrow\
       u_l Z_X(w_s)+(1-u_l) Z_Y(w_s)+G_l(w_s),\qquad
        E[G_l(w_s)G_m(w_r)]=D_{lm}\int_D w_s w_r .                \tag{7}
$$
下标 $m$ 在 $D_{lm}$ 中仅作标签用。$G$ 独立于两层宏观场。$D_{lm}=E[V_lV_m]/(q b_{\rm old}^2 H_lH_m)$，故 $D_{ll}\le D_*^2$。当 (6) 的量已是此前各级的极限时，对 (7) 也取相应的逐次极限。磁荷和二阶矩联合保留。

将 $F^\pm_{u_l}$ 先按独立白噪声作下述**确定性**平均，
$$
    f_l^\pm(z)=E_{\widetilde G}
          F^\pm_{u_l}\big((z_s+\sqrt{D_*^2-D_{ll}}\
                                      \widetilde G(w_s))_s\big).
$$
在原格上从 $l$ 向 $l+1,l-1$ 分去的实际读数是
$$
                        V_l^\pm=b_R H_l f_l^\pm(Z_l) .
$$
由 (4)，两份都递增，而二者之和正是上一步读数的均匀平均。两份仍为奇函数。因补加以后 (7) 中单标签的总高斯方差系数精确为 $D_*^2$，取远端磁荷时由 (3) 得到
$$
           \ell_X(V_l^\pm)\to a_l(\tfrac12\pm\gamma),\qquad
           \ell_Y(V_l^\pm)\to b_l(\tfrac12\mp\gamma).               \tag{8}
$$
例如正向的第一层，$z_0$ 的系数在除以 $a_l$ 后给一，正弦组合给 $B_X^*(u_l)$。相减的 $C_u$ 使两层的偏置恰好相反。第二层的 $b_{kR}/b_R\to\lambda$ 已计入 $u_l$。

## 合并不增加一笔大的方差

用 $l$ 的右行流与 $l+2$ 的左行流合成新标签 $l+1$ 的读数。记这两个旧标签为 $p,r$，新标签的两层总系数为 $H'$。假设相邻两个标签上，$a$ 与 $b$ 的比值各在 $[e^{-\gamma},e^\gamma]$。则由 (8)
$$
    H'=\tfrac12(H_p+H_r)
             +\gamma\big(a_p-\lambda b_p-a_r+\lambda b_r\big),
      \qquad
      |H_p/H'-1|+|H_r/H'-1|+|u_p-u_r|\le C\gamma .                 \tag{9}
$$
只要 $\gamma$ 充分小，常数与 $K$、标签数和阶段均无关。写 $s_p=H_p/H'$, $s_r=H_r/H'$。

现在对极限 (7) 做二阶矩估计。先由条件 Jensen，给两标签各加独立的补充噪声，直接用 $F^+,F^-$。于是高斯部分的两边各有方差系数 $D_*^2$，跨项为 $\rho D_*^2$，$-1\le\rho\le1$。在给定 $X,Y$ 后，把 $\rho$ 提高到一，平方期望不减。单边项不变，乘积项对 $\rho$ 的导数为
$$
      D_*^2 E\int_D
       \left(\sum_s w_s(x)\partial_s F^+_{u_p}\right)
       \left(\sum_t w_t(x)\partial_t F^-_{u_r}\right)dx\ge0
$$
乘一个正系数。此等式只需在有限个权的线性张成上用高斯分部积分，边界用二阶连续性，符号由 (4)。这一步只上盖方差，没有改变真实分支。

用同一份标准白噪声 $G_*$ 写
$$
       R(u)_s=uZ_X(w_s)+(1-u)Z_Y(w_s)+D_*G_*(w_s).
$$
则 $\|R(u_p)-R(u_r)\|_2\le C\gamma$，而 $\|R(u)\|_2\le C(1+D_*)$。由 (5)、(9) 和两输出相加的恒等式，
$$
 \begin{split}
    \|s_p F^+_{u_p}(R(u_p))+s_r F^-_{u_r}(R(u_r))-R(u_p)_0\|_2
                                             &\le C\gamma(1+D_*),\\
                  E R(u_p)_0^2&\le D_*^2+C.
 \end{split}
$$
因此新读数除以 $b_R H'$ 后的极限二阶矩至多
$$
                D_*^2+C+C\gamma(1+D_*^2)\le K/\delta.
$$
最后一式因为 $K/\delta-D_*^2=K/q$，$\gamma=\epsilon(\delta/K)^m$，上盖中的两项代价有独立于 $K$ 的固定界。取 $K$ 足够大即可。由此保持 (6)。若只对每一支单独平方再相加，$O(\epsilon^2 D_*^2)$ 的费用会破坏该结论。

## 起点与终点

用有限环 $-N_0,\ldots,N_0$，其中 $N_0=4j+\lceil 1/\gamma\rceil$，越界转到另一端。第零步令
$$
       p_l=\frac{e^{-\gamma |l|}}{\sum_{i=-N_0}^{N_0}e^{-\gamma |i|}},
            \qquad V_l=p_l(x_0^{\rm spin}+y_0^{\rm spin}).
$$
这里上标表示原点两枚自旋，与立方位置 $x_0$ 区别。$a_l=b_l=p_l$，初始 (6) 成立。由 (8)，每个 $a$ 作右偏 $\gamma$ 的独立步分布卷积，每个 $b$ 作左偏 $\gamma$ 的卷积。每次卷积保持相邻项比在 $[e^{-\gamma},e^\gamma]$ 内，因为成对的被加项都满足这一界。故每次均可用 (9)。所有旧读数的和为表标平均，两支相加为规则中心平均，合并不改变总和。于是每一步都具备[微分费用 (2)](infinitesimal.md)的梯度预算。

终点分成正标和非正标两组。对于第一种游走，在起点 $|l|\le j$ 时始终不会越界。要落在非正标，起点必须不大于 $-\gamma j$，或 $j$ 步和比其均值 $2\gamma j$ 至少少 $\gamma j$。几何尾代价至多 $C e^{-\gamma^2 j}$，越界的代价至多 $C e^{-\gamma j}$，分母用 $N_0\ge1/\gamma$。独立有界步的指数矩给步和尾至多 $e^{-\gamma^2 j/2}$。另一种游走对正标同理。因此
$$
                 \sum_l\min(a_l,b_l)\le C e^{-c j\gamma^2}.
$$
因 $\gamma^2=\epsilon^2(\delta/K)^{2m}$，代入 (2) 即有 (1)。

## 逐次极限与原表

先按理想的每步 (7)–(8) 计算系数、补充噪声强度和两两二阶矩。起点已知。每一步只需上一层的磁荷和二阶矩，即可由 (7) 及确定的高斯平均得到本层的二阶矩。矩阵半正定性可由 (7) 直接归纳。以这些理想定数规定原表的 $H_l,u_l,f_l^\pm$，**不再**按每一张实际旧表的噪声临时改系数。故即使某张实际表在极限前短暂超过 (6)，也不妨碍原表公式有意义。每一步的奇性、(4) 及和为均匀平均都是精确的。

对固定的 $j,\delta$，标签数、分支数和全部权都是有限的。每个上一层均值、二阶矩与本层磁荷在逐次极限中按 (7)–(8) 收敛。具体地，旧表固定时先用规则中心联合极限，得到以**实际**旧表磁荷和协方差填入 (7) 的极限，归一分母仍用预选的理想定数。每一步的有限维公式对所有这些输入连续，由有界磁荷代表和固定正分母，二阶连续性用高斯平方根与 (5)。再按旧层从外到内取极限即可。因此真实表的各磁荷总误差能小于 $e^{-j\gamma^2}$。极限最小一项可能很小，但每次选择时它是固定正数，不需均匀相对误差。在同一逐次选择中按[行和稿 (10) 之后](fisher.md)保留有限组积分夹逼即可得 (2)。

## 边界

* 所用正弦组合的系数可以有负值。合法性来自 (4) 在所有实输入上成立，并不由三个或更多光滑权各自的导数符号推出。
* 只用总方差控制合并。结论关于远端微分费用，未把 (1) 原样断言于有限正负倾斜下的实际同翻。另一个候选办法是单独维持两份条件方差上盖。
* (2) 是在假设两点核不同的条件下把两边的数量级对准。上盖里的正常数来自有限张分辨表，尚未与下盖的精确常数作能排除失配的比较。
