# 真面法向能量在无穷远的首项

沿用 [有限面片](slit.md) 的 $A_r,\mathcal B$，为免与 [整面能量](../energy.md) 的格上求和记号相混，本页写 $B_X=\mathcal B$。另用 ising-c4-05 [法向正性](../../20261211-ising-c4-05/energy/normal.md) 及 [平方标定 (1)](../../20261211-ising-c4-05/energy/square.md)。以下按这些候选输入作条件推导。注意各固定 $F,G$ 的远处六次上盖已经在平方标定稿中。此处确定所有近端读数的**同一首项及严格余项**，并取临界四次矩。

## 结论

任取同一模型的实际磁切线 $X$，按轴距一二点归一。$P$ 为水平真面，$\xi$ 为面迹，$u_F=E[F\mid\xi]$，$\Gamma_\xi(F,G)$ 为给定面迹后的上半空间协方差。$F,G$ 是上确界至多一、支在半宽 $r$ 的 $Q_r$ 内、紧含于正高度的读数，允许用 $A_r$ 代替。水平距离 $R=|y|$ 本页用欧氏范数。记 $e_y(F,G)$ 为已减真空项的法向能量密度，取
$$
     \int f(y)e_y(F,G)\,d^2y=-\langle u_G,\mathcal R_3(f)u_F\rangle .
$$
有连续的径向正函数 $j_X(R)\asymp R^{-6}$，使 $r/R$ 充分小时
$$
 \boxed{\quad e_y(F,G)=j_X(R)\,B_X(F,G)
             + O\!\left(\frac{r^3}{R^6}(r/R)^\epsilon\right).\quad} \tag{1}
$$
其定义无须选择 $F,G$，
$$
 j_X(R)=\lim_{r\downarrow0}
         \frac{e_y(A_r,A_r)}{B_X(A_r,A_r)} .
$$
可取统一的 $\epsilon>0$ 与一致误差常数。用的是**两次不同的极限**。先对能量取高度趋零的标定，后在另一端令读数支撑相对于水平间距趋小。

对 $B\ge L\ge C_*r$、任意 $|w|\le1$ 的可测径向实权，
$$
 \begin{split}
 \int_{L<|y|<B} w(|y|)|y|^4 e_y(F,G)\,d^2 y
 &=2\pi B_X(F,G)\int_L^B w(t)t^6 j_X(t)\,\frac{dt}{t}\\
 &\qquad+O\big(r^3(r/L)^\epsilon\big).                             \tag{2}
 \end{split}
$$
特别，取 $w=1$，除以任一 $B_X(A_r,A_r)>0$ 对应的四次矩，所得比在 $B\to\infty$ 时趋于 $B_X(F,G)/B_X(A_r,A_r)$。若将角向部分另乘一枚积分零的有界角函数，则该四次矩在无穷远按环收敛。以上均未假设 $X$ 有伸缩律。

## 两个小端都保留相对阶

设 $A_h^y$ 是 $A_h$ 水平平移到 $y$ 后的读数。记
$$
     C_h(y;F,G)=E_\pi[\Gamma_\xi(A_h^y,F)\Gamma_\xi(A_h^y,G)] .
$$
先证 $0<h\le c R$ 时
$$
 \begin{split}
 & C_h(y;A_r,A_r)\asymp\frac{r^3h^3}{R^6},\\
 &\left| C_h(y;F,G)-
       \frac{B_X(F,G)}{B_X(A_r,A_r)} C_h(y;A_r,A_r)\right|
       \le C\frac{r^3h^3}{R^6}(r/R)^\epsilon.                      \tag{3}
 \end{split}
$$
若仅把 $A_h^y$ 当作远处有界读数，会失去 $h^3/R^3$，于是不能送 $h\downarrow0$。以下额外一次半盒预测保留这一因子。

先在原格写 $x=r/R$，取 $\ell=\lfloor c_0R\rfloor$，$c_0>0$ 充分小，$Y_i=\sigma_{z_i}/g_i$，$b=\Gamma_\xi(Y_r,Y_\ell)$，$P_2=E_\pi b^2$。另在 $y$ 处取半宽 $s=\lfloor R/16\rfloor$ 的半盒，侧顶面 $S$。可令 $c\ll1/16$。给出 $S$ 后预测 $A_h^y$，减去该预测在所有 $S$ 图样中的最小值，再除以其振幅 $a(\xi)$，所得 $K$ 满足 $0\le K\le1$。$a,K$ 都只读 $y$ 侧半盒，允许其中的底面。于是
$$
        \Gamma_\xi(F,A_h^y)=a(\xi)\Gamma_\xi(F,K),\qquad
       E_\pi a^2\le C(h/R)^3 .
$$
第二式对磁平均的每个单站先扩大到自身半宽 $s/2$ 的侧顶振幅，按 [平方 (1)](../../20261211-ising-c4-05/second.md) 取二次范数再求平均。振幅为零时置 $K=0$。下界用 [平方 (2)](../../20261211-ising-c4-05/second.md) 和 [清洁 Harnack (2)](../../20261211-ising-c4-05/relay.md)，先比较窗中任意点与相应的窗中心，给出 (3) 第一式。

现有
$$
       E_\pi b^2 a^2\le C P_2 (h/R)^3.
$$
确实 $b$ 可按 [贴壁 (1)](../../20261211-ising-c4-05/wall.md) 换为以 $z_r$ 为中心、半径 $\ell$ 的振幅除以 $g_r$，代价为固定倍。因而只需比较两个互隔固定大倍的底面区域，使用全格相对表上盖即可。

令 $d\pi_2=b^2d\pi/P_2$。对 $K$ 和任意内端有界 $F$ 使用 [平均秩一稿 (2)、(6)–(7)](../annealed.md)，取 $\ell$ 足够小的固定倍率使 $K$ 始终在外区，得
$$
       \Gamma_\xi(F,A_h^y)=a b\left[l_F(\alpha)n_K(\beta)
                                                     +O(x^\delta)\right].
$$
$\alpha,\beta$ 分别为以原点为中心的近、远两块底面记录，中间留有半径比为 $x$ 的某个负幂的空环。$l_F,n_K$ 均一致有界，$a$ 也只读 $\beta$。若 $F=A_r$，仍先用清洁小盒替换。乘另一个 $G$ 的同式，再按 [重权相对混合 (1)](../mixing.md) 分开 $l_F l_G$ 和 $a^2 n_K^2$，得到
$$
 C_h(y;F,G)=P_2 E_{\pi_2}[l_F l_G] E_{\pi_2}[a^2 n_K^2]
                     +O(P_2 (h/R)^3 x^{\delta'}).
$$
这里相对混合的误差用 $E_{\pi_2} a^2$，不使用振幅的上确界。对 $A_r$ 作比值时，$E_{\pi_2} l_{A_r}^2\asymp1$。由 [有限面片 (7)–(8)](slit.md) 的内端极限证明，
$$
 \frac{E_{\pi_2}[l_F l_G]}{E_{\pi_2} l_{A_r}^2}
       =\frac{B_X(F,G)}{B_X(A_r,A_r)}+O(x^{\delta''}).
$$
在原格这里先用与 $R$ 同阶的另一枚正高度磁平均作远端定标，比值误差仍为正幂。给定所有正尺度，按 [整面强收敛](../../20261211-tangent-uniqueness/fk/sharp.md) 传到切线，再按面片稿确定上述极限。故不需要在传极限时识别单个格站的条件预测，证得 (3)。

## 点密度及四次矩

按 [平方标定 (1)](../../20261211-ising-c4-05/energy/square.md) 有 $d_X(h)\asymp h^{-3}$ 使 $d_X(h)C_h(y;F,G)\to e_y(F,G)$。用 (3) 先乘此因子，再送 $h\downarrow0$。得到 $e_y(A_r,A_r)\asymp r^3/R^6$，且 (1) 暂用 $j_{X,r}(R)=e_y(A_r,A_r)/B_X(A_r,A_r)$。取水平旋转对称的参考磁窗，故比值径向。用 $r/2\le r'\le r$ 的 $A_{r'}$ 代替 $F,G$，误差常数仍一致。除以 $B_X(A_{r'},A_{r'})\asymp r^3$，得
$$
     |j_{X,r'}(R)-j_{X,r}(R)|\le C R^{-6}(r/R)^\epsilon .
$$
二幂求和证明 (1)，也得 $j_{X,r}\to j_X$ 在正半径紧集上一致，故 $j_X$ 连续。用极坐标直接积分，余项受 $\int_L^\infty(r/t)^\epsilon dt/t$ 控制，得 (2)。

## 无参考窗的单位

有正数 $\mu_X\asymp1$，使
$$
     \mu_X=\lim_{r\downarrow0}d_X(r)B_X(A_r,A_r).
$$
确实，固定 $|y|=R_0$ 为一枚充分大的常数。在 (3) 中令 $h=1$，再用 $r/2\le r'\le r$ 的 $A_{r'}$ 作内读数。与上一节相同的二幂求和给 $C_1(y;A_r,A_r)/B_X(A_r,A_r)$ 的严格正极限。而
$$
       d_X(r) C_1(y;A_r,A_r)= d_X(r) C_r(0;A_1^y,A_1^y)
                           \longrightarrow e_0(A_1^y,A_1^y)>0
$$
由 (3) 的下界及平方标定。相除即得。取
$$
         B_X^\circ=B_X/\mu_X,\qquad j_X^\circ=\mu_X j_X .
$$
则 (1) 中两因子可同时换成带圆点的版本，且
$$
 j_X^\circ(|y|)=\lim_{h,r\downarrow0}d_X(r)d_X(h)C_h(y;A_r,A_r).
                                                                    \tag{4}
$$
这是联合极限。为见这一点，(3) 及相邻半径比较给出
$$
   \frac{C_h(y;A_r,A_r)}{B_X(A_r,A_r)B_X(A_h,A_h)}
$$
在任一端半径换成其一半到原值之间的数时，变化分别至多 $C R^{-6}(r/R)^\epsilon$ 和 $C R^{-6}(h/R)^\epsilon$，另一端一致。分别求尾和得联合极限，乘回两个收敛的单位，按先 $h$ 后 $r$ 的极限识别为 (4)。

若将 $A_r$ 换成同一几何范围内另一固定光滑非负单位质量窗 $A'_r$，两种 $B_X$ 只差常数。确实 [面片 (8)](slit.md) 对替换另一远窗的比值同样成立。平方标定用各自的 $d_X,d'_X$。在 (4) 中一端换成 $A'_r,d'_X$，上述联合极限论证仍适用，先送 $r\downarrow0$ 时得到同一 $e_0$。反向送极限即得 $j_X^\circ$ 不变，故 $B_X^\circ$ 也不变。对 $X_s=X(s\,\cdot)/g_X(s)$，把 $X_s$ 读数 $F$ 拉回 $X$ 记 $F^{[s]}$，有
$$
 \begin{split}
 B_{X_s}^\circ(F,G)&=s^{-3}B_X^\circ(F^{[s]},G^{[s]}),\\
 j_{X_s}^\circ(R)&=s^6 j_X^\circ(sR).
 \end{split}                                                       \tag{5}
$$
按 [法向正性](../../20261211-ising-c4-05/energy/normal.md) 的通量换元，$e_y^{X_s}(F,G)=s^3 e_{sy}^X(F^{[s]},G^{[s]})$，也可直接由该稿的相隔片位移式取导数和面面积换元。由任一非零配对作标定即得 $d_{X_s}(r)/d_X(sr)\to s^3$。代入 (4) 得第二式，再在 (1) 取远端比值得第一式。在有尺度律的切线上因而 $j_X^\circ(R)=j_X^\circ(1)R^{-6}$。

## 对单面状态的作用

$B_X^\circ(F,G)$ 只依赖 $u_F,u_G$。由 (1)，若 $u_F=0$ 则 $e_y(F,G)=0$ 对所有 $y$ 成立。除以 $j_X(R)$ 后令 $R\to\infty$ 即可。另有 (3) 与 (1) 的版本允许 $F,G$ 分别再乘任意有界的平面局部函数，仍按上确界和包含全部支撑的半径计费。此时 $e_y$ 只在远区用平方标定的右侧极限定义。为说明极限，依 (3) 的证明在 $y$ 作近端，用固定的 $B_X$ 比较全部缩小的参考窗，远端换为 $F,G$，后者在 $y$ 处只需有界且为远读数。邻半径比较给 $C_h(y;F,G)/B_X(A_h,A_h)$ 的极限，再乘 $d_X(h)B_X(A_h,A_h)$ 即可。该值无须声称在整个平面给出能量密度。若 $a$ 是有界局部面函数，则由条件协方差一侧的乘法，
$$
                   B_X^\circ(aF,G)=B_X^\circ(F,aG).
$$
此处只对严格正高度读数证明了对 $u_F,u_G$ 的依赖。

尚未把 (4) 等同于未扣除条件均值的应力二点，也没有用 (2) 排除三次标量响应。特别是对数系数的因式分解不表示 $B_X^\circ$ 本身是秩一双线性型。
