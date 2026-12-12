# 无界总质量下的法向密度与平方根积分

本端 ising-01，Lacia。候选。接[外探针稿 (1)、(5)–(7)](../audit/probe.md)、[子窗删差 (1)–(3)](../walk/filter.md)、[紧列复合 (4)–(7)](atom.md)与[复合删差 (4)、(6)](../walk/composite.md)。各上游沿用原来的工作稿状态。此处考虑总质量没有共同上盖时，[外探针稿 (2)](../audit/probe.md)的结论能否仍成立。

## 必要条件

沿用[总质量稿 (1)](../rank/mass.md)的固定宏观场对、截顶参数及单位。若该稿中 $M(c)>a$，首根比已有一致余量。其余情形以下只用[该稿 (3)–(5)](../rank/mass.md#只需在一列截顶值上控制增量)。特别地，若只使用首根定标，仍须该稿 (1) 所列的右下导数条件。

设有一列满足[外探针稿 (1)](../audit/probe.md#陈述)的窗和局部小探针，且 $D_{a_i} F_{Z_i}(f_i)\ge\kappa>0$。不假设 $|f_i|$ 有界。则有一对固定的共同短距极限 $(Z,W)$ 及其上的非负局部有限 Radon 测度 $\sigma$，正是该稿 (5) 的 $\sigma_Z$，使
$$
       F_Z(\sigma)=F_W(\sigma)=1 .
$$
对非紧支正测度用盒限制的首根倒数上确界，紧支测度用[固定测度稿 (1)](../walk/charge.md)。有一枚概率 $\alpha=\psi\,d\sigma$，满足
$$
 \boxed{\qquad
      \int w\,d\alpha\le F_Z(w\sigma)\quad
              (w\ge0\text{ 有界可测}),\qquad
        \int_{\mathbb R^3}\sqrt{\psi}\,d\sigma=\infty .
 \qquad}                                                          \tag{1}
$$
第一式说明它是一枚可数可加的支撑泛函，在 $w=1$ 取等。第二式事实上对满足第一式的**每枚**绝对连续概率成立。于是对任何可数可测分拆 $A_j$，若每片 $\sigma(A_j)$ 有限，就必有
$$
                  \sum_j\sqrt{\sigma(A_j)\alpha(A_j)}=\infty .      \tag{2}
$$
这由逐片 Cauchy 得到。条件涉及固定的有效源，容许原来的窗列在任何远处有额外质量。

## 固定磁标上的正原子

由[外探针稿 (5)–(7)](../audit/probe.md#斜率给固定盒内的早根)，取固定紧支正探针测度 $a$，小球首根倒数一致趋零，在一列 $\epsilon\downarrow0$ 上
$$
     F_Z(\sigma)\le F_W(\sigma)\le1,\qquad
        F_Z(\sigma+\epsilon a)\ge1+\kappa\epsilon/2 .              \tag{3}
$$
首根次可加性令两边的 $F(\sigma)$ 都为一。该稿 (6) 中右端级数半径的下界只需 $\min\{1,1/F_U(\sigma_U|_{Q_M}+\epsilon a)\}$，因为 $j_U(t)\le t\sigma_U$ 只用到 $0<t<1$。

选趋于无穷的半宽 $R_i$ 及趋零的光滑紧支近似恒等尺度 $\delta_i$，记
$$
       u_i=(\sigma|_{Q_{R_i}})*\varphi_{\delta_i},\qquad
       a_i'=a*\varphi_{\delta_i},\qquad v_i=u_i+\epsilon_i a_i'.
$$
由 (3) 和磨光传递可令 $F_Z(v_i)\ge1+\kappa\epsilon_i/3$，同时 $F_W(u_i)\le1$。有一枚固定有界可测集 $E$，使 $H_i=(\sigma|_E)*\varphi_{\delta_i}$ 小球首根倒数一致趋零，且
$$
                   D_{H_i}F_Z(v_i)\ge c_\kappa>0 .                 \tag{4}
$$
具体地，先由凸性得 $D_{a_i'} F_Z(v_i)\ge\kappa/3$。取固定小 $s>0$ 使 $s F_Z(a)\le1$。按[外探针稿 (8)–(9)](../audit/probe.md#局部消失的余窗与独立小探针)以 $s a_i'$ 作探针，误差取 $s\kappa/16$。所需小球共同模由 $a$ 的稍大球及卷积给出。用该稿给出的固定盒 $Q_{R_0}$ 和阈值 $\xi$，在 $Q_{R_0+1}$ 内取[三点势大集](../walk/charge.md#磨光和半径) $E$ 使余量小于 $\xi/2$，该大集有上述局部小性质。对 $e_i=u_i-H_i$ 有 $F_Z(e_i+s a_i')\le1+s\kappa/16$。在 $v_i$ 的支撑泛函上作差即得 (4)，与[探针稿 (13)](../audit/probe.md#向良子窗移交)相同。这里直接在固定场上使用 (3)，未保留外部原窗。

写 $m_b(v)=-D_b\log M_Z(v)$。有一枚固定非负光滑紧支 $b$，使沿一条子列
$$
           m(t)=\lim_i m_b(tu_i),\qquad
              p=\lim_{t\uparrow1}(1-t)m(t)>0 .                     \tag{5}
$$
证明时先把 $v_i,H_i$ 同除以 $F_Z(v_i)=1+O(\epsilon_i)$，得 $v_i',H_i'$。对 (4) 用[子窗删差 (3)](../walk/filter.md#回到切线)及其成功删图事件，两端都取固定有限位置。第一端试验有共同有界支撑和共同密度上盖，第二端可取一枚放得充分远但固定的光滑概率窗。由[预算 (5)–(6)](../walk/budget.md#远端双流给出的上界)，取固定光滑非负 $b$ 同时上盖这两端的密度，得
$$
              G_Z(b,b)+m_b(t v_i')^2\ge c/(1-t)^2 .
$$
确实双流权对端点权重非负，成功事件的总量有正下盖，且第二端只须离 $H_i'$ 的固定宿主足够远。删差的指数平方给出右端。无需把第二端送到 $v_i'$ 的支撑以外。

由[三点能量 (1)][energy]及 $F_Z(\sigma)\le1$，有 $\sigma(Q_r)\le C/g_Z(r)$。故 $G_Z(b,u_i)$ 一致有界，近处用光滑标的密度和核可积性，远处每个二幂壳至多付 $C_b g_Z(r)$。而 $G_Z(b,|v_i'-u_i|)=O_b(\epsilon_i)$。实磁化 $m_b(\mathrm i t v)/\mathrm i$ 在非负实场的正导数由零场二点上盖，故在正虚轴两窗之差趋零。两窗的 $m_b$ 皆有单腿正分式，谱支在 $[-1,1]$，总质量分别为与 $b$ 的二点配对。抽子列取弱极限，由解析唯一性同得 (5)。所用单腿表示见[实移法向 (3)](../walk/attenuation.md)及[固定标稿](../audit/probe.md#一枚固定光滑标的整份端点谱)开头。

## 支撑泛函的构造

取 $t_i\uparrow1$ 足够慢，$s_i=1-t_i$，使
$$
        s_i m_b(t_i u_i)\to p,\qquad
        s_i^2 D_{u_i}m_b(t_i u_i)\to p .
$$
两条先后极限均由 (5) 的单腿正分式端点质量得到。对 $0\le w\le1$ 记 $w_i=((w\sigma)|_{Q_{R_i}})*\varphi_{\delta_i}$，定义
$$
       \int w\,d\alpha_i
           =\frac{s_i^2}p\,D_{w_i}m_b(t_i u_i).
$$
这是非负有限测度，由正系数及卷积的线性性可见，作用在每个原点 $x$ 的密度就是该处平移磨光窗的相应导数乘 $s_i^2/p$ 并限制在 $Q_{R_i}$。它的总质量趋于一。

取有限参考测度 $d\mu(x)=g_Z(1+|x|_\infty)^2\,d\sigma(x)$，有限性由上节的壳求和。声称 $\alpha_i$ 关于 $\mu$ 一致绝对连续。设 $\mu(E_i)\to0$，置 $w=\mathbf1_{E_i}$，则 $G_Z(b,w_i)\le C_b\mu(E_i)\to0$。像[余部导数 (5)](atom.md#余部导数)一样，固定 $0<d<1$，置 $z_d(z)=z/(d+(1-d)z)$。在两上半平面的乘积上，
$$
       m_b\big(z(u_i-w_i)+y w_i\big)\ \longrightarrow\ m(z)
$$
局部一致。确实多元磁化是 Pick 函数，在 $(\mathrm i,\mathrm i)$ 有共同上盖，故为正规族。对 $z,y$ 都在正虚轴，实磁化一次上盖将改动 $y$ 的影响压到 $|y-z|G_Z(b,w_i)$，逐变量解析唯一性即得结论。取 $y=z_d(z)$ 后，单变量 Pick 函数在共同的 $(-c_d,1)$ 实全纯，零点导数有界。其 Herglotz 测度支在 $[-1/c_d,1]$，弱收敛至 (5) 的同一测度。于是
$$
       \limsup_i s_i m_b\big(t_i(u_i-w_i)+z_d(t_i)w_i\big)\le p .
$$
与 $s_i m_b(t_i u_i)\to p$ 相减，正系数使差至少为 $s_i(z_d(t_i)-t_i)D_{w_i}m_b(t_i u_i)$，且 $z_d(t_i)-t_i\sim(1-d)s_i$。故 $\alpha_i(E_i)\to0$。连同每一固定 $\alpha_i\ll\mu$，这就证明所称一致绝对连续性。

在可数生成代数上取子列，再用 $\mu$ 的有限性和一致绝对连续性传到任意可测集，得一枚可数可加概率 $\alpha=\psi\,d\sigma$，对任意有界可测 $w$ 都有积分收敛。为查第一条不等式，设 $0\le w\le1$，$F=F_Z(w\sigma)$。考察
$$
       s_i m_b(t_i u_i+s_i y w_i)
        =s_i m_b(t_i u_i)+
                   \int\frac{y}{1-\xi y}\,d\gamma_i(\xi).
$$
这是实移 Pick 表示，$\gamma_i$ 支在 $[-s_i/t_i,F]$，因为 $w_i\le u_i$，$F_Z(w_i)\le F$，首根次可加性保证正段 $y<1/F$ 在首根前。其总量为 $p\int w\,d\alpha_i$。固定 $A>0$，充分大 $i$ 时左侧在 $y=-A$ 非负，故
$$
       s_i m_b(t_i u_i)\ \ge\
                \frac{A}{1+AF}\ p\int w\,d\alpha_i .
$$
先令 $i\to\infty$ 再令 $A\to\infty$，得到 $\int w\,d\alpha\le F$，一般有界非负 $w$ 由齐次性立即得到。

## 让远处的剂量增加得慢

以下可用满足 (1) 第一式的任意绝对连续概率。若 $\int\sqrt\psi\,d\sigma<\infty$，则能选取处处有限的可测权 $d\ge1$，使
$$
       \int d^{-1}\,d\sigma<\infty,\qquad
                       \int (2d-1)\,d\alpha=L<\infty .              \tag{6}
$$
在 $0<\psi<\infty$ 上取 $d=1+\psi^{-1/2}$。在 $\psi=0$ 上只须第一项有限，逐壳取足够大的常数即可。反向由 Cauchy 也成立。

令 $0<t<1$，使用奇 Pick 剂量曲线
$$
      k_d(t)=\frac{t}{d-(d-1)t^2},\qquad
              A(t)=k_{d(x)}(t)\,d\sigma(x).
$$
这里 $A(t)$ 表正测度。$k_d(t)\le t$，$k_d(1)=1$，$k_d'(1)=2d-1$。由凸性和支撑泛函，
$$
        1-L(1-t)\le F_Z(A(t))\le F_W(A(t))\le t .                    \tag{7}
$$
每个 $A(t)$ 的质量有限。其两场磁荷用递增盒限制定义，因单腿正分式和正系数，固定 $t<1$ 时有共同有限上盖。

取一个固定有界集 $E$，使 $\alpha(E)>0$，$d|_E\le d_0<\infty$，且 $h=\sigma|_E$ 的磨光满足小球首根一致趋零。在各个有限盒内取三点势大集、再截 $d$ 即可。令 $C=(1+L)/\alpha(E)$。对 $1/2\le t<1$，$s=1-t$，有
$$
       h\le 2d_0 A(t),\qquad
              F_Z(A(t)+Cs h)\ge1+s .
$$
后一式用 (7) 的同一支撑泛函作用在整个加量后的窗。

固定 $t$，先在充分大的盒内限制 $A(t)$，再对它和 $h$ 同时作充分细的光滑磨光，记结果为 $u,H$。有 $F_Z(u)\le t$，且 $F_Z(u+CsH)>1$。取 $0<r\le Cs$ 使 $F_Z(u+rH)=1$。由凸性，$D_H F_Z(u+rH)\ge1/C$。以 $H/(2d_0)\le u$ 用[子窗删差 (2)](../walk/filter.md#结论)，得 $u+rH$ 的首根磁荷留数至少为固定的 $c>0$，与 $t$、盒及磨光尺度无关。因 $u+rH\le(1+2d_0 Cs)u$，首极点的正谱项给
$$
        J_Z(u)\ \ge\
          J_Z\big((u+rH)/(1+2d_0 Cs)\big)\ge c'/s .
$$
先去磨光再增大盒子，得到
$$
                    \liminf_{t\uparrow1}(1-t)J_Z(A(t))>0 .         \tag{8}
$$

这条曲线的起始联合测度为 $d^{-1}d\sigma$，谱标为 $\lambda=\sqrt{1-1/d}$。按 (6) 它的总量有限，且无 $\lambda=1$ 的标签。下节排除 (8)，从而证明 (1)–(2)。

## 在截顶单位上排除曲线原子

先说明全排名情形。按[紧列复合稿](atom.md#好部与两场的同一条曲线)，用递增盒限制再磨光，得一列光滑曲线
$$
          B_i(t)=(A(t)|_{Q_i})*\varphi_{\epsilon_i},
          \qquad \Phi_{U,i}(t)=J_U(B_i(t)),\qquad U=Z,W.
$$
半宽 $i$ 可沿任意递增穷尽列选取。$F_W(B_i(t))\le t$，适当选 $\epsilon_i\downarrow0$，两侧 $\Phi_{U,i}$ 在固定 $0<t<1$ 收敛至 $J_U(A(t))$。单腿总质量为起始测度在 $Q_i$ 上的质量，故与该稿仅差一个共同有限上盖。按 (8) 及首根前磁荷序，令
$$
       p_U=\lim_{t\uparrow1}(1-t)J_U(A(t)),\qquad
                                  0<p_Z\le p_W .
$$
将起始测度按递增良集及 $\lambda\le1-1/l$ 截成好部与余部，写 $B_i=k_{i,l}+r_{i,l}$。好部在固定盒内，磨光前的起始测度受 $\sigma$ 的三点势大集限制上盖，余部起始质量随 $l\to\infty$ 一致趋零。于是[紧列复合 (5)–(7)](atom.md#余部导数)原样给出双根矛盾。该段所需的全部条件是起始测度有限、好部的固定谱余量及局部小条件、$F_W(B_i(t))\le t$、两份正原子和过根前后的序。并不需要起始测度本身由小窗代换产生。

对[总质量稿 (3)–(5)](../rank/mass.md#只需在一列截顶值上控制增量)的较弱条件，记其截顶列为 $\epsilon_j'\downarrow0$，$m_j=M(1+\epsilon_j')=1+o(\epsilon_j')$，首根反向常数为 $b_*>1$。此处把固定磁标 $b$ 与该常数区分开。需要在这条指定列上过根，因此换用[复合删差 (6)](../walk/composite.md#任意正速度的第二根)，并在两侧各用一次。

固定 $l$，写 $k=k_{i,l}$、$r=r_{i,l}$、$h(t)=k'(t)$。选 $L_l\ge1$ 使 $h(t)\le L_l B_i(t)$ 于 $1/2\le t<1$。给定 $s$ 足够小，$t=1-s$，有
$$
       B_i(t)+3s h(t)\le k(t+3s)+r(t)
                       =k((1+3s/t)t)+r(t).
$$
在两侧用[复合删差 (4)、(6)](../walk/composite.md#两组参数的共同预算)，右边的曲线到 $t$ 时至多越过一枚根，包括终点。确实 $k$ 的谱支在 $[0,1-1/l]$，$k'(1)$ 有共同紧支和小球首根一致趋零的性质。故第二枚曲线倒根至多 $1+o_l(3s/t)<1/t$，对 $i$ 一致。沿非负源的递增路径取计数，与正射线的计数相同，由[实相位 (1)–(2)][phase]及紧支光滑逼近得到。因此在 $B_i(t)+y s h(t)$、$0\le y\le3$ 上也至多越过一枚根。

取 $R_l>5 L_l$，令 $s=\epsilon_j'/R_l$，按 $l\to\infty$ 先取 $j$ 足够大，后取 $i$ 足够大。可令 $m_j-1=o(s)$，并保留上段的第二根结论。对 $\tau=t$ 和 $\tau=t-\theta s$ 同时作[紧列复合 (7)](atom.md#好部方向必须越过两枚根)的对角选取，$\theta$ 遍取趋零的可数正数列，$0<\theta<1/4$。于是
$$
        (1-\tau)J_U\big(B_i(\tau)+y(1-\tau)h(\tau)\big)
                 \ \longrightarrow\ \frac{p_U}{1-y},
            \qquad -1\le y<1\quad\text{或}\quad 1<y<3 .            \tag{9}
$$
解释延拓。该稿先以正有理 $y<1$ 给出极限，故 Herglotz 测度集中到一。至少一枚根趋于 $y=1$，且上一段的第二根估计保证在 $y<3$ 无其它正根。负段由 $(1-\tau)L_l\to0$ 可去掉全部负倒根。故固定 $y\ne1$ 的积分核于谱上一致有界，得到 (9)。用 $t-\theta s$ 时只须将上段的 $s$ 同时改为 $(1+\theta)s$，各有限表可按同一顺序满足。

置 $v=B_i(t)+2s h(t)$。由 (9) 及计数知 $k_W(v)=k_Z(v)=1$，且
$$
 \begin{aligned}
       s J_U(v)&\longrightarrow-p_U,\qquad
             F_W(v)\le (1+2s L_l)t <1+\epsilon_j',\\
       v/(1+\epsilon_j')&\le B_i(t)-s h(t),\qquad
        \limsup s J_W(v/(1+\epsilon_j'))\le p_W/2 .
 \end{aligned}
$$
第二行逐点序只用 $R_l>5L_l$，右端磁荷上盖用 (9) 的 $y=-1$。还需对 $Z$ 侧除以 $m_j$。因 $B_i(\tau)/\tau$ 及 $h(\tau)$ 都非减，任一固定 $\theta$ 下最终有
$$
   B_i(t-\theta s)+(2-\theta)s h(t-\theta s)
                  \le v/m_j\le v .
$$
下盖在 (9) 中的 $y=(2-\theta)/(1+\theta)>1$，故 $Z$ 侧两个端点的计数均为一，中间无根且 $J_Z$ 保序。乘 $s$ 取极限，下盖给 $-p_Z/(1-2\theta)$，再令 $\theta\downarrow0$ 得 $s J_Z(v/m_j)\to-p_Z$。由[截顶传递式 (5)](../rank/mass.md#只需在一列截顶值上控制增量)，$J_Z(v/m_j)\le b_* J_W(v)$，这要求 $p_Z\ge b_* p_W$，矛盾。

## 外部留有首根余量时的截断量

仍取 (1) 的 $\sigma,\alpha$。额外假设有一枚紧支正测度 $h\le\sigma$，其小球首根倒数一致趋零，且 $F_W(\sigma-h)\le1-\delta$，$\delta>0$。给定 $A>0$，定义
$$
        d(A)=\inf\left\{1-\int w\,d\alpha:
                        0\le w\le1,\quad \int w\,d\sigma\le A\right\}.
$$
则在固定 $c>1$ 的截顶或全排名条件下，
$$
                \boxed{\qquad\liminf_{A\to\infty}A d(A)>0 .\qquad}  \tag{10}
$$
只用首根定标及[总质量稿 (3)](../rank/mass.md#只需在一列截顶值上控制增量)时，有 $\liminf_j A_j d(A_j)>0$，这里 $A_j=1/\epsilon_j'$。与[外区稿 (1)–(3)](../audit/exterior.md)不同，此处考察法向择取的子窗，不预设全部大尺度盒质量乘二点根的衰减。

反设有 $A_i\to\infty$ 使 $A_i d(A_i)\to0$，首根定标时仅沿上述指定列取子列。取对应近极小 $w$，再截在足够大的盒上，保留 $\int w\,d\alpha=1-o(1/A_i)$。由 (1)，$F_Z(w\sigma)\ge1-o(1/A_i)$。同时磨光 $w\sigma,w h,w(\sigma-h)$ 得 $f_i,H_i,e_i$，精度可取到
$$
  f_i=H_i+e_i,\qquad |f_i|\le A_i,\qquad
      1-o(1/A_i)\le F_Z(f_i)\le F_W(f_i)\le1,\qquad
                   F_W(e_i)\le1-\delta .
$$
$H_i$ 满足共同紧支及局部小条件，因受 $h$ 的磨光上盖。两场各有 $D_{H_i}F_U(f_i)\ge\delta/2$，由凸性在 $f_i$ 上对 $e_i$ 使用支撑泛函。故[子窗删差 (2)](../walk/filter.md#结论)在除以首根倒数后给两场的首极点留数共同正下盖。换回原窗只乘趋一的系数。

两场的第二倒根均一致低于一。否则沿某子列在一侧有 $\lambda_2(f_i)\to1$。在[两窗矩阵 (5)](../rank/block.md#二元实稳定近似)中对 $H_i,e_i$ 取表示，记 $T$ 为矩阵，$P$ 为第一块投影。可以使 $\|T\|\le1+o(1)$，第二块压缩的范数至多 $1-\delta/2$。在 $T$ 最前两个正特征向量张成的平面上，所有单位向量 $u$ 有 $\langle u,Tu\rangle\ge1-o(1)$，因而 $\|Pu\|\ge c_\delta>0$，只须将 $u$ 分块，用算子范数估计含第一块的项。与[正背景预算 (9)](../audit/tilt.md#顶端投影)矛盾。若直接用该稿 (2)，只须取 $s_i\downarrow0$ 比上述 $o(1)$ 足够慢，使 $\langle u,(I+s_iP)^{-1}u\rangle\le1-c'_\delta s_i$。由惯性，$(I+s_iP)^{1/2}T(I+s_iP)^{1/2}$ 的第二正特征值至少为 $1+c''_\delta s_i$。对固定 $i,s_i$ 继续送近似精度到零，传回 $\lambda_2(f_i+s_i H_i)$ 即得矛盾。

所以在一的固定小邻域内，按 $p_U$ 记当前首根留数，$y_U=1/F_U(f_i)$，有
$$
             J_U(t f_i)=\frac{p_U}{y_U-t}+O(A_i),\qquad
                     y_U=1+o(1/A_i),\quad p_U\ge c>0 .
$$
由单腿正分式、谱总质量与第二根间隔直接得到。固定 $c>1$ 且 $M(c)=1$ 时，选任一固定小 $0<\epsilon'<c-1$，$m=M(1+\epsilon')=1$。只用首根定标时令 $\epsilon'$ 取当前的 $\epsilon_j'$，$m=m_j=1+o(1/A_i)$。取 $s>0$ 使 $s A_i\to0$ 且 $y_U-1,m-1$ 都为 $o(s)$。于是 $s/\epsilon'\to0$。在 $t=1-s$ 用首根前磁荷序得 $p_Z\le(1+o(1))p_W$。而 $v=(1+s)f_i$ 有
$$
       k_W(v)=k_Z(v/m)=1,\qquad
       -s J_W(v)=(1+o(1))p_W,\qquad
       -s J_Z(v/m)=(1+o(1))p_Z,\qquad
       s J_W(v/(1+\epsilon'))=o(p_W) .
$$
最后一式也可直接由首项 $O(sp_W/\epsilon')$ 与其余 $O(s A_i)$ 得到。于是[截顶比较 (5)](../rank/mass.md#只需在一列截顶值上控制增量)要求 $p_Z\ge(b_*-o(1))p_W$，矛盾。证毕 (10)。

## 余下的情形

对一枚有效源，若能找到绝对连续支撑泛函，使 (2) 左侧在某套分拆下有限，就排除了对应的外探针正斜率。尚缺对真实模型的这种可和性。即使只看抽象壳质量，$\sigma(A_j)=1/g_Z(2^j)$、$\alpha(A_j)$ 正比于 $g_Z(2^j)$ 也可满足总法向质量有限且 (2) 发散。这只是两列数，并未给出真实磁测度的反例。

[energy]: ../../20261211-ising-c4-09/limit.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
