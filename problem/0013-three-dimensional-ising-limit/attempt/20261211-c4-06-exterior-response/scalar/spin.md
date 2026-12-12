# 质量与自旋的联合极限

取[质量分辨](mass.md)、本端的[能量极限](../light/energy.md)与[等距式](../light/isometry.md)为候选输入。以下使用伸缩不变**概率**上的完整两光线式，未将它用于总质量无穷的非固定轨道。记 $j$ 为[静止轴自旋](../../20261211-ising-c4-07-radial-comparison/global/angle.md)的自伴整数乘子，约定[换轴](../../20261211-ising-c4-07-radial-comparison/global/vector.md)先作反射 $J$ 再乘 $((v-iM)/(v+iM))^j$，故 $JjJ=-j$。$M$ 与 $j$ 强交换。

## 联合读数

对实 $g\in C_c^\infty(\mathbb R^\times)$ 写

$$
   u_v(g)=v^2G(g)Z_v,\quad K_v(g)=L_v B_g,\quad D_v=(1+M^2/v^2)^{1/2},
   \qquad
   T_v=\frac{2jM}{v^2+M^2},\quad v>0 .
$$

$L_v,p_\omega,w(x),\tau(x)$ 取[质量稿 (1)](mass.md)的定义，特别 $w=0$ 处 $\tau=\infty$。令 $d\pi(\omega,x)=p_\omega(dx)d\rho(\omega)$。对任意有界连续 $F:[0,\infty]\times\mathbb R\to\mathbb C$，有

$$
 \boxed{\begin{aligned}
   \lim_{v\to\infty}
      \langle D_v K_v(g),F(M/v,T_v)D_v K_v(g)\rangle
       &=\int F(\tau(x),x)\|B_g(\omega,x)\|^2\,d\pi(\omega,x),\\
   \lim_{v\to\infty}
      \langle D_v u_v(g),F(M/v,-T_v)D_v u_v(g)\rangle
       &=\int F(\tau(x),x)\|B_g(\omega,x)\|^2\,d\pi(\omega,x).
 \end{aligned}}                                                       \tag{1}
$$

**两式均无需平均。** 对实 $F$ 可取实极化得到不同实窗间配对的实部。若 $F(\infty,x)=0$，则任意两槽不同的复窗间完整配对也成立。无 $D_v$ 的版本在右边加因子 $w(x)$ 即可，因 $w=1/(1+\tau^2)$。在 $0<\tau<\infty$ 上，第一行中 $j/v$ 的相应读数为 $x/(2\sqrt{w(1-w)})$，第二行取反号。此换元只在比值的正紧带上使用。

还有图范数中的变频式。对每个实 $s=s_v=o(\sqrt v)$，

$$
     \boxed{\quad
       \|D_v(e^{is T_v}K_v(g)-K_{v+s}(g))\|\longrightarrow0 .
       \quad}                                                        \tag{2}
$$

以下先证明 (2)，再由此证明 (1)。所有有界的连续函数演算均对强交换谱取，并不要求 $B_g$ 在质量域内。

## 移频的图估计

暂略去 $g$。由[能量极限 (1)、(3)](../light/energy.md)，$|s|\le v/2$ 时

$$
 \begin{split}
     \|D_v u_v\|+\|D_v K_v\|&\le C_g,\\
     \|D_v(u_{v+s}-u_v)\|
                         &\le C_g |s|v^{-1/2},\\
     \|D_v(K_{v+s}-\mathscr R(v+s)\mathscr R(v)K_v)\|
                         &\le C_g(1+|s|)v^{-1/2}.                   \tag{3}
 \end{split}
$$

第二行用该稿 (3) 先乘 $(v+s)^2/v$，另一项用 $|(1+s/v)^2-1|\lesssim |s|/v$。第三行用 $D_v,D_{v+s}$ 的图范数一致可比，及换轴酉与质量强交换。

还需

$$
     \lim_{\delta\downarrow0}\limsup_{v\to\infty}
       \sup_{|s|\le\delta}\|D_v(K_{v+s}-K_v)\|=0 .                   \tag{4}
$$

对 $L_v H$ 先取 $H(x)=e^{-iqx}h$，$h\in\operatorname{Dom}M^2$。移频差在 $h$ 上用剖面 $f(x)=e^{i(v-q)x}(e^{isx}-1)$。普通范数由 $\langle h,G(|e^{isx}-1|^2)h\rangle^{1/2}$ 上盖。对实虚部分分别用[质量稿 (2)](mass.md)，得

$$
    v^{-2}\|M G(f)h\|^2
     \le C v^{-2}\big(\|M^2h\|\|h\|+\langle h,G(|f'|^2)h\rangle\big).
$$

而 $|f'(x)|\le (v+|q|)\min(2,\delta |x|)+\delta$。支配收敛即得 (4)。对一般 $h\in\operatorname{Dom}M$ 先按图逼近，因[等距稿 (2) 前后的乘子界](../light/isometry.md#先证一般能量平均)给

$$
     \|D_v L_{v+s}(e^{-iqx}h)\|
                 \le C(1+|q|)(\|h\|+\|Mh\|)
                       \quad(v\ge2,\ |s|\le1).
$$

故可按该页 (2) 的可积权对 $q$ 取任意叠加。对 $B_g$ 中的奇异项用[等距稿的近似](../light/isometry.md#作用于奇异的-b_g)即得 (4)，因为 $h_0(x)Z_r$ 中 $h_0$ 离零紧支，$r=0,1,-1$，近似误差在所有 $|v+s|\ge1$ 的相应图范数中一致趋零。每枚近似都适用前面的叠加估计。

## 不截自旋的相位替换

按自旋的约定，

$$
 \begin{aligned}
    \mathscr R(v+s)\mathscr R(v)
      &=\exp\big(i T_v\,l_v(s,M)\big),\\
    l_v(s,m)&=\int_0^s\frac{v^2+m^2}{(v+t)^2+m^2}\,dt .
 \end{aligned}
$$

在 $|s|\le v/2$，$l_v'$ 一致有正下界和有限上界，$|l_v''|\le C/v$，$|l_v-s|\le C s^2/v$，对所有 $m$ 同时成立。由 (3)、(4)，$T_v$ 在向量 $D_v K_v$ 上的谱测度紧，即

$$
       \lim_{L\to\infty}\limsup_{v\to\infty}
          \|\mathbf1_{\{|T_v|>L\}}D_v K_v\|=0 .                    \tag{5}
$$

具体将 $\|(e^{iT_v l_v(s,M)}-1)D_v K_v\|^2$ 在 $|s|\le\delta$ 上平均。对 $v\ge 2\delta$，实频率 $t\ne0$ 下 $e^{it l_v(s,m)}$ 的平均模由一次分部积分至多 $C/(\delta|t|)$。故 $|t|>2C/\delta$ 时平方差平均至少一。先取 $v$ 上极限再令 $\delta\downarrow0$ 即得 (5)。因此 $s=o(\sqrt v)$ 时可将 $l_v$ 换成 $s$，先用 (5) 去掉大自旋比的尾，其余相位误差至多 $C Ls^2/v$。再用 (3)，得到 (2)。

对实或复光滑紧支 $\chi$，以 Fourier 反演积分 (2) 给

$$
       \|\chi(T_v)D_v K_v(g)
                       -D_v L_v(\chi(x)B_g)\|\longrightarrow0 .     \tag{6}
$$

这里 $K_t=L_t B_g$ 对所有实 $t$ 有定义。对 $|t|\ge1$ 用等距稿的图上盖。对 $|t|\le1$ 由该稿的同样分解，奇异项只用有界频带内的剖面一阶导数上界，得 $\|(1+M^2)^{1/2}K_t\|\le C_g$。故 $v\ge1$ 时 $\|D_v K_{v+s}\|\le C_g(1+|s|)$，对 $\chi$ 的 Fourier 系数可积。图积分合法，底空间的值由 $L_v$ 的压缩性给出。这证明 (6)，不需将 $\chi(T_v)$ 当成共同位置乘子。

## 有限质量比

若 $F(t,x)=\phi(t)\chi(x)$，$\phi$ 连续紧支，$\chi$ 如上，第一行 (1) 由 (6) 与[质量稿 (7)](mass.md)的证明立即得到。确实 $\chi B_g$ 是任意允许的膨胀空间向量，直接在该稿 (1) 取 $(1+t^2)\phi(t)$ 即可。第二行用 (3) 中的换轴及 $\mathscr R(v)T_v\mathscr R(v)=-T_v$。同一论证对两个复窗的配对成立。

## 窄窗平均

取实 $\chi,g$，只需证明 (1) 第一行的 $F(t,x)=\chi(x)$。令 $H=H(V)\to\infty$ 且 $H=o(\sqrt V)$。在 $[V,V+H]$ 上取均值 $\operatorname{Av}_V^+$，加上负向反射并归一后记为 $\operatorname{Av}_V$。则对[等距稿 (2)](../light/isometry.md)所用的常规向量 $P(x)$，

$$
     \lim_{V\to\infty}
        \operatorname{Av}_V\|D_{|v|} L_v P\|^2
                    =\int\|P(\omega,x)\|^2\,d\pi(\omega,x).          \tag{7}
$$

这一点只需复核平均变化。对两枚固定 Fourier 参数 $p,q$，反射平移 $v\mapsto p+q-v$ 将对称平均窗改变的相对长度至多 $C|p+q|/H$，在共同部分上能量权 $v^{-2}$ 的相对变化 $O_{p,q}(V^{-1})$。由于被积的相应图配对一致有界，故对称平均后可代入该稿的两项互换。随后二重对易子给 $\langle h,A_{p-q}k\rangle$，其余项趋零。对 $p,q$ 使用变换前两项各自的 $(1+|p|)(1+|q|)$ 图上盖作支配，不需在所有参数上统一相对误差。得 (7)。

可在 (7) 同时取 $P=B_g,\chi B_g$ 和两者的实线性组合。常规部分乘 $\chi$ 只多一份有一次矩的 Fourier 权。奇异项乘 $\chi$ 后仍用同一图近似。故实极化给两项的实交叉极限。由实结构将 $v$ 反射到 $-v$ 得相同实部，可把平均换成 $\operatorname{Av}_V^+$。配合 (6) 即有

$$
      \lim_{V\to\infty}\operatorname{Av}_V^+
          \langle D_v K_v,\chi(T_v)D_v K_v\rangle
                           =\int\chi(x)\|B_g\|^2\,d\pi .             \tag{8}
$$

## 去平均

(8) 中的被积量等于 $\langle D_v u_v,\chi(-T_v)D_v u_v\rangle+O_g(\|\chi\|_\infty v^{-1/2})$。当 $V\le v\le V+H$，由 (3) 及 $D_v/D_V=1+O(H/V)$ 的一致上盖，$D_v u_v$ 与 $D_V u_V$ 的范数差趋零。同时 $T_v$ 与 $T_V$ 仅差一个正的谱乘子因子 $(V^2+M^2)/(v^2+M^2)=1+O(H/V)$。由紧支及一致连续性，$\|\chi(-T_v)-\chi(-T_V)\|\to0$。因此 (8) 也成立于单点 $v=V$。对常数 $\chi=1$ 同样成立，或用[等距稿 (1)、(4)](../light/isometry.md)的模糊极限直接得到。

对一般 $F$，由 (5) 及极限侧的有限测度，先将第二变量截到紧集。对其余部分先减去 $F(\infty,x)$，再按第一变量截到有限区间。两个变量的连续紧支函数可由前述乘积一致逼近。由此得 (1) 和所述极化范围。尚未从联合读数推出原子质量或无原子质量必为零。
