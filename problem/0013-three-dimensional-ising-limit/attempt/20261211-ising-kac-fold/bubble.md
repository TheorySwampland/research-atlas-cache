# 全尺度平方泡与接线臂

本页给出从弱滑动幂到全尺度平方泡的推导。固定[尺度稿](scale.md)的任意核，另需
$$
            q(s)/q(r)\le C_\eta (r/s)^{1-\eta}
                         \qquad(1\le r\le s,\ 0<\eta<1).             \tag{1}
$$
由[滑动上幂](upper.md)，[满足镜像序条件的核](reflection.md)已有 (1)。下述证明对只满足 (1) 的其他核同样适用。结论是
$$
 \boxed{\quad B_R\asymp J_R,\qquad B_r/B_R\lesssim(r/R)^\epsilon,
             \qquad a_R^+\asymp a_R\asymp\sqrt{q(R)}.\quad}            \tag{2}
$$
$a_n^+$ 为 $Q_{n-1}$ 外全正条件下的中心磁化，$a_n$ 为无限自由 FK 中原点连到 $Q_{n-1}$ 外的概率。采用 t13h [全尺度稿][base]的层次，替换其谱、紧邻分隔和幂次预算。以下标明哪些常数容许依赖记录的参数。

## 临界连续性和均匀正场

(1) 给 $G(z)\to0$，因此满足 [Aizenman–Duminil-Copin–Sidoravicius 定理 1.2][ads] 的自由态平均长程序消失条件。其 C1–C4 是平移、铁磁、可和及正键路连通。临界自发磁化为零，零场唯一。非零背景、删图或局部穷竭时可用 [Ding–Song–Sun][dss] 去掉共同场，再由 GKS 以原格零场的正负边界差控制远边界影响。

记 $v_r=\chi_r/r^3$，$w_r=B_r/(r^3v_r^2)\asymp B_r/J_r$，$b_r=1/(r^3\sqrt{v_r})$。齐次场磁化满足
$$
          m(t b_r)\lesssim\sqrt{v_r}
                   \left((t w_r)^{1/3}+t^\tau\right)                 \tag{3}
$$
其中 $\tau>0$ 固定。沿用[正场四阶式][mag]的有限图结论及其有限源极限。对紧支非负权 $0\le f\le1$，记 $m_f$ 为源 $hf$ 下按 $f$ 加权平均的磁化，$X=m_f'(h)$。由该式的内外截断和弱 MMS，
$$
                m_f(h)\ge c h^3 X^4/(B_L+q(L)X).
$$
本页取固定 $\eta_0=1/4$，$\alpha=1-\eta_0$。在 $L\ge r$ 用 (1) 得 $B_L\le B_r+C J_r (L/r)^{3-2\alpha}$。取 $L/r=\max(1,(X/\chi_r)^{1/(3-\alpha)})$，令 $\rho=(3-2\alpha)/(3-\alpha)<1$。分母至多 $C J_r [w_r+(X/\chi_r)^\rho]$。令 $\mu(t)=m_f(t b_r)/\sqrt{v_r}$，有 $\mu'=X/\chi_r$ 和
$$
        \mu'(t)\lesssim(w_r\mu(t))^{1/4}t^{-3/4}
                         +\mu(t)^{1/(4-\rho)}t^{-3/(4-\rho)} .
$$
两项均可积到零，将右侧 $\mu$ 用终值上盖并求解即得 (3)，$\tau=(1-\rho)/(3-\rho)$。用增大的盒源取得齐次极限。于是有固定 $c>0$ 使 $h=c b_r/w_r$ 时 $m(h)\le \sqrt{q(r)}/4$，因 $w_r\gtrsim1$。

## 从正场到厚壁

以下使用[非负场分隔引理及补丁界][bar]。若一张分隔面厚度 $O(m)$、面积 $O(N^2)$，两源合场在其上磁化至多 $K\sqrt{q(r)}$，则交叉磁压至多 $C_K N^2/r^2$（$N\ge r$）。证明取直径 $\theta r$ 的补丁，内二点至少 $c q(\theta r)$，由 (1) 选 $\theta$ 使这一数的平方根比 $K\sqrt{q(r)}$ 大所需常数。固定 $r$ 取足够大环面，有限小半径可直接切键。此处补丁常数对固定 $K$ 统一。

以 $p(n)$ 表全正半空间 $\{x_1\le0\}$ 右方深度 $n$ 的磁化。只钉住最后 $m$ 层给同值；半空间嵌套使 $p(n)$ 非增，且 $p(n)\to0$。六面及 GHS 给 $a_n^+\le6p(n)$。令 $d(A)=\min\{n\ge1:p(n)\le A\}$，$A=\sqrt{q(r)}$，$n=d(\sqrt{q(r/2)})$，$k=d(A)-n$。按[正壁测试][wired]有
$$
           (k-m)_+ h A\lesssim r^{-2},\qquad
           a_{\lceil C T_r\rceil}^+\le C'\sqrt{q(r)},\qquad
           T_r=\sum_{s\le r,\ s\ {\rm 二幂}}s w_s .                 \tag{4}
$$
给出厚壁细节。只需 $k>m$。在大环面放一张 $m$ 层正壁，在其右方深度 $n+m,\ldots,n+k-1$ 放场 $h$。分隔集取深度 $n,\ldots,n+m-1$ 及正壁左方相应层。先取环面极限，再令壁场趋于无穷。分隔集磁化由 GHS 至多 $p(n)+m(h)\le C A$，可在有限图留固定余量。故交叉压至多 $C N^2/r^2$，而沿体源积分的下界是 $(k-m)N^2 h(A-m(h))$。这证明第一式。因为 $1/(r^2 h A)\asymp r w_r$，逐二幂对有符号的深度差求和，负差也满足同一上界，得 (4)。这里没有假定 $q$ 精确单调。

## 记录的费用

若 $B_R/J_R$ 无界，按[记录选择][record]对任意固定小 $\delta>0$ 取 $B_r r^{-\delta}$ 的二幂前缀新高 $r$，有
$$
 B_r\lesssim\delta^{-1}J_r,\qquad
 B_s\le(s/r)^\delta B_r\ (s\le r,\ s\text{ 为二幂}).
$$
需证明 $a_r^+\le K_\delta\sqrt{q(r)}$。此处才用 (1) 取 $\eta=\delta/4$，则 $s/J_s\le C_\delta (r/J_r)(r/s)^{\delta/2}$。于是
$$
                T_{2^{-\ell}r}\le C_\delta r\,2^{-\ell\delta/2}.
$$
固定充分大的 $\ell=\ell(\delta)$，由 (4) 和固定倍率比较得所需 $K_\delta$。小半径调整常数。两次新高间可有任意长无记录区间，否则由固定倍率比较已有全尺度结论。若新高终止就从末次开始。在这样的区间最小化 $J_u u^{-2\delta}$ 取 $R$，连同左端点 $r$ 参与比较。右端值与起点的比至多 $C_\delta 2^{-\delta\,\mathrm{长度}}$，故 $R/r$ 可任意大，且
$$
            J_R/J_s\le (R/s)^{2\delta}
                      \qquad(r\le s\le R,\ s\text{ 为二幂}).         \tag{5}
$$

## 整盒接线

取任意 $r$ 满足 $a_r^+\le K\sqrt{q(r)}$，$W=Q_r(o)$。在含完整 $Q_{L_K r}(o)$ 的任意有限自由删图 $T$ 中，设 $m_W^T$ 表钉正 $W$ 后的磁化。需要
$$
 \begin{aligned}
 m_W^T(y)&\le C_K G_T(o,y)/\sqrt{q(r)},\\
 G_{T,\mathrm{wire}}(W,W')&\le C_K G_T(o,o')/q(r),
                         \qquad W'=Q_r(o').                          \tag{6}
 \end{aligned}
$$
第一式用于 $|y-o|\ge2L_Kr$。次式在两处都有完整缓冲且 $|o-o'|\ge4L_Kr$，两盒分别接线。这里完整区内 Harnack 已在任意半径适用，用 (1) 选固定缓冲倍数使[厚板 (5)](fold.md)的截断损失小，再用[内点论证](annulus.md)的 (4)–(5)。小半径用有限正键路与 GKS 补足。

依[壳预算][shell]，全格 $m_W$ 在某个厚壳 $F=Q_s(o)\setminus Q_{s-m}(o)$，$16r\le s\le C_{K,\varepsilon}r$，满足 $\max_F m_W\le\varepsilon\sqrt{q(s)}$。所需改动如下。

* 固定大 $r$，以 $3r$ 处厚壳代单面，令 $E_s=Q_s\setminus Q_{s/2}$，对远壳用 $t_s\mathbf1_{E_s}/(s^3\sqrt{q(s)})$ 的测试场，$s=2^j r$，$j\ge4$，$0\le t_s\le1$。$3r$ 壳的磁化至多 $C_K\sqrt{q(r)}$，故交叉压有界。二次型的分离壳交叉费用由 $(u/s)^{\alpha/2}$ 控制，仍在二幂指标上可和。由同稿的凸性和吸收步骤，$\sum_s[(s^3\sqrt{q(s)})^{-1}\sum_{E_s}m_W]^2\le C_K$。
* 从平均到最大值只需弱 MMS。加一枚不反射的鬼点代表 $W$ 上有限正场。从远点到鬼点的源路在进入 $W$ 前，必须踏上位于二者间的一组至多 $2m$ 张平行格面之一。对各面，在物理边的折图上交换一条到该面的路径，鬼边保持不动。各反射像的 $O(m)$ 位移由 GKS 及固定正键路支付。此论证可先在亚临界温度由局部极限完成，源路远尾可用一访上盖，鬼边有限且 $m_W(z)\le\sum_{w\in W}G(z-w)$（GHS）。再令温度趋临界及正场趋无穷。按[壳预算][shell]末段的三步反射将每个厚壳点送入 $E_s$ 的 $c s^3$ 个不同位置。可将三个位移参数都限在 $[s/32,s/16]$，保证留出 $O(m)$ 的厚度。故最大值至多是壳平均的固定倍数。有限小 $r$ 的 $W$ 直接用 $m_W(x)\le\sum_{w\in W}G(x-w)$ 并取较远固定壳。

由[两盒接线的吸收推导][hit]得 (6)。具体地，单盒接线后 $Q(i,y)\le G_T(i,y)+m_W^T(i)m_W^T(y)$，分隔上盖 $Q(a,y)\le 2\max_F Q(a,i)\max_F Q(i,y)/(c q(s))$ 允许吸收 $2\varepsilon^2/c$ 倍待估量。两盒接线后令 $g=Q(a,b)$，$m_1,m_2$ 为各自单盒磁化，DSS 给 $Q(a,i)\le m_1(i)+g m_2(i)$ 及对称式。用另一处单盒界和 (1) 使 $F$ 上 $\max m_2\le\varepsilon\sqrt{q(s)}$，再吸收并在两处完整区各用一次 Harnack。所选 $L_K$ 可依赖 $K$。

## 同时保留少访问事件

设 $d=o_1\asymp R$，$R\gg L_Kr$。在对称宿主及其板外对称删图上，折叠附板集命中 $W$ 的概率至多是镜像两盒接线二点的固定倍数。证明沿用[接线命中][hit]，在幸存点间加镜像成对的树键。对未命中的每份完整附板记录，外围配分比随树键增强非增。令强度趋无穷，再用[首次入板 (1)](fold.md)上盖单点命中，常数只依赖固定板内路径。若有孔则可以在接线后增域恢复全部站，用 (6) 的全格上盖。普通双无源中 $w$ 的分量碰 $W$ 的概率同理由 $m_W(w)^2$ 上盖。

固定正侧标点集 $P$，距 $o$ 至少 $C_K r$，揭出折叠试验中未碰板的标点分量之并 $V$。完整记录下的余图为 $T=\Gamma-(V\cup\theta V)$。若 $V$ 不碰 $Q_{L_Kr}(o)$，由 (6) 得该图上后续命中概率至多 $C_K G_T(o,\theta o)/q(r)$。平均时对全部好记录有
$$
 \sum_{\rm good}m_P(V)h_V G_T(o,\theta o)
        \le L_P(o,\theta o)+Cq(R)^2|P|.
$$
这直接用[厚板稿 (4) 次行](fold.md)的配分比较，**不需要单点触板概率等于镜像腿**。坏记录由 $h_V\le w_V$ 上盖到正半格普通双无源碰缓冲盒的概率。用 $O_K(1)$ 个 $r$ 盒覆盖并应用单盒接线；其余图上后续命中率再用全格粗界。于是
$$
 \Pr(A\cap W\ne\varnothing,\ A\cap P=\varnothing)
 \le \frac{C_K}{q(r)}
 \left[L_P(o,\theta o)+q(R)^2|P|
            +q(R)\sum_{w\in P}\frac{q(|w-o|)^2}{q(r)}\right].        \tag{7}
$$

在 (5) 的尺度上取[壳稿](annulus.md)的 $s_i$，下截 $r_0$ 为不小于 $C_K r$ 的最小二幂，$C_K$ 取充分大。令 $P$ 是前 $l=\lfloor N/2\rfloor$ 枚壳的 Poisson 标点集。第一项的均值至多 $Cq(R)e^{-c l}$，用[壳稿收缩证明](annulus.md)中只留后半壳的普通源根指数矩。第二项至多 $Cq(R)\sum_{j\le l}D^{-j}$，**直接使用前半段起首壳时此界不消失**。故实际取 $P$ 只来自 $\lceil l/2\rceil,\ldots,l$，正是同一收缩证明所用的标点。此时第二项至多 $Cq(R) D^{-\lceil l/2\rceil}$，最后一项由 $\sum_{j\le l}q(s_j)/q(r)\le C D^{l-N}$ 控制。将避免概率换成下尾并缩小 $\alpha_1$，得
$$
 \Pr(A\cap W\ne\varnothing,\ \sum_{j\le N}Y_j(A,o)<\alpha_1 N)
                    \le C_K [q(R)/q(r)]e^{-c_1 N}.                  \tag{8}
$$
$D,\alpha_1,c_1$ 与 $K$ 及 $\delta$ 无关，只依赖核与固定深度区间。$N$ 有界时用粗界。此处 $q$ 高度选壳使得 (8) 同时支付了两端的损失。

## 末层与结论

对 (5) 取 $K=K_\delta$。[严格幂稿 (4)–(5)](power.md)的前两类保持不变，$J_R/J_{s_j}\lesssim D^{2j\delta}$。末类改以 $O((R/r)^3)$ 个 $r$ 盒覆盖。每盒总平衡荷至多 $C/q(r)$；有末类荷时由壳嵌套必满足 (8)，因为 $s_N$ 远大于 $r$。故对任意固定正侧紧集 $E$，
$$
 \begin{aligned}
 q(R)E\operatorname{cap}(A\cap RE)
 &\le C\left[\frac{D^{2n\delta}}n+
               \sum_{i>n}D^{2i\delta}e^{-c(i-1)}\right]
          +C_\delta(J_R/J_r)e^{-c_1 N}.
 \end{aligned}                                                       \tag{9}
$$
这里 $R/r\le C_\delta D^{C N}$，由 (5) 给 $q(r)/q(R)\ge(R/r)^{3/2-\delta}$ 及 $q(r)/q(r_0)\le C_\delta$。先固定紧集和壳常数，再取 $\delta\downarrow0$、$n=\lfloor\delta^{-1/2}\rfloor$，使前两项任意小且 $2C\delta\log D<c_1/2$。此后在无记录区间令 $R/r$ 足够大，使末项也任意小。以递增紧集穷竭正半空间，得到[严格幂稿 (6)](power.md)的容量消失列。再用该稿第二次选尺度，额外要求 $2^M\le\sqrt{R/r}$，使所选尺度仍在 (5) 中。由[平面投影排除](projection.md)得矛盾。

故 $B_R\lesssim J_R$。按 $B_R-B_{R/2}\asymp J_R$ 迭代得 (2) 的幂。此时 $T_r\lesssim r$，(4) 与固定倍率比较给正臂上界。自由臂下界用[接线稿末段][arm]的远盒簇体积一、三矩与 Hölder，距离只需固定倍率。即得 (2) 全部结论。

[base]: ../20261211-tangent-uniqueness/higher/bootstrap.md
[mag]: ../20261211-tangent-uniqueness/paper/magnetization.tex
[bar]: ../20261211-tangent-uniqueness/paper/barrier.tex
[wired]: ../20261211-tangent-uniqueness/paper/wired.tex
[record]: ../20261211-tangent-uniqueness/paper/record.tex
[shell]: ../20261211-tangent-uniqueness/paper/shell.tex
[hit]: ../20261211-tangent-uniqueness/paper/hit.tex
[arm]: ../20261211-tangent-uniqueness/core/wired.md
[dss]: https://arxiv.org/abs/2107.09243
[ads]: https://arxiv.org/abs/1311.1937
