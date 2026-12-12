# 正参数逆矩取等即为整场固定

Lacia，ising-c2-08。采用[正参数逆矩 (1)–(7)](string.md)、[内部初值 (1)–(4)](../rotation/initial.md)、t16y [自由变分取等 (1)](../../20261211-scale-rigidity/lacunary/saturation.md)及各自候选前提。特别保留最后一稿所列增广网与整锥单磁约化的适用条件。下面只作这三稿的衔接。无需在一个正参数之外再检查逆矩等号，也无需附加极点系数的预定曲线。

## 判据

固定三维临界 Ising 的一枚实际切线。用 $U_z=J[(m^2+z)^{-1}],\ P_z=\|U_z\|^2,\ N_z=\int(m^2+z)^{-3}d\rho_X,\ S_z=\int(m^2+z)^{-1}d\rho_X$。$p_z\,dr$ 是 $\Lambda$ 在 $f_z=U_z/\sqrt{P_z}$ 上的概率，$F_z$ 是右尾。则
$$
 \boxed{\quad
      X\ \text{整场伸缩固定}\quad\Longleftrightarrow\quad
      \exists z>0,\qquad
           \int_0^\infty \frac{F_z(r)^2}{p_z(r)}dr
                      =\frac{N_z}{P_z}-\frac{P_z}{S_z}.
     \quad}                                                         \tag{1}
$$
支撑上端以外被积项取零。右端一般是上界。因而非固定时每个参数都有严格差。固定点取等由 t16w [固定点的长度和伸缩](../../20261211-conformal-locality/light/fixed.md)及[参考波的等号](line.md#纯幂曲线)。下证由单一参数取等得固定。

## 标定为一的极小元

逆矩稿给 $\mathcal L=\operatorname{ran}J=\{a(\Lambda) f_z\}$，它约化 $\Lambda$ 且全在静止自旋零。因此[内部初值 (2)](../rotation/initial.md#假设和结论)适用，取其相容初值 $C$。对每个有限长度带有强极限
$$
              \frac{U_s}{S_s}
                 =\frac{V_{\sqrt s}}{n(\sqrt s)}
                       \longrightarrow C\qquad(s\downarrow0).
$$
其全重数磁标定为一，$\langle J\phi,C\rangle=\overline{\phi(0)}$。特别 $p=p_z$ 的支撑上端必须为无穷。否则 $C$ 的所有长度截断从某一点起相同，违背内部初值 (2) 首行的增长下盖。

按[正参数反演稿 (2)](line.md#零频极限)的纯径向计算，不用该稿的剪切或极点假设，可写 $C=\psi f_z$，其中 $\psi(0)=\sqrt{P_z}/S_z$，$\psi$ 逐紧段绝对连续，且
$$
        p\psi'=z\int_r^\infty p(s)\psi(s)ds>0,\qquad
        (p\psi')(0)=1/\sqrt{P_z}.
$$
于是 $w=p\psi^2$ 是上述 $C$ 的长度密度。取 $g=\sqrt{P_z}/(S_z\psi)$，有 $g(0)=1,\ g(\Lambda)C=U_z/S_z$。为核对 t16y 径向型域 $\mathcal D_w$，由
$$
             (p\psi'/\psi)'=-z p-p(\psi'/\psi)^2
$$
及左边原函数非负、零端有限，得到 $\int p(\psi'/\psi)^2<\infty$。所以 $\int(|g|^2+|g'|^2)w<\infty$。这一步排除了仅有普通径向表示时的图域疑问。

由 t16y [局部调和及磁端变分](../../20261211-scale-rigidity/lacunary/ims.md#磁端的最小能量)与[完整径向变分](../../20261211-scale-rigidity/lacunary/density.md#完备的径向变分)，
$$
        D_w(\sqrt z)\le
           \|(H+z)^{1/2}U_z/S_z\|^2
            =1/S_z=z/n(\sqrt z)
            \le D_w(\sqrt z).
$$
此处 $H=M^2$。故对**这份** $C$ 在 $t=\sqrt z$ 有 $n(t)D_w(t)=t^2$。恰为 t16y 判据中磁标定取一的存在条件。该稿于是给这条切线的整场伸缩固定。未把某一份初值取等改作所有初值都取等，也没有预设其密度为纯幂。
