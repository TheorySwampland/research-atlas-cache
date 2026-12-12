# 从一枚非零虚背景出发的删图压强预算

本端 ising-01，Lacia。候选，使用 09 端[连续输运 (5)、(7)][transport]、[环面法向][normal]，本端[双窗矩阵 (5)][block]、[单流试验 (4)][ghost]与[删图预算 (5)–(6)][budget]。本稿给[原预算 (7)][budget]的任意正速度版本。允许观测部分本身的首根倒数趋于一，也允许其余窗带有重叠支撑的任意强微观成分。

## 结论

令 $U_i$ 为实际磁切线，二点平方根 $g_i(1)$ 留在固定正紧集。设 $0\le h_i\le f_i$ 为非负光滑紧支窗，满足
$$
 \begin{gathered}
      F_{U_i}(f_i)\le1,\qquad
       \bigcup_i\operatorname{supp}h_i\subset K\Subset\mathbb R^3,\\
      \lim_{r\downarrow0}\limsup_i\sup_x
               F_{U_i}(h_i\mathbf1_{B_r(x)})=0 .
 \end{gathered}                                                       \tag{1}
$$
$f_i$ 的支撑直径和总质量都可以无界。对任意 $r_i\downarrow0$，
$$
 \boxed{\qquad
         \lambda_{2,U_i}(f_i+r_i h_i)\le1+o(r_i).
       \qquad}                                                       \tag{2}
$$
$\lambda_j$ 是正根倒数。条件 (1) 的最后一行只检查 $h_i$，不检查 $f_i$ 在 $K$ 附近的限制。这样就能用在奇异测度的良集上，参见[紧列稿](tight.md)。

## 有限图上的微分式

设 $A\ge D$ 为同一站集上的两张有限零场铁磁图，逐键比较。记 $M_\Gamma(w)=E_{\Gamma,0}e^{i\sigma(w)}$，$p_\Gamma(w)=-\log M_\Gamma(w)$，$\Delta p=p_A-p_D$。取实非负向量 $B,v$ 及 $t>0$，满足 $F_A(B+t v)<1$。$\Lambda_{j,\Gamma}$ 表 $z\mapsto M_\Gamma(B+z v)$ 的正根倒数，按降序计重。不用正负对称性。对 $0<q<1/t$ 定义
$$
 \begin{aligned}
   G_{q,t}(x)&=\mathbf1_{x>q}
      \left[\frac{x}{1-t x}-\frac{q}{1-t q}
                        -\frac{x-q}{(1-t q)^2}\right]\\
      &=\mathbf1_{x>q}\frac{t(x-q)^2}{(1-t x)(1-t q)^2}
                        \qquad (x<1/t).
 \end{aligned}
$$
则
$$
 \boxed{\quad
    \frac d{dt}\Delta p(B+t v)
          \ \ge\ \sum_j G_{q,t}(\Lambda_{j,A})
                    -\sum_j G_{q,t}(\Lambda_{j,D}) .
       \quad}                                                       \tag{3}
$$
若在 $D$ 上连至 $z=1/q$ 之前都无正根，则右端只余第一项。

先假设 $D$ 连通且 $B,v$ 每站严格正。在两图之间逐键增加耦合 $J_{ab}$，写 $\partial$ 为这一键导数。沿途保持首根前条件，由删图单调性。在当前图上令
$$
 \begin{aligned}
     m(z)&=\partial_{w_b}p_\Gamma(w)\big|_{w=B+zv},\\
     U(z)&=-i\,B_{ab}^{\rm tr}\big(i(B+zv)\big),
 \end{aligned}
$$
$B_{ab}^{\rm tr}$ 是[连续输运 (5)][transport]的键商。该式给
$$
                         \partial p_\Gamma(B+zv)=m(z)U(z).
$$
两因子均为上半平面的 Pick 函数，分别用 Lee–Yang 及[连续输运 (7)][transport]。具体地，$i(B+zv)$ 各实部严格负，通常的磁化及键商由全体翻号的奇性有非正实部，乘 $-i$ 得非负虚部。两者在 $[0,t]$ 实解析，且 $m_0=m(0),U_0=U(0)$ 非负。这里首根前的 $m$ 正，键商的常数项符号见[三站传递 (5)][triple]或删图系数序。因此有有限正测度
$$
        m(z)=m_0+\int\frac{z}{1-xz}\,d\mu(x),\qquad
        U(z)=U_0+\int\frac{z}{1-az}\,d\nu(a).
$$
这是实轴 Herglotz 表示将极点位置取倒数，线性项在零处。两份支撑都在 $(-\infty,1/t)$ 的紧子集。有限图中两函数亚纯，离开倒数零的支撑为离散原子。因[环面法向][normal]，配分的实根为单根，且对应的 $-\partial_{w_b} M_\Gamma$ 非零。故 $m$ 的非零倒极点正是配分的倒根，$U$ 在这些点没有极点。

对支撑所在区间的 Lipschitz 函数 $H$，置
$$
     \mathcal D(H)=m_0\!\int H\,d\nu+U_0\!\int H\,d\mu+
         \iint\frac{H(a)-H(x)}{a-x}\,d\nu(a)d\mu(x).
$$
以下函数在两支撑可能相交的零点可微，分差在那里用导数。凡 $H$ 非负非减，就有 $\mathcal D(H)\ge0$。令 $H_t(x)=(1-tx)^{-2}$，乘积求导给
$$
      \partial\frac d{dt}p_\Gamma(B+t v)=\mathcal D(H_t).
$$
事实上两项 $z/(1-az),z/(1-xz)$ 的乘积正是这两项关于 $a,x$ 的分差。

令 $H=(H_t-H_t(q))_+=G_{q,t}'$。则
$$
             \mathcal D(H)=\partial\sum_j G_{q,t}(\Lambda_{j,\Gamma}).
                                                                    \tag{4}
$$
为核对这一步，$H$ 在 $x\le q$ 为零，只涉及有限个 $>q$ 的倒极点。在乘积中按这些点分别收集 $z/(1-xz)$ 的系数。两个不同极点的乘积用上述分差拆开，故每个系数乘 $H(x)$ 后的和恰为 $\mathcal D(H)$。与某个指定 $>q$ 的倒极点取分差时，另一份支撑与它有正距。若该点只来自 $U$，乘积在此可去，系数为零。对配分倒根 $\Lambda$，由 $\partial[-\log(1-\Lambda z)]=(\partial\Lambda)z/(1-\Lambda z)$，系数为 $\partial\Lambda$。$G_{q,t}(q)=G_{q,t}'(q)=0$ 允许越过阈值。因 $H_t-H=\min(H_t,H_t(q))$ 仍非负非减，(4) 得所需键导数比较。沿路径积分得到 (3)。保留完整带符号谱作分差，避免对负根作无根据的删取。

一般 $D$ 先在两图补相同趋零正键，$B,v$ 也可加趋零正向量。左端由无零开性连续，右端只用远离零的有限倒根，由复紧开收敛、实根性和阈值处的连续性传递。若删除站集，先把被删站作为孤站保留。应用中它们的源逐站足够小使其正倒根低于 $q$，再丢掉孤站只增大左端，因为每个孤站贡献 $v_j\tan(B_j+t v_j)\ge0$。

## 反设产生的两枚根

反设沿子列有 $0<\theta\le1$ 使 $\lambda_2(f_i+r_i h_i)\ge1+\theta r_i$，以下略去场名。置
$$
     e_i=f_i-h_i,\quad
     k=\theta/2048,\quad d=k/1000,\quad \eta=d,\qquad
     B_i=(1-d)e_i,\quad v_i=h_i+d e_i.
$$
取 $1-1/2000\le t<1$，写 $\tau=1-t$，$s=k\tau$，$v_{i,s}=h_i+(d-s)e_i\ge0$。固定 $t$ 后，充分大的 $i$ 有
$$
      \Lambda_{2,U_i}(B_i,v_{i,s})\ \ge\
                     (1+\tau/32)^{-1}.                             \tag{5}
$$
这里的两变量记号指前节的背景和方向。只需逐个固定 $t$，毋须同时处理所有接近一的 $t$。

采用[双窗矩阵 (5)][block]的 $h_i,e_i$ 两块近似，$P$ 表第一块投影，矩阵为 $T$。可在每个固定 $i$ 上取足够精细的近似使 $\|T\|\le1+\theta r_i/8$，且
$$
            (I+r_iP)^{1/2}T(I+r_iP)^{1/2}
$$
的第二正特征值至少为 $1+\theta r_i/2$。故存在二维子空间，在其任一单位向量 $u$ 上，
$$
     \langle u,Tu\rangle\ge (1+\theta r_i/2)
                 \left(1-\frac{r_i}{1+r_i}\|Pu\|^2\right).
$$
与范数上盖合用得 $\|Pu\|^2\ge\theta/4$ 及 $\langle u,Tu\rangle\ge1-r_i$。在 $z=1+\tau/32$ 处置
$$
        W=zP+[1-s+(d-s)(z-1)](I-P).
$$
于是
$$
  \langle u,W^{-1}u\rangle
        \le 1-\frac{\theta}{4}\frac{\tau}{32+\tau}+2s
        \le 1-c\theta\tau .
$$
固定 $t$ 后取 $i$ 足够大，$W^{1/2} T W^{1/2}$ 至少有两枚特征值大于一。在 $z=0$ 时第二块权为 $1-d$、第一块为零，所有特征值均小于一。让 $z$ 从零增加，行列式至少经过两枚零点，重合时按零空间维数计下盖。令近似趋于极限即得 (5)，因为行列式在复紧集上一致收敛，在零点处的初值非零。

## 对数预算

先对固定的 $i$ 回格并自由耗尽，记全图为 $A$。按[原预算 (5)–(6)][budget]取双流带端分量的删图 $D$，只保留
$$
                      F_D(h_i)\le\eta .                             \tag{6}
$$
有共同常数 $c_\eta,C_\eta>0$，记那里的未归一端点加权测度为 $\omega_i$，则在充分晚的实现格与自由盒上
$$
          \omega_i((6))\ge c_\eta,\qquad
          \int e^{2\Delta p(u f_i)}\,d\omega_i
               \le C_\eta\left(1+
                      \frac{u^2}{(1-u^2F_A(f_i)^2)^2}\right)
                        \quad(0<u F_A(f_i)<1).                     \tag{7}
$$
这里下盖只需对 $h_i$ 用[单流试验 (4)][ghost]。上盖所用两端测试窗有共同紧支及密度上盖，与 $f_i$ 的二点配对一致有界。确实由[首根能量 (1)][energy]，$g_i(r) f_i(B_r(x))\le C$。距离不大于一时先积分测试槽，使用核的局部可积性与 $f_i$ 在稍大紧盒的质量上盖。远于一时固定测试点，$f_i$ 槽按二幂壳求和至多 $C\sum_{j\ge0}g_i(2^j)\le C'$。可对每个固定试验先选包含支撑的有限层数再取足够细的实现格。两端测试密度允许依赖格，此时近处仍用统一密度和格上滑动幂估计。故 (7) 无须 $f_i$ 总质量有界。(1) 的上极限局部小可改成对全列一致小，因为每个固定 $h_i$ 有界。删去的孤站可在 (6) 中保留，单站格源在每个固定试验上均一致趋于零。$\Delta p$ 在 (7) 仍对真正的删站图取值。

对固定 $T\in(1-1/2000,1)$ 及 $t\in[1-1/2000,T]$，置 $q=(1+100\tau)^{-1}$。当 (6) 成立，在 $z=1/q$ 处写 $\beta=1-s+100(d-s)\tau$。由次可加性，
$$
    F_D(B_i+z v_{i,s})\le \beta F_A(f_i)+(z-\beta)\eta
                    \le 1-0.7 k\tau+o(1) .
$$
这里 $\beta\le1-0.9k\tau$，$0\le z-\beta\le(100+k)\tau$。格误差在固定 $T$ 后可取一致小，故删图在 $0\le z\le1/q$ 上无根。另一方面，$B_i+t v_i\le(1-d\tau)f_i$ 在全图首根前。[删图混合系数序][delete]及 (3) 给
$$
 \frac d{dt}\Delta p(B_i+t v_i)\ \ge\
     \left.\frac d{dz}\Delta p(B_i+zv_{i,s})\right|_{z=t}
             \ \ge\ \sum_{j=1}^2 G_{q,t}(\Lambda_{j,A}(B_i,v_{i,s})).
                                                                    \tag{8}
$$
第一步仅比较一次导数，两边的背景、位移与方向逐项有序。右边的导数保持 $s$ 固定。右端在选定的删图之间完全相同。

对 (8) 在上述 $t$ 段积分。左端积分非负且至多为 $\Delta p((1-d(1-T))f_i)$。在 (7) 中取 $u=1-d(1-T)$ 再取对数，得右端积分至多 $\log(1/(1-T))+O_{\eta,d}(1)$，先令实现格及自由盒趋于极限。此步对右端可用 Fatou，因其非负，且各固定 $t$ 的背景倒根由整函数收敛传递。再对 $i$ 用 Fatou 及 (5)，右端积分的下极限至少为
$$
       2\int_{1-1/2000}^T
        \frac{t(100-1/32)^2}
             {(1+1/32)(1+\tau/32)\,101^2}\,\frac{dt}{1-t}.
$$
分数系数在所取区间大于 $0.9$。送 $T\uparrow1$，得矛盾，证明 (2)。

## 顶端投影

在 $h_i,e_i$ 的[共标矩阵 (1)–(2)][marker]中，记 $P_i$ 为 $h_i$ 块投影，$T_i$ 为全矩阵。对任意 $\delta_i\downarrow0$，
$$
 \boxed{\quad
    L_i=\mathbf1_{[1-\delta_i,1]}(T_i),\qquad
       \lambda_2(L_i P_i L_i)\longrightarrow0 .
       \quad}                                                       \tag{9}
$$
此处 $\lambda_2$ 记第二大特征值，不足时为零。否则在 $L_i$ 内有二维子空间使 $P_i$ 的二次型至少为 $c>0$。取 $r_i=\sqrt{\delta_i}$，则其上 $T_i\ge1-\delta_i$ 而 $(I+r_iP_i)^{-1}\le1-c r_i/(1+r_i)$。由惯性，$\lambda_2(f_i+r_i h_i)\ge1+c r_i/2$ 于充分大 $i$，与 (2) 矛盾。零块可用单窗表示或添一枚独立零块。若暂不用共标矩阵，任何精度充分的双窗行列式近似也有相同的投影结论。

[transport]: ../../20261211-ising-c4-09/deform/transport.md
[normal]: ../../20261211-ising-c4-09/deform/modulus.md
[triple]: ../../20261211-ising-c4-09/deform/transfer.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[block]: ../rank/block.md
[budget]: ../walk/budget.md
[ghost]: ../walk/ghost.md
[marker]: ../polar/marker.md
[energy]: ../../20261211-ising-c4-09/limit.md
