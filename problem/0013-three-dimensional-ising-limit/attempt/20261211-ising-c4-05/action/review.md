# 平方根实现与双法向配对的复核

**ising-05，局部已复核。** 本页按 [root](../information/root.md) 与 [pair](../information/pair.md) 列出的输入检查推导。未重审依赖原稿的更早前提。沿用两稿记号。

## 外部实现

给定 $o$，令 $\nu_o=\pi(db\mid o)$、$p_b=\pi(b\mid a,o)$。格上每个有限的 $b$ 都有正概率。由上下侧的独立镜像，
$$
 D(S)\sqrt{r'/r}
  = E_{K_\xi}(e^\Delta\mid S)e^{E_0/2}
       \sqrt{\nu_o(b)/\nu_o(b')}.
$$
$S$ 分隔内盒与改动区，右边不依赖 $a$。两个有界因子须在左边逐项估，两份 $K|_S$ 的密度之比由给定 $a,o$ 后 $S,B$ 的相对表给出。若使用有限多个小盒，可依次给出先前的小盒记录，再应用同一共同实场界。取 $F$ 的支持严格在 $S$ 内，给定 $S$ 后两律预测相同，故
$$
 u_{J F}=r^{-1/2}\int\sqrt{r'}\,u_F'\,d\nu_o
          = r^{-1/2}\Pi(r^{-1/2}u_F).
$$
条件密度的分母 $d\pi(da\mid e,c)/d\pi(da\mid e)$ 用[投影稿 (3)–(4)](../../20261211-tangent-uniqueness/fk/projection.md)四核式，外组从 $(e_2,b,c)$ 换为 $(e_2,c)$，圈带和远组距离界不变。上下盖使商和平方根在各有限阶空间强收敛。对 $J_{\rm lat}$ 只需弱极限，固定报告后可用有限坐标逼近内端。正侧与立方外域的交用[片迹的第一条条件表](../../20261211-tangent-uniqueness/fk/subplane.md)处理，由给定 $P\setminus D$ 后 $D$ 与 $C_-$ 的等价条件律去掉负侧记录。这一步不能单凭两种可测性取集合交。

## 法向配对

在 $f$ 的支撑处，$J$ 的逼近可全取在共同正距之外。取同一份正窗口 $H_*$。由 [oscillation (1)](../oscillation.md) 及 [square (6) 前](../energy/square.md)，
$$
 |\Gamma_\xi(A_h^x,J-J_n)|
     \le C\Gamma_\xi(A_h^x,H_*) E[|J-J_n|\mid\xi].
$$
对固定 $t>0$ 的应力壳代表可用同一比较，常数允许依赖 $t$。因此链式误差受 $C_t\|J-J_n\|_2$ 控制，所用积分上盖是 [measure (1)](../energy/measure.md) 的二阶界。只要 $u_{J_n}$ 与 $u_J$ 共同有正下界，分母的差也如此估。先固定 $t$，再令 $h\downarrow0$，无需 $C_t$ 一致。

记 $B_h=u_{A_h^x}-u_{J A_h^x}/u_J$。由上述比较及 [measure (4)](../energy/measure.md) 有 $\|B_h\|_2\lesssim h^{3/2}$。两次替换中，$L_f U(g,t)\to-C(f,g)$ 与 $\log r=-2\log u_J+\text{不读 }B\text{ 的项}$ 先给正二，$\Gamma_\xi(A_h^x,J)/u_J=-B_h$ 与 $\Gamma_\xi(A_h^x,T(g,t))\to-L_g u_{A_h^x}$ 又给正号。[profile (2)](../energy/profile.md) 对 $\nabla g$ 的守恒积分付 $O(h^{3/2}t^\kappa)$，乘 $d(h)\|B_h\|_2$ 后为 $O(t^\kappa)$。两处不读 $B$ 的项分别由 [vacuum (2)、(6)](../../20261211-ising-c4-03-even-channel/plane/vacuum.md) 消去。最后 [两端单位 (1)、(4)](../../20261211-ising-c4-03-even-channel/plane/energy.md) 中 $d(h) B_X(A_h,A_h)\to\mu_X$，正好把 $j_X$ 变为 $j_X^\circ$。所以所得核为 $+2j_X^\circ$。未见直接推导中的符号、常数或换限缺口。
