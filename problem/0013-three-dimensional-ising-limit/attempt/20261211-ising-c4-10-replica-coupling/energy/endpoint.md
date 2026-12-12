# 高度公式的两个非负差在每个端点成立

沿用[单层路径 (1)–(5)](path.md)的有限铁磁图。固定根 $o$ 和任意站 $i$，不把端点求和。对连续表上的实函数 $H$ 写
$$
 \begin{aligned}
 U_{oi}(H)&=K_{oi} E H(\sigma-\tau),\\
 C_{oi}(H)&=W_{oi}[E_\tau H(A-\tau)],\\
 D_{oi}(H)&=\tfrac12E[(\sigma_o+\tau_o)(\sigma_i+\tau_i)
                                                  H(\sigma-\tau)].
 \end{aligned}                                                      \tag{1}
$$
三者都是正测度，质量同为 $K_{oi}$。最后一项的正性按[标记稿](../variation/mark.md)在给出整张差表后计算。对任意光滑 $H$，若其所有二阶偏导在输入范围内非负，含重复坐标，则
$$
                   \boxed{\quad U_{oi}(H)\ge C_{oi}(H)
                                               \ge D_{oi}(H).\quad} \tag{2}
$$
不要求 $H$ 或一阶偏导非负。

## 后一个差

三项都只依赖 $H$ 的偶部，可先取偶部。由交换两层和[单层路径 (2)](path.md)，
$$
 \begin{aligned}
 D_{oi}(H)
    &=E[\sigma_i(\sigma_o+\tau_o)H(\sigma-\tau)]\\
    &=C_{oi}(H)+\sum_j W_{ij}
           \big[E_\tau (A_o+\tau_o)(\partial_j H)(A-\tau)\big].
 \end{aligned}
$$
每个 $\partial_j H$ 递增，所以由[逐路径 (4)](path.md)得 $D_{oi}\le C_{oi}$。更一般地，若 $|\partial_{ju} H|\le b_{ju}$，则
$$
      |(C_{oi}-D_{oi})(H)|
          \le\sum_{j,u} b_{ju}
                      \left(K_{ij}K_{ou}-W_{ij}[A_o A_u]\right).
                                                                    \tag{3}
$$

## 前一个差

给定路径及 $r_a=|A_a|$，$A_a=r_a \xi_a$，$\xi$ 的铁磁键为 $r_ar_b J_{ab}\le J_{ab}$。固定 $\tau$，先将 $\xi$ 的这些键逐步恢复到原值。由零场 FK 表示，每次增键可耦合使实簇分划只合并。有限图上的该耦合也可直接由单边条件开概率构造。若两端已经由其余边相连，该概率为 $p$，否则为 $p/(2-p)$，其中 $p=1-e^{-2J}$。对两套键用同一均匀数逐边更新即保序，取平稳极限即可。

对任一固定分划，各簇取独立公平符号。若合并两个簇，给定其它符号后，可把输入写成 $z\pm u\pm v$，两个振幅向量 $u,v$ 各自非负。合并后只保留同号选择。均值不减，因为
$$
            H(z+u+v)+H(z-u-v)-H(z+u-v)-H(z-u+v)\ge0
$$
是 $u^\mathsf T(\nabla^2H)v$ 的矩形积分。对于已经恢复原边的分划，再在同一簇内将 $r_a$ 逐站增至一。此时保留一枚簇符号，其余固定，条件均值为 $[H(z+u)+H(z-u)]/2$，对 $u_a$ 的导数为 $[\partial_a H(z+u)-\partial_a H(z-u)]/2\ge0$。这一步需要允许相同坐标的二阶偏导非负。两步合并，即使先固定 $\tau$，全图自旋的均值也不小于路径平均中的相应均值。故 $U_{oi}\ge C_{oi}$。

若 $|\partial_{ju}H|\le b_{ju}$，可先将 $b$ 对称化，再对 $\tfrac12\sum b_{ju}d_jd_u\pm H(d)$ 用所得的比较。直接计算二次项得
$$
       |(U_{oi}-C_{oi})(H)|
          \le \tfrac12\sum_{j,u} b_{ju}
                \left(K_{oi}K_{ju}-W_{oi}[A_j A_u]\right).
                                                                    \tag{4}
$$

## 平面远根

以真实单位对平面作非负格胞观测，将 $o$ 用远端正窗平均、$i$ 以任意非负紧支面窗 $g$ 平均、再按[单面远根](../plane/charge.md)除远腿二点。$U,D$ 分别趋向
$$
            \left(\int g\right) E H(D),\qquad
                         \int g(z)P_{z,0}(H)\,dz
$$
其中 $P$ 为[高度稿 (1)](../plane/height.md)的磁标。中项 $C_{oi}$ 可以按有限组测试同时取子列，因 (2)–(4) 的上盖，也可用条件于振幅时的 Wick 上盖。无需假设每个固定端点各有唯一的路径律极限。

特别地，取 $H=\nabla_i G$ 后对 $i$ 作总和，即使不选子列，中项由[单层路径 (2)](path.md)精确化为 $E[\sigma_o G(\sigma-\tau)]$，传到面极限为 $\mathcal L_-G/2$。对三阶偏导非负的 $G$，得到
$$
 \boxed{\quad
       E\int\nabla_zG\,dz\ \ge\ \tfrac12\mathcal L_-G(D)\
              \ge\ \tfrac12\mathcal L_+[S(\nabla G)].
 \quad}                                                            \tag{5}
$$
于是[高度稿 (7)](../plane/height.md)所给的全高差可以在每个端点分成两个正差。在对称三次核上，前一个差恰为后一差的一半，见 (3)–(4) 的二次取等计算及[四点对称性 (6)](path.md)。对一般检验没有这个固定比例。这里的中间正测度还未表示为同一条高度路径上确定的加权平均。
