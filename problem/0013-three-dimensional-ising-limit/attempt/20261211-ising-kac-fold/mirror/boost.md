# 大推进下的二阶能量分布

固定任一实际磁切线。取[带权能带估计 (1)–(5)](weight.md)、[联合闭型 (1)–(2)][form]和 05 的[光向一次读数 (1)–(2)][limit]、[归一位置算子强极限 (1)–(2)][strong]为候选输入。本页不需要轨道平均。在真面上将坐标写成 $Y=(x,y)$，$x$ 为推进方向，$y$ 为横坐标。另一个平面位置写成 $Z$。$\pi$ 及 $M=M^H$ 是同一张面的律与随机能量测度。用 $E_\pi\iint$ 表示对记录及其两份位置积分。所有内积对第一槽共轭。

令 $A$ 为物理正能量，$a,b$ 为两枚光向动量，$B_\epsilon$ 用 [05 的推进约定][limit]。写
$$
    \tau=\sqrt2\epsilon,\qquad E_\epsilon=\tau B_\epsilon A B_\epsilon^*
                     =b+\epsilon^2 a,\qquad u=B_\epsilon^*\psi,\quad v=Du .
$$
先取固定 $\psi$ 在 $A$ 的有界谱段。由此对某个 $C\ge1$，$E_\epsilon\psi$ 也在同一固定的 $E_\epsilon\le C$ 段，$u$ 在 $A\le C/\tau$。对光滑紧支面权 $f$，记 $g(y)=f(0,y)$。联合光向位置概率记作 $\lambda(dy)$，即在光向中心 $Y_{\rm c}$ 处平移内部位置概率后所得，用
$$
         G_g=\int g(y)\lambda(dy),\qquad H_g=b G_g
$$
标定。$\lambda$ 与 $b$ 在同一个交换谱中。其在真空上的定义不影响以下公式。

## 强极限及两次取位置

$L_f=D^* fD$，先取实权。成立
$$
 \boxed{\qquad
       \tau B_\epsilon L_f B_\epsilon^*\psi
                    \ \longrightarrow\ H_g\psi
                                  \qquad\text{于 }L^2(\pi).
 \qquad}                                                            \tag{1}
$$
(1) 没有在 $L_f$ 两边各放半次逆能量。再定义两份真面上的非负测度
$$
 \begin{aligned}
   dR_\epsilon(Y,Z)
       &=\tau^2 E_\pi\left[|D_Z v_Y|^2 M(dY)M(dZ)\right],\\
   dJ_\epsilon(Y,Z)
       &=\tau^2 E_\pi\left[k(Y,Z)|v_Y-v_Z|^2 M(dY)M(dZ)\right] .
 \end{aligned}
$$
$D_Z v_Y$ 是固定 $H$ 下联合型中的记录导数。对任意有界连续 $F$，有
$$
 \boxed{\begin{aligned}
     \int F\,d(R_\epsilon+J_\epsilon)&\longrightarrow
       \left\langle b\psi,\left[
        \iint F\big((0,y),(0,z)\big)\lambda(dy)\lambda(dz)
                                  \right]b\psi\right\rangle,\\
     \int F\,dJ_\epsilon&\longrightarrow 0
                             \qquad\text{若 } F(Y,Y)=0 .
 \end{aligned}}                                                     \tag{2}
$$
右边是在**同一**光向剖面上独立取两次位置。第二行没有指定对角线上两种能量的各自份额。在任意两张互离紧片的积上，第一行可将 $R_\epsilon+J_\epsilon$ 换成
$$
       \tau^2 E_\pi[|c_u(Y,Z)|^2 M(dY)M(dZ)],\qquad
       c_u(Y,Z)=D_Z v_Y+c_H(Y,Z)v_Y .
                                                                    \tag{3}
$$
这里的替换是指测试支在该积上。$u$ 为正高度的预测时，(3) 正是条件三点累积量的平方。一般 $u$ 只按闭梯度解释。特别对这类复向量不取三点累积量的普通平方。

## 去掉逆能量

写 $Q_f=(D A^{-1/2})^*f D A^{-1/2}$，在真空取零。对固定 $R>2C$ 取光滑实 $\chi_R$，在 $[0,R]$ 等于一，在 $[2R,\infty)$ 等于零。按型配对，
$$
   \chi_R(E_\epsilon)\tau B_\epsilon L_f B_\epsilon^*\psi
      = \chi_R(E_\epsilon) E_\epsilon^{1/2}
                (B_\epsilon Q_f B_\epsilon^*) E_\epsilon^{1/2}\psi .
$$
左边确有二次向量，由[能带上盖 (1)](weight.md)。右边第一因子含平方根是有界连续函数，按 $a,b$ 的联合谱强收敛至 $\chi_R(b)b^{1/2}$。最右端的输入趋于 $b^{1/2}\psi$，中间有 [05 的强收敛][strong]。故右边趋于 $H_g\psi$，用 $b$ 与 $G_g$ 交换。去掉 $\chi_R$ 的代价由能带上盖 (1) 第二行至多 $C_{f,\psi}\tau^\delta$，即得 (1)。这里没有把紧能带输入先作一次无界算子后的输出也当成紧能带。

## 分离测试

若 $f,h$ 为实光滑紧支面权，支撑有正距，则有
$$
 \begin{aligned}
     \langle L_f u,L_h u\rangle
       = E_\pi\iint f(Y)h(Z)\big[
          |c_u(Y,Z)|^2-2k(Y,Z)\overline{v_Y}v_Z\big] M(dY)M(dZ).
                                                                    \tag{4}
 \end{aligned}
$$
核对其定义域。$v\in\mathscr V$ 且 $dv=0$ 由[梯度交织及位置配对](motion.md)，故 $c_u$ 对称。$fv,hv$ 在联合型域内由[能带估计](weight.md)。其反对称微分为 $(f(Y)-f(Z))c_u(Y,Z)$ 等。在有界位置上先离开对角，记录导数给出此式，随后用 $dv=0$ 及 $f v,hv$ 的入域得到完整公式。对两份向量用 [07 的散度平方和式 (2)][form] 极化。势和记录微分项在两片分离时相消，跳项给 $-2k$ 项。反对称微分内积移到右边给 $|c_u|^2$ 项，得 (4)。这也给出了 [05 分离式 (1)][second] 在有限物理能带上的版本。

用支在稍大片内的光滑截断，使其中一张片上取一、另一张上取零。由[带权估计 (2)](weight.md)，$-2k$ 项乘 $\tau^2$ 后为 $O(\tau^{2-2r})$，其中 $r=(1+\rho)/2<1$。$|c_H|^2\lesssim k$ 在该紧片对上同样适用，故在 (3) 中删去 $c_H v_Y$ 的二次向量误差乘 $\tau$ 后为 $O(\tau^{1-r})$。最后 $J_\epsilon$ 在两片上的质量也为 $O(\tau^{2-2r})$。结合 (1)，即得分离测试 $F(Y,Z)=f(Y)h(Z)$ 下的 (2) 两式和 (3)。

## 第一边际、紧性和对角线

记 $\nu_\epsilon=R_\epsilon+J_\epsilon$。由[联合闭型][form]与有界势 $V$，
$$
    \nu_\epsilon(1)=\tau^2\|Au\|^2-\tau^2\int V |v|^2\,d\mu
                           \longrightarrow\|b\psi\|^2 .
$$
对实光滑紧支 $f$，
$$
     \int f(Y)\,d\nu_\epsilon
         =\tau^2\Re\langle Au,L_f u\rangle+O_{f,\psi}(\tau^{1-r})
         \longrightarrow \langle b\psi,G_g b\psi\rangle .           \tag{5}
$$
确实 $\langle Au,L_f u\rangle=\mathfrak h(v,fv)$。在跳项里提出 $f(Y)|v_Y-v_Z|^2$，余项用一次跳差 Cauchy 及带权估计 (2)，成本至多 $C_{f,\psi}\tau^{-1-r}$。势只需 $O(\tau^{-1})$。取极限时 $\tau B_\epsilon Au=E_\epsilon\psi$。这证明第一边际弱收敛，因上式总量已相同。

为了不遗漏第二位置逃逸，取一张任意固定的大闭圆盘 $U$，$U'$ 为再加厚一倍长度单位的同心圆盘。取等于一于 $U$ 且支于 $U'$ 的光滑截断。在 $U\times(U')^c$ 上 $|c_H(Y,Z)|^2\le C_U k(Y,Z)$ 对无穷尾仍成立。可用[三标记的树比较](../path/smooth.md)对二端截断作同样的分段，或直接用 [07 远尾的两个振幅][tail]。具体在有界端先投到固定小壁，远端先投到与其距离同阶的侧顶壁，余下固定端向远处再付一份相应的壁振幅。两份条件二点的下盖用[两段相乘][two]。除以两个参考分母后 $c_H$ 在此有确定上盖，$k$ 有确定正下盖。于是 (2) 的前述截断估计给出
$$
    \tau^2 E_\pi\iint_{U\times(U')^c}
      |D_Z v_Y-D_Y v_Z|^2 M(dY)M(dZ)
             \le C_U\tau^{2-2r}.
$$
这里用了 $dv=0$。故该矩形的 $R_\epsilon$ 质量与互换后矩形的质量之差为 $o(1)$，$J_\epsilon$ 本来就对称。按第一边际的紧性，先取足够大的固定 $U$，再令 $\epsilon\to0$，便得第二边际紧性。

任一弱聚点在对角外由分离测试唯一确定。其在对角上的部分由第一边际减去对角外部分的第一边际唯一确定。这给出 (2) 第一行，不要求光向剖面无原子。第二行由 $0\le J_\epsilon\le\nu_\epsilon$ 和分离测试下极限为零得到。

## 适用范围

由 (2) 可在两点交换谱上恢复
$$
    \lim_{\epsilon\downarrow0}\frac12\int
        |f(Y)-f(Z)|^2\,dR_\epsilon
          =\langle b\psi,(G_{g^2}-G_g^2)b\psi\rangle
$$
对任意有界连续实权成立。右端是剖面内的位置方差。此式没有给出对角线上的 $R_\epsilon$ 趋零，也没有排除剖面集中于两点分布的邻域。后者与 t16w [线段必要下盖][tube]有关，仍缺足够的反向估计。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[limit]: ../../20261211-ising-c4-05/boost/limit.md
[strong]: ../../20261211-ising-c4-05/boost/strong.md
[second]: ../../20261211-ising-c4-05/energy/second.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[two]: ../../20261211-ising-c4-05/second.md
[tube]: ../../20261211-conformal-locality/midpoint/tube.md
