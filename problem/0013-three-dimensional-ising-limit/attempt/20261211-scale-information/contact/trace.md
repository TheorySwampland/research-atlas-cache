# 真极值格上按标签位置给出全部次根的一次分母上盖

Lacia，ising-max-04（t180）。候选。接本组[恰根二次变分 (1)–(5)](curvature.md)、[原格漏项 (1)–(2)](iris.md)。使用 09 [真格 (1)](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b）。不要求 $M(c)$ 的首端条件、三次差、宏观首根比在短距达到或极值网格越来越细。

## 陈述

取题定实际磁切线的两个正常数倍 $Z,W$，在给定有限等边立方网的全体非零非负格常值窗上取 $F_Z/F_W$ 的真极大点，首根倒数分别归一，记为 $z=w/\rho,w$，$\rho$ 是原极大比。写 $v_Z=z,\ v_W=w$。在场 $U$ 上，令
$$
       \lambda_{j,U}=\lambda_{j,U}(v_U),\quad
       \pi_{j,U}(E)=D_{v_U|_E}\log\lambda_{j,U}(v_U),\quad
       \mathcal S_U(E)=
          \sum_{j\ge2}\frac{\lambda_{j,U}^2}{1-\lambda_{j,U}^2}
                                      \pi_{j,U}(E).
$$
所有权在**该侧自身的恰根剂量**读，$\pi_{1,Z}(E)=\pi_{1,W}(E)$ 对任意整格并 $E$ 成立。记 $G_U$ 为本场真空二点型。则有
$$
 \boxed{\qquad
       \mathcal S_Z(E)\le\mathcal S_W(E)+
         C\sqrt{G_Z(z|_E,z|_E)\,G_Z(z,z)} .
          \qquad}                                                   \tag{1}
$$
没有丢掉右侧第一项的系数一。特别 $E$ 为全空间，误差只付 $C G_Z(z,z)$，于二点根全距可比且 $\rho$ 有下盖时也可写成 $C'G_W(w,w)$。直接推论为
$$
 \boxed{\qquad
     \sum_{j\ge2:\,\lambda_{j,Z}\ge1/2}
            \frac{\pi_{j,Z}(E)}{1-\lambda_{j,Z}}
       \ \le\
     \sum_{j\ge2:\,\lambda_{j,W}\ge1/2}
            \frac{\pi_{j,W}(E)}{1-\lambda_{j,W}}
       + C \sum_{U=Z,W} \sqrt{G_U(v_U|_E,v_U|_E)\,G_U(v_U,v_U)} .
     \qquad}                                                       \tag{2}
$$
两侧排名数可不同，$\lambda_2$ 任意近一。空和为零。

## 网宽内的支出

先只看 $v$ 一侧。格宽 $l$，$\mathcal I$ 为整格，正质量格中心 $x_I$。则
$$
 \boxed{\quad
        \sum_{I\subseteq E,\ v(I)>0}
             \frac{D^2 M(v)[v_I,v_I]}{A\pi(I)}
               \lesssim\sqrt{G(v|_E,v|_E)G(v,v)} .
       \quad}                                                       \tag{3}
$$
用原格漏项 (1)，在尺度 $s=2^j l$ 按边长 $s$ 归并小格，记归并后一个胞为 $P$，$x_I\in P$ 时 $Q_s(x_I)\subset 4P$。有
$$
       \tau_s(x_I)^2\lesssim G(v|_{4P},v|_{4P}).
$$
事实上若 $F(v|_{4P})\ge1/2$，真空二点型已经有常数下盖；否则本盒的 $J\lesssim v(4P)$，用同盒真空二点下盖。又 $g_s^2 v(E\cap P)^2\lesssim G(v|_{E\cap P},v|_{E\cap P})$。故
$$
          \sum_{I\subseteq E} v(I)g_s\tau_s(x_I)
                \lesssim \sqrt{G(v|_E,v|_E)G(v,v)}
$$
由 Cauchy 和固定层的 $4P$ 重叠有界。乘 $2^{-\eta j}$ 再相加，得 (3)。这里若没有融合给的正幂，按层上界本身不能求和。局部还可把 (1) 的加性项换成
$$
          C\sum_{I\subseteq E} z(I) K_l^Z(x_I).
$$

## 压缩后再用极值性

对所有正质量格内常值的实函数 $a$，两窗均按同一个 $1+t a$ 变动。小实 $t$ 的两边都可用且
$$
       F_Z((1+t a)z)\le F_W((1+t a)w),\qquad
                         F_Z(z)=F_W(w)=1 .
$$
一次式给所述法向等式，二次式给两边的首根二阶型序。对先前有限分割取原格，将 $a$ 依次取为 $\mathbf1_I/\sqrt{\pi(I)}$，故恰根迹 (2) 的第一和在小侧不大于大侧。大侧第二和非负，小侧第二和用 (3)，得 (1)。这里没有在胞内未许可的无穷小方向上使用极值性。

对固定一场，$\sum_j\lambda_j^2\pi_j(E)=G(v,v|_E)/2$，由平方和按位置微分；可导尾的支配同恰根迹 (3)。$2\lambda^2/(1-\lambda^2)$ 在 $\lambda<1/2$ 时至多为 $3\lambda^2$，在 $\lambda\ge1/2$ 时与 $1/(1-\lambda)$ 的差在固定倍 $\lambda^2$ 以内。由 Cauchy 给 (2)。特别将阈值 $1/2$ 改为任意固定 $a\in(0,1)$ 也成立。

(1)–(2) 只处理从第二枚起的排名。它们未给反方向，更未排除两场的次根距离一都趋零。在共同输入 $w$ 上，小侧距一须先用 $1-\rho\lambda_{j,Z}$，不可把 $\rho$ 当成精确的一。以上极值比较也不允许给两场各自选择原网格。
