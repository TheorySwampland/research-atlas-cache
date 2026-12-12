# 两站混差平方的三次幂有相应下盖

**条件证明，ising-c4-05。** 用[远差必要贡献 (7)](loss.md)、[整块对数改动证明](coarse.md)、[半环 (1)–(4)](../annulus.md)和[相邻比值](ratio.md)。承前稿 $f_N=T^N v_0$，$b_{i,N}=D_i f_N$，$H_{ij,N}=D_iD_j f_N$，$s_N^2=E_\pi b_{0,N}^2\asymp q_N/N^3$。此处两处 $D$ 均取半差。令
$$
          L(j)=\lim_{N\to\infty} E_\pi H_{0j,N}^2/s_N^2 .
$$
极限存在，并有固定 $K>1,c>0$，使所有充分大 $R$ 满足
$$
 \boxed{\quad
  0\le L(j)\le C(1+|j|)^{-3},\qquad
       \sum_{R/K\le|j|\le K R} L(j)\ge c/R .
 \quad}                                                            \tag{1}
$$
ising-c4-03 的[远处两次翻号 (1)](../../20261211-ising-c4-03-even-channel/derivative.md)已有对应上盖。下盖是每个固定倍率环上的总和，不是逐方向下盖。直接在[前稿 (7)](loss.md)用 Cauchy 只能取得 $c q_R$ 的总下盖。以下把不同根上的一阶振幅相乘，从中取回 $1/(R q_R)$。

## 固定两站的极限

$H_{0j,N}/b_{0,N}$ 由 $b_{0,N}$ 在两种 $j$ 符号下的比值和原 $\eta_j$ 决定。对 $N'\ge N\gg1+|j|$，这个比值之商为 $1+O(((1+|j|)/N)^\gamma)$，由[对数混差 (1)](distortion.md)。该比值一致有界，因为有限改场保持协方差可比。故 $H_{0j,N}/b_{0,N}$ 一致收敛至连续函数。乘以 $b_{0,N}^2$ 的归一重权用[正幂局部极限 (1)](balance.md)即得 $L(j)$。若把原点和 $j$ 同时平移固定距离，远端磁点不动，则同一极限仍为 $L(j)$，由[两标记 (2)](ratio.md)对原图样及翻站图样同时使用。上盖取[前稿 (6)](loss.md)中的两个近根相同，或用上引两翻号稿。

## 分开的三处

以下 $i,k,j$ 距原点至多 $K_0 R$，两两距离至少 $\delta_0R$，其中 $K_0,\delta_0>0$ 取[前稿 (7)](loss.md)末节的固定常数。取 $N$ 充分大于 $R$。省略条件场 $\eta$，写
$$
  \alpha_a=\alpha_a(cR),\qquad
  U=V_\eta(CR,N),\qquad
  J_a=\Gamma_\eta(\sigma_{u_a},\sigma_{z_N}),\qquad
  G_{ab}=\Gamma_\eta(\sigma_{u_a},\sigma_{u_b}).
$$
$c$ 足够小，$C$ 足够大，使三个近端和外端分别只读互隔的底面。按[振幅相乘 (9)](../second.md)、清洁 Harnack 和[两壁根 (2)](../wall.md)，
$$
        J_a\asymp b_{a,N}\asymp\alpha_a U,\qquad
         G_{ab}\asymp\alpha_a\alpha_b,\qquad
         |H_{ij,N}|\le C'\alpha_i\alpha_j U .                     \tag{2}
$$
末式用[前稿 (4)](loss.md)。关键是归一比
$$
                      B_{ij}=\frac{H_{ij,N}}{b_{i,N}\alpha_j}.
$$
任取 $s$ 在 $1\ll s\ll R$，保持 $j$ 附近不变，只允许改动半宽 $s$ 的 $i$ 和 $k$ 两处底面记录。则
$$
           \operatorname{osc} B_{ij}
                    \le C'\{(s/R)^\gamma+R^{-p}\}.                 \tag{3}
$$
这里 $k$ 并非 $H_{ij,N}$ 的差分站。它是平方求和中另一项的根。两片的任意修改均可见于 (3)。

## 归一三阶项

以 $X_a$ 表 $\sigma_{u_a}$ 减其条件均值，$Y$ 表 $\sigma_{z_N}$ 的同样中心化。单站改场的密度是 $1+\lambda X_j$，$|\lambda|\le C$。由[热浴系数](calibration.md)，分别改成 $j$ 底面正负号时的两枚 $\lambda$ 的半差恰为 $\kappa_j$。故
$$
 \frac{H_{ij,N}}{b_{i,N}}
    =\kappa_j\frac{E_\eta[X_i X_j Y]}{J_i}
             +O\!\left(G_{ij}(1+J_j/J_i)\right).
                                                                    \tag{4}
$$
确实 $D_j J_i$ 的一次项为 $\kappa_j E[X_i X_j Y]$，二次项由 $C G_{ij}J_j$ 上盖。另 $b_{i,N}=\kappa_i J_i$，且 $|D_j\kappa_i|\le C G_{ij}$，由 $\kappa_i$ 的单站分式和两枚根有界场改变下协方差可比。由 (2) 和 $\alpha_a\lesssim R^{-p}$，(4) 的误差至多 $C R^{-p}\alpha_j$。中心化三阶项本身由三个分离壁预测上盖于 $C\alpha_i\alpha_j U$。只须控制 (4) 主项。

先改 $i$ 附近。记各点原均值为 $m_a,m_Y$。改场的非负似然只读该半宽 $s$ 的底片正上方。由[整块改动](coarse.md)中将似然投到半宽 $c' R$ 侧顶壁的论证及两目标的分离壁预测，
$$
              |\Delta m_j|\lesssim (s/R)^p\alpha_j,\qquad
              |\Delta m_Y|\lesssim (s/R)^p U .
$$
后者先给 $\Sigma_{CR}$，前者先给 $j$ 小半盒壁。同理 $|\Delta\kappa_j|\lesssim (s/R)^p$。故三阶项写成
$$
    \Gamma_\eta\big(\sigma_{u_i},
          (\sigma_{u_j}-m_j^*)(\sigma_{z_N}-m_Y^*)\big) ,
$$
两星号固定为修改前均值，除以 $J_i$ 后的误差至多 $C(s/R)^p\alpha_j$。这是因为两项均值改动分别乘 $J_i,G_{ij}$，由 (2) 可控。

## 内端半环

以 $i$ 为心取半宽 $t\asymp c_1 R$ 的壁，$c_1$ 小，使该壁仍与 $j$ 的小半盒有正比例间距。记两星号乘积和远端磁点在此壁上的预测分别为 $A,B$。因给壁分隔，两者都不读 $i$ 的修改区域。逐图样
$$
             \|A\|_\infty\lesssim\alpha_j U,\qquad
             \operatorname{osc} B\asymp U,\qquad
             \operatorname{osc} K_{t/4}B\asymp U .
$$
第一式先把 $j$ 和远端磁点投至各自壁，预测的中心化绝对值分别至多 $C\alpha_j,CU$，仍可同时用于给定 $i$ 壁后的期望。其余两式为[反向灵敏度 (7)](../second.md)和清洁 Harnack。可选 $t$ 为四的幂。

从 $t$ 传至 $t/4$，任意单边
$$
            |\nabla K_{t/4} A|\le C \alpha_j \nabla K_{t/4} B .
$$
确实[半环稿 (3)–(4)](../annulus.md)给翻一站后的条件密度比之振幅至多 $C\nabla A_{t/4}$，其中 $A_{t/4}$ 是该稿的公共严格递增函数。因此左侧至多 $C\alpha_j U\nabla A_{t/4}$。对右端按该稿 (1)，其振幅为 $U$ 量级且 $\operatorname{osc} A_{t/4}\le C$，故 $\nabla K_{t/4} B\ge c U\nabla A_{t/4}$。于是可取 $C\alpha_j B\pm A$ 的传递像为递增函数。再传至半宽 $2s$ 至 $8s$ 的同心壁，使用同一外核的[相对收缩 (2)](../annulus.md)。所有内侧改动都只改变最后与 $\sigma_{u_i}$ 取协方差的正泛函。两星号协方差除以 $J_i$ 后，随这种改动的振荡至多 $C\alpha_j (s/R)^\gamma$，如[有号收缩 (5)](../../20261211-ising-c4-03-even-channel/annealed.md)。结合 (4) 证得 $i$ 片的 (3)。

对 $k$ 片，不需再取比值收缩。在 $k$ 的半宽 $c'R$ 小半盒壁上，改场的归一似然与一至多相差 $C(s/R)^p$。该壁与 $i,j$ 自身两个小半盒分开，仍在大壁 $\Sigma_{CR}$ 内。将两根与磁点先分别投到这些壁后，它们的原中心化上确界至多 $C\alpha_i,C\alpha_j,CU$。三阶项变化至多 $C(s/R)^p\alpha_i\alpha_j U$，其中包括重新中心化的费用。$J_i$ 的变化同理至多 $C(s/R)^p\alpha_i U$，$\kappa_j$ 的变化至多 $C(s/R)^p$。由 (2) 得 $k$ 片的 (3)。这也完成 (3) 的证明。

## 两个近根的幂次换算

给定小常数 $\tau>0$，取 $s=\lfloor c_\tau R\rfloor$，$c_\tau$ 充分小，再令 $R$ 充分大。将 $i,k$ 两个半宽 $s$ 内底面固定为全正，所得 $B_{ij}^*$ 与 $B_{ij}$ 的差至多 $\tau$。设 $E=\{|B_{ij}^*|>2\tau\}$。在 $E$ 上有 $|B_{ij}|\ge\tau$，在其余处至多 $3\tau$。由 (2)，
$$
 |H_{ij,N}H_{kj,N}|
       \lesssim \alpha_i\alpha_k\alpha_j^2 U^2
                                         (3\tau+C\mathbf1_E).
$$
不含指示的项用四片相对混合，期望至多
$$
                     C \tau (q_R/R^2)s_N^2 .
$$
这里 $E_\pi U^2\asymp(R/N)^3 q_N$，且常数与 $\tau$ 无关。对指示项，将 $i,k$ 两处振幅分别换到半径 $c' s$，固定倍率比较的常数允许依赖 $\tau$。$E,\alpha_j,U$ 都仅读两处半宽 $s$ 的片外，故按[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)把两枚局部振幅移出，得到指示项的期望至多
$$
                  C_\tau (q_R/R^2)\,E_\pi[\mathbf1_E\alpha_j^2 U^2] .
$$
相反，$H_{ij,N}^2$ 在 $E$ 上至少为 $c\tau^2\alpha_i^2\alpha_j^2 U^2$。同样只移出 $i$ 的平方振幅，得
$$
 E_\pi H_{ij,N}^2\ge c_\tau R^{-3} E_\pi[\mathbf1_E\alpha_j^2 U^2].
$$
于是
$$
         E_\pi|H_{ij,N}H_{kj,N}|
             \le C\tau(q_R/R^2)s_N^2
                                  +C_\tau R q_R E_\pi H_{ij,N}^2 . \tag{5}
$$

在[前稿 (7)](loss.md)末段保留的三站和中，第一项最多有 $C R^6$ 个。先取 $\tau$ 小吸收，再在第二项对 $k$ 求和至多花 $C R^2$。因此
$$
  \liminf_N\sum_{i\in B_R}\sum_{\epsilon R\le |i-j|\le C R}
                              E H_{ij,N}^2/s_N^2\ge c R
$$
（可缩小一次 $\epsilon$）。取逐对极限，用平移性并除 $|B_R|$ 得 (1)。
