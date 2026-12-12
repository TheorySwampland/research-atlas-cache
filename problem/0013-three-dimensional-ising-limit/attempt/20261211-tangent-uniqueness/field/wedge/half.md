# 从大虚度实核直接到半虚度

**条件短法。** 以 07 [实射线 (1)–(4)](../../../20261211-ising-c4-07-radial-comparison/pole/ratio.md) 的候选链为前提，另用本端[有限段探测器 (1)–(2)](detector.md)及末节的类空配对。本页说明同一全内部结论可覆盖 $d\ge1/2$，其中 $d$ 表虚度平方比。只在原有 $d'>1$ 一侧用有侧实核。与 08 [同号核的交换 (1)](../../../20261211-ising-c4-08-even-spectrum/screen/cross.md) 所探索的全小虚度路线无依赖关系。本法仍有门槛，未得 $d\downarrow0$ 的结论。

写 $\delta=\beta-1/2<1/4$。沿用 07 记号 $J,m,M,\Phi,h_X(L),P_L$，取 $A_q=\mu(\ell(qx))$，$\ell=\cos$ 或 $\sin$，并记
$$
             f_d(s)=(s+d)^{-1},\qquad V_q(d)=J f_d(m^2/q^2).
$$
对任意 $d_{\min}>\sin^2(\pi\delta)$ 和固定紧段 $I_0\subset[d_{\min},\infty)$，有共同 $\eta>0$，使每个 $q\ge1$ 和 $d\in I_0$ 满足
$$
 \boxed{\qquad
 \inf_{c\in\mathbb R}\|P_1(A_qV_q(d)-c\Phi)\|
                               \le C_{I_0} q^{-\eta}.
 \qquad}                                                          \tag{1}
$$
其余带和系数如 07 (1)，用同样的换元、望远镜与复参数插值即可。因 $\delta<1/4$，可取 $d_{\min}$ 严格小于 $1/2$。

## 先近似输入，保留大虚度的真实支撑

已有 07 结论覆盖 $[1,\infty)$。只需考虑 $d\in[d_{\min},1]$。记 $u_0=2\arccos\sqrt{d_{\min}}/\pi$。先选 $\eta>0$ 小于 07 [磁偶极和等虚度所需余幂](../../../20261211-ising-c4-07-radial-comparison/pole/ratio.md#余项列)，也小于该稿 $d=2$ 在充分高负质量图中已有的余幂。再取 $\sigma$ 满足
$$
             \frac{(\delta+\eta)u_0}{1-u_0}
                    <\sigma< 1-\beta-\eta .                        \tag{2}
$$
这在缩小 $\eta$ 后可行，因为 $1-\beta+\delta=1/2$。有固定 $I\Subset(1,\infty)$ 与 $\epsilon>0$，对每个预定的有限 $k$ 可取实光滑密度 $\chi_{q,d}$，使
$$
 \begin{gathered}
  \operatorname{supp}\chi_{q,d}\subset I,\quad
  \int\chi_{q,d}=0,\qquad \|\chi_{q,d}\|_{C^k}\le C_k q^\sigma,\\
  \sup_{s\ge0}(1+s)
    \left| f_d(s)-f_2(s)-\int\chi_{q,d}(a) f_a(s)\,da\right|
             \le C_k q^{-\delta-\eta-\epsilon}.                    \tag{3}
 \end{gathered}
$$

证明在 $C([0,\infty])$ 的实 Banach 空间内进行。置 $F(a)(s)=(1+s)(f_a(s)-f_2(s))$。取实连续泛函 $\lambda$，$\|\lambda\|=1$。取固定 $\tilde d>1$ 充分近一，令 $\tilde u_d=2\arccos\sqrt{d/\tilde d}/\pi$。如 t16x [参数带的换元](../../../20261211-ising-kac-fold/generator/lens.md#取对数后在条带插值)，在 $0\le\Re w\le b<1$ 上，
$\lambda F(\tilde d\cos^2(\pi w/2))$ 全纯于内部且一致有界。取 $\tilde u_{d_{\min}}<b<1$，则目标 $\tilde u_d$ 在带内部紧段，左边线的调和测度总量至少 $1-\tilde u_{d_{\min}}/b$。截去高度两尾只损失任意小的共同调和测度。左边线上的参数为 $\tilde d\cosh^2(\pi\Im w/2)>1$。因此对任意固定 $\theta<1-u_0$ 充分接近 $1-u_0$，先定 $\tilde d$ 再定 $b$ 充分近一，存在包含二的紧区间 $I'\Subset(1,\infty)$ 使
$$
             |\lambda F(d)|\le
                    C\big(\sup_{a\in I'}|\lambda F(a)|\big)^\theta.
$$
取 $\sigma'<\sigma$ 足够近，仍有 $\sigma'\theta/(1-\theta)>\delta+\eta+2\epsilon$，其中 $\epsilon>0$ 充分小。由
$C x^\theta\le q^{\sigma'}x+C' q^{-\sigma'\theta/(1-\theta)}$
和 Hahn–Banach 分离，$F(d)$ 距实绝对凸包
$q^{\sigma'}\operatorname{absconv}\{F(a):a\in I'\}$
至多 $C' q^{-\delta-\eta-2\epsilon}$。取有限和近似。展开 $F(a)$ 后，二处补偿点自动使总质量为零，变差至多 $2q^{\sigma'}$。用宽 $q^{-\kappa}$ 的单位积分实光滑窗卷积，并消去前 $l$ 个正次矩。先定 $\kappa>0$ 使 $(k+1)\kappa<\sigma-\sigma'$，再定 $l$ 使 $(l+1)\kappa>\sigma'+\delta+\eta+2\epsilon$。在固定稍大的 $I$ 上 $F$ 有任意固定阶一致界，故得 (3)。

## 对接纪录列

以下只列从 07 证明替换输入时的费用，保留几何、真实局域性与紧性的原前提。若 (1) 失败，按 07 (2) 对目标 $d_i$ 本身取纪录 $q_i,r_i,c_i$，在整枚紧段同时取上确界。于是 $r_i q_i^\eta\to\infty$，并有该式的增长界
$$
        w_i=(A_{q_i}V_{q_i}(d_i)-c_i\Phi)/r_i,\qquad
        \|P_L w_i\|\le C h_X(L)L^\eta\quad(L\ge1).
$$
换元只改 $q$，不动 $d$。以 $c_2$ 表同网同频的 $d=2$ 磁系数。省略下标 $i$，令
$$
   \chi=\chi_{q,d},\quad V_\chi=\int\chi(a)V_q(a)\,da,\qquad
   H_\chi=\int a^{-1}\chi(a)\,da,\quad e_{\cos}=1,\quad e_{\sin}=0 .
$$
由 $\|V_q(1)\|\lesssim q^\delta$，(3) 给
$\|V_q(d)-V_q(2)-V_\chi\|\lesssim q^{-\eta-\epsilon}$。因此
$$
       w_i=\frac{A_q V_\chi+(c_2-c_i)\Phi}{r_i}
                      +O(q^{-\epsilon'})                         \tag{4}
$$
在某个固定高负质量图中成立，$\epsilon'>0$。这里仅 $A_qV_q(2)-c_2\Phi$ 需要 07 的负图结论。逼近误差用全范数，未乘外资料的覆盖数。任意固定时空涂抹后 (4) 可取任意固定正能量图，因总窗迅降。

按 [11 接合 §4.1、§4.3](../../../20261212-ising-11-scale-rigidity/glue.md) 的用法，取 [t16w 相反调制 (1)、(5)](../../../20261211-conformal-locality/light/beat.md) 中 $K=R=q$、密度 $\chi$、纵向零阶点窗的 Hermitian 型 $B^\pm$。按余弦或正弦合并。取
$$
        P^\pm=\frac{-B^\pm+
                    (e_\ell H_\chi+c_2-c_i)\partial_v\phi}{r_i}.   \tag{5}
$$
此处及下文按所用总窗共同平移涂抹。使用以下四项。

* **两份代表与真空腿。** (5) 仍有相同的精确真空腿。外横频 $k$ 引起的 $k^2\mp2qk$ 偏移，代价至多 $C q^{\delta-1+\sigma+\eta}(1+|k|)^2$，对 $k$ 一阶导数也够。分母沿偏移路径下界为 $c_I(1+m^2/q^2)$，因 $I$ 离一有正距。恒等磁项换成 $H_\chi\Phi$ 的图误差 $O(q^{-2+\sigma+\eta})$。按 (2) 二者均为严格负幂。与 (4) 结合，在 11 §4.3 的共同真空腿图、纵推模与零旋转模中，须先合并分子再估总窗和截断尾。
* **真管。** 对共同真空腿仍用 06 [双向取值 (1)–(9)](../../../20261211-c4-06-exterior-response/jetcheck/chart.md) 和[单向真管 (1)–(3)](../../../20261211-c4-06-exterior-response/jet/causal.md)。对应有号测度 $\chi(a)\,da$ 总质量零，变差 $O(q^\sigma)$，支在固定 $I$，满足原稿的 $q$ 上盖。恒等磁项同该稿加回。实际所需的任意高幂精度是对 (5) 的**精确**真空腿，故在选精度时吸收 $r_i^{-1}$ 及磁系数的固定幂即可。没有将 (4) 的普通负幂当成 [11 接合 (4)](../../../20261212-ising-11-scale-rigidity/glue.md) 的高精度上边。真管外径、横频保护、终端锥与角平均仍沿 11 和 07 的参数次序。
* **图差与类空交换。** 选 $\sigma+\eta<\nu<1-\beta$。按[探测器 (2) 及类空交换](detector.md)，两岸差和 07 [倾斜楔棱 (7)–(8)](../../../20261211-ising-c4-07-radial-comparison/pole/edge.md) 所用的类空磁词交换，除后均有 $q^{-\nu+\sigma+\eta}$ 的余量。倾角变化本身有 $q^{\beta-1+\sigma+\eta}$。取 (3) 的 $k$ 覆盖所需有限阶，或对每项用实点质量的同一固定高阶消矩近似。$\chi$ 无须再缩成一枚点。棱上总窗的半径、平移光滑化等另外的 $q^{C\kappa'}$ 费用最后取 $\kappa'$ 小吸收。一次局域配对可直接将 (3) 的全范数误差与 [t16w 类空配对 (4)](../../../20261211-conformal-locality/light/spacelike.md) 结合，固定磁词任意长。
* **整缝投影。** [t16w 整缝外投影 (3)](../../../20261211-conformal-locality/light/exterior.md) 在固定总窗上直接读光滑密度版本的四分之一圈，取上项两岸差。得到 $C q^{-\nu+\sigma+\eta}\exp(C n)+o(1)$。磁扣项实，(4) 的误差只付联合投影范数一。故先取充分小的固定覆盖系数，再选固定高通门槛，仍有 07 需用的小量。其后变宽删除与接合用 (5) 的同一共用波。

所有需要 $\chi$ 有限阶的图界和支撑比较只涉及固定有限组。对随后任意的固定磁词也可逐词重选 (3) 的逼近，因为这时只对同一 $w_i$ 取独立的局域配对。若要一份密度同时覆盖全部固定阶，可取 $k\to\infty$ 的缓慢对角，先在 (2) 中给 $\sigma,\epsilon$ 各留一段固定余量，再按 $k$ 吸收 (3) 的常数。

这样 07 [实射线稿的投影、紧性与原列偶极判别](../../../20261211-ising-c4-07-radial-comparison/pole/ratio.md#投影的实性及两根零旋转) 均可继续使用，和 $\|P_1w_i\|=1$ 矛盾，得到 (1)。本法改进的原因是输入近似的总变差由**型的两岸差余幂**支付，输出纪录只须保有较小的 $\eta$。若将大虚度的低质量余项先逐项估模，再作参数延拓，便会遇到[实射线反测](sharp.md)的限制。
