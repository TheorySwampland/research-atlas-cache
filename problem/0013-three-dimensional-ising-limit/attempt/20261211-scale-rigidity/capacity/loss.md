# 任意两团正源合并时损失的磁荷

固定三维最近邻临界零场无限自由态，所有外场在指数中计。采用[多盒稿](../response/addition.md)的输入，另用 t13s [完整缓冲中的中转界 (4)][middle]、[非负分隔 (5)][barrier]及 t13t [镜像拉开 (2)][open]。以下为条件推导，目标是使多盒式的误差对任意弱小的磁荷也保留**相对**精度。

对任意有限支撑的非负外场 $h$，记
$$
 F_h=e^{\sum h_i\sigma_i}/E e^{\sum h_i\sigma_i},\qquad
        Q(h)=\ell(F_h),\quad q_r=G(r e_1),\quad g_r=\sqrt{q_r}.
$$
$\ell$ 是[磁荷][mag]在原格上的线性泛函，$\ell(\sigma_x)=1$。$Q(h)$ 也等于 $m_h(z)/G(z)$ 在 $|z|\to\infty$ 的极限。$m_h$ 是该实场下的磁化。

**合并定理。** 存在模型常数 $c>0$，对任意 $r\ge1$ 和支在同一半宽 $r$ 盒中的非负源 $h,k$，有
$$
 \boxed{\quad Q(h)+Q(k)-Q(h+k)
              \ \ge\ c q_r Q(h)Q(k)\,[Q(h)+Q(k)].\quad}           \tag{1}
$$
两支撑可以交叠，允许剂量无界及硬钉。弱源、形状或占据点数不进入常数。若两源各在半宽 $r$ 的盒中、中心 $x,y$，$|x-y|_\infty=R\ge C r$，还给出
$$
 Q(h)+Q(k)-Q(h+k)
       =G(x-y)\, Q(h)Q(k)[Q(h)+Q(k)]\,[1+O((r/R)^\eta)] .           \tag{2}
$$
令其中任一源为零时按两侧为零理解。正源限制很重要。

## 一枚外盒先读掉原格正源

取中心零，$h$ 支在 $Q_r$，令 $A=g_r Q(h)$。已有 $0\le A\le C$，由[有号首项][signed]。设 $V$ 是半宽 $Lr$ 的外边界自旋，$L$ 为充分大的**固定**整数。写 $F_h^+,F_h^-$ 分别为整体翻号的偶部和奇部，即分母相同的 $\cosh,\sinh$。有
$$
       \|E[F_h^-\mid V]\|_\infty\le C A,\qquad
       \|E[F_h^+-1\mid V]\|_1\le C A^2 .                           \tag{3}
$$
后一项只需一阶范数。其平方量级使小磁荷也能用 (2)。

### 到外边界的有效耦合

把源实现为一枚自由鬼点 $a$ 的铁磁星形键 $h_i$，$V$ 各站接到另一枚鬼点 $b$，强度 $H\to\infty$。记双鬼零场图的二点为 $T$，$d=T(a,b)$。去掉 $b$ 后的 $a,i$ 二点正是 $m_h(i)$。去掉 $a$ 后记 $b,i$ 二点为 $m_V(i)$，用全正外边界上盖。声称
$$
                            d\le C A,\qquad d\le1/2 .               \tag{4}
$$
先估计 $F=\partial Q_{4r}$ 上的 $m_h(i)$。在去掉 $b$ 的图中，$i$ 附近有固定比例 $r$ 的完整近邻盒，$a$ 及任一很远的 $z$ 都在外。由[中转界 (4)][middle]，
$$
                m_h(i) G(i-z)\le C q_r m_h(z).
$$
这里用 GKS 以未加星形时的原格二点替换左边第二因子。有限宿主先耗尽，$r$ 在有界初始段时可直接用 GKS 的 $m_h(i)G(i-z)\le m_h(z)$。送远端得到 $m_h(i)\le C q_r Q(h)$。

在双鬼图上有
$$
 T(a,i)\le m_h(i)+d\,T(b,i),\qquad
 T(b,i)\le m_V(i)+d\,T(a,i).
$$
事实上给定 $b=+$，偶相关不变，减去磁化乘积后的截断协方差由 DSS 上盖为去掉 $b$ 的零场二点。另一式交换两鬼。记 $m_{++}(i)$ 为两鬼全正时的磁化。

具体地，$T(b,i)\le m_{++}(i)\le C g_r$，$m_V(i)\le C g_{Lr}$，由条件磁化单调性和正臂；$m_h(i)\le Cg_r$。在 $F$ 上最小二点至少 $c q_r$。为先得 $d$ 小，可将 $V$ 分成有限片或直接用[内外接线比较][mix]，因为把 $Q_r$ 全接到 $a$、把 $V$ 全接到 $b$ 只会增加 $d$。故 $d\le C g_{Lr}/g_r\le1/2$。将两条直接式联立即得
$$
                 T(a,i)\le 2 m_h(i)+2d\, m_V(i).
$$
用[分隔式 (5)][barrier]于 $a,b$ 和 $F$，得到
$$
        d\le C q_r^{-1}\max_F T(a,i)\max_F T(b,i)
           \le C A+C d\, g_{Lr}/g_r.
$$
取固定 $L$ 足够大吸收即得 (4)。全部比较可先用有限宿主再送极限。

### 软源的偶权

下面说明一个有限图代数事实，与[两片接线 (1)][even]同法，但允许软场。写 $Z(f)=E e^{f\cdot\sigma}$。对任意非负 $h,H$，设双鬼图的 $d=T(a,b)$，则
$$
  1\le R=\frac{E\cosh(h\cdot\sigma)\cosh(H\cdot\sigma)}
                          {Z(h)Z(H)}
                    \le(1-d^2)^{-1/2}.                            \tag{5}
$$
下盖由 GKS。上盖可写为 $Z(h+H)Z(h-H)\le Z(h)^2 Z(H)^2$，因为 $Z(h\pm H)=(1\pm d)R Z(h)Z(H)$。为证，在第一份自旋加 $h+H$，第二份无场。给定一致域和分歧域，两域分别为双倍耦合、场 $h+H$ 的独立模型。记每域的 $Z_{\rm dom}(h-H)/Z_{\rm dom}(h+H)$ 为 $r_+,r_-$。它们均随自身域扩大而减小，见[镜像拉开的域权证明][open]。域权对数超模，故 $E(r_+r_-)\le E r_+ E r_-$。同时改两域正是把第一份场换成 $h-H$，单独改一域则把 $H$ 移到第二份或改号后移到第二份。代入即得上式。

回到 (3)，$H$ 取边界全正硬场。给定 $V$ 任意图样，$E[F_h^+\mid V]$ 至多为全正图样的值，因每个偶积在任意有号边界下由全正上盖，$\cosh$ 展开全为非负系数。后一个值正是 (5) 的硬场极限。因此 $E[F_h^+\mid V]\le1+C A^2$，而平均值为一，得 (3) 偶项。奇部同样由全正上盖其绝对值，可把正负边界分别接到两枚鬼点，固定相同或相反鬼号，对含一鬼的偶积用 GKS。全正处的奇部为 $d R$。亦可直接用 $\sinh(h\cdot\sigma)$ 递增及翻号对称性。故 (3) 成立。

## 远隔合并

取相隔 $R$ 的两盒，简写 $A=g_rQ(h), B=g_rQ(k)$，$D=g_R/g_r$，$P=p_R/p_r$。先把各因子投影到各自的 $Lr$ 面，使用 (3)。再传至半宽 $R/5$ 的各自格面，写两投影为 $1+V_i+W_i$，$V_i$ 偶且中心化，$W_i$ 奇。用[多盒稿 (3)](../response/addition.md)及热秩一，得
$$
 \begin{aligned}
       \|V_1\|_\infty&\le C P A^2,\qquad
       \|W_1\|_\infty\le C D A,\\
       \|W_1-A\,E[\sigma_x\mid\Sigma_1]/g_r\|_\infty
                          &\le C A (P/D)(r/R)^\zeta,
 \end{aligned}
$$
第二盒以 $B,y$ 代入。$L$ 固定，尺度换算只花常数。记 $\mathcal N=E[F_h F_k]$。因 $P\le C D^2(r/R)^\zeta$、$A,B\le C$，
$$
 \begin{aligned}
 \mathcal N-1&=\frac{G(x-y)}{q_r} AB+O(P AB),\\
 g_r\ell(F_h F_k)&=A+B+O(P AB(A+B)).
 \end{aligned}
$$
后一行只需估 $W_1V_2+V_1W_2$，整个大盒上 $g_r\ell$ 的一阶范数上盖为 $C/D$。两行相除，由 $G(x-y)/q_r\asymp D^2$ 得 (2)。

## 同盒下盖

将第二份源从同盒反射到距离为充分大固定倍数 $K r$ 的位置，镜用原格站镜，初始两个源都在其同一开侧。按[镜像拉开 (2)][open]，$Q(h+k)\le Q(h+\theta k)$，原来的单份磁荷不变。此步使用的是一次镜像比较，允许三维和交叠源，不需要一般三维连续形变的结论。由 (2) 用 $G(x-\theta x)\gtrsim_K q_r$ 得 (1)。固定支撑的无限剂量用有限图样极限即可。

[middle]: ../../20261211-tangent-uniqueness/harnack/extension.md
[barrier]: ../../20261211-tangent-uniqueness/core/barrier.md
[open]: ../../20261211-conformal-locality/choice/magnetic/opening.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/even.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
