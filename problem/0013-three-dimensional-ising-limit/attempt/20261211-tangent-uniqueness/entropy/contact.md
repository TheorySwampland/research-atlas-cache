# 扣除二阶后的真实两层接触压

在 $D=(0,1)^3$ 上采用[密度稿](density.md)的原格及方差规范。取两份独立原自旋，任意两个实半径 $R,S$，写
$$
 U_R(z)=R^3b_R\sigma_{\lfloor Rz\rfloor},\qquad
 A_R(z,z')=E U_R(z)U_R(z').
$$
撇号表示独立副本。以下新增的层间铁磁键按两套格胞的实际交叠体积乘磁化系数取值，没有宏观平滑。
$$
 \mathcal Z_{R,S}(t)=
   \exp[-t^2\operatorname{tr}(A_RA_S)/2]\,
   E\exp\!\left(t\int_D U_R(z)U'_S(z)\,dz\right).                   \tag{1}
$$

**定理。** 存在与半径无关的 $t_0>0$。若 $R_j,S_j\to\infty$ 上方差归一场分别趋于 $\mu,\nu$，对任一固定 $0<t<t_0$，$\mathcal Z_{R_j,S_j}(t)$ 趋于仅依赖 $\mu,\nu,t$ 的有限严格正数。允许 $\operatorname{tr} A_{R_j}^2$ 和 $\operatorname{tr} A_{S_j}^2$ 都趋于无穷。若两份切线在 $D$ 内有同一个协方差，则
$$
 \lim_{j\to\infty}
  [\mathcal Z_{R_j,R_j}(t)+\mathcal Z_{S_j,S_j}(t)-2\mathcal Z_{R_j,S_j}(t)]
                   \ \ge 0,                                      \tag{2}
$$
且取等号当且仅当 $\mu,\nu$ 在 $D$ 内的完整磁场律相同。若全体切线的二点唯一，只须检验 (2) 的左边在每两列半径上均趋零，便有整份场律唯一。

前稿的[逐点副本压力][old]先假定所比两端的平方泡与单层平方质量之比都有界。本篇只用[滑动尺度斜率严格大于一][scale]及[密度稿](density.md)。若另假定二点已经唯一，结合 t13d 的幂改进也能走有界泡比的旧路线。这里允许任意两枚不同协方差、任意平方泡比的切线，并在各自的物理二点单位中识别扣除发散项后的有限量。没有限定 $R,S$ 的相对速度。

## 共用一个高斯输入

在 $L^2(D)$ 做有限秩计算。取 $X=\sqrt t U_R$、$Y=\sqrt t U'_S$，协方差分别为 $A=tA_R,\ B=tA_S$。设 $M$ 是两算子范数的共同上界，可通过减小 $t_0$ 取到任意小。由[密度稿 (6)](density.md)，可固定 $3/2<p<2$ 使两个矩阵核非负并均由 $Ct|x-y|^{-p}$ 支配。记 $\gamma_H$ 为协方差 $H$ 的中心高斯律，$\gamma=\gamma_I$。定义
$$
 D_X(z)=E e^{\langle X,z\rangle-\|X\|^2/2},\qquad
 F_X(z)=\log D_X(z)-\log(d\gamma_{I+A}/d\gamma)(z)
$$
以及对应的 $D_Y,F_Y$。$D_X$ 是单位白噪声加 $X$ 的密度。对真自旋信号 $\|X\|^2$ 确定。由高斯积分
$$
 \begin{split}
 E e^{\langle X,Y\rangle}
   &=E_\gamma D_X D_Y\\
   &=\det(I-AB)^{-1/2}
             E_{\gamma_H} e^{F_X+F_Y},\\
 H&=[(I+A)^{-1}+(I+B)^{-1}-I]^{-1}.                               \tag{3}
 \end{split}
$$
用 $I+A$ 和 $I+B$ 分别左乘和右乘此逆协方差即得 $I-AB$，不需要两矩阵可交换。乘 (1) 的补偿因子后，行列式项成为
$$
             c(A,B)=\exp\!\left[\sum_{k\ge2}
                            \frac{\operatorname{tr}((AB)^k)}{2k}\right].
                                                                    \tag{4}
$$
由算子范数收敛、$AB$ 的 Hilbert–Schmidt 收敛和几何尾，各列有唯一有限、正的极限。具体地，两个 $|x-y|^{-p}$ 核卷积由 $C|x-y|^{-d}$ 上盖，$d=2p-3\in(0,1)$，可按离两端最近距离分壳验证。因此对 $AB$ 可用平方可积支配。沿同一列 $H-(I+A+B)$ 也依 Hilbert–Schmidt 范数收敛，因为它由含至少两个 $A,B$ 因子的收敛级数组成。

难点是 (3) 中输入的共同协方差。$F_X$ 在 $\gamma_{I+A}$ 下的强收敛不自动传给 $\gamma_H$。一阶差 $B$ 可以不在 Hilbert–Schmidt 类中。下文先证明一项加上 $B$ 时的统一估计。

## 用真实铁磁副本控制输入协方差改变

令 $P_\delta$ 为边长 $\delta=2^{-m}$ 的等胞平均正交投影，记
$$
 B_\delta^{\rm av}=P_\delta B P_\delta,\qquad
 B_\delta^{\rm in}=\sum_{Q}1_Q B 1_Q.
$$
后式是让不同小胞使用各自独立的整图 $Y$ 副本所得到的协方差，$1_Q$ 亦表示乘法算子。考虑以下共同输入
$$
 H_s=I+A+D_s,\quad 0\le s\le1,\qquad
 D_s=sB+(1-s) B_\delta^{\rm av}\quad\text{或}\quad
      sB\quad\text{或}\quad sB_\delta^{\rm in}.                    \tag{5}
$$
所有估计对半径、$s,\delta$ 一致。设 $C_X(z)$ 为先验 $X$ 按 $e^{\langle z,X\rangle}$ 倾斜后的协方差。要证在 $z\sim\gamma_{H_s}$ 下有
$$
 \begin{split}
 E |(\nabla^2 F_X)(z;x,y)|&\le C |x-y|^{-d'},\qquad d<d'<3-p,\\
 E\|\nabla^2 F_X\|_{\rm HS}^2+E|\nabla F_X|^2+E|F_X|^2 &\le C,\\
 E e^{8|F_X|}&\le C.                                                \tag{6}
 \end{split}
$$
$t_0$ 仅须选得充分小。证明分为建立比较测度、取逐核上界、撤销比较三个步骤。


### 比较测度

所有格胞和小胞都用有限公共细分，以各细胞的 $L^2$ 单位指示作基。均匀估计以对应的实际积分核书写。取独立的标准高斯向量 $z_0,z_1,z_2$，拼为 $z$。令 $L_i$ 为以下三个映射
$$
 L_0z=\sqrt{s}\,z_1+\sqrt{1-s}\,[P_\delta z_2+(I-P_\delta)z_0],
 \qquad L_1z=z_1,\qquad L_2z=z_2 .
$$
各自均有 $L_i L_i^*=I$。写 $L$ 为三个映射叠成的矩阵，$Q=LL^*$。其非对角块为 $\sqrt s I,\sqrt{1-s}P_\delta,0$ 及其转置，故 $Q$ 逐项非负。第 (5) 式后两种情形只保留 $L_0 z=\sqrt s z_1+\sqrt{1-s}z_0,\ L_1z=z_1$。令 $S_0=X$，其余 $S_i$ 为独立的 $Y$ 副本；在最后情形把 $S_1$ 换成胞间独立的 $Y$。记 $K_i=\operatorname{Cov}S_i$，$K=\operatorname{diag}(K_i)$。在高斯输入空间取
$$
 \frac{dP_*}{d\gamma}(z)=
          \frac{\prod_i D_{S_i}(L_i z)}{E_\gamma\prod_iD_{S_i}(L_i z)},
 \qquad
 H_*=I+L^*KL .
$$
$\gamma_{H_*}$ 下 $L_0z$ 的协方差恰为 $H_s$。而 $P_*$ 中给定 $z$，各 $S_i$ 的后验独立，是各自原模型加实场的状态。将 $z$ 积掉，各 $S_i$ 间新增
$\sum_{i<j}\langle S_i,Q_{ij} S_j\rangle$
作为指数权。因 $Q_{ij}$ 非负，这是铁磁键，即使两套格胞不匹配也一样。故新联合先验下每层零场二点逐项不低于原二点。这里用 $\|S_i\|^2$ 确定，层间系数非负，$\|S_i\|^2$ 的对角项已由 $D_{S_i}$ 中的减项精确抵消。

### 比较测度下的逐核界

令 $m_i$ 及 $C_i$ 分别为上述给定输入后的条件均值和条件协方差。DSS 给逐项 $0\le C_i\le K_i$。联合先验的 GKS 与全协方差公式给
$$
            0\le K_i-E_* C_i\le\operatorname{Cov}_*(m_i,m_i)
                                                               \tag{7}
$$
逐项成立。这里的右端取在 $P_*$ 的高斯输入坐标上。其密度的对数 Hessian 等于 $-I+L^*\operatorname{diag}(C_i)L$，故一致强对数凹。

具体有逐项上界
$$
 \operatorname{Cov}_*(m,m)
       \le K(I-QK)^{-1} Q K,\qquad m=(m_i)_i .                       \tag{8}
$$
为核对该式，记 $p_*$ 为 $P_*$ 对 Lebesgue 测度的密度，使用生成元 $\Delta+\nabla\log p_*\cdot\nabla$ 的平稳扩散，半群记为 $P_\ell$。漂移全局 Lipschitz，同噪声耦合按 $e^{-(1-\|L\|^2 M)\ell}$ 收缩。由对 $\int (P_\ell f)g\,dP_*$ 微分及分部积分，得到
$$
 \operatorname{Cov}_*(f,g)=
        \int_0^\infty E_*[\nabla P_\ell f\cdot\nabla g]\,d\ell .
$$
取 $f,g$ 各为 $m$ 的一个分量。沿扩散路径，关于初值的导数矩阵 $J_\ell$ 满足
$J'_\ell=(-I+L^*\operatorname{diag}(C_i)L)J_\ell,\ J_0=I$。因而 $L J_\ell L^*$ 从 $Q$ 出发，满足左乘 $-I+Q\operatorname{diag}(C_i)$ 的方程。迭代积分式给
$$
          0\le L J_\ell L^*
             \le e^{-\ell}\exp(\ell QK)\,Q
$$
逐项成立。半群两端的均值导数再各付一个 $C_i\le K_i$。积分即得 (8)。导数交换由有限维有界光滑条件矩和收缩界保证，渐近常数由耦合及平稳性给出。

(8) 的核由 $C t^2|x-y|^{-d}$ 上盖。在空间写 $g(x,y)=|x-y|^{-p}$，则 $P_\delta g,\ gP_\delta,\ P_\delta g P_\delta\le C g$，同样成立于 $p$ 换成 $d$。这是距胞大于两倍胞径时的距离比较和近处的球积分。胞内独立核也由同一 $Ct g$ 上盖。含两个 $K$ 的项用 $g*g\le C|x-y|^{-d}$；继续乘 $g$ 后已有有界核，因为 $p+d<3$。其余各次乘积使用有限行和即可。在有限公共细分中，核不等式理解为几乎处处；单位矩阵只执行原来的恒等作用。

### 撤销比较

设 $F_*=\log(dP_*/d\gamma_{H_*})$、$A_*=L^* K L$。有
$$
  \nabla^2F_*=-L^*\operatorname{diag}(K_i-C_i)L + A_*^2(I+A_*)^{-1}.
$$
由 (7)–(8) 及 $0\le K_i-C_i\le K_i$，每块 $E_*\|K_i-C_i\|_{\rm HS}^2$ 至多为 $C\int_{D^2}|x-y|^{-p-d}\,dx\,dy<\infty$。又 $\operatorname{tr}A_*^4$ 一致有界，由 $\|K L L^*K\|_{\rm HS}$ 的同一卷积估计即得。因此 $E_*\|\nabla^2F_*\|_{\rm HS}^2\le C$。$E_*\nabla F_*=0$ 由对称性成立。一致强对数凹给 Poincaré 不等式，故 $E_*|\nabla F_*|^2\le C$。这里及下面使用的 Poincaré 常数至多是负对数的 Hessian 下界的倒数，也可将 (8) 证明中的收缩和协方差积分用于 $f=g$ 直接得到。

说明如何取得所需的任意指定有限次幂界。记 $Z(u)=E_{\gamma_{H_*}}e^{u F_*}$，$P_u=e^{u F_*}\gamma_{H_*}/Z(u)$，$V(u)=E_u|\nabla F_*|^2$。有 $\|\nabla^2 F_*\|_{\rm op}\le C M$，故在预先指定的 $[-k,k]$ 取足够小的 $t_0$，每个 $P_u$ 的负对数 Hessian 均至少为 $I/2$。所有微分在固定有限维由二次上界和高斯可积性保证。Poincaré 和 Cauchy–Schwarz 给
$$
 |V'(u)|\le\sqrt{\operatorname{Var}_u(|\nabla F_*|^2)
                                  \operatorname{Var}_u(F_*)}
          \le C M V(u),\qquad
 0\le(\log Z)''(u)\le2 V(u).
$$
由 $V(1)\le C$ 及 $Z(0)=Z(1)=1$，全部 $Z(u)$ 一致有界。特别是 $d\gamma_{H_*}/dP_*$ 在 $P_*$ 下的任意预定有限次范数可控制。

在 (7)–(8) 的 $i=0$ 上用 Hölder，取上述逆密度的 $k-1$ 次范数。记 $\alpha=1/(k-1)$，有
$$
 E_{\gamma_{H_s}}[A-C_X(z)](x,y)\le
  C A(x,y)^\alpha (E_*[A-C_0](x,y))^{1-\alpha}
          \le C |x-y|^{-d'},\qquad d'=p\alpha+d(1-\alpha).
$$
取 $k$ 充分大使 $p+d'<3$。将逐项的确定上界 $A$ 再乘一次得 Hilbert–Schmidt 平方的平均控制。由
$\nabla^2 F_X=-(A-C_X)+A^2(I+A)^{-1}$
得到 (6) 第一式及第二式的 Hessian 项，因确定项按 Neumann 级数及卷积上盖为 $C |x-y|^{-d}$。梯度的二矩仍由 Poincaré 和对称性给出。

最后控制 $E_{\gamma_{H_s}} F_X$。在 $D_s=0$ 时由[密度稿 (5)](density.md)得到界。沿 (5) 各条线段取高斯输入微分，
$$
 \frac{d}{ds} E_{\gamma_{H_s}}F_X
        =\tfrac12 E_{\gamma_{H_s}}\operatorname{tr}(\dot D_s\nabla^2 F_X).
$$
右边由 $C\int |x-y|^{-p-d'}$ 上盖，故所有端点和中间点的均值一致有界。方差由 Poincaré 支付。对 $F_X$ 和 $\gamma_{H_s}$ 重复上一段的 $V$ 与 $Z$ 插值，从 $V(0)$、$Z(0)$、$(\log Z)'(0)$ 出发，得到最后一个指数矩界。(6) 证毕。


## 以算子范数和加权核积分输运

固定同一个单位白噪声 $W$ 读 $F_X(H_s^{1/2}W)$。在 (5) 的任一线段上，写 $J=H_s^{1/2}$。有
$$
 E\left|F_X(H_1^{1/2}W)-F_X(H_0^{1/2}W)\right|
 \le C\left(\|\dot D\|_{\rm op}
         +\int_{D^2} |\dot D(x,y)|\, |x-y|^{-d'}dx\,dy\right).        \tag{9}
$$
这里 $\dot D=D_1-D_0$。事实上 $J\dot J+\dot J J=\dot D$ 及 $J\ge I$ 给 $\|\dot J\|_{\rm op}\le\|\dot D\|_{\rm op}/2$，由积分 $\int_0^\infty e^{-rJ}\dot D e^{-rJ}dr$ 即见。左边路径微分为 $W\cdot u(W)$，其中 $u(W)=\dot J\nabla F_X(JW)$。两次标准高斯分部积分给
$$
 E(W\cdot u-\operatorname{tr}Du)^2
 =E[|u|^2+\operatorname{tr}((Du)^2)]
 \le E[|u|^2+\|Du\|_{\rm HS}^2]\le C\|\dot D\|_{\rm op}^2.
$$
另一方面，$\operatorname{tr}Du=\tfrac12\operatorname{tr}(\dot D\nabla^2F_X)$ 用 (6) 第一式控制。积分即得 (9)。不能直接以 $\|\dot D\|_{\rm HS}$ 替代右边。

对第一条线，$B-P_\delta B P_\delta$ 在先送格距极限、再令 $\delta\downarrow0$ 时使右边为零。算子部分用紧算子的投影逼近，核积分用离对角几乎处处收敛及 $C|x-y|^{-p-d'}$ 支配。具体地，固定 $\delta$ 后胞积分先收敛，连续极限中的胞平均再由 Lebesgue 微分定理收敛。对第三条线，$B_\delta^{\rm in}$ 同样使右边趋零，而且一致于半径，因为它支撑在 $|x-y|\lesssim\delta$，行积分为 $O(\delta^{3-p})$。

## 极限的识别

以下都在同一份 $W$ 上。令 $A\to A_\mu,\ B\to B_\nu$ 表[密度稿](density.md)所给的算子范数极限，已包含强度 $t$。记 $H^0=I+A+B$。由 (9) 第一条线，证明
$F_X((H^0)^{1/2}W)$ 在 $L^1$ 收敛，只须先把 $B$ 换成 $P_\delta B P_\delta$。固定 $\delta$ 后，两份协方差 $I+A+P_\delta B P_\delta$ 和 $I+A$ 相差有界秩的小算子。于是
$$
   V=(I+A)^{-1/2}(I+A+P_\delta B P_\delta)^{1/2}W
$$
的律相对 $\gamma$ 有一致的 $L^2$ 上界，常数可依 $\delta$，由逐本征值的高斯密度平方积分得到。又 $V$ 的每个固定坐标在同一份 $W$ 上均方收敛。由[密度稿 (1)](density.md)，函数
$w\mapsto F_X((I+A)^{1/2}w)$
在 $L^2(\gamma)$ 强收敛。把极限用有界连续柱函数逼近，再在上述 $V$ 处求值，Cauchy–Schwarz 给 $L^1$ 收敛，只依赖 $\mu,\nu$ 和 $\delta$。最后由 (9) 恢复完整的 $B$。因此有
$$
 F_X((H^0)^{1/2}W)\longrightarrow f_{\mu\mid\nu}(W),\qquad
 F_Y((H^0)^{1/2}W)\longrightarrow f_{\nu\mid\mu}(W)                  \tag{10}
$$
于 $L^1$，由 (6) 两个指数也在 $L^q$ 收敛，$1\le q<8$。

还需把 $\gamma_{H^0}$ 改为 (3) 的 $\gamma_H$。记
$J=(H^0)^{-1/2} H (H^0)^{-1/2}-I$。
$J$ 依 Hilbert–Schmidt 范数收敛，且算子范数至多 $CM^2$。相对于标准白噪声的 $I+J$ 高斯密度 $r_J$ 在 $L^2$ 收敛，极限严格正。为见此点，写
$$
 \log r_J=
 \tfrac12:\langle W,J(I+J)^{-1}W\rangle:
   +\tfrac12 \operatorname{tr}[J(I+J)^{-1}-\log(I+J)] .
$$
冒号为减去均值。首项在 $L^2$ 连续，第二项由从二次开始的迹级数连续。算子范数充分小时逐本征值求三次矩，得到 $E_\gamma r_J^3\le e^{C\|J\|_{\rm HS}^2}$。这也证明任何算子范数小且 Hilbert–Schmidt 的此种改变给等价的高斯律，无需 $J$ 的一次迹。

由 (3)–(4) 和 (10)，(1) 的极限为
$$
             c(A_\mu,B_\nu)
             E_\gamma r_{J_{\mu,\nu}}
                     e^{f_{\mu\mid\nu}+f_{\nu\mid\mu}}.             \tag{11}
$$
它有限且严格正。若 $A_\mu=B_\nu=A_0$，则 (10) 对每一端所用的 $P_\delta B P_\delta$ 极限相同，因而只依各自的切线和公共协方差。简记为 $f_\mu,f_\nu$。于是 (2) 左边为
$$
                c(A_0,A_0) E_\gamma r_{J_{\mu,\nu}}
                                  |e^{f_\mu}-e^{f_\nu}|^2 .         \tag{12}
$$

### 从共同输入退回单层

(12) 为零即 $f_\mu=f_\nu$ 几乎处处。不能简单断言 $\gamma_{I+2A_0}$ 与 $\gamma_{I+A_0}$ 等价。对固定 $\delta$，先在每套半径中把 $H^0$ 减到 $I+A+B_\delta^{\rm in}$。所减的是 $B$ 的跨胞块，依 Hilbert–Schmidt 范数收敛，因为不同胞上的 $|x-y|^{-2p}$ 可积，$2p<4$。写
$$
   V_\delta=(H^0)^{-1/2}(I+A+B_\delta^{\rm in})^{1/2}W .
$$
$V_\delta$ 相对 $\gamma$ 的二次密度范数一致有界（可依 $\delta$），且极限由共同协方差决定，逐坐标均方收敛。用 (10) 的 $L^2$ 收敛及同样的柱函数逼近，得
$$
 F_X((I+A+B_\delta^{\rm in})^{1/2}W)
       \longrightarrow f_\mu(V_{\delta,\infty}) .
$$
另一端的极限为 $f_\nu(V_{\delta,\infty})$，二者相等。由 (9) 第三条线再送 $\delta\downarrow0$，恢复[密度稿](density.md)的 $\log L_\mu=\log L_\nu$。对白化后观测同时施加相同逆变换，再用白噪声在任一有限组坐标上处处非零的特征函数约掉独立噪声，得到 $D$ 内两份场律相同。反向由 (11) 立即得到。若所有切线均有同一二点而且 (2) 的检验对任意两列成立，共同伸缩再重归一将 $D$ 内的相同场律传到任意固定有界盒（可先平移 $D$）。故有最后的全空间结论。

[old]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/overlap-contact.md
[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
