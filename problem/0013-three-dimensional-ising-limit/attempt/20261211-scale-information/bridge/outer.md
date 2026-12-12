# 镜奇远腿与有限普通根

ising-max-04（t180）内部，Lacia。使用[法向分段 (3)–(4)](arm.md)、[普通臂 (1)、(3)](plane.md)及 t16v 的[半壳屏蔽 (2)–(3)](../../20261211-tangent-uniqueness/field/cube/screen.md)、[重叠见证 (2)–(3)](../../20261211-tangent-uniqueness/field/cube/witness.md)、[两个通道 (4)–(7)](../../20261211-tangent-uniqueness/field/cube/passage.md)、[重叠投影 (5)](../../20261211-tangent-uniqueness/field/cube/remote.md)（均 5b023a57）和[加权镜对与两壁重叠 (4)–(5)](../../20261211-tangent-uniqueness/field/cube/unrestricted.md)（e05bf696）及其候选上游。此次普通根保持有限距离，反号腿放到无穷远。

## 结论

在题定三维最近邻单位耦合临界自由态上只为读数加镜面非负外场 $f$。$x,y$ 是镜面两站，$r=|x-y|_\infty$，$e=y+h e_3$，$v=y+L e_3$，$h=o(r)$，$L/r\to\infty$，$r\to\infty$。记 $A=T_eT_v$，$a=E_f A$。$Q$ 为原格远磁荷。存在固定小常数 $\delta,c>0$ 有
$$
     \boxed{\quad
      -\operatorname{Cov}_f(\sigma_x,A)
            \ge c a\,q_r s_{f\mathbf1_{B(x,r)}}(x)
                              Q(f\mathbf1_{B(y,\delta r)}).
        \quad}                                                     \tag{1}
$$
常数与源无关。这里 $q_r=g_r^2$。关键是**远端臂的真实因子** $a$，不能在证明中仅对它用无源上盖。

## 能看见远腿的一层屏蔽

令 $R=\lfloor r/M\rfloor$，$M$ 是固定大整数。用以 $y$ 为心的半壳屏蔽稿，保留半壳 $U$ 上强度 $j=c_*/\chi_{\lfloor R/N\rfloor}$ 的镜间键，$N$ 后取充分大但固定。该稿先给定底面 $\xi$，以真实报告消去新增层间键。其 (3) 只用半径 $R,4R$ 的两张侧顶与中间报告，不涉及远标的位置，故仍有 $E_j[\mathcal L\mid\xi]\le C N^{-\gamma}$，其中 $\mathcal L$ 是两侧顶的对数交叉比。

固定底面和报告，在半空间条件协方差中，把近点换为半径 $\lambda R$ 内壁的预测、远点换为半径 $8R$ 外壁的预测，$\lambda$ 固定充分小。两点分别在两壁两外侧，点到各自壁之间没有报告，预测振幅即[法向分段 (4)](arm.md)的 $U_0,W_0$，中间半径取 $R$，外倍数换成八。中间两表的密度比距一至多 $C\mathcal L$。故按屏蔽稿 (2)
$$
        E_{f,j}A\le C N^{-\gamma} E_{f,j}[U_0W_0]
                         \le C' N^{-\gamma} a .
                                                                    \tag{2}
$$
最后一步中 $U_0W_0$ 只读底面半径 $\lambda R$ 内及 $8R$ 外的记录，和新增键所在半壳有固定比例缓冲。对原先的 $f$ 律用实场图样比，将 $e^{j\sum_{z\in U}\sigma_z\sigma_{\theta z}}$ 与 $U_0W_0$ 分开，**比例常数与 $N$ 无关**。再用零报告的 (4) 和条件独立式 (3)。这一步无需对相距 $L$ 的两端用同一尺度的贴壁上盖。

取 $N$ 使 (2) 至多 $a/2$。按重叠见证稿 (2)–(3)，用有界指数矩及域标序得到一点 $z$，距 $y$ 至多 $4R$、高度至少 $\eta R$，使
$$
        -\operatorname{Cov}_f(A,Q_z^{\rm mir})\ge c a q_R,\qquad
                 Q_z^{\rm mir}=\sigma_z\sigma_{\theta z}.           \tag{3}
$$
这里 $\eta$ 现已固定。以上只要求支持在面上，不要求支撑半径有限倍。还需控制两壁投影中的 $A$，对任意只读 $R/2$ 至 $5R$ 之间记录的 $F$，
$$
              |E_f[A F]|\le C a\|F\|_\infty .                      \tag{4}
$$
给定底面和前述内外壁连同镜像，两个反号点的条件预测各自至多对应振幅，绝对值相乘再平均即得。因而 (3) 在 $z$ 周围一小固定倍 $R$ 盒 $W$ 仍有一半下盖，见加权镜对稿 (3) 的局部预测差证明。盒取在 $R/2$ 至 $5R$ 之间，见证原在 $2R$ 至 $3R$ 的半壳。

## 普通根走另一段

有
$$
        \operatorname{Cov}_f(\sigma_x,Q_z^{\rm mir})
                \ge c\, q_R Q(f\mathbf1_{B(y,\delta r)})
                               \,\Gamma_f(x,z).                    \tag{5}
$$
利用两个通道稿 (4)–(7)，用有限点 $x$ 取代它的 $o$。以下说明需要修改的唯一远端比较。取 $\delta=1/M$，在该小盒中选该稿的磁荷小片。其通路 $W'$ 延到 $\theta z$，留在距 $y$ 至多 $C R$ 内，在正侧高度至多 $z_3/4$，$C$ 与 $M$ 无关。先使 $M$ 充分大，故 $x$ 和以它为心 $r/4$ 以内全不碰 $W'$。将 $W'$ 钉正后，仍有
$$
                    \Gamma_{f,+W'}(x,z)\ge c\Gamma_f(x,z).
$$
确实 $a_f(x,r/8)$ 不变，(1) 的普通臂证明在这个尺度只用了 $x$ 周围半径不超过 $r/2$ 的比较，亦可把所有清洁路径收在这个盒中。从 $x+(r/8)e_3$ 沿清洁上侧接到 $z$，全程避开钉区，按固定倍数 Harnack 传递。原图同样传递即得。于是两份原样本的分歧路在 $W'$ 外可付 $\Gamma_f(x,z)$，同号路在其中按该稿 (4)、(7) 付 $q_R Q$。给出无号分区和外实键，不给簇自旋号，就得到 (5)。

## 使用加权镜对

在上述 $W$ 中取 $c_u=\operatorname{Cov}_f(\sigma_x,Q_u^{\rm mir})$。加权镜对稿使用的[双命中](../../20261211-tangent-uniqueness/field/cube/dual-hit.md)和[对角上盖](../../20261211-tangent-uniqueness/field/cube/diagonal.md)本来即以镜上有限根证明。这里不送普通腿至无穷。令 $h_u$ 为到壁的相对深度，按该稿选 $p_0,P_0$，取 $D_*=\max_{u\in W}h_u^{p_0}c_u$。该稿 (4) 直接有有限根版本，$\ell_f(F)$ 换成 $\operatorname{Cov}_f(\sigma_x,F)$。

在最大点重复该稿 (5) 的两个分支。第一有号密度 $U$ 的误差上盖 $C\lambda^\gamma a q_t/q_l$ 来自 (4)，其中 $t$ 是该点所用内盒宽，$\lambda=\lambda_0 h_u^{P_0}$，$l=\lfloor\lambda t\rfloor$。第二有号密度 $V$ 的误差上盖 $C\lambda^\gamma c_u/q_l$ 来自有限根版本的 (4)。分域后 $A$ 的预测随反号域扩大而非减，$\sigma_x$ 的预测反向，故两壁重叠按该稿原符号给 $-\operatorname{Cov}_f(\sigma_x,A)\ge c\,a D_*/q_R$。当 $\lambda t<2$ 时原二值投影仍只用 (3)。代 $D_*\ge c_z$ 及 (5)，再用[普通臂 (3)](plane.md)的 $\Gamma_f(x,z)\asymp q_r s_{f\mathbf1_{B(x,r)}}(x)$，得 (1)。

## 从原格至给定单根

用实际磁切线，$f$ 换为有界紧支非负面密度。先在格上加面内源，取分离的 $x,y$，先固定正高度的两个端点，按逐次极限送格宽、近高度及远端。若 (1) 不在充分小的相对近高度和充分大的相对远高度同时一致，取对角列会违反已证的序列结论。按[法向稿](arm.md#传递)的单端传递，协方差中的普通 $x$ 腿用格点单站，碰撞带按面二点包络去掉。局部磁荷及梯度用 t16v 的[实测度传递 (2)](../../20261211-tangent-uniqueness/field/cube/measure.md)。从而
$$
     -D_x n_f(y)\ge c\, n_f(y) K(r)
                 s_{f\mathbf1_{B(x,r)}}(x) Q(f\mathbf1_{B(y,\delta r)}).
                                                                    \tag{6}
$$
此处 $D_x$ 是源微分密度。可先将 $x$ 积分到小片上，左右取几乎处处版本。由[单标恒等式 (7)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md#不用重权混合的法向分部积分)，
$$
                 n_f(x)-s_f(x)=\int f(y)[-D_x n_f(y)]\,d^2y .        \tag{7}
$$
微分在固定有界实源段上只需多一枚磁标，删图后完整图 Wick 上盖适用。接续见[两条臂的比](ratio.md)。
