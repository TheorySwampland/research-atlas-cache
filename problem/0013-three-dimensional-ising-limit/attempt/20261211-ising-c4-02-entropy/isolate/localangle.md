# 两枚横移磁窗的转动差与端点自旋图

ising-02（t17d），Lacia。固定[真实旋转 (1)–(4)](rotation.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、单条实际磁切线和候选上游。另用 07 [反向零旋转 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)、[静止自旋 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)的正质量表示，本端[质量型 (1)–(3)](../review/internal.md)和 t16w [单磁质量支撑](../../20261211-conformal-locality/light/scalar.md)。五篇所读 Git blob 为 4e173c3b、7969ec24、a26cf54c、117ab71c、5064b929。只用 07 的群表示，不需要其不变概率上的通量交换子。

## 两个输入

令 $f$ 为支撑紧含于右楔的实光滑时空窗。取
$$
      v=e^{-t B^2+i r B}\Phi(f)\Omega,\qquad
      v_s=e^{isP}v,\qquad
      x_c(w)=E_{-,c}w,\qquad x(w)=-iQ_+w ,
$$
其中 $t>0,\ r\in\mathbb R$，$B$ 为楔推进，$P=-k$ 为横平移生成元，$E_{-,c}=T_{-1,c}/c$ 为前稿的 Laurent 插值系数，插值阶数固定且至少二。$M$ 表输出内部质量，$S$ 表静止自旋，$T=|MS|$。在正质量非零自旋部分置投影 $\Pi$，记
$$
                 e_s(c)=\|\Pi(x_c(v_s)-x(v_s))\| .
$$
已有 $e_s(c)=o(1)$。固定任意 $\tau\in\mathbb R$。有
$$
 \boxed{\quad
    \|(e^{i\tau P_c}-e^{i\tau P})\Pi x(v)\|
                       \le e_\tau(c)+e_0(c)+C_{v,\tau}c,
               \qquad P_c=P-2cJ .
       \quad}                                                       \tag{1}
$$
这里 $J$ 表空间转动，$e^{i\tau P_c}$ 绕相切盘心转动。故 (1) 使用普通空间转动与横平移的差。两个输入皆为单磁，不用归一误差在平移导数上的上盖。

证明时先令 $s$ 在连接 $0,\tau$ 的闭段内变化。全部 $v_s$ 可在同一个较大的起始盘作推进 Gaussian，$P$ 与 $B$ 强对易。由[真实旋转 (2)](rotation.md)取一阶，得
$$
 \frac{d}{ds}\big(e^{-isP_c}x_c(v_s)\big)
      =2i e^{-isP_c}T_{0,c} N_- v_s+O_{v,\tau}(c^2) .
$$
这是强导数，因 $x_c$ 为固定 $c$ 时的有界算子，(1) 的上游转动交织也给出 $x_c(v_s)$ 在 $P_c$ 图中连续。上式余项和 $\|(T_{0,c}-1)N_-v_s\|=O(c)$ 对上述 $s$ 一致。确实 [Laurent 稿 (6)–(7)](../front/laurent.md)的消项范数上盖只需共同的初始盘、起始向量的范数及固定的 Gaussian 参数，用 $N_\pm,P$ 的有限次导数后仍满足这些要求。所有 Poincaré 导数保持单磁子空间，故 $\Pi N_-v_s=0$，$\Pi$ 与 $P_c$ 强对易。投影后积分即得
$$
                  \Pi x_c(v_\tau)=e^{i\tau P_c}\Pi x_c(v)+O(c).
$$
又由 $[P,-iQ_+]=-2N_-$ 或由 $Q_+=b(Y^2+\kappa)$，有 $\Pi x(v_s)=e^{isP}\Pi x(v)$。合并得 (1)。

## 每壳下盖

取 $0<b_0<b_1<\infty,\ K<\infty$，置 $\mathcal R=[b_0,b_1]\times[-K,K]$，变量依次为 $b,k$，其中
$$
        4ab=M^2+k^2,\qquad E=a+b,\qquad
                       y=\Pi x(v).
$$
给 $R\ge1$ 取 $\Pi_R=\mathbf1_{\{R\le T<2R,\ E\le R\}}$，并令 $1/(2R)\le c\le1/R$。有固定小 $\tau>0$、稍大紧矩形 $\mathcal R'$，使
$$
 \boxed{\quad
   \|\Pi_R\mathbf1_{\mathcal R}y\|
     \le C\left(
         e_\tau(c)+e_0(c)+c+
           c\sum_{D=1,\partial_b,\partial_k}
                      \|\Pi_R\mathbf1_{\mathcal R'} E D y\|\right) .
        \quad}                                                       \tag{2}
$$
$D$ 在投影前作用，$b,k$ 在正向零轴适配标架中微分。$C$ 可依赖 $v,\mathcal R$。式中保留了任意大的质量，$E>R$ 的部分另以半阶能量图处理。

先说明在任意这样的 $\mathcal R'$ 上，
$$
              \sum_{D=1,\partial_b,\partial_k}
                        \|\mathbf1_{\mathcal R'}\sqrt E D y\|<\infty .
                                                                    \tag{3}
$$
记 $\mathfrak J$ 为单磁嵌入，$m$ 为输入磁质量，$v(b,k)=\mathfrak J h_{b,k}$。$h_{b,k}(m)$ 由 $f$ 的 Fourier 变换在 $a=(m^2+k^2)/(4b)$ 上取值并作推进 Gaussian。作为 $m$ 的偶 Schwartz 函数，它及其 $b,k$ 任意固定阶导数在紧矩形上的半范数一致。逐实推进时仅多 $e^{C|s|}$，由 Gaussian 支付。$Y=i\partial_k$，故
$$
                     y(b,k)=-ib\Pi\kappa\mathfrak J h_{b,k} .
$$
对任一上述偶 Schwartz 波 $h$，$\mathfrak J h$ 在任意固定的 $\Lambda=\sqrt\kappa$ 幂图中，系数由有限个半范数控制。用单磁质量支撑将余弦原像分成零端与二幂紧窗，$\Lambda$ 上限为对应的原像支撑半径，远窗的任意次衰减可支付所有这些幂。用同样上盖于 $m^2 h$。由质量型对 $p_j(z)=z^2/(1+z^2/j^2)$ 取 $j\to\infty$，有
$$
       \|M\kappa\mathfrak J h\|^2
            =\Re\langle\mathfrak J(m^2 h),\kappa^2\mathfrak J h\rangle
                         +4\|\Lambda\mathfrak J h\|^2 .
$$
确实对两个截断之差，平方乘子项在 $\mathfrak J h$ 上趋零，导数平方项由 $16z^2$ 支配趋零，故在 $M$ 图中为 Cauchy 列。因紧矩形上 $\sqrt E\lesssim1+M$，这给 (3) 并覆盖所需的弱导数。

用 07 静止自旋式，在固定质量与静止自旋的正向标架中
$$
          J=J_{\rm orb}+\frac{MS}{2b},\qquad
          J_{\rm orb}=i\left(\frac k2\partial_b+(a-b)\partial_k\right).
$$
这里取相应的自旋转向。确实 07 的光坐标是本页的 $u/2,v$，其 $a$ 换成本页的 $2a$，其 $N=2N_+,\ G=-N_-$，$J=N/2-G$。代入该稿 (2) 即得。该表示在质量、自旋和动量紧带直接适用，$\Pi_R$ 与 $J,P$ 均强对易。

令 $L=P-cMS/b$，为实乘子。取 $\tau$ 正且充分小，则 $\mathcal R$ 上凡 $R\le T<2R$ 都有
$$
         |e^{i\tau L}-e^{i\tau P}|
                =|e^{-i\tau c MS/b}-1|\ge c_*>0 .
$$
并且在 $E\le R$，从 $\mathcal R$ 出发沿角度至多 $2c\tau$ 的旋转轨道始终落在某个较大紧矩形内。因为 $\dot k$ 的模至多 $E$，$\dot b$ 的模至多 $E/2$。取光滑截断 $\chi$，在该较大矩形上为一，支在 $\mathcal R'$ 内。于 $\Pi_R$ 上，比较 $e^{i\tau P_c}y$ 和 $e^{i\tau L}y$ 在 $\mathcal R$ 的值，可将输入同时换为 $\chi y$。前者是真实 Poincaré 转动加平移，在动量上只按上述轨道搬运，后者只是乘子。对换过的输入用 Duhamel 积分，得
$$
 \begin{aligned}
    \|\Pi_R\mathbf1_{\mathcal R}(e^{i\tau P_c}-e^{i\tau L})y\|
       &\le 2c\int_0^\tau
                       \|\Pi_R J_{\rm orb}e^{isL}\chi y\|\,ds\\
       &\le C c\sum_{D=1,\partial_b,\partial_k}
                        \|\Pi_R\mathbf1_{\mathcal R'} E D y\| .
 \end{aligned}
$$
这里 $cT\le2$，故相位的两份动量导数在所用矩形上有共同上盖。可先限在 $M$ 的正紧带及有限自旋，$E$ 截断与 $J_{\rm orb}$ 对易，$L$ 乘子保持所需的一阶域。再以 (3) 和 $E\le R$ 解限。与 (1) 合并即得 (2)。

## 端点条件

取 $R=2^n$，任意选 $1/(2R)\le c_R\le1/R$。由 (2)–(3) 得到
$$
  \boxed{\quad
    \|\mathbf1_{\mathcal R}\sqrt T\,y\|^2
       \le C_{v,\mathcal R}
           \left(1+\sum_{R\gg1}R(e_\tau(c_R)^2+e_0(c_R)^2)\right).
       \quad}                                                       \tag{4}
$$
确实对 $E>R$ 用 $T<2E$，对 $E\le R$ 用 $R c_R^2 E^2\le E$，然后按互不相交的 $T$ 壳求和。只要右侧有限，即有
$$
         \int_{\mathcal R}
                \|\sqrt{|MS|}\kappa\mathfrak J h_{b,k}\|^2\,db\,dk
                                  <\infty .
$$
此处 $\tau$ 只需依赖所用矩形。例如两枚输入满足
$\int_0^{c_*}(e_\tau(c)^2+e_0(c)^2)\,dc/c^2<\infty$
便足够，按每壳平均选 $c_R$ 即可。若使用 $O(c^\sigma)$ 的共同上盖，则 $\sigma>1/2$ 足够。

式 (1)–(4) 只用了现有候选前提。右侧数列可和是尚缺的额外输入。所得端点只针对上述涂抹磁波，未去掉外变量换成单枚磁预解波，也未把[联合图 (1)](../pencil/joint.md)的严格不等号在原测试族上改成等号。
