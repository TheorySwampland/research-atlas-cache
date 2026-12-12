# 任意符号的温度窗口有固定幂余量

在原三维最近邻临界自由格上写 $q(s)=G(se_1)$，$\chi_s=\sum_{x\in Q_s}G(x)$。本页用[全尺度泡界](bootstrap.md)、[任意图样的偶融合](../fk/fusion.md)及[最近邻距离乘积求和](sparse-gluing.md)。于是有固定 $p<3/2$ 使
$$
       c(s/R)^p\le q(R)/q(s)\le C s/R,\qquad \chi_s\asymp s^3q(s)
               \quad(1\le s\le R).                                  \tag{1}
$$
令 $a_s^+(J)$ 为在 $Q_s^\circ$ 内采用给定键强、在 $\partial Q_s$ 全钉正的中心磁化。

**结论。** 存在固定 $\zeta>0$，对每个 $C_0<\infty$，允许全空间每条最近邻键各自满足
$$
                   |J_e-\beta_c|\le C_0 R^\zeta/\chi_R .             \tag{2}
$$
所有这些模型的任意无限体积 Gibbs 态，在与原格相同的方差规范下，其磁化场同原临界场的差趋零。准确地说，两者对任意固定个 Schwartz 窗的联合律在有界 Lipschitz 距离下相差 $o(1)$，各阶混合矩相差 $o(1)$，并有共同的 $\mathcal S'$ 紧性。无需原格本身已收敛。另有任意固定 $L<\infty$ 下的统一上盖
$$
                a_s^+(J)\le C\sqrt{q(s)}\qquad(1\le s\le LR),        \tag{3}
$$
只需 $R$ 足够大，起点可依赖 $C_0,L$。有限自由盒、全正盒、全负盒在每个固定正倍 $R$ 的半径上，原模型和受扰模型之间双向相对熵都趋零。本结论加强[原热窗口](../core/thermal.md)的阶数。

## 分成体域和边界层

取 $\alpha>0$ 小于[偶融合 (1)](../fk/fusion.md) 的幂，且 $p+\alpha<3/2$。再取
$$
   0<\theta<\frac{\alpha}{2(p+\alpha+1)},\qquad
   0<\zeta<\min\left(\frac{\alpha}{4},
                              \frac{\theta(2-p)}4\right).            \tag{4}
$$
本节半径 $s$ 将送大，令 $M=\lfloor s^{1-\theta}\rfloor$。采用 $Q_s$ 中自由边界或钉正 $\partial Q_s$，钉负由翻号处理。钉正时只计至少一端在开内区的键，另一端若固定则当作一枚鬼点 $g$，该键的自旋乘积取活动端自旋。原强度 $\beta_c$ 下的期望记 $E_0$。取 $|v_e|\le1$，沿路 $J_e=\beta_c+u v_e$，$0\le u\le t\le C_1s^\zeta/\chi_s$，$C_1$ 任意固定。总响应写成
$$
      S=\sum_e v_e\sigma_e=Y+Z ,
$$
其中 $\sigma_e$ 为两端自旋乘积，$Y$ 只计两端到边界距离均至少 $M$ 的体域键，其余为 $Z$。

## 原温度下体域的指数矩

一致地有某个 $\xi>0$ 使
$$
              0\le\log E_0 e^{2t(Y-E_0Y)}\le C_1' s^{-\xi}.          \tag{5}
$$
对于每枚体域键 $e$，在离它 $l\le M/4$ 处的一层立方边界上固定任意图样。给定此层后，其内条件律与原无限格给定相同图样完全一致。故由[任意图样偶融合](../fk/fusion.md) 用于内侧键事件，$\sigma_e$ 的条件均值与原无限格均值的差至多 $C q(l) l^{-\alpha}$。有限盒原期望也是这些条件均值的混合。因此
$$
       |E_0[\sigma_e-E_0\sigma_e\mid\text{该缓冲盒外}]|
                               \le C q(l)l^{-\alpha}.              \tag{6}
$$
常数倍半径的取整及有界 $l$ 可调常数处理。

将体域键按方向及首端坐标模固定充分大整数分为有限组。用 Hölder 逐组上盖，只把 $2t$ 换成固定倍数。对该组每条键写 $B_e=\sigma_e-E_0\sigma_e$，
$$
       e^{u_e B_e}=E_0[e^{u_e B_e}](1+c_e B_e),
            \qquad |u_e|\le C t,\qquad |c_e|\le C't.
$$
这是二值变量的恒等分解。前因子总对数至多 $C s^3 t^2\lesssim s^{2p+2\zeta-3}$。展开余下乘积，对其中任意 $k$ 枚不同键，以物理单位 $1/s$ 定义首端到其它所选首端的最近邻距离 $\rho_e$，截在一，无其它点时取一。以不超过 $c\min(s\rho_e,M)$ 的可比半径取不交缓冲，$c$ 固定小，各缓冲互不邻接。给定外部后，各键条件独立。由 (1)、(6)，每个因子至多花
$$
    C t q(s) s^{-\alpha+\theta(p+\alpha)} \rho_e^{-(p+\alpha)}.
$$
[最近邻距离乘积求和 (5)](sparse-gluing.md)适用于每一组，固定倍数的物理盒及子网格只改常数。故所有非空子集的绝对贡献之和至多
$$
          \sum_{k\ge1}
          \frac{(C s^{\zeta-\alpha+\theta(p+\alpha)})^k}
                  {(k!)^{1-(p+\alpha)/3}} .
$$
由 (4)，前因子总对数和该级数均按固定正幂消失。Jensen 给 (5) 的左界。

## 边界层的方差

暂取固定 $K$，假设在**均匀**上温参数 $\beta_c+u$ 有
$$
         a_l^+(\beta_c+u)\le K\sqrt{q(l)}
                   \qquad(0\le u\le t,\ 1\le l\le s).               \tag{7}
$$
这里升高的是逆温，后文只对这一上端作首次越界。由单调性，逐边扰动的正壁磁化也有相同上盖。写 $m_x,C(x,y)$ 为路上模型在有限盒中的均值与截断协方差。令 $d_x$ 为站到边界距离，最小取一。由在 $x$ 周围内接正盒，$m_x\le C_K\sqrt{q(d_x)}$。对自由图时 $m_x=0$，钉正图约定 $m_g=1,C(g,y)=0$。有
$$
           0\le C(x,y)\le C_K q(1\vee|x-y|_\infty).                 \tag{8}
$$
先由 GHS 撤去正外场，再用 GKS 加至全部键为 $\beta_c+u$ 的全格。对距 $l$ 的两站，在各自周围半径 $\lfloor l/4\rfloor$ 的两盒外条件化，内区独立，条件均值绝对值由 (7) 及固定倍率比较控制，得到 (8)。有界距离直接用常数。所用半径至多 $s$，故这一估计无需更大尺度的临界假设。

由[带正场的双层热导界 (2)](../core/bilayer.md)，两条键 $ij,kl$ 的协方差非负且至多
$$
 C_{ik} Q_{jl}+Q_{ik} C_{jl}+C_{il}Q_{jk}+Q_{il}C_{jk},
                 \qquad Q_{xy}=C(x,y)+m_xm_y.
$$
涉及固定端时同样成立，沿用该稿鬼点证明，或直接对固定端展开。取各键的某一活动端为位置 $x,y$，按实际物理键计重数。用 (8) 及相邻深度可比，上式至多
$$
           C_K\left[q_{xy}^2+q_{xy}\sqrt{q(d_x)q(d_y)}\right],
                   \qquad q_{xy}=q(1\vee|x-y|_\infty).
$$
第一项在边界层求和至多 $C_K s^2 M B_{2s}$。第二项对固定 $x$ 在深度 $d$ 的至多六片格面上有 $\sum_{y:d_y=d}q_{xy}\lesssim s^2q(s)$，由 (1) 和 $p<2$ 逐环求和。再用 $\sum_{l\le 2M}\sqrt{q(l)}\lesssim M\sqrt{q(M)}$，故
$$
 \begin{aligned}
      \sup_{0\le u\le t}\operatorname{Var}_u Z
        &\le C_K[s^2 M B_{2s}+s^4 q(s) M^2 q(M)]\\
        &\le C_K\chi_s^2\,s^{-\theta(2-p)} .                       \tag{9}
 \end{aligned}
$$
最后用全尺度平方泡界与 (1)。键权即使有号也可逐项取绝对值。

## 不跨出假设窗口的熵闭合

记 $P_u$ 为路上的有限盒律，令
$$
    D_*=t(E_t S-E_0 S)=
            \mathsf D(P_t\Vert P_0)+\mathsf D(P_0\Vert P_t).
$$
体域用熵不等式和 (5)，边界层沿路积分并用 Cauchy，得
$$
 \begin{aligned}
   t(E_tY-E_0Y)&\le \tfrac12(D_*+C_1's^{-\xi}),\\
   |t(E_t Z-E_0 Z)|&\le
       \sqrt{t^2\sup_{u\le t}\operatorname{Var}_u Z}\ \sqrt{D_*}.
 \end{aligned}
$$
第二行用 $D_*=t\int_0^t\operatorname{Var}_u S\,du$。由 (4)、(9) 后一行第一因子按正幂消失。相加吸收得 $D_*\le C_{K,C_1}s^{-\xi'}$，$\xi'>0$。边界层只在 $u\le t$ 使用 (7)。

## 正壁首次越界

先看 $s\le R$。对均匀逆温 $\beta_c+u$ 由 $u=0$ 向 $C_0R^\zeta/\chi_R$ 增加，取某个充分大的固定 $K$。若在任意大的 $R$ 上有第一次达到 $a_s^+(\beta_c+t)=K\sqrt{q(s)}$，选取达到的一个 $s$。原正臂上界的常数严格小于 $K$，而 $t\to0$，由固定半径的连续性有 $s\to\infty$。取 $l=\lfloor s/2\rfloor$，由 (1) 有 $t\le C_1 l^\zeta/\chi_l$。首次达到之前及当时，(7) 成立。

在半径 $l$ 的正壁盒里取中心半径 $\lfloor l/2\rfloor$ 的站均自旋 $U_l$。其在 $0,t$ 两处的二阶矩均至多 $C_K q(l)$，由 (7)–(8) 和行和。由双向熵上盖、Pinsker 及 Cauchy，
$$
      E_t U_l\le E_0 U_l+o_K(\sqrt{q(l)})
                           \le C\sqrt{q(l)}+o_K(\sqrt{q(l)}).
$$
末步只用原格正臂上界。对每个被平均的站 $x$，大盒 $Q_s(x)$ 包含这个半径 $l$ 的盒，故由正壁单调性 $a_s^+(\beta_c+t)\le E_t U_l$。用固定倍径比较，选 $K$ 大于此处不带 $K$ 的常数，矛盾。于是 (7) 闭合。将 $R$ 换成 $LR$ 时只需调整 $C_0$，即得 (3) 和所有声明的有限盒熵估计。

## 无限体积

对一组固定紧支光滑窗取 $L$ 大到其支撑都在 $Q_{LR/2}$ 内，采用 $R^3\sqrt{q(R)}$ 规范。条件于 $Q_{LR}$ 外部，任意受扰无限 Gibbs 态在盒内都被该键组的正负壁律夹住。用单调耦合，归一化窗与正壁版本的平均绝对差至多 $C_f\sqrt{q(\lfloor LR/2\rfloor)/q(R)}\le C_f L^{-1/2}$，原模型亦然。两种正壁在固定 $L$ 由相对熵比较得全变差趋零。先送 $R$ 后送 $L$，给出所述联合弱比较。

对物理边长一的任意平移立方，非负有界窗的归一化磁量在一切固定阶上一致有界。把该立方放在固定倍半径的正负壁盒中央，正参数指数矩由正壁均值及 GHS 零场方差上盖，负参数由翻号。均值用 (3)，方差用 (8)。分解带号窗，并在单位物理立方上以 Schwartz 尾和付费，即得任意固定阶矩一致可积、Schwartz 窗尾的统一可去性及固定 Schwartz 半范数的二阶控制。混合矩比较随即成立，紧性可直接用[原场的 Hermite 紧性论证](../../20261211-critical-magnetic-path/paper/field.tex)。原格的任一固定非负非零 Schwartz 参考窗标准差与上述规范可比，所以全结论也适用于题设的参考窗规范。

整个论证只在有限域和有限缓冲上使用实际强度比较，体域部分不要求扰动有同一符号，也不要求格平移不变。这里给出的 $\zeta$ 是一项存在性余量，未对真实热指数给出等号。
