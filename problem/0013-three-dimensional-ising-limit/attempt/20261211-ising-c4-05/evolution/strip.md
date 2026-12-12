# 把线段检验移到正高度并只保留两端

**ising-c4-05 子研究，Lacia 的条件证明。** 接 t13t 的[窄条检验 (1)–(3)](../../20261211-conformal-locality/shellflux/strip.md)、[真面线段公式](../../20261211-conformal-locality/shellflux/segment.md)、[单条切线 (1)](../../20261211-conformal-locality/light/single.md)、06 的[横距展开 (6)](../../20261211-c4-06-exterior-response/filter/segment.md)，并用本端[平方标定 (1)](../energy/square.md)、[相对梯度 (1)](../energy/rank.md)、[逆波 (1)–(3)](defect.md)。所有输入保留候选状态。

固定一条实际切线，$g(s)^2=K(s)$ 为径向磁二点，$1/2<\alpha\le\beta<3/4$ 是滑动幂。$A$ 是真实平面正能量，$P_t=e^{-tA}$，$D$ 是平面梯度，$\mathscr E=L^2(\pi(d\xi)M_\xi(dx))$，$\|Du\|_{\mathscr E}=\|A^{1/2}u\|_2$。下列配对按实双线性再复线性延拓。$q_t$ 是迹的逆质量波。

取沿第一坐标从左至右的三个小矩形 $I_-,I_0,I_+$，第一坐标投影两两隔正距。取紧支光滑实窗 $\chi(x),a(y,z)$，分别支在 $I_0,I_-\times I_+$。$b$ 为光滑紧支实偶概率窗，$C(v)=\int b(u)e^{iuv}du$ 在 $[0,1]$ 上严格正。令
$$
 \begin{aligned}
   f_N(x)&=\chi(x)e^{iNx_2},&
   H_N(y,z)&=a(y,z)e^{-iNy_2}b(N(z_2-y_2)),\\
   G_N&=(\xi\otimes\xi)(H_N),& t&=c/N,\qquad 0<c<\infty .
 \end{aligned}
$$
左右端的固定开邻域 $O_-,O_+$ 取有界且两两分离，离中间矩形也有正距。可把各窗支撑取得相对间隔任意小。记 $O=O_-\cup O_+$，$d\mu=\pi(d\xi)M_\xi(dx)$。

## 结论

对任意这样的窗和 $c$，
$$
 \boxed{\begin{aligned}
   -2N\!\int_{x\in O} Dq_t(f_N) D P_tG_N\,d\mu
      &\longrightarrow e^{-2c}\mathcal L(\chi,a,b),\\
 \mathcal L(\chi,a,b)
      &=\left\langle\Lambda_a(r,\ell),\
          C(\ell/r)\int a(y,y+r e_1)\chi(y+\ell e_1)\,d^2y\right\rangle .
 \end{aligned}}                                                     \tag{1}
$$
$\Lambda_a$ 沿用 06 端记号，其下标是接触参数，与窗 $a(y,z)$ 无关。另有
$$
 \boxed{\quad
 \|{\bf1}_{O^c}D P_t G_N\|_{\mathscr E}\le C_c\,t^{3-2\beta},\quad
 \|D P_t G_N\|_{\mathscr E}\le C_c\,t^{2-2\beta},\quad
 \|Dq_t(f_N)\|_{\mathscr E}\le C_c\,t^{-1/2}.
 \quad}                                                            \tag{2}
$$
故若有内段缺陷，存在三枚小矩形和窗使得对任意上述固定开邻域、每个固定 $c>0$，
$$
 \boxed{\qquad
       \|{\bf1}_O Dq_{c/N}(f_N)\|_{\mathscr E}
                      \ge c_* N^{1-2\beta}\quad(N\ge N_*).
       \qquad}                                                      \tag{3}
$$
$c_*,N_*$ 允许依赖所选参数。若在每条实际切线、每个这样的几何上，至少某个 $c>0$ 及某个趋于无穷的子列使 (3) 左端为 $o(N^{1-2\beta})$，则由 t13t [选择稿 (1)](../../20261211-conformal-locality/light/selection.md)的其余输入推出完整 Comparator C。指数 $1-2\beta$ **为负**，远端梯度的常数上盖还不够。

## 正高度读出线段

先在 (1) 去掉 $O$ 的限制。由 $q_{s+t}=P_s q_t$ 与梯度极化，
$$
       -\int Dq_t(f_N)D P_tG_N\,d\mu
          = E[(\partial_h q_h)(f_N) G_N]\big|_{h=2t}.
$$
固定 $N$ 两磁窗可按张量逼近，正高度的核在该几何上光滑。用真面线段稿的坐标
$$
     z=y+r e,\quad x=y+\ell e+u J e,\quad
     s=Nr(e\cdot e_2),\quad e\cdot e_1>0
$$
其中 $J e_1=e_2$。$N r\,de=ds/(e\cdot e_1)$，相位为
$$
           \exp(i s\ell/r)\exp(i N u (e\cdot e_1)).
$$
$b(s)$ 使 $s$ 有界，$r$ 在正紧段，$u$ 在固定紧段。对 $r,\ell$ 的每个固定有限阶导数，第二因子均有一致上盖，因为 $e\cdot e_1=(1-s^2/(N^2 r^2))^{1/2}$ 的各正阶导数是 $O(N^{-2})$。在小 $|u|$ 的固定邻域中只用内段紧集。06 稿的横距展开给
$$
 \partial_h q_{\sqrt{u^2+h^2}}(-\ell,r-\ell)
    =\frac{h}{u^2+h^2}\frac{\Lambda_a(r,\ell)}{2\pi}
                                    +O\big(h(u^2+h^2)^{-\beta}\big).
$$
这里左边是两磁点配对核的记号，误差按 $r,\ell$ 测试。由刚才的导数上盖，积分误差为 $O(h^{2-2\beta})$。离开小 $|u|$ 邻域时核在平面反射下光滑偶，故一阶导数为 $O(h)$，所有相位的模为一即可。主项令 $u=h v$，在任意固定有限阶测试拓扑下用 $C/(1+v^2)$ 支配，先对有界 $v$ 取极限再去尾。极限的横向积分为
$$
      \frac1\pi\int_{\mathbb R}\frac{e^{2icv}}{1+v^2}\,dv=e^{-2c}.
$$
$s$ 积分给 $C(\ell/r)$，其余光滑窗取 $e=e_1,u=0$。这证明不限制位置的 (1)，无需对固定 $f$ 的真面导数强极限要求频率一致性。

## 两端以外的条件响应

用[半盒振幅二次标定](../second.md)、[贴壁比较](../wall.md)、[正高度点壳](../../20261211-conformal-locality/local/point.md)、[分离组相对上盖](../../20261211-tangent-uniqueness/fk/mixing.md)。与 t16x 的[偏移 (2)](../../20261211-ising-kac-fold/generator/offset.md)同样在原格先作振幅比较，再对保留下来的条件协方差传递。以下写出不要求条件密度极限的证明。

对 $x\notin O$，取 $R=1+|x|$，在 $x$ 取半宽 $\epsilon R$ 的半盒，$\epsilon$ 固定且充分小。另在左右端分别取固定半盒，底片 $B_\pm$ 包含相应磁窗水平支撑且有正余量，三盒互隔。可先把 $a$ 分成有限个小片，故总能满足此条件。记 $A_l^x$ 为半径 $l/16$、中心 $(x,l/2)$、除以 $g(l)$ 的标准正磁窗，$l\ll t$。记 $Y_y=X(y,t)$，$Z_z=X(z,t)$。在原格上先用宽 $\delta t$ 的正概率磁窗，$0<\delta<1/16$。给定整张底面和三盒各自的侧顶壁，三份内预测条件独立。$A_l^x$ 的预测在侧顶壁上的振幅记为 $U_x$，另两份记为 $V_y,V_z$，均只依赖自己的底片。按磁单位，
$$
       E U_x^2\le C(l/R)^3,\qquad
       E V_y^2+E V_z^2\le C t^3 g(t)^2.                             \tag{4}
$$
上盖按先固定几何再传格极限的上极限理解。第一项换 $R$ 作单位。后两项的点与同一位置标准窗用清洁内盒 Harnack 比较，故常数对 $\delta$ 一致。

令 $\bar Y_y=E[Y_y\mid\xi_{B_-}]$，$\bar Z_z=E[Z_z\mid\xi_{B_+}]$。各侧顶预测与对应的这份局部预测之差绝对值至多 $V_y,V_z$，因局部预测也是在同一底片下对壁取平均。记
$$
       W_z=\int H_N(y,z)\bar Y_y\,d^2y,\qquad
       W'_y=\int H_N(y,z)\bar Z_z\,d^2z .
$$
则
$$
        \sup_z\|W_z\|_2+\sup_y\|W'_y\|_2\le C_c t^{3/2-\beta}.       \tag{5}
$$
确实条件期望收缩后用磁二点。对一条长 $O(1)$、宽 $O(t)$ 的条带 $B$，
$$
       \int_B\int_B |u-v|^{-2\beta}\,d^2u\,d^2v
                           \le C t^{3-2\beta}.
$$
固定第一点，距它小于 $t$ 的积分为 $O(t^{2-2\beta})$，较远的为 $O(t\int_t^1 r^{-2\beta}dr)$，最后乘面积。窄正磁窗只需对固定平移后的条带分别使用此式，再以 Minkowski 叠加。在原格上也可先逐个窗收缩后传二点极限，不需局部预测自身的传递。

把 $Y_y,Z_z$ 的侧顶预测各写为局部预测加余项，在条件协方差中把第一盒的侧顶预测减去其最小值。常数乘积项消失。于是
$$
 \left|\Gamma_\xi\!\left(A_l^x,\iint H_N(y,z)Y_y Z_z\,d^2y\,d^2z\right)\right|
 \le C U_x\left(\int V_z|W_z|\,d^2z+
          \int V_y |W'_y|\,d^2y+\iint |H_N|V_yV_z\,d^2y\,d^2z\right).
                                                                    \tag{6}
$$
第一项先对 $y$ 积分，因为另一个侧顶余项只依赖 $z$ 及自己的盒。第二项同理。每项作二次范数的 Minkowski 估计时，三因子各只读自己的底片，故可用相对上盖分开。该上盖关于 $R$ 一致，远处先分开两端的固定并和 $x$ 端，再分左右。由 (4)–(5) 及 $\iint |H_N|\le C_c t$，(6) 的二次范数至多
$$
             C_c(l/R)^{3/2}\big[t^{3-\beta}g(t)
                                    + t^4 g(t)^2\big]
                  \le C_c(l/R)^{3/2}t^{3-2\beta}.                 \tag{7}
$$
此处在 $|W_z|$ 内先把有号读数求和。若把磁点逐个以上确界替换，会损失所需的幂。

具体传递时，(6) 左边只含给定真面的预测及其乘积，可在固定 $l,t,N,\delta$ 传格极限，用整面强收敛及 Wick 矩，光滑权先按有限张量或同一格上的位置积分处理。(5) 对每条带的原格上界在 $\delta,t$ 固定后可用光滑窗二点极限，所需参数在紧集，平移模由窗导数控制。(4) 在各端分别换回真实条件协方差时已先分开三组。固定几何和 $\delta$ 时有一致的有限上盖，故对位置积分也可取上极限。送 $\delta\downarrow0$ 由分离点壳收敛，保留 (7)。正高度时两枚磁点各有分离的有界壳代表，所积预测即 $P_tG_N$。乘 $d_2(l)\asymp l^{-3}$ 取平方极限，由单点能量标定得
$$
 E[|D_x P_tG_N|^2 M(dx)]
                \le C_c(1+|x|)^{-3} t^{6-4\beta}\,d^2x
                          \qquad (x\notin O).
$$
这里可逐个固定 $x$ 取协方差平方极限得到密度，再积分。尾部可积，得 (2) 首式。

## 检验的范围

(2) 次式来自 $\|A^{1/2}P_t\|\le C t^{-1/2}$ 及 t13t 窄条稿的 $\|G_N\|_2\le C N^{2\beta-5/2}$。末式由逆波的质量谱上盖 $\rho_0([0,L])\le C L$ 及 $\|f_N\|_2=\|\chi\|_2$。故在 (1) 去掉 $O^c$ 的代价至多 $C_c t^{3/2-2\beta}=o(1)$，严格用到 $\beta<3/4$。若有内段缺陷，按窄条稿选窗使 $\mathcal L\ne0$，从 (2) 次式即得 (3)。

这把[穿孔真面稿](hole.md)中的外权问题缩到两个正高度磁腿的梯度。它只需排除内段缺陷，不声称这两种检验逐条等价。尚未在真实模型中得到 (3) 所需的反向小量。
