# 有限接线源的多壳磁化预算

在原三维最近邻临界零场格上，记 $B_s=[-s,s]^3\cap\mathbb Z^3$，$q(s)=G(se_1)$，$a^+_r$ 为盒边界全正时的中心磁化。固定整数 $r\ge1$，假设
$$
                          a^+_r\le K\sqrt{q(r)}.                     \tag{1}
$$
取非空 $W\subset B_r$，$m_W(x)$ 表示将 $W$ 全部钉正后的磁化。这也等于将 $W$ 接为一个自由点 $A$ 后的零场二点 $G_{\rm wire}(A,x)$。有
$$
 \boxed{\quad
 \sum_{s=2^j r,\ j\ge4}
      \frac{\max_{|x|_\infty=s}m_W(x)^2}{q(s)}\le C_K .
 \quad}                                                             \tag{2}
$$
这里盒子均以原点为心，也可平移。只有初始 $r$ 用了 (1)。以后任何壳都不需要接线臂或平方泡上界。特别地，给定 $\epsilon>0$，$2^j r$ 中至多 $C_K/\epsilon^2$ 个半径不能满足 $\sup_{\partial B_s} m_W\le\epsilon\sqrt{q(s)}$。用到的输入是[正障碍](../core/barrier.md)、[场差比较 (4)](../core/surface.md)与[原格二点比较](../../20261211-critical-magnetic-path/paper/scale.tex)。

## 远壳的任意一组弱源

取 $E_s=B_s\setminus B_{s/2}$。只在有限多个上述半径上选 $0\le t_s\le1$，置
$$
             f=\sum_s \frac{t_s}{s^3\sqrt{q(s)}}\,\mathbf1_{E_s}.
$$
用 $P(h)=\log E_0 e^{\langle h,\sigma\rangle}$，令 $H\ge0$ 支于 $W$，场强任意。先证
$$
                   P(H+f)-P(H)-P(f)\le C_K .                       \tag{3}
$$
在半径 $3r$ 上取 $F=\partial B_{3r}$。任一 $z\in F$ 处的 $H+f$ 磁化至多
$$
       m_z(H)+m_z(f)
       \le a^+_r+\sum_x G(z,x) f_x
       \le a^+_r+C\sum_s\sqrt{q(s)}
       \le C_K\sqrt{q(r)} .
$$
第一步由 GHS，第二步在 $z$ 周围半径 $r$ 盒钉正作上盖，最后用 $q(s)/q(t)\lesssim t/s$ 于 $s\ge t$。有限自由耗尽中只要包含所有这些盒，同样有效。

在这样的有限图中应用正障碍，以 $F$ 分开 $H,f$。在非负补偿 $b$ 的极小点，$\mathrm{supp}\,b\subset F$，$m_z(H+f-b)=0$ 于其支撑上，且
$$
 \begin{aligned}
 P(H+f)-P(H)-P(f)
   &\le P(H+f)-P(H+f-b)\\
   &\le \sum_{z\in F} b_z m_z(H+f).
 \end{aligned}                                                      \tag{4}
$$
由场差比较，凡 $b_z>0$ 有 $m_z(b)\le 2 m_z(H+f)\le C'_K\sqrt{q(r)}$。

取小固定数 $\theta>0$，用 $O_\theta(1)$ 个直径至多 $\ell=\lfloor\theta r\rfloor$ 的小盒覆盖 $F$。在 $r$ 充分大时，任一小盒中的任一概率权 $p$ 均满足 $p G p\ge c q(\ell)$，常数与 $\theta$ 无关。有限自由耗尽只需充分大，因固定 $r$ 后涉及有限批位置。令 $p$ 为该小盒上 $b$ 的归一化，若该盒总权至少为 $L=q(\ell)^{-1/2}$，则由 GKS、凸性及翻号
$$
        \sum_z p_z m_z(b)\ge \sum_z p_z m_z(Lp)
               \ge P(Lp)/L\ge \log(1+c/2)\sqrt{q(\ell)} .
$$
但 $q(\ell)/q(r)\gtrsim\theta^{-1}$，先取 $\theta$ 小使之矛盾。故 $\sum_z b_z\le C_K/\sqrt{q(r)}$，代入 (4) 得 (3)。对有限多个小 $r$，可直接在 $F$ 外侧删去跨面键，磁压差至多 $2\beta_c$ 乘删键数，切开后两源可加且各自的磁压不增。最后取自由耗尽，(3) 的常数独立于 $H$、壳数和最大半径。

## 二次型和壳均值

定义 $D_s(H)=(s^3\sqrt{q(s)})^{-1}\sum_{E_s}m_x(H)$。由凸性及 $P(f)\le fGf/2$，
$$
                  \sum_s t_s D_s(H)\le C_K+C\sum_s t_s^2.          \tag{5}
$$
的确，同壳与相邻壳对 $fGf$ 的费用由半径 $4s$ 的行和 $O(s^3q(s))$ 控制。相隔 $s\ge4u$ 的两壳至多贡献
$$
                C t_s t_u\sqrt{q(s)/q(u)}
                    \le C t_s t_u\sqrt{u/s},
$$
在二幂指标上可和。先单取 $t_s=1$ 得 $D_s(H)\le C'_K$。再在任意有限多个壳上取 $t_s=c_K D_s(H)$，$c_K>0$ 小到符合上限并可吸收右边二次项，即得 $\sum_s D_s(H)^2\le C''_K$。将 $W$ 上的强度同时送至无穷，此界传给 $D_s(W)=(s^3\sqrt{q(s)})^{-1}\sum_{E_s}m_W$。

## 从平均到一张完整盒面

若格反射面的法向为坐标向量或带符号的两个不同坐标向量之和，面过格点且 $W$ 全在内侧，则外侧的 $x$ 满足 $m_W(x)\le m_W(\theta x)$。可先取对该面反射对称的大自由图。每对镜像自旋固定其同号或异号类型，各取内侧自旋为代表。给定类型，异号代表在诱导图上以双倍耦合运动，同同号代表及面上自旋的交叉项抵消。没有直接跨越格面的最近邻键。异号代表只感受内侧的非负源，平均非负，故自旋差的期望非负。固定源先耗尽，再钉正，得上述比较。

给定 $|x|_\infty=s$，选带符号的坐标系使 $x_1=s$ 且 $x_2,x_3\ge0$。任取整数 $1\le l_i\le\lfloor s/16\rfloor$，依次从当前点减去
$$
            l_2(e_1+e_2),\qquad l_3(e_1+e_3),\qquad 2l_1 e_1.
$$
每步都是上述可用反射。前两步的镜面方程为 $z_1+z_i=x'_1+x'_i-l_i$，最后为 $z_1=x'_1-l_1$，$x'$ 表示步前位置，$W\subset B_r$ 始终在内侧。这些终点互异且都在 $E_s$，数目至少 $c s^3$。故 $m_W(x)\le C\sqrt{q(s)}D_s(W)$，从而 (2) 成立。
