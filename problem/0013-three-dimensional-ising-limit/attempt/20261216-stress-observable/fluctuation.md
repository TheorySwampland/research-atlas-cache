# 应力插入的存在与格点涨落

[应力定理][stress] 给出一次测试与任意固定磁矩的混合极限。这里讨论同一个格点和在原概率空间中的行为。第二节的固定剪切障碍来自 [Ising Cache 的局部形变稿][old]。第一节直接利用这次定下的模板，得到对任意非平凡测试的区间概率界。

## 固定格点模板不紧

取实光滑紧支矩阵窗 $H$，记 $H_0=(H+H^{\mathsf{T}})/2-\operatorname{tr}(H)\mathbf{1}/3$。令

$$
Z_a(H)=\sum_{z\in\mathbb{Z}^3} B(z):H(az).
$$

**命题。** 若 $H_0$ 不恒为零，存在 $c_H,C_H>0$，使充分小的 $a>0$ 满足

$$
\boxed{\displaystyle
\sup_{b\in\mathbb{R}}\mathbb{P}\big(\lvert Z_a(H)-b\rvert\le L\big)
 \le C_H(1+L)a^{3/2}\quad(L\ge0),\qquad
c_H a^{-3}\le\operatorname{Var} Z_a(H)\le C_Ha^{-3}.}
\tag{1}
$$

因此减去任何确定性常数列也不能产生紧的实随机变量族。若 $H_0=0$，每个格距的测试都恒为零。这里的结论针对 [固定的一圈二次模板](ATTEMPT.md#共同单位)。

**找到许多不会相消的自旋对。** 只需取 $H=H_0$。展开为无序自旋对的和。若某个 $H_{ii}$ 在一小盒中同号且绝对值有正下界，取盒内的边 $\{z,z+e_i\}$。它的系数为

$$
-\frac{H_{ii}(az)+H_{ii}(a(z+e_i))}{2\ell_D}.
$$

若用到非对角 $H_{ij}$，取面对角 $\{z,z+e_i+e_j\}$。它的系数为

$$
-\frac{1}{2\ell_F}\sum_{b,c=0}^{1}H_{ij}\big(a(z+be_i+ce_j)\big).
$$

这条面对角只在这个方格中出现，因两个指标顺序均计入收缩而有因子二。至少一种选择可行。取较小盒中 $z\in 5\mathbb{Z}^3$，得到 $m\asymp_H a^{-3}$ 对，系数绝对值有共同正下界。不同对之间既无 Ising 最近邻边，也不共享 $Z_a$ 的二次项。

**条件化。** 固定这些对以外的自旋。最近邻 Gibbs 条件律使各对独立，每一对的四种符号都有共同下界 $p_*>0$。这一点也可先在有限自由盒中写出有限区域的条件律再取极限。此时 $Z_a$ 是固定偏移加上 $m$ 个独立变量

$$
Y_j=d_j s_j t_j+u_j s_j+v_j t_j,\qquad
\lvert d_j\rvert\ge d_*>0,\qquad \lvert Y_j\rvert\le M_H.
$$

最后一界由每个站点只参与固定个数的有界项得到。对任意常数 $b$，四种符号下 $(Y_j-b)^2$ 的等权平均是 $d_j^2+u_j^2+v_j^2+b^2$。故条件方差至少 $4p_*d_*^2$。求和再去条件给出 (1) 的方差下界。上界由 [二点绝对可和](covariance.md#从移动格点到可求和的界) 逐个极化求和，非零测试站点只有 $O_H(a^{-3})$ 个。

**区间概率。** 在上述条件律下取 $Y_j'$ 为独立同分布副本。对 $\lvert t\rvert\le t_0$，取 $2M_H t_0\le1$，有

$$
1-\lvert\mathbb{E}e^{itY_j}\rvert^2
=\mathbb{E}\big[1-\cos(t(Y_j-Y_j'))\big]\ge c_H t^2 .
$$

故和的条件特征函数在此区间内绝对值至多 $e^{-c_H m t^2}$，允许减小 $c_H$。取 $\eta=\min(t_0,(1+L)^{-1})$。函数

$$
\left(\frac{\sin(\eta x/2)}{\eta x/2}\right)^2
=\frac{1}{\eta}\int_{-\eta}^{\eta}
 \left(1-\frac{\lvert t\rvert}{\eta}\right)e^{itx}\,dt
$$

在 $\lvert x\rvert\le L$ 上有绝对正下界。代入 $x=Z_a-b$ 取条件期望，得到上界 $C_H/(\eta\sqrt{m})$，与 $b$ 及外部图样无关。去条件即得 (1)。仅凭方差发散不足以得出不紧，这里用到了区间概率。

## 任何两磁 Ward 实现的固定剪切障碍

下面改用 [旧稿的固定剪切实验][old]，写出在已有磁场尺度律下的短证明。不要求新模板是二次式、有限程或原来那一份 $B$。

取一个紧支无散度场 $v$，在一小盒中等于 $(x_1,-x_2,0)$。可取向量势 $(0,0,\chi(x)x_1x_2)$ 的旋度，$\chi$ 在该盒附近为一。设 $Y_a$ 是在磁场 $X_a$ 的同一原格上实现此 $e(v)$ 的任意中心化随机变量，即对任意实光滑紧支 $f,g$，

$$
\lim_{a\downarrow0}\mathbb{E}[Y_a X_a(f)X_a(g)]
=\langle\sigma(-v\cdot\nabla f)\sigma(g)\rangle
 +\langle\sigma(f)\sigma(-v\cdot\nabla g)\rangle .
\tag{2}
$$

**命题。** 对每个 $1<q\le\infty$，$\|Y_a\|_q\to\infty$。在连续磁律上也不存在用普通乘积期望实现 (2) 右端的中心化 $L^q$ 随机变量。这里并不从一般范数发散推断一般实现都不紧。

**一组小窗。** 在上述盒内任取 $m$ 个不同中心。在每个中心放置相距 $s$、沿第一轴分开的两个同形非负光滑窗 $f_{i,s},g_{i,s}$，各自半径 $s/100$、积分一。记

$$
b_s=\langle\sigma(f_{i,s})\sigma(g_{i,s})\rangle=b_1s^{-2\Delta}>0,\qquad
V_{m,s}=\frac{1}{m b_s}\sum_{i=1}^{m}\sigma(f_{i,s})\sigma(g_{i,s}).
$$

$b_1$ 只涉及按单位间距放置的两枚标准窗。$\mathbb{E}V_{m,s}=1$。尺度律给单项除以 $b_s$ 后所有固定阶矩的一致界。固定 $m$ 后，不同中心间的二点有共同上界。由 [原格四点不等式在磁矩极限下的形式][old]，两窗乘积间的协方差至多是两种跨中心二点乘积之和。因此

$$
\limsup_{s\downarrow0}\operatorname{Var}V_{m,s}\le C/m.
$$

先选 $m\to\infty$，再逐个取足够小的 $s=s(m)$。由高矩一致界和插值，$V_{m,s}-1$ 在每个有限 $L^p$ 中趋零。

**响应。** 设 $W=\operatorname{diag}(1,-1,0)$。同对两窗支撑间的差向量 $z$ 均有 $z^{\mathsf{T}}Wz\ge c\lvert z\rvert^2$。对分离核分部积分，(2) 在每一对上的响应为

$$
-2\Delta\iint f_{i,s}(x)g_{i,s}(y)
 \frac{(x-y)^{\mathsf{T}}W(x-y)}{\lvert x-y\rvert^{2\Delta+2}}\,dx\,dy
\le -2c\Delta b_s.
$$

故对 $V_{m,s}-1$ 的响应绝对值始终至少 $2c\Delta$。先固定 $m,s$，把 $V_{m,s}$ 中的 $\sigma$ 换成 $X_a$。磁矩收敛与较高偶矩控尾给出相应 $L^p$ 范数的收敛。由 Hölder 不等式，

$$
2c\Delta\le\big(\liminf_{a\downarrow0}\|Y_a\|_q\big)\,
              \|V_{m,s}-1\|_p,\qquad 1/p+1/q=1 ,
$$

其中若下极限有限就沿实现它的子列取极限。令右端的第二因子趋零得到矛盾。同一论证去掉格距极限即得连续律的断言。由于 $v$ 无散度，磁场维数造成的迹接触不影响这个实验。

[stress]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L174
[old]: https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-stress-renormalization/work/local-deformation-singularity.md
