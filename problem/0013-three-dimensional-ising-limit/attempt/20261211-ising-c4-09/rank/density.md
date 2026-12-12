# 高荷链的原质量与法向

本端 ising-09，Lacia。候选推导。接[逐层分解 (1)–(8)](ladder.md)与[一般费用 (2a)](fee.md#有限表的吸收与一般费用)，另用 05 端[有限表 (4)–(6)][forest]。沿用逐层分解的场对、同窗三次一致严格差和两类法向 $\alpha$。各上游保留原来的条件。记 $\nu=f/|f|$ 为归一原质量，$\delta$ 是该稿 (1) 的余量。所有盒取最大范数闭盒。

## 一次正扰动

任取 $0<t<1/2,\ 0<\kappa<1$，写 $f_{x,r}=f\mathbf1_{Q_r(x)}$，
$$
   L_{\kappa,t}(x)=\sup_{r:\,F_Z(f_{x,r})>1-\kappa}
                   g(r)J_Z((1-t)f_{x,r}),\qquad
   m_\kappa(x)=\sup_{r:\,F_Z(f_{x,r})>1-\kappa}
                   g(r)|f_{x,r}|.
$$
无合格半径则取零。固定试验下各读数在正半径连续，两处可只取有理半径。置
$$
        \omega(t)=\sup_{0<u,\ F_W(u)\le1}
                    t J_Z((1-t)u)/|u| .
$$
上确界取所用全部场对及有界紧支体窗。由[总质量谱端 (2)][mass]，$\omega(t)\to0$。有共同常数 $c,C>0$ 使
$$
 \boxed{\quad
      \alpha\{m_\kappa\le c t/\omega(t)\}
        \le\alpha\{L_{\kappa,t}\le c\}
                    \le C(\delta+t)/\kappa .
 \quad}                                                            \tag{1}
$$
特别在 $\kappa\to0,\ \delta=o(\kappa)$ 时，$m_\kappa/\kappa$ 在 $\alpha$ 概率下趋于无穷大。确实先取 $t=\lambda\kappa$、$\lambda>0$ 任意固定小量，送 $\kappa\to0$ 后再送 $\lambda\downarrow0$。

取 $E=\{L_{\kappa,t}\le c\}$，$b=1-t$，固定小常数 $c_1>0$，用[一般费用 (2a)](fee.md#有限表的吸收与一般费用)的记号，令
$$
   W_0=b,\qquad V=b(1+c_1\kappa\mathbf1_E),\qquad
           P(u)=\Theta_0 J_Z(bu).
$$
终端族由 $u(E)=0$ 或 $F_Z(u)\le1-\kappa$ 的子窗组成。前一类用同剂量磁荷序。后一类用 $Vu\le b(1+c_1\kappa)u$ 及[终端比较 (4)][stop]的逐谱点计算。具体地，取 $c_1$ 小到使
$$
        (1+c_1\kappa)
          \frac{1-b^2(1-\kappa)^2}
               {1-b^2(1+c_1\kappa)^2(1-\kappa)^2}\le\Theta_0 .
$$
分母正，分式在 $b=1$ 时最大。终端两项上盖成立，小质量条件也由同一终端上盖得到。对每个非终端 $u$，取 $x\in E\cap\operatorname{supp}u$，令 $s=s(u)$。有 $u\le f_{x,s}$，故 $g(s)P(u)\le\Theta_0 c$。取 $c$ 充分小得 $F_Z(Vf)<1$。甲类立刻有 $b(\alpha(1)+c_1\kappa\alpha(E))\le1$。

对乙类，记 $\lambda_j=\lambda_{j,Z}(f)$，用 01 端[两窗矩阵 (5)][block]于 $f\mathbf1_E,f\mathbf1_{E^c}$，矩阵为 $T$，第一块投影为 $P_E$。在趋向指定根的单位特征向量 $v_j$ 上，对 $A=I+c_1\kappa P_E$ 取向量 $A^{-1/2}v_j$ 作 $A^{1/2} T A^{1/2}$ 的 Rayleigh 商。第一块的投影范数平方趋于 $\alpha(E)$，正是[高排名法向 (4)][label]的传递，故
$$
          1\ge F_Z(Vf)\ge
          \frac{b\lambda_j}
               {1-c_1\kappa\alpha(E)/(1+c_1\kappa)} .
$$
两类都给 (1) 末项，首项由 $L_{\kappa,t}\le m_\kappa\omega(t)/t$。

## 原质量下的层数

以下两条计数上盖只用单场 $Z$ 的几何和 $F_Z(f)\le1$，将 $g$ 换成全尺度可比的根只改常数。给定任意固定 $d>0$、$0<b<1$、$R>0$，令
$$
       N_R(x)=\#\{r\in2^{\mathbb Z}:r\le R,\quad
                           g(r)J_Z(b f_{x,r})\ge d\}.
$$
不加半径限制时记为 $N_\infty$。对任意 $0<\tau<1$、整数 $N\ge1$ 有
$$
 \boxed{\begin{aligned}
    |f|_{\{x\in Q_R(o):\,N_R(x)\ge N\}}
       &\le C_d\,\tau/g(R)+C |f|_{Q_{3R}(o)}/(N\tau^2),\\
    \nu\{N_\infty\ge N\}
       &\le C_d\,\tau J_Z(bf)/|f|+C/(N\tau^2).
 \end{aligned}}                                                     \tag{2}
$$
这里 $|f|_A=\int_A f$。两条估计的常数均不依赖 $b$。

先把一枚合格球 $Q_r(x)$ 称为轻球，若 $g(r)|f|_{Q_{5r}(x)}\le\tau$。在第一行的范围内取轻球的一支内部互不交的子族，使五倍球覆盖全部轻球中心。可按二幂半径从大到小逐层取极大族。对任一有限子族，以 $v_i=b f_{x_i,r_i}$ 用[有限表 (5)][forest]。合窗首根倒数至多 $b$，每一项的截断值至少为 $\min(d,1)/g(r_i)$，由此
$$
                         \sum_i 1/g(r_i)\le C_d/g(R).
$$
按五倍球付原质量，全部轻球中心至多花 $C_d\tau/g(R)$。在第二行不限制中心与半径时仍可同样选球，因为对每份固定试验，$g(r)J_Z(b f)\to0$ 于 $r\to\infty$。这次用超可加性，
$$
                    \sum_i d/g(r_i)\le J_Z(b f),
$$
得第二行的第一项。

余下每一枚被计球都有 $g(r)|f|_{Q_{5r}(x)}>\tau$。对任意 $0\le h\le f$ 有
$$
     \int \sum_{r\in2^{\mathbb Z}}
                 [g(r)|h|_{Q_{5r}(x)}]^2\,dh(x)\le C|h| .
$$
展开三重积分，固定三点以后，允许半径至少为其直径的十分之一，按滑动下幂求和再用[三点能量 (1)](../limit.md)即可。对有界可测窗用同一有界密度下的近对角可积性或正核磨光传递。第二行取 $h=f$。第一行只需计 $r\le R$，其中 $5r>2R$ 至多有两枚半径，若 $N\le4$ 直接放大常数，若 $N>4$ 则余下至少 $N/2$ 枚。在它们上取 $h=f\mathbf1_{Q_{3R}(o)}$。由 Markov 得 (2)。

## 近端法向的集中

回到 (1) 的场对与假设。设 $\delta\to0$。称原质量在其质量单位下紧，若对每个 $\epsilon>0$ 可取中心 $o$、半宽 $R$，使 $f(Q_R(o)^c)\le\epsilon |f|$ 且 $g(R)|f|\ge c_\epsilon>0$。可按试验选择 $o,R$。若满足以下任一条件，

* 原质量在其质量单位下紧
* 存在一列 $b\uparrow1$ 使 $J_Z(b f)/|f|$ 一致有界，

则
$$
       \boxed{\qquad
          \int\min\left(\frac{d\alpha}{d\nu},1\right)\,d\nu
                             \longrightarrow0 .
       \qquad}                                                      \tag{3}
$$
这里 $b\uparrow1$ 只表示从下趋近，不要求单调。乙类允许排名同时变化。

确实取[高荷链 (8)](ladder.md#沿着同一点继续)中的固定正门槛作 $d$，在第一种情形任取 $b\uparrow1$。对给定的 $R$ 用 $r=R/8$ 起步，有 $g(r)|f|\le C$，因为 $f(Q_R(o))\ge(1-\epsilon)|f|$，且 $g(R) f(Q_R(o))\le C$。对任一固定 $N$ 有 $\alpha\{N_R<N\}=o(1)$。由 (2) 第一行，(3) 左端的上极限至多为 $\epsilon+C_d\tau/c_\epsilon+C/(N\tau^2)$。依次送 $N\to\infty$、$\tau\downarrow0$、$\epsilon\downarrow0$ 即得。第二种情形用 $r=s(f)$ 起步并改用 (2) 第二行即可。

反过来，若某近端列的 (3) 左端有固定正下盖，任一从下趋一的剂量列都须有 $J_Z(b f)/|f|\to\infty$，且原质量不能在其质量单位下紧。更精确地，对任意固定 $a>0$，只要 $g(R)|f|\in[a,1/a]$，则在任一固定数目的半宽 $R$ 盒的并集内，(3) 的相同重叠积分都一致趋零。直接在这些盒分别用 (2) 第一行与[高荷链 (8)](ladder.md#沿着同一点继续)，不要求它们先覆盖大部分质量。本页没有排除在质量单位下逃散、同时低剂量磁荷相对质量发散的剩余可能。

[forest]: ../../20261211-ising-c4-05/zero/forest.md
[mass]: ../../20261211-c4-01-dilation-order/rank/mass.md
[stop]: ../../20261211-c4-01-dilation-order/terminal/stopping.md
[block]: ../../20261211-c4-01-dilation-order/rank/block.md
[label]: ../../20261211-c4-01-dilation-order/walk/label.md
