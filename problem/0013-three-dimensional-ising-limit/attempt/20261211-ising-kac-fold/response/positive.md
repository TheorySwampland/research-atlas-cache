# 饱和导数立方根在整个源上严格正

本端 Lacia。接[同探针等式 (1)–(10)](equality.md)及其全部候选前提，尤其使用 09 端的[局部三次式 (2)][local]和[饱和根 (4)、(14)][root]。这里仍采用同一套价格，$q=3$，$0<p<1/3$。本页不预设 $L$ 的有限性。关键是把补偿项的费用只放在当前胞的一个固定倍邻域内。

## 结论

在所引候选链上，
$$
     \boxed{\qquad Z>0,\qquad L<\infty,\qquad
                       Z^3 L=c P'_\mu\quad\mu\text{ 几乎处处}.\qquad} \tag{1}
$$
$L$ 含全部非负胞价，$c=c_*$。取[极限变分 (8)][station]，有 $\delta\le P'_\mu\le C$，因为同探针 $\ell_Y$ 有固定上盖且分胞奖励的导数密度至多一。下文先用 $Z^3 L\le cP'_\mu$ 在 $\{Z>0\}$ 成立，以及该集合上 $L<\infty$、$Z\le C$。

## 将独立饱和荷下盖转给邻域中的 $Z$

固定一枚大常数 $M$。沿用[外场斜率稿](price.md)的 $x_C^*,B_C^*,M_C^*$，记 $r=r_J$，$C^+=B_{2r}(o_C)$。对几乎每一份摊开平移，充分大的 $J$，有
$$
     \boxed{\quad
        (B_C^*)^{1/3}x_C^*\le
             C_M\int_{C^+}Z\,d\mu+C_M (B_C^*)^{1/3}\mu(C^+).
           \quad}                                                  \tag{2}
$$
这里 $B_C^*>0$ 对每个固定 $J,C$ 成立，由[点标极限 (6) 后][trace]的固定空球下盖。常数可以与 $J$ 无关。

固定 $N\ge1$，取 $v=1$ 在 $C^+$，在其余处取 $N$，并对 $\mu_n$ 取同一乘子。令 $h=sv\mu_n$。先固定 $J,N,s$，则最终 $h\le H_n$。用[局部三次式 (2)][local]，先将 $C$ 放大至 $B_r(o_C)$，得到
$$
        Q_X(h|_C)\le C\int_{C^+}
          \left(b(h|_{B_{4r}(x)};x)^{1/3}
                        +Y_{4r}(h;x)^{1/3}\right)dh(x).
$$
$Y_{4r}$ 是该式的球补偿项，不是第二份场。其指数取[饱和根 (4) 证明][root]所用的充分大固定值。对 $x\in C^+$，有
$$
       B_C(h)b(h|_{B_{4r}(x)};x)\le C_M b(h;x).
$$
先用[空球相对式 (4)][trace]将外读数移至 $x$；因 $B_{Mr}(o_C)\subset B_{(M+2)r}(x)$，可用 GHS 把外梯度再上盖为后一球外的梯度。内梯度按[切口 (1)](cut.md)换成半径 $(M+2)r$ 内的量只花固定倍，最后用[无空环 (1)][factor]。

核对补偿项。按[饱和根 (4) 的证明][root]，$\lambda_1>0$ 且 $\eta$ 在有界区间有一份幂下盖，故有常数 $C$ 与 $N$ 无关，使
$$
 \begin{aligned}
   \limsup_{n\to\infty} s^2\int Y_{4r}(h;x)\,dh(x)
       &\le C s^2 [ A(sv\mu/2)-A_\mu ] ,\\
   \limsup_{s\to\infty}\limsup_{n\to\infty}
                     s^2\int Y_{4r}(h;x)\,dh(x)
       &\le C\int v^{-2}P'_\mu\,d\mu
           \le C'\big(\mu(C^+)+N^{-2}|\mu|\big).
 \end{aligned}
$$
第一步用 $A(h/2)-A(h)$ 中的平均胞价差，弱球与径向比较的常数都在 $h\le H_n$ 下使用，再由固定剂量传递得到。第二步用[极限变分 (4)][station]，其余项在固定 $N$ 后消失。现在
$$
     \int_{C^+}Y_{4r}^{1/3}\,dh
          \le \mu_n(C^+)^{2/3}\left(s^2\int Y_{4r}\,dh\right)^{1/3}.
$$
在局部三次式两边乘 $B_C(h)^{1/3}$，先送 $n$，再送 $s$。第一项用[点标 (2)–(3)][trace]传递和[饱和根 (1)][root]的弱收敛，正是至多 $C_M\int_{C^+} Z\,d\mu$。固定 $N$ 的外空球读数、独立荷饱和值与 $N$ 无关，因 $1\le v\le N$。最后送 $N$ 到无穷给 (2)。此处的乘子因胞壁为 $\mu$ 零测而可以直接传递。上盖只用 $\mu(C^+)$，不用整份 $|\mu|$。

## 未知有限性的外价上盖

对每枚胞写
$$
     l_C=1+\operatorname*{ess\,inf}_{\mu|_{C^+}}L.
$$
若选中的胞都满足 $l_C<\infty$，则[斜率稿 (3)](price.md)可换成粗式
$$
 \limsup_{s\to\infty}\limsup_{n\to\infty}
        \mathbb E_\sigma [A(h)-A(h+V)]
             \le C_M d\,\mathbb E_\sigma
                     \sum_{C\in\mathcal I} x_C^* B_C^*\,l_C
                          + C E_J^* .                              \tag{3}
$$
这里恢复 $h=s\mu_n$，$V$ 仍是所选胞增加的 $d$ 比例光滑源。不要求[斜率稿 (1)–(2)](price.md)。确实该稿 (4) 和[两点归一 (3)](normalized.md)直接以常数支付探针部分；对固定有限个粗层只用该稿 (7)，负层的几何尾照旧。其余 $k\le l\le J$ 层，$k$ 取充分大固定值，使用该稿 (10)–(11)，取 $i$ 的范围从 $C$ 扩为 $C^+$，只需将其中 $D_0$ 增大固定倍。对同一枚 $\mu$ 典型的 $i\in C^+$ 将费用相加，得到 $C(1+L(i))$。因此可以取本质下确界。$l>J$ 的光滑接触项依旧由 $C E_J^*$ 支付。固定 $J$ 先用逐层有限上盖及几何尾传递平移平均，故不需要 $l_C$ 跨层一致有界。

令 $E_+=\{Z>0\}$。由 (2)，若
$$
                        x_C^*>2C_M\mu(C^+),                        \tag{4}
$$
则 $\int_{C^+}Z\,d\mu>0$，故 $l_C<\infty$。又 $Z\le C l_C^{-1/3}$ 在 $C^+$ 几乎处处，由 $Z$ 的有界性及 $Z^3 L\le cP'_\mu$ 在 $E_+$ 上成立。吸收 (2) 末项后即得
$$
              x_C^* B_C^* l_C
                       \le C_M\frac{\mu(E_+\cap C^+)^3}{(x_C^*)^2}. \tag{5}
$$

## 零集中的选胞

反设 $E_0=\{Z=0\}$ 有正质量。先固定大 $K$，再选一列 $\theta_J\downarrow0$ 足够慢，使下列条件同时成立的胞总质量至少为 $\mu(E_0)/2$，充分大的 $J$ 及几乎每个平移均可，
$$
  \mu(C^+)\le K M_C^*,\qquad
  \mu(E_+\cap C^+)\le\theta_J M_C^*,\qquad
  1-y_C^*/M_C^*+M_C^*/x_C^*\le\theta_J.                            \tag{6}
$$
只要求平均质量下盖也足够。第一项的例外质量至多 $C|\mu|/K$，因 $C^+$ 的重叠数有界。为验证第二项，取紧集 $E'\subset E_0$ 使所漏 $E_0$ 质量充分小。只看与 $E'$ 相交的胞，则
$$
     \sum_{C\cap E'\ne\varnothing}\mu(E_+\cap C^+)
            \le C\mu(E_+\cap\{\operatorname{dist}(x,E')\le4r_J\})
                         \longrightarrow0.
$$
故取 $\theta_J$ 足够慢，所漏质量趋零。第三项按[等式稿 (6)](equality.md)；该处的证明对任意单份平移都成立，因为三点能量的小直径尾是与网格无关的上盖。只需极限测度不给实际取用的胞壁质量。令 $\mathcal I$ 为 (6) 中的非空胞，固定 $d=1/2$。由 $M_C^*/x_C^*\to0$ 一致和第一项，最终 (4) 在全部选中胞成立。合并 (3) 及 (5)，得到
$$
  \limsup_{s\to\infty}\limsup_{n\to\infty}
      \mathbb E_\sigma[A(h)-A(h+V)]\le C_M\theta_J^3 N_J+C E_J^*,
      \qquad N_J=\mathbb E_\sigma\sum_{C\in\mathcal I}
                                    \frac{(M_C^*)^3}{(x_C^*)^2}.
$$
按[等式稿 (9)](equality.md)，$N_J\ge c(1+J)^{-2p}$。另一方面[逐胞节省 (2)–(3)](equality.md)和[选择性摊开 (1)](switch.md)给出
$$
                c_0 N_J\le C_M\theta_J^3 N_J+
                                 C(H_J^*+H_J^S(\mu))
$$
对充分大 $J$，$c_0>0$。这里价格下降只用 $P\ge\delta |\cdot|$ 中的质量项及 $S$ 的单调性，奖励尾仍为 $o(1)$ 倍所省质量。按等式稿末节的区间平均即矛盾，证得 (1)。

## 强收敛与确切系数

对任意固定正上下界的可测 $v$，置 $Z_s(v)=s v b_X(sv\mu)^{1/3}$。在这些条件下还有
$$
 \boxed{\begin{aligned}
  2s^2[A(sv\mu)-A_\mu]&\longrightarrow c\int v^{-2}P'_\mu\,d\mu,\\
  2s^2[Q_X(\infty\mu)-Q_X(sv\mu)]
                      &\longrightarrow \int v^{-2} Z^3\,d\mu,\\
  Z_s(v)&\longrightarrow Z\quad\text{在 }L^3(\mu)\text{ 中强收敛}.
 \end{aligned}}                                                     \tag{7}
$$
第一式由[饱和根 (12)–(14)][root]的全部非负项下盖、(1) 和[极限变分 (4)][station]的上盖。同一证明若将 $\epsilon Q$ 从 $A$ 的下降中单独取出，剩余各项的下极限仍至少是 $\int v^{-2} Z^3(L-\epsilon)\,d\mu$。因为只在非负项中先取有限和、再取极限，这一步不需要对无穷和直接微分。磁荷项自身的相应下盖由饱和根稿取得。由于 $\epsilon>0$，第一式的上下相等迫使第二式成立。

写 $I=\int v^{-2} Z^3\,d\mu$，由 GHS，沿 $s$ 的正向导数 $q'(s)=\int v b_X(sv\mu)\,d\mu$ 非增，差分可积分见[点标 (2)][trace]。在 $[s,as]$ 和 $[s/a,s]$ 上按第二式取差商，先送 $s$ 至无穷，再令 $a\downarrow1$，即 $s^3 q'(s)\to I$。故 $\int v^{-2} Z_s(v)^3\,d\mu\to I$。按[饱和根 (1)][root]弱 $L^3$ 收敛，因 $v^{-2}$ 有正上下界，在 $L^3(v^{-2}\mu)$ 中仍弱收敛，范数收敛和一致凸性证明末式。特别 $s^3 b_X(sv\mu)\to v^{-3}Z^3$ 在 $L^1(\mu)$ 中强收敛。同探针的 $s^3\ell_X$、$s^3 c_X$ 还可分别乘上[点标 (8)][trace]的极限比。这里 $v$ 固定，不对每个 $s$ 可重选的任意振荡乘子断言强收敛一致。

(1)、(7) 是饱和端的必要条件。此前全部候选链仍需独立复核。未得到所有实际磁切线之间的比较，也未由此推出 Comparator C。

[local]: ../../20261211-ising-c4-09/entropy/limit.md
[root]: ../../20261211-ising-c4-09/entropy/root.md
[trace]: ../../20261211-ising-c4-09/entropy/trace.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
[factor]: ../../20261211-ising-c4-09/entropy/factor.md
