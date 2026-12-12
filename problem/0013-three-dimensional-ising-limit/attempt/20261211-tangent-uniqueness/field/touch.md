# 一段强度定标后只须上极限能同时逼近

本页把[共同极值](envelope.md)中的两端改为一端。采用[远端磁荷](../transport/charge.md)、[短点平方的全阶自平均](../rigidity/square.md)、[有号磁首项](../higher/signed.md)、[正窗整函数阶数](rayleigh.md)、t13w 的[远端严格 Rayleigh 界 (1)](../../20261211-scale-rigidity/zero/remote.md)与[分离核实解析](../../20261211-conformal-locality/stress/kernel.md)。均按同题候选稿使用。**无需尺度律、反演或二点相同。**

## 判据

任意固定一枚非零非负光滑紧支窗 $v$，可取单位球中的通常光滑隆起。令 $O=\{v>0\}$。定义
$$
         Q_X(f)=\frac{\mathcal L_X(e^{X(f)})}{E e^{X(f)}},
       \qquad P_X(f)=\log E e^{X(f)} .
$$
从题面方差一的每条实际切线 $X$ 出发，把场乘以唯一正数 $c$ 使
$$
             \int_1^2 Q_{cX}(t v)\,\frac{dt}{t}
                                =\tfrac12\int v .                    \tag{1}
$$
这是一次固定的标量定标。因为 $Q_{cX}(tv)/t=Q_X(ct v)/(ct)$ 随 $c$ 从 $\int v$ 严格降到零，理由同[高斯接触稿 (1)](envelope.md)。定标后仍为紧族 $\mathcal A_v$，反向用原高斯窗方差还原。

**候选定理。** 在 $\mathcal A_v$ 中，任意两枚不同的场 $X,Y$ 都不可能满足
$$
          Q_X(f)\ge Q_Y(f)\quad
                \text{对所有非负光滑紧支 } f .                      \tag{2}
$$
只在 $O$ 内的非负紧支窗上比较也已足够。特别地，Comparator C 当且仅当对每一对非负光滑紧支源 $f,g$，
$$
       \max_{Z\in\mathcal A_v}\big(Q_Z(f)+Q_Z(g)\big)
          =\max_{Z\in\mathcal A_v}Q_Z(f)+\max_{Z\in\mathcal A_v}Q_Z(g).
                                                                         \tag{3}
$$
也可以全部只取最小值。测试 (3) 时可要求两源支撑相隔任意预设距离，不限制总直径。原格实现取[共同极值稿](envelope.md)的 $H_R$，以 $\int_1^2 H_R(c_R t v)/(c_Rt)\,dt=\frac12\int v$ 定 $c_R$，在 (3) 用 $H_R(c_R f)/c_R$ 及 $R\to\infty$ 的上极限。单调性与子列传递同该稿。

一旦排除 (2)，由[共同极值稿的有限求和](envelope.md)，式 (3) 使任意有限个源有共同最大点，再用紧性取全体共同最大点，即只剩一律。这里只对全空间源用平移远隔的求和，不能把这一步直接限制在 $O$ 中。**原格的 (3) 尚待证明。**

## 从射线上的取等到倾斜磁化相同

假设 (2)。$v$ 可用 $O$ 内的紧支非负光滑窗有界逼近，故在 $v$ 及其足够小的双向紧支内扰动仍有同方向比较。由 (1)，$Q_X(tv)=Q_Y(tv)$ 于 $1\le t\le2$。实解析延拓后在整个实轴成立。

两边的 $Z(v)$ 有相同分布。确实在复平面上用
$$
     Q_Z(i t v)=i\,\frac{\mathcal L_Z(\sin(t Z(v)))}
                             {E\cos(t Z(v))}
$$
作亚纯延拓。由 Lee–Yang，分母的零点全为实数。由[远端严格界 (1)](../../20261211-scale-rigidity/zero/remote.md)在每个零点分子非零，沿 $v$ 的分母导数非零，故两个分母有完全相同的零点及重数。它们均为偶整函数，在零处为一，阶数严格小于二，故 Hadamard 分解给相同函数。阶数也可由[正场上界 (4)](../transport/dynamics-current.md)沿射线积分，复值绝对值用实指数矩上盖。

写 $H=Q_X-Q_Y$。在 $v$ 处 $H=0$，全部方向以下取自 $C_c^\infty(O,\mathbb R)$。$DH=0$ 且 $D^2H$ 半正定。记 $s=DQ_X(v)=DQ_Y(v)$，$m_Z=DP_Z(v)$。$s>0$ 几乎处处，由[高斯接触稿的 GHS 和解析论证](envelope.md)，该论证只要求非负基场。按[磁荷短点式 (5)](../transport/charge.md)，对任意非负 $b\in C_c^\infty(O)$，
$$
                     0\le -2\int b\,s\,(m_X-m_Y).
$$
故 $m_X\le m_Y$ 于 $O$。另一方面一维律相同给 $\int v m_X=\int v m_Y$，故 $m_X=m_Y$ 于 $O$。

## 高阶局部接触引理

下面只使用 $H$ 在 $v$ 取得的零极小值、$s>0$ 及 $m_X=m_Y$ 于 $O$。若 $H$ 在此有首个非零导数 $H_n$，则 $n\ge2$ 偶，$H_n[h^n]\ge0$ 对所有实内扰动成立。写
$$
 R_Z(h)=\frac{E e^{Z(v+h)}}{E e^{Z(v)}},\qquad
 N_Z(h)=\frac{\mathcal L_Z(e^{Z(v+h)})}{E e^{Z(v)}}-Q_Z(v) R_Z(h)
        =(Q_Z(v+h)-Q_Z(v))R_Z(h).
$$
记 $\delta$ 表 $X$ 项减 $Y$ 项，$R_j,N_j$ 表零点 $j$ 阶导数，不含阶乘倒数。先有
$$
   \delta R_j=0\ (j\le n-2),\qquad \delta N_j=0\ (j<n),\qquad
   H_n=\delta N_n-n\,\operatorname{Sym}(s\otimes\delta R_{n-1}).      \tag{4}
$$
$n=2$ 时另有 $\delta R_1=0$。证明第一项时，对两份
$$
  \lim_{\epsilon\downarrow0}\int b(x)
    D^2 Q_Z(v+h)[\phi_{\epsilon,x},\phi_{\epsilon,x}]\,dx
                   =-2\int b(x)\,DQ_Z(v+h)(x)\,DP_Z(v+h)(x)\,dx
$$
逐次求 $j-1$ 个 $h$ 方向导数，$1\le j\le n-2$。$\phi_{\epsilon,x}$ 是单位质量光滑磨光窗。左边之差为零，因为 $j+1<n$。右边 $Q$ 导数均相同，按 $j$ 归纳，只剩 $s$ 乘 $P$ 的 $j$ 阶导数密度差，因此该差为零。严谨地可在求商后逐项求导，含中心化磨光平方的项按[全阶自平均 (3)](../rigidity/square.md)仍趋零，固定磁窗与指数权的矩不受影响。一次点插入密度对这些固定方向局部有界，普通矩用 Wick，远端矩用[有限钉稿 (4)](../../20261211-ising-kac-fold/extremal/point.md)中的带一枚自由标记的 Wick 上盖再作指数级数求和。故余项用磨光逼近。由 $\log R$ 的低阶相等得到 $R$ 的低阶相等。其余两式对 $N$ 的乘积求导即得。

## 全部槽两两收缩

取实 $\chi\in C_c^\infty(O)$，令 $b=\chi^2$，$W$ 为白噪，$h_\epsilon=\int\chi(x)\phi_{\epsilon,x}\,W(dx)$。证明
$$
                       E_W H_n[h_\epsilon^n]\longrightarrow0 .       \tag{5}
$$
每一对收缩都插入 $\int b(x)\phi_{\epsilon,x}^{\otimes2}\,dx$。对 $Z=X,Y$ 记
$$
    U_{Z,\epsilon}=\int b(x) Z(\phi_{\epsilon,x})^2\,dx,\qquad
                      a_{Z,\epsilon}=E U_{Z,\epsilon}.
$$
$U_{Z,\epsilon}-a_{Z,\epsilon}$ 在每个固定有限阶范数中趋零。$n\ge4$ 时，由 (4) 两边倾斜的 $R_2$ 相同，而倾斜下 $E_v U_{Z,\epsilon}=a_{Z,\epsilon}+o(1)$。因此 $a_{X,\epsilon}-a_{Y,\epsilon}=o(1)$，可取**同一个** $a_\epsilon=a_{X,\epsilon}$ 中心化。这里不要求两个零场二点完全相同。

在 $\delta N_n$ 的全收缩中，把每个 $U$ 换为 $U-a_\epsilon$ 不改变差，因为所有含公共常数的项先由 (4) 精确消去。换完后用 Hölder 和磁泛函局部一次范数得零极限。第二项中 $s$ 与一枚 $R$ 槽配对，留下一个固定有界支撑、振幅一致有界的源
$$
            w_\epsilon=\int b(x) s(\phi_{\epsilon,x})\phi_{\epsilon,x}\,dx .
$$
另有 $n/2-1\ge1$ 枚 $U$。同样先精确消去公共常数再用 Hölder，因 $Z(w_\epsilon)$ 各固定阶矩一致有界，得零极限。$n=2$ 时第二项已为零，第一项各自有 $N_Z(0)=0$，可分别用自己的中心化常数。这证明 (5)。

最后，$H_n[h_\epsilon^n]$ 是非负的至多 $n$ 阶高斯多项式。高斯超收缩及插值给 $\|H_n[h_\epsilon^n]\|_2\le C_n E_W H_n[h_\epsilon^n]$。另一方面，最高阶混沌的二次范数趋于 $\sqrt{n!}\,\|\chi^{\otimes n}H_n\|_2$，可选 $\chi$ 使其严格正。核的局部平方可积性由带自由标记的 Wick 界、$4b_{\rm mag}<3$ 及乘法中各项占用互异槽得到，$b_{\rm mag}$ 是滑动幂的上指数。这与 (5) 矛盾。

故 $Q_X,Q_Y$ 在 $v$ 的全部紧支内扰动上有相同 Taylor 展开。沿任意固定内扰动实解析延拓至任意幅度，再用 $O$ 内紧支窗逼近 $v$ 去掉基场。由[磁荷恢复](../transport/charge.md)得 $O$ 内场律相同。各阶分离磁矩实解析，故从任一开球延拓到全部互异构形，Wick 界排除对角余项，得全律相同。证毕。
