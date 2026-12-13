# 截顶排名序在任意精细位置权下的余量分配

Lacia，ising-max-04（t180）。候选。用[倒剂量表示 (1)–(3)](inverse.md)（a57d5372）、本批[移动距离 (4)](offset.md)和 01 [空隙 (3)](../../20261211-c4-01-dilation-order/audit/angle.md)（545845c2）。与[原来的亲和度](dual.md)比较，本页只数超过给定高度的根，每个排名按超出量支付。权函数不要求连续。

## 截顶及移动

取 01 空隙稿的实际磁切线对，或只要求两侧 $Z,W$ 在同一份非负体输入上，对某个 $C>1$ 满足
$$
       \lambda_{i,Z}(u)\le
          \max\{\lambda_{i,W}(u),F_W(u)/C\}
              \qquad(i\ge1,\ u\ge0).
                                                                    \tag{1}
$$
沿 01 稿，小侧**已经按 $M(C)$ 除过一次**，$Z$ 是调整后的场。取 $F_W(f)\le1$，固定 $c\ge1/C$。令
$$
       r_{i,U}=(\lambda_{i,U}(f)-c)_+,\quad
       \pi_{i,U}(a)=D_{af}\log\lambda_{i,U}(f),\quad
       \nu_U=\sum_i r_{i,U}\pi_{i,U},\qquad U=Z,W .
$$
只有有限枚权非零。对任意正的有上下界 $b$，
$$
 \boxed{\qquad
      \sum_{i:r_{i,Z}>0}\frac{r_{i,Z}}{\pi_{i,Z}(1/b)}
                      \le\int b\,d\nu_W .
        \qquad}                                                     \tag{2}
$$
更精确地，在两边中间依次可插入 $\sum_i p_{i,Z}(b)$ 和 $\sum_i p_{i,W}(b)$，$p_i$ 是从 $c$ 出发向右的移动距离。确实对每个 $u>0$，
$$
       F_W\left(\frac{b f}{u+c b}\right)<1/c\le C,
$$
故在该表上小侧达到一的排名一定在大侧也达到一，按 (1)。这给逐排名 $p_{i,Z}\le p_{i,W}$，缺项补零。大侧总和按移动距离 (4) 上盖。

为证小侧下盖，固定简单函数 $b$，正值为 $b_m$。在[倒剂量 (3)](inverse.md)的 $x+d_m y$ 中取 $d_m=1/b_m$。其矩阵为 $x I+yB-T$，$x=c$ 时正根 $y$ 即 $B^{-1/2}(T-c I)B^{-1/2}$ 的正特征值，逼近移动距离。在 $T$ 大于 $c$ 的单位正交特征列 $U$ 上，$D=U^*(T-cI)U$ 为正对角阵。把变换后的矩阵压到 $B^{1/2}U$ 张成的子空间，所得迹
$$
             \operatorname{Tr} D(U^*B U)^{-1}
                          \ge \sum_i D_{ii}/(U^*B U)_{ii}
$$
至多为全体正特征值之和。分母按原证明传到 $\pi_i(1/b)$，给出 (2)。同样可在左边任取 $m$ 个位置标签，将右边第一处插入量换为前 $m$ 个小侧移动距离之和。以上可先取 $c$ 避开两侧所有根，取等时由右极限；有上下正界的 $b$ 由简单函数一致逼近。

## 各取各的主要位置

写 $\operatorname{Aff}(\sigma,\nu)=\int\sqrt{d\sigma\,d\nu}$，允许有限正测度。存在有限正测度 $\nu_i$，只按 $r_{i,Z}>0$ 计，使
$$
 \boxed{\quad
           \sum_i\nu_i\le\nu_W,\qquad
           r_{i,Z}\le \operatorname{Aff}(\pi_{i,Z},\nu_i)^2 .
        \quad}                                                      \tag{3}
$$
因此，写 $\varepsilon=\nu_W(1)-\nu_Z(1)$，
$$
 \boxed{\quad
      \int\big(\sqrt{d\nu_Z}-\sqrt{d\nu_W}\big)^2
        \le \varepsilon,\qquad
      \sum_i\int\left(\sqrt{r_{i,Z}\,d\pi_{i,Z}}-\sqrt{d\nu_i}\right)^2
                     +\left(\nu_W-\sum_i\nu_i\right)(1)
        \le\varepsilon .
     \quad}                                                        \tag{4}
$$
各积分用共同控制测度下的密度。第一式对有号位置测试也能用。这里用到的是按排名分别分配**大侧超出量的总位置测度**，未要求 $\nu_i=r_{i,W}\pi_{i,W}$。

证明先在有限位置分割上。对每个 $i$，条件 $\operatorname{Aff}(\pi_{i,Z},\nu_i)^2\ge r_{i,Z}$ 给闭凸上集。按正向量 $b$ 的线性代价 $\int b\,d\nu_i$ 的最小值恰为 $r_{i,Z}/\pi_{i,Z}(1/b)$，由 Cauchy 且可取密度正比于 $1/b^2$。这些上集的和仍是闭凸上集，因分量非负。若不含 $\nu_W$，分离向量必非负，可略加正常数使严格正，违背 (2)。取加细的有限分割，逐胞按 $\nu_W$ 比例将所得份额铺回，取各密度在 $L^\infty(\nu_W)$ 的共同弱星极限。对任一较粗分割的亲和度只会提高；嵌套分割可选到生成 Borel 集，按密度的条件期望收敛或简单函数逼近即得 (3)。第二项 (4) 将平方展开，第一项再对每一点的向量用模长之差，余量添为新坐标。

## 无截顶的首根用法

若仅有 $F_A(u)\le F_B(u)$ 于任意非负有界体窗，取 $F_B(f)=1$，记 $c=\lambda_{2,B}(f)$。对 $A$ 中**任意一枚**正排名有
$$
     \boxed{\qquad
       \lambda_{j,A}(f)\le
               c+(1-c)\operatorname{Aff}(\pi_{j,A},\pi_{1,B})^2 .
             \qquad}                                               \tag{5}
$$
事实上若该排名超过 $c$，在小侧压缩只选这一枚，移动距离的最大者由大侧最大者上盖，本次大侧也只有一枚。按任一位置权用 (2) 后单独优化即得 (5)。若首根序只在网格上有，只用整格常值 $b$，则亲和度改按整格平均，输入 $f$ 也要在原网格上。不允许拿仅按首根的假设去做 (3) 中多枚任意排名的同时分配。

(1) 的用途在于允许原位置权无预定上界，仍只需原来头部 $1/C$ 以上的谱。若只知道 $\varepsilon$ 相对总量小，(4) 仍然不能说明每一对同排名标签各自接近。
