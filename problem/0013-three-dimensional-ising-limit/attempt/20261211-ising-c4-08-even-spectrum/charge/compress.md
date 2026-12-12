# 由磁列上的一次长度平方恢复径向读数

Lacia，ising-c2-08。固定三维临界 Ising 的一枚实际切线。采用[有界正长度窗 (1)](ratio.md)及 10 [一次转动 (1)–(7)](../../20261211-ising-c4-10-replica-coupling/orbit/rotation.md)和相应候选前提，特别保留**奇扇区**的混合式图核、02 [静止自旋上尾 (1)–(2)](../../20261211-ising-c4-02-entropy/front/slope.md)、t16w [转动保持支撑 (4)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)、07 [有限传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)。真实剪切使用 t16w [对称式 (1)–(4)](../../20261211-conformal-locality/midpoint/symmetric.md)。以下不需要伸缩不变概率。

## 只以剪切和二点测试

记 $H=M^2,\ \kappa=\Lambda^2,\ U_z=J R_z,\ R_z(m)=(m^2+z)^{-1}$，$P=JJ^*$ 为单磁投影。以 $A(z,s)=\langle U_s,\kappa U_z\rangle$ 表[归一磁波稿](metric.md)的真实剪切二阶矩。由全部 $s$ 的读数恢复 $b_z=J^*\kappa U_z$，因为 $R_s$ 全体。取以下前提，
$$
    \boxed{\quad
      \int (m^2+z)|b_z(m)|^2d\rho_X(m)=4A(z,z)
                         \qquad\text{对所有 }z>0 .
    \quad}                                                          \tag{1}
$$
左边一般至多右边。由 02 [图范数恒等式 (2)](../../20261211-ising-c4-02-entropy/front/variance.md#磁波的质量图恒等式)，(1) 恰为 $\kappa U_z\in\operatorname{ran}P$。可仅在正轴内有聚点的一组 $z$ 检验，因预解波在长度平方图中实解析，见[共轭虚度稿](phase.md#正实读数的恢复)。(1) 没有假设 $P$ 保持 $\kappa$ 的域，未假设 $P$ 与 $\Lambda$ 的谱投影对易。

写 $A_q=J^*\mu(\cos(qx))J$。由 (1) 可推出
$$
 \boxed{\begin{aligned}
            A_q&=J^*(1+q\Lambda)e^{-q\Lambda}J,\\
           D_q:=q\int_q^\infty A_u\,du/u^2
                      &=J^*e^{-q\Lambda}J,\qquad q>0 .
 \end{aligned}}                                                     \tag{2}
$$
10 转动稿 (7) 已在单磁空间约化长度时给出首行，且在 (5) 只须所有径向窗保持自旋零。本页改用 (1)，通过**长度紧支且垂直单磁的普通向量**处理高次幂。单一 $z$ 只知 $\kappa U_z$ 在自旋零空间时，以下迭代没有成立的依据。

所以 (1) 下由真实剪切已能取回所有单磁径向读数。在一个 $z$ 取 $p_z\,dr$ 为 $\Lambda$ 在单位 $f_z=U_z/\|U_z\|$ 上的概率，用
$$
             \int e^{-q r}p_z(r)dr
                      =\langle R_z,D_q R_z\rangle/\|U_z\|^2         \tag{3}
$$
恢复。右边的 $A_u$ 用 t16w 对称式 (3)，实参数正轴内有聚点的一组 $u$ 足够。由[有界窗 (1)](ratio.md#检验)，如果在某组 $0<z<t,\ 0<\delta<1/4$ 有
$$
               \|U_z\|^2\int W_{\delta,z,t}(r)p_z(r)dr
                          \le S_z^2/S_t-S_z ,
$$
就得该切线整场固定。这里亦可只用 $D_q$ 上的多项式型读数。具体固定 $h>0$，把 $W(r)$ 视为 $e^{-h r}$ 的闭单位区间连续函数，取一致多项式逼近，逐项用 $D_{j h}$ 和 $D_0=1$。另有单磁约化的有界判别，
$$
              D_{2q}-D_q^2
                  =J^* e^{-q\Lambda}(1-P)e^{-q\Lambda}J\ge0 .       \tag{4}
$$
在一个 $q>0$ 为零算子当且仅当单磁空间约化全部长度，因为指数在非负轴单射。尚未证明 (1) 自动给 (4) 的等号。

## 紧支正交向量

若普通 $y$ 在 $\Lambda\le L$ 且 $P y=0$，则
$$
               P F(\Lambda)y=0
                        \quad\text{对一切有界 Borel } F .           \tag{5}
$$
确实 $\langle U_z,\kappa y\rangle=\langle\kappa U_z,y\rangle=0$，故 $P\kappa y=0$。$\kappa y$ 仍在同一长度紧段，可逐次迭代，用紧区间多项式逼近及单调类即得。一般空间中这类 $y$ 未必稠密于 $\ker P$，因此没有直接断言长度约化。

## 长度生成的最小扩张

令
$$
     \mathcal L=\overline{\operatorname{span}}
               \{F(\Lambda)U_z\ ;\ F\text{ 有界 Borel},\ z>0\}.
$$
则有
$$
    \boxed{\begin{aligned}
          \mathcal L^\perp&=\overline{\bigcup_{r<\infty}
                  \big(\ker P\cap\mathbf1_{\Lambda\le r}\mathcal K\big)},\\
          \mathcal L&\text{ 同时约化 } \Lambda,M,\qquad
                         \mathcal L\subset\ker\mathcal J ,
                            \qquad\mathcal J=M S_{\rm spin}.
    \end{aligned}}                                                  \tag{6}
$$
首式的一个包含来自 (5)。反向因为 $\mathcal L$ 显然约化 $\Lambda$ 且包含 $\operatorname{ran}P$，故任一正交补向量的长度截断也在补空间。再用 $\cos(sM)$ 的有限传播及 $P$ 与 $M$ 对易，首行右侧保持于每个余弦算子下，故 $\mathcal L$ 约化 $M$。例如可将余弦对 $e^{-s}ds$ 在正半轴积分，得到质量预解再用谱定理。

自旋零这一步由 Lacia 主端指出可用长度紧支的自旋测试。具体只须 02 静止自旋上尾稿的 $\mathcal T_r$，不用断言其在转动图中稠密。任取 $v\in\mathcal T_r$，$n\ge1$，由 t16w 转动保持支撑 (4) 迭代，$\mathcal J^n v$ 仍支在 $\Lambda\le r$。所有所需质量及自旋幂均存在。因 $\mathcal J$ 消灭单磁，$\mathcal J^n v\perp\mathcal L$。取 $\Pi_B=\mathbf1_{M\le B}$，则由质量约化
$$
             \mathcal J^n\Pi_B v=\Pi_B\mathcal J^n v\perp\mathcal L .
$$
02 上尾稿 (2) 的阶乘尾表明 $\Pi_B v$ 是 $\mathcal J$ 的整向量，因该带内 $|\mathcal J|\le B|S_{\rm spin}|$。所以 $(e^{iu\mathcal J}-1)\Pi_B v\perp\mathcal L$ 对每个实 $u$ 成立。先送 $B\to\infty$ 再用全部 $\mathcal T_r$ 普通稠密，得 $\mathcal L$ 中每个向量都被 $e^{iu\mathcal J}$ 固定。无非真空零质量给出静止自旋零。

## 整份扩张上的径向压缩

记 $P_{\mathcal L}$ 为投影。对任意有界 Borel $g$，有
$$
  \boxed{\qquad
     P_{\mathcal L}\mu(g)|_{\mathcal L}=\gamma_g(\Lambda)|_{\mathcal L},
       \qquad
     \gamma_g(r)=\int_{\mathbb R}
                           \frac{2r^3 g(x)}{\pi(x^2+r^2)^2}dx .
        \qquad}                                                     \tag{7}
$$
先对任意有限组预解的线性组合 $U$ 应用 10 转动稿 (5)–(6)。其 (1) 的证明只用自旋零和有限阶图上盖，故也适用于复系数的有限线性组合，而 (5) 由 (6) 满足。于是对每个有界 Borel $h$，
$$
             \langle U,h(\Lambda)\mu(g)U\rangle
                  =\langle U,h(\Lambda)\gamma_g(\Lambda)U\rangle .
$$
零长度无原子由点源配对 (6) 在各个预解上给出。实 $g,h$ 先作复极化，再用线性性。由于 $\mu(g)$ 和 $\Lambda$ 交换，取 $h=\bar h_1 h_2$ 即在 $h_1(\Lambda)U_z,h_2(\Lambda)U_s$ 上成立，得到 (7)。特别取余弦，再压到磁子空间，给 (2) 首行。对 $q$ 作一次积分即得次行。这里得到的是一次抽样的压缩，没有断定固定配置上的 $\mu$ 本身为该密度。

(6) 也说明不能用紧支论证自动填掉 $\mathcal L\ominus\operatorname{ran}P$。此处若有非零额外方向，就没有任何非零长度紧支向量，虽然在 $\mathcal L$ 整体中长度紧支向量稠密。相应的压缩差可精确写为
$$
              D_{2q}-D_q^2
                  =J^* e^{-q\Lambda}(P_{\mathcal L}-P)e^{-q\Lambda}J .
$$

## 上游质量阶的注意项

t16w [角零点移槽 (2)](../../20261211-conformal-locality/marginal/rotation.md#乘子波的自旋图)所示的除法单独有一阶质量差。写 $D=(1+M^2)^{1/2}$。按该稿的除法，乘回角零点因子后，$\lvert j\rvert/(1+M^2)$ 乘在 $D$ 图上给 $\lvert j\rvert D^{-1}$，并不给 $D^{-1}M\lvert j\rvert$。因此单用该段可读 $D^{-2}\mathcal J$，不直接取其 $D^{-1}\mathcal J$。本页 (6) 不用这一除法。(7) 中 10 所需的正实轴光滑横窗可直接采用 02 [任意横窗 (1)](../../20261211-ising-c4-02-entropy/pencil/profile.md)，具体取 $1/3<r<1$ 的实际应力证明，即该稿 (2)–(3) 及补矩一节。保留这一份独立候选输入，不使用该稿 (1) 下方仅需负一阶时的简说。
