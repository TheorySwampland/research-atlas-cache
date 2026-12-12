# 两枚切线的非负源最小磁荷比

令 $X,Y$ 是任意两枚实际磁场切线，按正高斯窗方差一归一。用[远端恢复 (1)](../transport/charge.md)记 $L_X(f)$ 为按 $e^{X(f)}$ 倾斜后的归一远端磁响应。记 $C_X(D)$ 为[硬钉稿](../../20261211-ising-kac-fold/extremal/capacity.md)定义的正钉磁荷，$D$ 取有限枚两两正距、有理顶点、坐标平行、同边长的立方之并。允许边长随 $D$ 变化。$Y$ 同样定义。写
$$
       K_X(r)=E[X(0)X(re_1)],\qquad g_X(r)=\sqrt{K_X(r)} .
$$
以下使用分离二点传递、硬钉极限以及原格的[三次容量](capacity.md)。分开陈述有无尺度律时的结论。

## 量级与精确次序

定义
$$
   c_*=\inf_{D\ne\varnothing} C_X(D)/C_Y(D),\qquad
   R(a)=\inf_{\substack{f\in C_c^\infty(\mathbb R^3)\\ f\ge0,\ f\ne0}}
                   \frac{L_X(a f)}{L_Y(f)}\qquad (a>0).
$$
对任意两枚切线有
$$
 \boxed{\qquad
      c_*\asymp\inf_{r>0}g_Y(r)/g_X(r),\qquad
      R(a)\asymp\min(a,c_*).\qquad}                                 \tag{1}
$$
如果另知两枚切线各自具有**同一磁维数 $\Delta$ 的伸缩律**，则还有精确式
$$
 \boxed{\qquad R(a)=\min(a,c_*) \qquad(a>0).\qquad}                  \tag{2}
$$
在此假设下，对任意 $c>0$ 下列两项等价：
$$
 \begin{aligned}
   & C_X(D)\ge c C_Y(D)\qquad\text{对所有上述 }D ,\\
   & L_X(c f)\ge c L_Y(f)\qquad\text{对所有非负光滑紧支 }f .
 \end{aligned}                                                       \tag{3}
$$
由 $L_{cX}(f)=c^{-1}L_X(cf)$，第二行也可写为 $L_{cX}\ge L_Y$。若两个方向都能取 $c=1$，由[远端恢复](../transport/charge.md)即得同律。只有常数因子的上下比较尚不能由此推出同律。

## 容量传到切线

对固定非负有界紧支 $f$，定义
$$
     \mathcal E_X(w)=\iiint K_X(\operatorname{diam}_\infty\{x,y,z\})
                                      w(x)w(y)w(z)\,dx\,dy\,dz .
$$
则有
$$
       L_X(f)\asymp\sup\{\|w\|_1:0\le w\le f,\quad
                                      \mathcal E_X(w)\le\|w\|_1\}. \tag{4}
$$
取给出 $X$ 的格宽列，以 $u_R$ 表格胞磁密度单位。原格场为 $h_i=u_R\int_{\text{胞 }i} f$。用[实际强度下的容量式](cell.md)并除以 $u_R$。若 $w_i=u_R\int_{\text{胞 }i}w$，原格能量除以 $u_R$ 相当于在三次积分中用核 $u_R^2 q_{1\vee\operatorname{diam}_\infty\{i,j,l\}}$。该核在避开三点全重合的紧集上一致趋于所列核，由[分离二点传递](../scale/plane.md)，而近处由 $C(\operatorname{diam}_\infty\{x,y,z\})^{-2b}$ 控制，$b<3/4$。反向任意 $0\le w_i\le h_i$ 可在每格胞使用 $w=(w_i/h_i)f$ 实现，$h_i=0$ 处取零。这样的密度可抽取弱星极限，在三重乘积中先离开对角再用同一包络，能量也收敛。故 (4) 上下均成立，下界处理恰好取等的权时可先缩小固定倍。实际磁荷的收敛用[远端传递 (3)](../transport/charge.md)，对有界紧支源可先用二点包络和指数矩作光滑逼近。

设 $d=\inf_{r>0}g_Y(r)/g_X(r)$。把 $Y$ 的可行权乘以 $\min(a,d)$ 即得 $X$ 和 $a f$ 的可行权，故 $R(a)\gtrsim\min(a,d)$。另一方面小场给 $R(a)\le a$，正源趋于硬钉给 $R(a)\le c_*$，由[硬钉磁荷](../../20261211-ising-kac-fold/extremal/capacity.md)或[固定正钉极限](../box/fixed.md)先用 $t\mathbf1_D$ 再送 $t\to\infty$。取 $a\ge d$ 即得 $c_*\gtrsim d$。单立方的 $C_X(B_r)\asymp1/g_X(r)$ 给 $c_*\lesssim d$，由连续性可只取有理边长。这证明 (1)。

## 用逼近下确界的硬钉图样作小块

以下假设同一伸缩幂。此时 $0<c_*<\infty$。固定任意一枚有理图样 $D$，记 $r=C_X(D)/C_Y(D)$。在两枚切线上都有
$$
                   C_Z(\delta D)=\delta^\Delta C_Z(D),
                              \qquad Z=X,Y .
$$
这是场缩放和远端泛函单位换算的直接推论，可先对软源使用再令强度趋无穷。这一步使**同一枚逼近下确界的图样**可以搬到任意小尺度，并且两边的比保持为 $r$。

取有理 $\delta\downarrow0$，记 $q_Y=C_Y(\delta D)$、$q_X=r q_Y$。将含 $f$ 支撑的固定有理立方细分成 $n^3$ 块，令 $n^3 q_Y\to M$，其中 $M$ 取大固定常数。按[同尺寸硬钉的软源替换 (7)](../../20261211-ising-kac-fold/extremal/capacity.md)选部分中心 $x_i$ 使 $q_Y\sum_i\delta_{x_i}\Rightarrow f(x)\,dx$。由于 $n\delta\to0$，各中心的图样 $\delta D$ 互相分离，它们的并集 $D_\delta$ 仍为允许的同边长有理立方并集。

取每个入选格块中的同心小立方，边长占比为充分小的固定 $\eta$。在 $Z$ 层用均匀软源，质量分别取
$$
                 m_X=(1+\varepsilon)q_X,\qquad
                 m_Y=(1-\varepsilon)q_Y .
$$
用[同一替换 (4)–(5)](../../20261211-ising-kac-fold/extremal/capacity.md)，$X$ 层的软场从上控制该硬钉，$Y$ 层从下控制。原稿的小立方硬钉换为 $\delta D$ 所需的核对如下。归一硬钉权减一的一阶范数至多二，支撑半径 $O_D(\delta)$，荷 $q_Z\asymp_D\delta^\Delta$。在距中心 $c/n$ 的分隔面用[有号相对投影](../../20261211-ising-kac-fold/extremal/order.md)，其相对误差至多 $C_D(n\delta)^\gamma$。软场项仍取归一权减一，按引稿 (4) 相对误差至多 $C_D(\eta^\gamma+q_Z(n/\eta)^b)$。在格上操作时先固定 $\delta,\eta$，并按每层场单位换算，随后令格宽趋零。因此可取 $\varepsilon=C_D'\eta^\gamma$，先固定小 $\eta$ 再取充分小的 $\delta$。两层分别逐块替换，不按块数支付误差，因为分隔面似然比有确定次序，其余实际外场保留 FKG。

记两套软场为 $f_X^\delta,f_Y^\delta$。有
$$
           L_X(f_X^\delta)\ge C_X(D_\delta)
                \ge c_* C_Y(D_\delta)\ge c_* L_Y(f_Y^\delta).
$$
固定 $\eta$ 时软场密度一致有界，分别弱收敛到 $(1+\varepsilon)r f$ 与 $(1-\varepsilon)f$。二点核近对角可积，故场测试均方收敛，磁荷随之收敛。送 $\eta\downarrow0$ 得 $L_X(r f)\ge c_* L_Y(f)$。最后才让 $D$ 遍历逼近下确界的一列，得到
$$
                        L_X(c_* f)\ge c_* L_Y(f).
$$
沿非负射线用 GHS 凹性及单调性，得 $L_X(a f)\ge\min(a,c_*)L_Y(f)$。这与小场和硬钉两项上盖合起来证明 (2) 和 (3)。没有同一尺度律时，单个小块的硬钉比未必能逼近 $c_*$，上面的替换不直接给精确式。

## 点态次序与接触

继续假设共同的 $\Delta$，并采用[共形提升](../../20261211-conformal-locality/ward/sum.md)。记 $P_X(f)=\log E e^{X(f)}$，$m_X^f$ 为它的一阶变分密度。在 (3) 中还可等价地加入以下任一项：
$$
 \begin{aligned}
    &m_X^{cf}(x)\ge c\,m_Y^f(x)
          \qquad\text{对任意非负光滑紧支 }f\text{ 和所有 }x,\\
    &f\longmapsto P_X(cf)-c^2 P_Y(f)
                       \qquad\text{在非负源锥上递增}.
 \end{aligned}                                                       \tag{5}
$$
确实，两层按同一正高斯窗的方差定标，故二点 $A|x-y|^{-2\Delta}$ 的 $A$ 相同。[包络稿 (6)](../field/envelope.md)的反演公式给 $m_X^{cf}(x)=A L_X(c g)$，其中 $g(z)=|z|^{-6+2\Delta}f(x+z/|z|^2)$，另一层同理。先取 $f$ 离 $x$ 正距，后由 GHS 去掉小孔。该过程也给出连续版本。反向只须把 $x$ 送到无穷远。两行互推用一阶变分，第二行的系数是 $c^2$，因为第一项求导也带 $c$。

还有一条严格性。若 $0<c\le c_*$ 且两律不同，则对任意处处严格正的 Schwartz 窗 $f$，
$$
                          L_X(cf)>c L_Y(f).                         \tag{6}
$$
否则 $L_{cX}$ 与 $L_Y$ 在 $f$ 处接触。因为 $f$ 在每个紧集上有正下界，可作双向紧支扰动。按[包络稿 (3)–(5)](../field/envelope.md)，远处二点比趋一。该论证中只用基窗的 Schwartz 尾及共同的正磁荷值，可把 $\psi,q_0$ 换成 $f,L_Y(f)$。由于两层原二点完全相同，这给 $c^2=1$。这时 (5) 与接触恰有包络稿 (6)–(8) 及末节恢复的全部条件，故同律，矛盾。

## 紧支正源下的严格压差

仍在共同 $\Delta$ 下，若 $0<c\le c_*$ 且两律不同，则每个非零非负光滑紧支 $f$ 都有
$$
                          P_X(c f)>c^2 P_Y(f).                     \tag{7}
$$
事实上由 (5)，若这里取等，则对全部 $0\le g\le f$ 都取等。在开集 $O=\{f>0\}$ 的任意有限组紧支非负光滑测试上取充分小的正系数，再用实解析性，可知在 $O$ 内 $c^4 U_{4,X}=c^2 U_{4,Y}$，其中 $U_4$ 是四点累积量。将其中两点碰到 $x$，其余两点保持在不同的 $y,z$，由[近对校正](../fk/defect.md)末节，两份未乘幂的累积量都趋于 $-2K(x-y)K(x-z)<0$。故 $c=1$。此时 $O$ 内两律的压力完全相等，给出局部同律，再由平移和共同伸缩延到全场，矛盾。

当 $1\le c\le c_*$ 时，(6) 的严格性还适用于非零非负光滑紧支 $f$。若两端相等，在 $O$ 内作双向扰动。按[包络稿的接触论证](../field/envelope.md)，两磁荷的一阶变分在 $O$ 内是同一几乎处处严格正密度。二阶差非负及[短点式 (5)](../transport/charge.md)给 $c m_X^{cf}\le m_Y^f$ 于 $O$，而 (5) 给相反方向 $c m_X^{cf}\ge c^2 m_Y^f$。由 $m_Y^f$ 在 $O$ 上有正积分，得 $c=1$ 且两磁化在 $O$ 上相同。现在只对支在 $O$ 内的全部测试使用包络稿的留一条腿恢复，得到两份 $f$ 倾斜律在 $O$ 上相同。所用实方向均紧支在 $O$，因而双向扰动合法，白噪截断也取在 $O$ 内。$X(f)$ 可由 $O$ 内紧支测试的均方极限读出，倾斜后同样成立，由指数矩及 Hölder。去倾斜再用平移和共同伸缩，给出同律，仍矛盾。这里没有处理 $c<1$ 时紧支窗的磁荷接触。
