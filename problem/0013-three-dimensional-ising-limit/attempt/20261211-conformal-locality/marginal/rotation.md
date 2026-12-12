# 反向旋转排除双径向质量实现

本页只排除[双径向例](spectator.md)及[共同零点版](boundary.md)中指定的**全质量作用**。它们保留了单磁压缩、位置概率与质量型，却不能再满足下列反向零旋转混合式与角零点。不要求模型的 Hilbert 空间约化自旋，因而允许添加新的自旋方向。此检验不从已知的磁压缩反推出全质量作用。

## 所用输入

记 $H=\mathcal M^2$，$D=(1+H)^{1/2}$，$S$ 为自伴静止自旋，$\mathcal J=\mathcal M S$。假设 $S$ 有整数谱并与 $\mathcal M$ 强对易，$\mathcal J J=0$，其中 $J$ 为磁嵌入。记
$$
       \mathcal V=\operatorname{Dom}D,\qquad
       \mathcal D=\mathcal V\cap\operatorname{Dom}(D^{-1}\mathcal J).
$$
$\mathcal J$ 在 $\mathcal D$ 上的值按 $\mathcal V^*$ 读，$\mathcal V^*$ 为型域的反对偶。假设对 $G_f=\mu(f)$、实 $f,g\in C_c^\infty$，有
$$
 \boxed{\quad
   [G_f,[\mathcal J,G_g]]
      =\mathcal B(f,g)
      =\mu\big(x f'g'-(fg)'\big)
                      +\mu(f')G_g+\mu(g')G_f .
 \quad}                                                             \tag{1}
$$
先在一个 $\mathcal D$ 图稠密的共同测试族上按型，且 $G_f$ 把该测试族送入 $\mathcal D$。所有 $G_f$ 保持 $\mathcal V$。另假设 02 的[单磁角零点 (1)](../../20261211-ising-c4-02-entropy/front/angular.md#零点)。允许在更大的 Hilbert 空间中使用上述输入，只要双径向例所在子空间约化 $\mathcal M$ 和全部 $G_f$。所用混合式与 07 [内部式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)及[乘积式 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)的型版本一致。该两稿原先取翻号偶扇区。这里列明需要的是同一式在**含磁列的扇区**上，若作为实际切线应用，应另保留该扇区的输入。07 [全扇区零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)、[反向零旋转 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)及 02 [带权估计 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md)是相应的候选来源。奇扇区的逐切线传递见[五个角频率稿](../midpoint/direction.md#转动的支撑性质)。

**结论**　在这些条件下，不存在采用前述任一双径向实现、$0<a<1/4$ 的系统。关键是双位置权角与质量平方在内点对易，然而由 (1) 它与自旋的对易子沿长度给出单位导数。再用两次质量平方对易就能检出逆平方势。与 06 [二原子旋转 (2)–(5)](../../20261211-c4-06-exterior-response/invariant/angular.md#质量与转动的压缩)的区别在于，这里已指定内点的全质量作用，测试取磁预解窗而非剪切调和波。

## 乘子波的自旋图

**勘误（2026-12-12，08 指出）。** 原稿从 $D$ 图的角零点除法推 $D^{-1}\mathcal J$ 时少算了一次 $\mathcal M$。该步一般只能给 $D^{-2}\mathcal J$。以下把单频 (2) 限在本页指定的两种双径向质量实现，补入其二阶估计。对实际切线的任意 Schwartz 窗，若需 (3)，改用 02 [任意横窗 (1) 的主证](../../20261211-ising-c4-02-entropy/pencil/profile.md)，保留其上游前提。不要从该结果单独推出无空间衰减的实指数窗。

写 $f_\lambda=(N^2+\lambda)^{-1}$。对 $\lambda>0$、$j=1,2,\ldots$ 记 $u_j=J f_\lambda^j$。**在本页的两种指定模型内**存在常数 $C_j,K_j$ 使
$$
       \|D^{-1}\mathcal J \mu(e^{iqx})u_j\|
                       \le C_j(1+|q|+|q|^{-1})^{K_j},
                         \qquad q\ne0 .                            \tag{2}
$$

先补模型内的二阶图。写 $z>0$ 为权坐标，$r$ 为第一份长度，$H=\mathcal M^2$。置
$$
       F(r,z)=\mu(e^{iqx})-1
             =\frac{e^{iqrz}+z^2 e^{-iqr/z}}{1+z^2}-1 .
$$
有 $F(0,z)=F_r(0,z)=0,\ |F_{rr}|\le q^2,\ |F_r|\le |q|,\ |F|\le q^2 r^2/2$，对全部 $z$ 一致。对 $\Re s>0$ 和 $\epsilon>0$ 置
$v_\epsilon=J[e^{-\epsilon N^2}f_{s^2}]$。在两种模型均有
$$
 H(Fv_\epsilon)=F H v_\epsilon
        -2 F_r\partial_r v_\epsilon
        -\big(F_{rr}+(2a-1)F_r/r\big)v_\epsilon .
$$
确实 $F$ 保质量型域，且在第二模型的共同迹处将迹送到零。按两份径向导数型分部，新增边界项有因子 $r^{2a-1}F_r=O(r^{2a})$。可先在 $r$ 为正的内区分部并以宽 $\eta$ 的截断靠近零，导数碰截断时由 $|F_r|\le q^2 r$ 和两槽局部平方积分直接消失。$\partial_r$ 的范数由质量图控制。又
$$
    H v_\epsilon=J[e^{-\epsilon N^2}]-s^2 v_\epsilon,\qquad
    \|FJ[e^{-\epsilon N^2}]\|
       \le C q^2\epsilon^{1-\delta/2},
$$
末式由[模型的 Gaussian 公式](spectator.md#质量与长度)及 $r\le R$。$v_\epsilon\to J f_{s^2}$ 于一阶图，故由闭性，$\Re s\ge\sigma=c_0\min(1,q)$、$q>0$ 时
$$
            \|D^2 F J f_{s^2}\|
                  \le C(1+|s|+q+q^{-1})^K .
$$
这里 $c_0$ 取小于 $1/4$ 及 $\sqrt\lambda/4$，用径向质量谱控制预解式。一阶图在此半面至多付 $|s|+\sigma^{-1}$ 的固定次幂。

再用角零点。把 02 角零点稿 (1) 分母改为 $s+q-2\sigma+i\operatorname{sgn}(k)\mathcal M$，分子仍是 $s-q+i\operatorname{sgn}(k)\mathcal M$，$k$ 为自旋行。所得因子在 $\Re s=\sigma$ 模一。先作有限正紧质量和有限自旋截断，除去各行的 $(|k|-2)_+$ 次因子并用最大模。为免无穷远影响，可再除 $(1+s)^{K+1}$，在每份固定截断的无穷半圆上逆因子一致趋一。于是除法后的向量有同一类多项式界，幂不依赖截断。

在 $\sqrt\lambda$ 的一个固定小盘内，因子模平方比一至少小
$$
          \frac{c q}{(1+q^2)(1+\mathcal M^2)} .
$$
乘回后，在取 $D^2$ 图的向量上再乘 $|k|/(1+\mathcal M^2)$ 只多付 $C(1+q^2)/q$，因为 $v e^{-\eta v}\le1/\eta$。这控制 $|S|$，因而控制 $D^{-1}\mathcal J$。常数项的 $\mathcal J$ 为零。撤去截断，再对 $s^2$ 用 Cauchy 求导得 (2)。负 $q$ 用反射，或直接取两份共轭角零点。因而当 $f$ 在物理位置有足够多的消矩时，$G_f u_j\in\mathcal D$，由 Fourier 积分和闭性。下文只需 $1\le j\le4$。

若 $v,G_f v,G_g v\in\mathcal D$，按 07 [乘积式 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)有 $G_fG_g v\in\mathcal D$ 及 (1) 的向量式。只须在 (1) 先固定测试族的一端，另一端移回 $\mathcal J$ 后仅需 $\mathcal D$ 图逼近，再移回到 $v,G_fv,G_gv$ 上，按图对偶和共同谱截断取值。迭代及光滑逼近得对任意有限份上述读数的光滑函数 $P,Q$，
$$
   P u_j\in\mathcal D,\qquad
         [P,[\mathcal J,Q]]u_j
          =\sum_{i,l} P_i Q_l\,\mathcal B(f_i,f_l)u_j .
                                                                    \tag{3}
$$
在更多乘子作用后的 $u_j$ 上也成立。光滑逼近只需读数紧盒上三阶导数一致收敛，因质量型给一阶有界乘法的图控制。以上没有假设任意 $G_f$ 保持全 $\mathcal D$。

## 双位置开坐标

在本模型 $r>0,\ z>0$，写 $\theta=2\arctan z\in(0,\pi)$。任一 $F\in C_c^\infty((0,\infty)\times(0,\pi))$ 都可由 (3) 所许的读数实现。事实上两位置 $x_+=rz,\ x_-=-r/z$ 在指定紧片分别落在正负半轴的紧段。在这两段各取一枚恒为一的光滑窗，在同一半轴远处以互异中心的光滑小窗补足所需的消矩，要求乘 $x$ 后也有相应的消矩。可用 Vandermonde 矩阵，近似小窗后仍可逆。正窗 $g$ 和 $xg$ 的读数之比恢复 $x_+$，负窗恢复 $x_-$。对分母加正下截断，使目标支撑附近不变。在可取比值处总能精确恢复位置，再取 $r=\sqrt{-x_+x_-},z=\sqrt{-x_+/x_-}$。因此读数盒上可取光滑延拓，模型子空间内恰给 $F$。

在坐标盒内，(3) 的双导数系数满足
$$
         \mathcal B(r,r)=\mathcal B(\theta,\theta)=0,\qquad
         \mathcal B(\theta,r)=1 .
                                                                    \tag{4}
$$
计算 $r^2$ 可在位置紧段以 $x^2$ 作读数，代入 (1) 得 $\mathcal B(r^2,r^2)=0$ 和
$$
    \mathcal B(r^2,G_f)
         =\mu((x^2+r^2)f'-2xf)
         =(1+z^2)r\,\partial_z G_f .
$$
权 $w=(1+z^2)^{-1}$ 在该段可用只读正位置的平顶窗，故 $\mathcal B(w,w)=0$。由 $\partial_z\theta=2/(1+z^2)$ 得 (4)。若取相反的静止转向，(4) 末项反号，不影响矛盾。用足够多消矩的剖面时，可在位置紧段以外补矩，计算不变。

令 $H$ 在双径向子空间按任一版作用。对 $j\ge2$，
$$
   H(Fu_j)=
        F(u_{j-1}-\lambda u_j)
       -\left(F_{rr}+(2a-1)F_r/r\right)u_j
       +\frac{r F_r}{j-1}u_{j-1}.
                                                                    \tag{5}
$$
因为 $\partial_r u_j=-r u_{j-1}/(2(j-1))$，由[预解式的热积分](boundary.md#两份低质量的计算)或半径 $R=\sqrt{r^2+s^2}$ 的同一 Gaussian 公式得到。$F$ 离 $r=0$ 有余量，所以两版质量型对它的作用相同。严谨地先对型测试把径向导数移到 $F$ 及 $u_j$，无 $r$ 边界项，$s$ 方向用 $u_j$ 原来的域，所得右边是普通向量。于是一次 $H$ 后仍在 (3) 所用的图内，$j=4$ 足以支付下文的两次作用。若只问等式在模型上的限制，$F$ 在整个空间的延拓不需要保 $H$ 域，因为 $F u_j$ 本身位于约化子空间中。

## 两次质量平方对易

固定一枚非零 $F$，取 $u=v=F u_4$，在其支撑稍大的开盒取紧支乘子 $\Theta,R_0$ 恰为 $\theta,r$。下文对各内点波按 (5) 作用，支撑始终留在原紧片。在这些波上 $[H,\Theta]=0$。记
$$
      C(u,v)=\langle\Theta u,\mathcal J v\rangle
                              -\langle\mathcal J u,\Theta v\rangle .
$$
$\mathcal J$ 可只按型对偶使用。由 $H,\mathcal J$ 强对易及 (5)，
$$
   C(Hu,v)=C(u,Hv),\qquad
   C(u,R_0v)-C(R_0u,v)=\langle u,v\rangle .                         \tag{6}
$$
第二式用 (3)–(4)。第一式在所有需要的组合上由共同谱截断成立，因为移过 $H$ 前后每个槽都已有 $\mathcal D$ 图，不需要 $H\mathcal J v$ 是普通向量。

在第二式先对两槽作一次 $H$ 差，得到
$$
         C(u,[H,R_0]v)+C([H,R_0]u,v)=0 .
$$
这是用 (6) 的第一式移动 $H$。再作同样一次差，
$$
         C(u,[H,[H,R_0]]v)-C([H,[H,R_0]]u,v)=0 .
$$
在内点乘 $r^{a-1/2}$ 把第一份径向密度换成 $dr$，其质量平方为 $-\partial_r^2+c_a/r^2$，$c_a=(a-1/2)(a-3/2)$。第二份质量与 $r$ 对易，故
$$
            [H,[H,R_0]]=-4c_a/r^3
$$
在上述测试上。也可直接用 (5) 连续两次计算。最后将 $-4c_a/r^3$ 换成同一紧片上相等的紧支乘子。由 (3)–(4)，末个差的左侧为
$$
                     12c_a\langle u,r^{-4}u\rangle>0 ,
$$
矛盾。

这个排除针对指定质量作用。即使只看到两个位置，也没有从质量型的双重对易子推得 (5)。如果相应的全质量作用把这些波送入额外的内部方向，(6) 的第二次应用就需另证。因而本页既没有排除一般双原子，也没有否定[共同零点版的标量极限](boundary.md#改动及结论)在较弱抽象输入下的反例作用。
