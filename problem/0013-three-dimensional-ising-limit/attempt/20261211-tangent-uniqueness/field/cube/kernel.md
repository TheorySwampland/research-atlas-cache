# 磁荷对数积分的 Markov 核有统一谱隙

采用本端[严格混差 (1)](curvature.md)、[实测度传递](measure.md)、[实场矩阵正性](../../scale/spectrum.md)和[正实部](../../defect/capacity.md)。核沿用 ising-c4-09 的[对数积分 (1)](../../../20261211-ising-c4-09/coefficient/entropy.md)、[Markov 核 (2)–(4)](../../../20261211-ising-c4-09/coefficient/kernel.md)，平面版见 ising-c4-10 [对称核 (1)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/operator.md)。新增结论是定量的共同下盖和谱尾，不要求场有尺度律。前述估计均按候选稿使用。

## 结论

在固定物理盒内取概率测度 $\mu$，假设
$$
                   \mu(Q_r(x))\le C_0 r^d
                         \quad(0<r\le1),\qquad d>b .              \tag{1}
$$
$Z$ 为实际切线，$Q_Z$ 用[有号延拓 (2)](measure.md)。写
$$
 \begin{aligned}
    E_Z(\mu)&=\int_0^\infty
         [t\mathbf1_{t\le1}\,|\mu|-Q_Z(t\mu)]\frac{dt}{t^2},\\
    T_{Z,\mu}(a,b')&=\int_0^\infty
          -D^2Q_Z(t\mu)[a\mu,b'\mu]\,dt .
 \end{aligned}
$$
$|\mu|$ 在这里表非负测度的质量，方向取有界实函数 $a,b'$。$E_Z$ 的定义允许一般有限非负测度。$T=T_{Z,\mu}$ 对应于 $L^2(\mu)$ 上可逆、半正定的 Markov 算子，即对称正收缩，保持常数一及逐点非负性。这里“可逆”指满足细致平衡，未假定有有界逆。核测度记为 $\Pi$，两份边际均为 $\mu$。存在 $c>0$ 只依赖模型、支撑盒、$d,C_0$，使
$$
 \boxed{\quad
        \Pi\ge c\,\mu\otimes\mu,\qquad
        0\le T(a,a)\le(1-c)\int a^2\,d\mu
                                  \quad\left(\int a\,d\mu=0\right).
       \quad}                                                       \tag{2}
$$
首项为测度不等式。这也适用于原格上的概率表，(1) 只从 $r=1/R$ 起检验，位置按 $i/R$ 计算。

若另有 $\mu(Q_r(x))\ge c_0 r^d$ 对全部支撑点及 $r\le1$ 成立，则算子紧，并有统一奇异值上盖
$$
                        s_n(T)\le C n^{-\delta}                    \tag{3}
$$
对某 $\delta>0$ 成立。也适用于原格近似表，只须有上下质量界到 $r\asymp1/R$。因此包括均匀线段、方片和体盒。对不满足下质量界的一般光滑窗，(2) 仍成立，此处不主张 (3)。

## 格上正核

以 $\mu_i$ 为格上质量。$L$ 是有号实场磁荷，$b_i=\partial_iL$。按无量纲强度 $t$ 写
$$
   H_t(i,j)=-\frac{1}{g_R}\partial_i\partial_j L(t\mu/g_R),
   \qquad
   \Pi_R(i,j)=\mu_i\mu_j\int_0^\infty H_t(i,j)\,dt .
$$
$H_t$ 逐项非负且半正定，分别用 GHS 和实场矩阵正性。对行求和，
$$
 \sum_j\mu_j\int_T^\infty H_t(i,j)\,dt=b_i(T\mu/g_R)
                                    \qquad(\mu_i>0).               \tag{4}
$$
末端 $b_i\to0$ 由 $b_i$ 非增及 $L$ 有界，亦可在固定格上把该站钉正。$b_i(0)=1$。因此 $\Pi_R$ 为所述联合概率，强度换元没有改变核。用 $g_{ij}=g_{1\vee|i-j|_\infty}$，从[加厚稿 (4)](saturation.md)有
$$
   H_t(i,j)\le C g_{ij}/g_R,\qquad
                   \sum_j\mu_j g_{ij}\le C g_R .                  \tag{5}
$$
次项由 (1) 按二幂求和，$d>b$。故在共同的 $0\le t\le t_0$ 内，$b_i(t\mu/g_R)\ge1/2$，进而 $L(t\mu/g_R)\ge t/(2g_R)$。于是[严格 GHS (1)](curvature.md)给
$$
            H_t(i,j)\ge c t\quad(0\le t\le t_0).
$$
积分给核下盖。减去 $c\mu\otimes\mu$ 后除以 $1-c$，余下仍是对称 Markov 核，其算子范数至多一，得 (2)。

## 传递到测度

单独对实轴磁荷值使用[有号延拓 (2)](measure.md)。为取 Hessian，给有限份非负子测度 $\mu_1,\ldots,\mu_m$，考察
$$
     \frac1{u_R} L\left(u_R\sum_j z_j\mu_{j,R}\right),
                    \qquad \operatorname{Re}z_j>0 ,
$$
其中 $\mu_{j,R}$ 是各自格胞质量。有限图的非负实部由多变量 Lee–Yang，先对远端磁化使用，再除以正二点，送自由耗尽和远端极限。正实轴的界及右半平面正规族给极限全纯性。具体在乘积域中用 Cayley 变换将右半平面送到单位圆盘，在全一处实值有界排除变换后恒等于一的聚值。实开集上的极限唯一，故全纯及所有固定偏导在内部局部一致收敛。$\mu$ 及两个受支配方向可用有限个非负子测度表示，使 $t\mu$ 的坐标均严格正。比如把有界方向 $a,b'$ 同除以一个足够大的数成为 $A,B$，用 $(1\pm A)(1\pm B)\mu/4$ 四份即可。

故固定正紧强度区间上，二次型可传到连续情形。若采用 $u_R$ 代替 $1/g_R$，只把 $t$ 的单位乘以一个有正上下界的常数；下文强度估计对这两种写法都成立。低端由 (5) 控制。高端在有界方向上由 (4) 以
$$
      C_{a,b'}\sum_i\mu_i b_i(T\mu/g_R)
                  \le C_{a,b'} g_R L(T\mu/g_R)/T\le C'_{a,b'}/T
$$
控制。因此核测度沿指定磁切线收敛，其两边际与正性保持。先取连续方向，所有有界可测方向可由 $L^2(\mu)$ 逼近，或在上面的四份子测度中直接使用。二次型正是 $D^2 E_Z(\mu)[a\mu,b'\mu]$。确实小强度时线性项相消，$1-b_i(t\mu/g_R)\le Ct$ 给可积余项；大强度用上述尾界及 $L\le C/g_R$。有限个相对扰动保持在固定倍的 $\mu$ 之间，积分及两次微分的尾估计对它们一致。正规化换单位使 $E_Z$ 只改质量的常数倍线性项。

## 逐行尾部

以下另有下质量界。对每个支撑点 $i$ 和格二幂 $1\le r\le R$，设
$$
              M_r=L\big(T\mu\mathbf1_{Q_r(i)}/g_R\big).
$$
直接按[环带下盖](shell.md)的累积质量证明，从包含根本身的 $r=1$ 盒开始，有
$$
      -\log b_i(T\mu/g_R)\ge c\sum_{r=2^j\le R}q_r M_r^2 .         \tag{6}
$$
只在 (6) 中 $Q_r$ 使用格单位。若下质量界从 $c_1/R$ 起算，只用 $r\ge c_1$ 的二幂。在 $Q_r(i)$ 内把质量除以其总量 $m_r$，所得概率测度在 $r$ 单位下仍有统一 (1)。故在该盒用 (5) 的小强度下界，若 $T m_r g_r/g_R\ge t_0$，则 $M_r\gtrsim1/g_r$。此条件由
$$
               T m_r g_r/g_R\ge c T(r/R)^{d-a}
$$
保证，$a>1/2$ 为滑动幂下端。因此当 $1\le T\le R$ 时，(6) 至少有 $c'\log T-C'$ 个这样的项，例如保留 $r\ge C R T^{-1/(1+d)}$ 的二幂。因此对全部支撑点有
$$
                    b_i(T\mu/g_R)\le C T^{-\eta}                   \tag{7}
$$
其中 $\eta>0$ 固定。结合 (4)，高强度尾算子由对称性和行和估计，范数至多 $C T^{-\eta}$。对连续测度，先固定 $T$ 再取切线即可，因而 (7) 不再有上限 $R$。

## 谱尾

取 $0<\rho<1$。在 $t\le T$ 的部分，(5) 对距离至多 $\rho R$ 的贡献给每行上盖 $C T\rho^{d-b}$，由 (1) 按二幂求和。余下的核相对 $\mu\otimes\mu$ 的密度至多 $C T\rho^{-b}$，Hilbert–Schmidt 范数亦然。连续侧可直接将 (5) 给出的低强度测度上盖
$C T(1+|x-y|^{-b})\mu(dx)\mu(dy)$
传递，近对角费用对 $R$ 一致趋零。故
$$
           s_n(T_{Z,\mu})\le C\left(T^{-\eta}
                        +T\rho^{d-b}+T\rho^{-b} n^{-1/2}\right).
$$
取 $\rho=n^{-1/(4d)}$、$T=n^{(d-b)/(8d)}$ 得 (3)。原格的非零奇异值编号 $n\le C R^d$，因对支撑点取固定格距的极大分离网，由下质量界控制网点数，每个网点邻域只含固定个站。所以充分大的 $R$ 时上述选取满足 $\rho R\ge1$ 和 $T\le R$。小 $R$ 可调常数。

## 两窗的严格熵差

若 $f,g$ 为同一紧盒内相互有界可比的概率密度，且均满足相同的 (1)，则
$$
   0\le E_Z(g)-E_Z(f)-D E_Z(f)[g-f]
                     \le(1-c)\int g\log(g/f) .
$$
在两者之间的每个凸组合上，方向 $g-f$ 除以该密度后均值为零。将 (2) 沿线段积分两次即可。对任意固定的有界密度上盖，$c$ 可共同选取。没有支撑和局部质量上盖时，任意远隔的两份窗会破坏这样的统一余量。式 (2) 和 (3) 没有证明在不同磁切线上取到相同的核。
