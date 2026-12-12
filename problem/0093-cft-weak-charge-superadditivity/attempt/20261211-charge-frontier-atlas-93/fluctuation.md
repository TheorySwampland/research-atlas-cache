# 平衡轨道的一圈阈值

**结论。** 在[两支变分](cone.md)给出的全局最低轨道上，固定 $Q=q,F=0$，按三维模空间 EFT 的标准减法，全部切向场的高斯有限项 $C$ 严格为正。以下给出不依赖数值的界。等同于亲本最低维数的截距还需要[谱匹配](match.md)。

## 二次型

沿用 $a=1/\delta$，$A=a/4$，$B=a^2/4$，$\mu=1/(2\sqrt A)$。写 $t=1-\delta\in(1/4,1/2)$。下式中的 $\tau$ 是柱面时间。取 $r=r_0+\rho$，并取正交归一变量

$$
p=r_0\sqrt A\,(\psi-\mu\tau),\qquad
x=r_0\sqrt A\,u,\qquad
y=r_0\sqrt B\,\varphi.
$$

约定常量初相位已移去。将度量 (1) 代入柱面动能并减去空间梯度与共形势，常数背景满足 $A\mu^2=1/4$。去掉线性全导数后得到

$$
\mathcal L_2=
\frac12\sum_{v=\rho,p,x,y}(\dot v^2-|\nabla v|^2)
+\rho\dot p+x\dot y+\frac{t}{2}x^2.
\tag{1}
$$

交叉项系数分别为 $2\mu\sqrt A=1$ 和 $\mu\sqrt{B/A}=1$。势能对应的质量平方是 $-(B-A)\mu^2/A=-t$。第二支的 $S$ 在非零 $X$ 背景处是法向重模，不应再作为一个轻复标量计入。

在单位球面取 $\lambda=\ell(\ell+1)$，重数 $2\ell+1$。纵向 $(\rho,p)$ 给出 $\ell,\ell+1$。横向 $(x,y)$ 的频率满足

$$
(\lambda-t-\omega^2)(\lambda-\omega^2)-\omega^2=0,\qquad
\omega_{\ell,\pm}^2=\lambda+\frac{\delta}{2}\pm
\sqrt{\lambda+\frac{\delta^2}{4}}.
\tag{2}
$$

对 $\ell\ge1$，$\lambda-t>0$，平方完成后哈密顿量正定。零模中 $p,y$ 的共轭动量分别是总 $Q,F$ 涨落的线性部分乘以固定因子，须置零。横向零模哈密顿量为 $(p_x^2+(p_y-x)^2-tx^2)/2$，约化后留下一个频率 $\sqrt\delta$ 的振子。纵向同理为频率一。两条零频线均不贡献零点能。若允许 $p_y$ 任取，可出现不稳定方向，恰是亲本只固定 $Q$ 时失去极小性的机制。这里保留所有 $\ell\ge1$ 的 $y$ 模。

### 独立零模检查

空间常值角流形为 $S^3/\{\pm1\}\simeq SO(3)$。固定 $F=0$ 的标量波函数与 $\varphi$ 无关，角 Laplace 算子约化为半径 $\sqrt A$ 的二球算子，$Q=-i\partial_\psi$。最低角本征值为 $q(q+1)/A$，含整数 $q$ 的球谐函数实际存在。四实维锥上频率 $1/2$ 的径向振子基态能为

$$
\frac{1+\sqrt{1+q(q+1)/A}}{2}
=\sqrt\delta\,q+\frac{1+\sqrt\delta}{2}+O(q^{-1}).
$$

可把常数体积吸收进 $r$，令径向波函数为 $r^\nu e^{-r^2/4}$，取 $\nu(\nu+2)=q(q+1)/A$ 得此值。故两条非零的空间零模频率确实给出相应的半和。此检查只用于零模，未删除非均匀涨落。

## 旋量

用 $\mathcal N=2$ 无质量切向手征多重态的二导数 sigma 模型。其四个实 Majorana 分量对应四个实切方向，联络为 Levi-Civita 联络的拉回。这里按内部实维数数 Majorana 场。参见 [Cuomo–Rastelli–Sharon §2 的旋量作用量](https://arxiv.org/abs/2406.19441v2) 和 [Popov–Sharon §3.4](https://arxiv.org/pdf/2607.28726v1)。

在随 $\psi$ 平移的正交标架中，时间联络由 Killing 场 $V=\mu\partial_\psi$ 给出，矩阵为 $\nabla V$。确实 $[V,e_i]=0$ 蕴含 $\nabla_V e_i=\nabla_{e_i} V$。由 $V^\flat=\mu r^2[(A+(B-A)u^2)d\psi+Bu\,d\varphi]$，在 $u=0$ 有

$$
\frac12 dV^\flat=\mu r A\,dr\wedge d\psi+
\frac12\mu r^2 B\,du\wedge d\varphi.
$$

在单位标架中两个反对称块的转速绝对值分别为 $\mu\sqrt A$ 与 $\mu\sqrt{B/A}/2$，均等于 $1/2$。$Q,F$ 是普通味荷，旋量没有额外的超荷 R 旋转。球面无质量旋量的正频率为 $n=1,2,\dots$，重数 $2n$。每块移位为 $n\pm1/2$，无过零或填充，成对之和不变。自由旋量真空有限项为零，等价于 $\zeta(-2)=0$。在此假设下没有其他无质量场。

## 减法与解析下界

记 $j=\ell+1/2$ 和 $s_\ell=\omega_{\ell,+}+\omega_{\ell,-}$。对横向部分采用

$$
C=\sum_{\ell=0}^\infty R_\ell,\qquad
R_\ell=j s_\ell-2j^2+\frac t2 .
\tag{3}
$$

这是以半整数 $j$ 为变量作幂发散减法，等价于取 $\sum_\ell j^{-z}j s_\ell$ 解析延拓到 $z=0$ 的值。因 $\zeta(-2,1/2)=\zeta(0,1/2)=0$，减去的两项没有常数。纵向频率之和恰为 $2j$，故纵向有限项为零。该处方与 [Popov–Sharon 的频率求和](https://arxiv.org/pdf/2607.28726v1) 一致。下列估计直接证明剩余级数绝对收敛。

当 $\ell=0$，

$$
R_0=\frac{\sqrt{1-t}-(1-t)}{2}
=\frac{t\sqrt{1-t}}{2(1+\sqrt{1-t})}>\frac t5.
$$

对 $\ell\ge1$，令 $D_\ell=(\sqrt\lambda-\sqrt{\lambda-t})^2$。式 (2) 给出

$$
s_\ell^2=4j^2-2t-D_\ell,\qquad
-R_\ell=\frac{D_\ell+(2j-s_\ell)^2}{4}.
$$

此时 $\lambda\ge2$，故 $D_\ell\le t^2/(3\lambda)$，$2t+D_\ell\le25t/12$，$s_\ell/(2j)\ge9/10$。于是

$$
0\le -R_\ell
\le \frac{t^2}{\lambda}\left(\frac1{12}+
\frac{(25/12)^2}{16(1+9/10)^2}\right)
<\frac{t^2}{6\lambda}.
$$

用 $\sum_{\ell=1}^\infty1/[\ell(\ell+1)]=1$，得到

$$
\boxed{\qquad \frac{7t}{60}<\frac t5-\frac{t^2}{6}< C<\frac t4 .\qquad}
\tag{4}
$$

正号来自固定第二个荷后留下的零模振子与局域减法共同决定的有限项。所有更高球谐的负尾均已计入。式 (3) 的有限项在另一种含任意局域有限反项的计算中如何与物理谱相接，需要对亲本理论作匹配。
