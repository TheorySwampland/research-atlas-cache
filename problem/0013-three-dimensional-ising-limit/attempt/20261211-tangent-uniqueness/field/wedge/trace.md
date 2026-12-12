# 固定横窗的法向壳只余应力迹

**条件推导。** 取 08 [移频壳 (2)](../../../20261211-ising-c4-08-even-spectrum/pencil/shell.md) 及其[两次法向分部 (2)–(4)](../../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md)，保留真应力、增广楔网与推进 Gaussian 测试的候选前提。对一枚固定光滑紧支横窗，在真空波中先将适配静止轴的 $zz$ 分量写成一份紧贴两楔公共边的局域测试。余下主项正是 $-\Theta/M^2$ 的标量谱。此处没有对该逆质量波假设局域性。

## 结论

在每一枚实际切线 $X$ 上用相位 $au+bv-ky$，$2ab=M^2+k^2$，$H_f=bG_f$。令 $\rho_{\ell,X}$ 为 $\ell=-\Theta/M^2$ 的质量测度，按 08 [静止三列 (2)](../../../20261211-ising-c4-08-even-spectrum/average.md#固定质量上的两个正交分量) 的规范。令
$$
   B_{N,X}(R)=\int_0^\infty(1+M^2/R^2)^{-N}\,d\rho_{\ell,X}(M).
$$
$B_{N,X}(R)\lesssim_N R$ 于 $N\ge1$。$x$ 为固定的 08 测试，亦允许在固定的 $v$ 坐标移楔顶点及取有限线性组合。对每个固定 $f\in C_c^\infty(\mathbb R)$、$A\ge2$ 和任意固定 $N\ge1$ 有
$$
 \boxed{\quad
       \|\mathbf1_{\{A\le a\le2A\}} H_f x\|
           \le C_{x,f,N} A^{-1}
                     \big(1+\sqrt{B_{N,X}(\sqrt A)}\big).
 \quad}                                                           \tag{1}
$$
常数允许依赖测试的代表。若 $\rho_{\ell,X}=0$，壳幂达到一，未由每档上盖推出 $aH_fx$ 在普通 Hilbert 空间。若在大 $R$ 有 $\rho_{\ell,X}([0,R])\lesssim R^\theta$，$0\le\theta\le1$，则壳幂为 $1-\theta/4$。例如 $\theta=1/2$ 给 $7/8$，是 06 [实核二阶响应末段](../../../20261211-c4-06-exterior-response/jet/shell.md) 所需的门槛。只用 $\theta=1$ 时，(1) 弱于 08 的 $5/6$，应取两个上盖的较小者。

## 先在有限中心窗工作

取 02 [两种有界代表 (7)–(8)](../../../20261211-ising-c4-02-entropy/audit/disjoint.md#两种有界代表) 的原点推进版本 $x=\mathcal A\Omega=\mathcal A'\Omega$，先假定原测试属于右楔，置 $R_x=\mathcal A'-\mathcal A$。所有平移生成元的固定阶交换子有界。写 $h=A^{-1}$，用移频壳稿的 $\rho,\lambda=\rho'',\chi,\theta_0,\zeta$，其中 $\theta_0$ 是光滑纵向阶跃，$\chi$ 是支在正紧段、在 $[1,2]$ 为一的谱窗。令 $g=f''$。依该稿 (2)，
$$
 h^{-3/4}\chi(ha)\widehat\lambda(ha)H_fx
      = R_x W_h(g)+O(h^{1/4}),\quad
 W_h(g)=\chi(ha)h^{5/4}\int
       \rho_h(u)\theta_0(v/h)\zeta(hv)g(y)T_{yy}\Omega .
                                                                    \tag{2}
$$
积分按 $du\,dv\,dy$，$\rho_h(u)=h^{-1}\rho(u/h)$，等式在普通范数。下文可按一条切线长度一的对数轨道窗积分。真空三列 $\ell,t,u_0$ 的质量累计上盖均为 $C R$，足以逐纤维作所需估计。

用[适配轴](../../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#真空波的一致平移模)作真空谱分解，取使 $a$ 固定的标架，谱体积为 $da\,dk\,d\rho/a$，共同常数略。令
$$
    W=\ell/2+t,\qquad U=\ell/2-t,\qquad
    T_{uu}\Omega=a^2 W,\quad
    T_{yy}\Omega=M^2 U+Mk V+k^2 W .
$$
$V$ 是非对角标签的固定倍数。特别 $U+W=\ell$。定义
$$
 d_h(a)=2\chi(ha)ha\,\widehat\rho(ha),\qquad
 m_h(b)=b\int e^{ibv}\theta_0(v/h)\zeta(hv)\,dv .
$$
由 $2ab=M^2+k^2$，
$$
 W_h(g)=h^{1/4} d_h(a)\widehat g(k)m_h(b)
             \frac{M^2 U+Mk V+k^2 W}{M^2+k^2} .                    \tag{3}
$$
在 $b>0$ 分部，有 $m_h(b)=i\widehat{\theta_0'}(hb)+r_h(b)$，$|r_h(b)|\le C_j(1+b/h)^{-j}$。尾项来自 $v\asymp 1/h$ 的固定缩放光滑窗。因 $a\asymp 1/h$，$b/h\gtrsim M^2$，尾项在 (3) 的范数代价为 $O_g(h^{1/4})$。把分式换成 $U$，各列误差系数上盖 $C\min(1,|k|/M)$，其平方对质量积分至多 $C|k|$。于是
$$
   W_h(g)=h^{1/4}d_h(a)\widehat g(k)
                i\widehat{\theta_0'}(hb)\,(\ell-W)+O_g(h^{1/4}).
                                                                    \tag{4}
$$
这里实际额外费用是 $h^{1/4}\||k|^{1/2}\widehat g\|_2$。未将它用于任意 $L^2$ 单位横窗。

## 去掉静止系的一列

(4) 的 $W$ 项正是 $T_{uu}$ 真空波乘以
$$
      h^{1/4}\frac{d_h(a)}{a^2}\,
               \widehat g(k)i\widehat{\theta_0'}(hb).
$$
因为 $\chi$ 离零，$d_h(a)/a^2$ 是 $h^2$ 乘一枚关于 $ha$ 的固定光滑紧窗。其物理 $u$ 原像在尺度 $h$ 上快降，$v$ 原像支在 $|v|\le Ch$。按[应力能量图](../../../20261211-ising-c4-08-even-spectrum/operator.md)，将 $u$ 限到 $|u|\le h^{1/2}$，在任意固定平移图只损失任意高幂。记截后的局域应力为 $T_h$，其固定图代价至多 $h$ 的固定逆幂。

把两份代表的推进 Gaussian 积分都限到 $|s|\le|\log h|/4$，记所得差为 $R_{x,h}$。由 02 两代表稿 (7)–(8)，两代表在算子范数中误差任意高幂，且 $R_{x,h}\Omega$ 在任意固定平移图中任意高幂小。原紧测试到两张零面的余量均为固定正数，故截后第一代表在 $u<-c h^{1/4},\ v>c h^{1/4}$ 的缩入楔。反代表在反向的缩入楔，等价地属于一个扩出右楔的交换子代数。后一断言只需原点模共轭把两根零平移反号并把原楔送往交换子，复移作用在 Gaussian 核上。因 $T_h$ 的两坐标远小于上述余量，它与两代表都强对易。由应力从属及 $R_x\Omega=0$ 得
$$
    R_x T_h\Omega
       =(R_x-R_{x,h})T_h\Omega+T_h R_{x,h}\Omega=O_j(h^j)
                 \qquad(j\text{ 任意}).
$$
于是 (2) 中 $R_x W_h(g)$ 可换成
$$
                h^{1/4} R_x\left[
                d_h(a)\widehat g(k)i\widehat{\theta_0'}(hb)
                                   \,\ell\right]+O_g(h^{1/4}).      \tag{5}
$$
$T_{uu}/a^2$ 的实现只用普通带上离零的 $a$。对 $\ell$ 未作这种局域实现，不能把此列一并去掉。

## 只付实际可达的迹质量

写 $Z$ 为 (5) 的方括号。对每个 $N$ 有
$$
 \|(1+b)^{-N/2}Z\|^2\le C_{g,N} B_{N,X}(h^{-1/2}),
$$
因为 $b\gtrsim h M^2$。取整数 $n>N/2$，对 $x'= (1+b)^n x$ 使用 (2)–(5)。此测试仍是给定有限张成中的向量，且 $H_f$ 保持 $b$。再给两端乘 $(1+b)^{-n}$。$R_{x'}$ 的平移交换子有界给
$\|(1+b)^{-n}R_{x'}(1+b)^n\|\le C_{x',n}$，可对伴随反复用交换子。故无需对 $b$ 穿过有界代表作任何谱截断。得到
$$
 \|\chi(ha)\widehat\lambda(ha)H_fx\|
          \le C_{x,f,N}h(1+\sqrt{B_{N,X}(h^{-1/2})}).
$$
在 $[1,2]$ 上 $\widehat\lambda$ 离零，遂得 (1)。另一楔按反射。上述若先在有限轨道窗证明，则照 06 [搬回单切线](../../../20261211-c4-06-exterior-response/jet/shell.md#单切线壳及其使用位置)，取 $X_s=\sigma_s X$，$0\le s\le1$，$f_s(y)=f(e^s y)$。$a_s=e^s a$ 时原壳由有限个同档壳覆盖，且 $d\rho_{\ell,X_s}$ 是 $d\rho_{\ell,X}$ 在质量乘 $e^s$ 后再乘 $e^s$ 的推前，所以 $B_{N,X_s}(C\sqrt A)\le C_N B_{N,X}(\sqrt A)$。所有固定测试半范数沿此短段有界。由此取回指定单枚切线，不要求从直积分不等式读出纤维常数。

## 二次响应的两楔差

保持 06 [二阶响应 (1)](../../../20261211-c4-06-exterior-response/jet/shell.md)的全部前提与该式的固定测试 $C_\pm,f,h$，此处 $h$ 恢复该稿的纵窗含义。若 $\rho_{\ell,X}([0,R])\lesssim R^\theta$ 对 $R\ge1$、$0\le\theta\le1$，在该稿的带 $a\asymp R^2/G$ 上以 (1) 代其 (2)，高端按二幂绝对求和，得 $C(R^2/G)^{-1+\theta/4}$。因此所用每项 $R^2$ 乘上该稿 (3) 之后，支付的 $G$ 幂在小端为
$1-\theta/4-1/2-\beta/3>0$。故该稿两代表差项的总费用至多
$$
               C_\epsilon R^{-1+\theta/2+\epsilon}g_X(1/R).
$$
还须保留该稿真空替代本身的 $O_\epsilon(R^{-3/4+\epsilon}g_X(1/R))$ 距离。于是 $\theta<2(1-\beta)$ 足以在这一批固定楔测试上得到严格负幂。特别 $\theta=1/2$ 已足够。**未从一般物理输入证明这样的迹质量增长率，也未由固定楔测试推出全内部压力为零。**
