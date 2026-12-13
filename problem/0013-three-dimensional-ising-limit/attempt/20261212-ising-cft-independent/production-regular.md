# 离开质量组和时逐能量的四粒子产生律

**条件证明候选。** 取[指数窄窗 (1)](production-fine.md)、[带位置矩的出态逼近 (1)](production-distance.md)、[加权极限吸收 (4)](absorb.md)及[实际角核 (1)](regular-angle.md)的全部前提。仍是同一实际欧氏临界磁切线，沿同格距列严格升温，零外场。记
$$
        \mathcal T=\{w>1:2m\sqrt w\in\mathcal T_+\},
$$
$\mathcal T_+$ 为按翻号取得总偶的全部质量原子有限和，允许一项，见[闭可数性 (1)](mass-threshold.md)。$\mathcal T$ 是相对闭可数集。仍用
$$
       b(w)=\operatorname{arcosh}\left(1+\frac{2w}{(w-1)(w-4)}\right).
$$
存在八的一枚开段 $J$ 和 $c>0$。在任意 $K\Subset J\setminus\mathcal T$，对正偶 $j$，
$$
   \boxed{\begin{aligned}
         e^{j b(w)} I_j(w)
             &=e^{j b(w)} I_j^0(w)+O_K(e^{-cj}),\\
         e^{j b(w)} P_{4,j}(w)
             &=\frac{2}{\sqrt w}e^{j b(w)} I_j^0(w)+O_K(e^{-cj}) .
   \end{aligned}}
 \tag{1}
$$
第一行可用连续代表在每点取，比较系数用[显式积分 (4)–(5)](cross-density.md)在本段的代表；第二行按本质一致，$P_{4,j}$ 是产生四枚最低粒子的概率。于是
$$
   \boxed{\quad
          j^2\log^4j\, e^{j b(w)} P_{4,j}(w)
                          \ \longrightarrow\ \frac{4\pi^2(w-4)^2}{w}
                     \quad\text{在 } L^\infty(K).
                   \quad}
 \tag{2}
$$
任意固定容差的[两对指定形状](production-shape.md)也满足 (1) 第二行与 (2)，允许相应缩小 $J,c$。特别在上述开段内几乎每个 $w$，所有充分大正偶角动量都有实际 $2\to4$ 粒子产生。在正距离开例外集的紧段上门槛一致。未证明 $8$ 本身离开该例外集；在该点仍可读[指数窄窗](production-fine.md)。

## 从质量谱读取剩余通道的上盖

先取 $Q=\Pi_4^+$ 或上述形状投影，记 $H_{Q,j}=2 I_j/\sqrt w-P_{Q,j}\ge0$。取[带权逼近 (1)](production-distance.md)中在 $P_*$ 附近恒一的 $g$，以 $f_j=V_j-u_{j,h}$。对任意预定阶 $k$，可先取 $h$ 足够大，再取该近似。由[原波包位置矩 (1)](production-weight.md)，
$$
         \|f_j\|\le C_k e^{-(\lambda_*+c_0)j},\qquad
            \|f_j\|_h\le C_k e^{B j},
 \tag{3}
$$
$\lambda_*=b(8)/2$，$c_0>0$ 和有限的 $B$ 不随 $k$ 变化，必要时加大 $B$ 一。

令 $\chi$ 是在 $\operatorname{supp}g$ 旁为一的光滑紧总谱窗，由[加权极限吸收 (4)](absorb.md)及上下边缘的谱反演，$\chi(\mathbf Z)f_j$ 在 $w$ 的谱测度在 $\mathcal T$ 的补上有 $C^k$ 密度 $d_j$，并满足
$$
      \int_{K'}d_j(w)\,dw \le C_k e^{-2(\lambda_*+c_0)j},
      \qquad \|d_j\|_{C^k(K')}\le C_{K',k} e^{2B j}
$$
对任一较大的紧内段 $K'$ 成立，允许取有限个小段。这里把真实质量变为 $w$ 的 Jacobian 光滑正。第一界来自总范数，第二界用 $N^h$ 在预解式两边各一次。截断 $\chi$ 避免在大总动量处要求共同的质量估计。

在 $K$ 内用尺度 $l=e^{-c_0 j/2}$ 的高阶平滑核取值，使积分为一、第一到 $k-1$ 阶矩为零，可由固定小支撑光滑窗乘多项式得到。Taylor 余项与绝对积分给
$$
             \sup_K |d_j|
               \le C_{K,k}\big(l^{-1}e^{-2(\lambda_*+c_0)j}
                                     +l^k e^{2B j}\big).
$$
先固定 $k$ 足够大，使 $k c_0/2>2B+2\lambda_*+c_0$。则右侧至多 $C_K e^{-(2\lambda_*+c_0)j}$。这一步是要求 (3) 两个指数不读位置矩阶数的原因。

$(1-Q)\chi f_j=(1-Q)V_j$，且 $Q$ 约化总谱。因而 $(1-Q)V_j$ 的非负谱测度受 $d_j(w)\,dw$ 支配。由[角乘子](production.md#投影后的角动量)，该测度的密度是 $H_{Q,j}(w)$ 乘以 $|g(P)|^2$ 按该能量的总空间动量积分，所带的 Jacobian 也包含在其中。这个因子在八旁有共同正下界。故
$$
                    \|H_{Q,j}\|_{L^\infty(K)}
                             \le C_K e^{-(2\lambda_*+c_0)j}.
 \tag{4}
$$
全程没有对 $Q$ 与位置权之间的对易性作任何假设。

## 总吸收和解析的首项

由[指数窄窗证明 (5)](production-fine.md)，
$e^{j b(w)}(I_j-I_j^0)\,dw$
在每个小区间上的有符号质量为 $O(e^{-c_1 j})$，共同 $c_1>0$。在八的更小实段，$e^{j b}I_j^0$ 可换成一族共用复邻域的一致有界解析函数 $A_j^0$，差一致指数小，见[比较系数的内段积分](production-fine.md#对比较函数也有高频增益)。原比较积分的代表可按实变量取值，指数小尾不需要连续。

由[实际角核 (1)](regular-angle.md)，$I_j$ 在 $K'$ 上有任意给定固定阶的共同导数上盖。因此
$$
                F_j=e^{j b}I_j-A_j^0,\qquad
                     \|F_j\|_{C^k(K')}\le C_{K',k} e^{B'j}
$$
其中 $B'$ 固定大于所用实段的 $\sup b$，不随 $k$ 变。对 $F_j$ 作上段的同一高阶平滑，卷积项用区间原函数的上盖分部积分，至多 $C_k l^{-1}e^{-c_2 j}$，$c_2>0$ 也读比较尾的余量；Taylor 误差至多 $C_{K,k} l^k e^{B' j}$。取 $l=e^{-c_2 j/2}$ 及足够大 $k$，得
$$
                       \sup_K |F_j|\le C_K e^{-c_3 j}
 \tag{5}
$$
其中 $c_3>0$ 不读 $K$。同一推理可对任意固定阶导数使用，取更高阶平滑核，卷积项多付固定次的 $l^{-1}$，再将 $l$ 的指数相应减小。后一个导数说法只针对 $F_j$，不对截边的密度尾求导。

(5) 给 (1) 第一行。将 $J$ 缩到 $\sup_J b<2\lambda_*+c_0/2$，用 (4) 得第二行；由[高侧密度系数 (5)](cross-density.md)得 (2)。尽管 $P_{4,j}$ 本身只按测度类给定，余项的上盖来自一个连续的支配密度。任取可数紧段覆盖及所有正偶角动量的共同满测集即可得几乎处处的断言。
