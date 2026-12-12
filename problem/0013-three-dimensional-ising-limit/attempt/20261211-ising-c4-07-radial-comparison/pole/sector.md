# 全正虚度比及一个共同复扇区

ising-07，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。对象为原格得到的所有实际磁切线，二点在距离一取一。合并 02、06、08、11、t16v、t16w、t16x 及本端的候选结果。以下按各稿前提给条件推导，尤其保留真实磁场网和增广网的识别、位置概率及二次型、两岸差、原格条件比较和镜奇磁秩一。**没有从此确定系数、得到压力的反向不等式或证明 Comparator C。**

## 结论

用[比例稿 (1)–(2)](ratio.md)的规范。$m$ 为单磁输入质量，$M$ 为全奇输出质量，$J=J_X$，$\Phi_X=J1$，$g_X(R)=\sqrt{K_X(R)}$，$h_X(L)=g_X(1/L)/\sqrt L$，$P_L=\mathbf1_{M\le L L_0}$，$X^{[L]}=X(\cdot/L)/g_X(1/L)$。置
$$
      W_{X,q}(d)=\mu_X(\ell(qx))J[(d+m^2/q^2)^{-1}],
                         \qquad\ell=\cos,\sin .
$$
有共同 $\eta>0$，对每条切线有函数 $a_X(d)$，在
$$
       \mathcal S=\left\{d\ne0:
                 |\arg d|<\frac{\pi\eta}{\eta+\delta}\right\},
                    \qquad \delta=\beta-1/2\in(0,1/4)
$$
全纯，正实轴取实值，正弦支恒零。

对每个紧集 $K\Subset\mathcal S$，$0<\epsilon<\eta-(\eta+\delta)\max_{K}|\arg d|/\pi$，均有
$$
 \boxed{\begin{aligned}
     |a_X(d)|&\le C_{K,\epsilon},\\
     \|P_L(W_{X,q}(d)-a_{X^{[q]}}(d)\Phi_X)\|
        &\le C_{K,\epsilon}\, h_X(L)(L/q)^\epsilon,\qquad
                  1\le L\le q,\quad d\in K .
 \end{aligned}}                                                    \tag{1}
$$
特别 $d$ 可在**任一**正实紧段内变化，余幂可取一个共同正常数。$W$ 和主项中的 $a$ 同乘 $d$ 即为 06 的分子规范。常数不宣称对趋零、趋向无穷的 $d$ 一致。取 $q=1/t$ 按单位反向换元，(1) 等价于
$$
 \|\mathbf1_{M\le L_0 t}(W_{X,1}(d)-a_X(d)\Phi_X)\|
                 \le C_{K,\epsilon}\, h_X(t)t^\epsilon,\qquad 0<t\le1 .
                                                                    \tag{2}
$$
若 $s>\delta$，在 (1) 按质量二幂求和得到 $(1+M)^{-s}$ 负图的 $O(q^{-\epsilon'})$，$0<\epsilon'<\min(\epsilon,s-\delta)$。紧段内的参数导数可用稍大紧集的 Cauchy 公式。特别在任一固定 $d_0>0$ 展开到第 $j$ 项只多付 $C_K^j$，半径可取 $d_0$ 的固定正比例。

## 只需处理小虚度比

大于一的部分与一的邻域先用[比例稿 (4)–(5)](ratio.md)，不使用本页。固定一枚 $e=2$，将上述 $\eta$ 取得严格小于该处及等虚度处某充分高负图上的余幂，也小于 $1/20$ 与 [08 磁偶极 (1)][dipole]的 $\gamma$。于是只剩 $I\Subset(0,1)$，$\eta$ 不依赖 $I$。沿实轴在 $P_1$ 上取最佳实磁系数 $c_{X,q}(d)$，余项范数记作 $r_{X,q}(d)$。要证
$$
       \sup_{X,q\ge1,d\in I} q^\eta r_{X,q}(d)<\infty .             \tag{3}
$$
否则如[比例稿 (2)](ratio.md)取纪录列 $X_i\to X,\ q_i\to\infty,\ d_i\in I$，简记 $q=q_i,\ d=d_i,\ c=c_i,\ r=r_i$。该步骤只用了换元、$\|W_{X,q}(d)\|\le C_I h_X(q)$ 和 $P_1\Phi_X$ 的共同下盖。故在原列上
$$
   w_i=(W_{X_i,q}(d)-c\Phi_{X_i})/r,\quad
   q^\eta r\to\infty,\qquad
   \inf_{a\in\mathbb R}\|P_1(w_i-a\Phi_{X_i})\|=1,\qquad
   \|P_L w_i\|\le C_I L^\eta h_{X_i}(L)\quad(L\ge1).                \tag{4}
$$
取 $z_i(F)=ib\widehat F(a,b,k)w_i$，相位 $au+bv-ky$，$2ab=M^2+k^2$。下节证明紧性所需的接法，再用一次波的局域判别。

## 强紧性的输入

照 06 [角平均 (1)–(4)][fan]与[比例稿 (3)](ratio.md)的几何，$N=\log q$。取固定光滑紧支实总窗。按 (4) 的带上盖，$z_i$ 有各阶能量图及纵推、保持 $b$ 的零旋转的共同一阶模。以下列出小虚度比时必须替换的输入。

### 角平均

用 11 [接合 §8][glue] 的 $d(\chi_d-\chi_e)$ 与局域磁导数，其中 $\chi_d,\chi_e$ 是宽 $q^{-\tau}$、质量一、消够多阶矩的光滑实窗。该稿的最佳系数和除数取 $dc,dr$。两枚极点的磁核分别取同号、反号边值。由 08 [两岸差 (1)][below]及 t16x [正切口 (5)–(6)][cut]，先选 $\eta<\nu_1<\nu_2<1/20$，再取 $\tau$ 充分小，后定消矩阶。真空腿合并后与 $z_i$ 在每个固定正图差 $O(q^{-\nu})$，某 $\nu>0$，两型差在充分高的两端负图亦有严格负幂。这一比较在 $D\le q^{1/4}$ 用低带分母的正隙、消矩和 $e$ 处的已知磁余项，高端用固定总窗的快降与单型粗图。未涂抹点的真空腿只用负图。实际代入有侧型时保留横向移位。真管和型之间的比较需要任意高精度，不能在那一步使用已撤移位的 $z_i$。

取 $b$ 的同一台阶 $N^{-4}$ 至 $N^4$。由 06 [对称真管 (1)][tube] 得半径 $O(N^5)$ 的真实对称插入，作用两次于真空的范数至多 $q^{C}$。

合并后撤台阶的低端用 $b\,db\,dk$ 和 (4)，故整波误差 $O(N^{-4})$，高端用共同高图。先用 t16x [半径 (2)–(3)][radius] 给某个固定 $N^{P_0}$ 以外的真面截尾及充分远的单侧锥幂界。然后以 t16v [推进磨光 (1)–(5)][soften] 代替平直楔的精确交换版本，使用 08 [同号真空交换 (5)][cross]。如该稿终端说明，取须控制的最大输入尺度 $N^{P_1}$，再把终端放在 $N^P$，$P>10P_1$ 并足够超过半径稿门槛。逐步翻倍不增开度，固定倍放宽后终端只需 $C N^{P_1/32}<(N^P)^{1/200}$。这里 $O(N^{-4})$ 只在终端换一次。磨光版的单锥和两锥逐积上盖在这有限段仍为距离的严格负幂。按 06 角平均稿选 $P_1>5P_0+2$，接 t16x 的秩估计及扇形估计，得
$$
           \Pi_j z_i(F)\quad\text{对每个固定旋转频率 }j
                                  \text{ 跨切线强预紧。}             \tag{5}
$$
锐横高通的版本照 06 角平均稿 (4) 后，先以固定实横卷积逼近，取投影后用普通误差。

### 定宽缝

这里不用本端[倾棱稿](edge.md)中单点型在任意两端图上交换的强假设。对 (4) 的点波，08 [半轴 (1)–(4)][half]只用真空交换和共同推进，把两份相反半轴核在远处各个中心的差压到任意固定对数负幂。各核的有限阶消矩按词长和所需对数幂选择，中心最多多对数个。于是满足 08 [后缀 (1)][suffix]，其中 $\lambda=\delta+\eta$ 有 $\beta+\lambda<2$，06 [光向降频 (1)][scan]的长度尾来自同稿余弦分割。后缀 (2) 及 t16x [有界传递 (1)][lift] 正给出固定宽带的平方和消失，所需各能量型尾由 (4) 给出。按[整条带反推 (9)–(10)](scan.md)只需两根光轴的严格降频。分块投影的普通范数为一，故最后可用固定紧支横卷积逼近锐高通。这笔误差不逐中心支付。

### 变宽区与缝外投影

采用 t16w [缝外 (1)–(6)][outside]的删区，固定竖条半宽 $d_0$，取 $|t|+|x_{\rm space}|<d_0/4$ 内的实总窗。真面至多读取多对数半径，按该稿 (5)，保留区正片的相对覆盖数
$$
                        n\le C A N/d_0+o(N).
$$
投影虚部使用本端[锐角菱形 (1)–(8)](diamond.md)，代入 t16x [联合导数 (1)–(5)][column]、[单纵窗 (1)–(4)][bank]及[截尾 (2)–(3)][tail]。

具体地先将最终虚部投影本身在普通范数逼近至任意固定精度，用上确界至多 $q^{B_*}$ 的实乘积表测试。只有实边的换腿误差付此幂，由法向截宽任意负幂及纵窗平滑支付。主项只付表的二次范数和 $q^{-\nu_1+\eta}\exp(Cn)$，$C$ 与所用截尾精度无关。先取 $A>0$ 充分小使该项趋零。用实紧支横卷积换回锐横高通时仍只付一次普通范数。

在 $|y|\ge AN$ 的变宽区用 11 [接合 §8，尤其 (12)][glue]。双向真管覆盖整个正快度段，只在负快度一段切换到小倾角的点型。需 08 真空交换 (1) 时按 t16v [第一槽 (1)–(3)][tomita] 付对楔 Tomita 图，切换型的负幂只在原普通图上用。该稿 §4.3 所需的同侧锥上盖用推进磨光稿末段，按固定辅助宽度的次数调整终端。选完实边和接合的精度后，再取固定足够大的 $k_0$。全过程无需把 $P^\pm$ 直接与任意测试算子交换。

于是按缝外稿 (1) 的两组删区合并及本端[竖条 (1)–(5)](slit.md)，得到对 $|k|>2k_0$ 的波 $z_i^>(F)$ 的实投影条件。$k_0$ 对总窗的小平移共用。适配零旋转在此仅平移横频，跳点窄带由 $b\,db\,dk$ 与 (4) 控制。由 (5) 及 06 [两根零旋转 (1)–(6)][compact]，高通波强预紧。撤高通和纵支撑按[比例稿 (3) 后](ratio.md#撤去横频及源的限制)给出任一固定实紧支光滑 $F$ 的 $z_i(F)$ 强预紧。

## 实局域与实轴余项

在可数稠密窗上共同取强极限，(4) 给测试连续性。由本端[剖面 (1)–(7)](profile.md)，相应点波分布 $W$ 有 $E^{-s}(1+b)^{-l}$ 上盖，$(\beta+\eta)/2<s<1/2$，且对源两侧分组、跨侧类空的任意磁词有实性。由 11 [接触 (1)–(4)][contact]、t16x [同伦 (1)–(4)][homotopy]，当 $F$ 支在半径 $t$ 的菱形时，
$$
                z(F)=W(F)\in V_X(Q_{16t}).
$$
真空实性在极限网用，末步经 t16w [短时间带 (1)–(2)][net] 恢复外部小盘的重采样。这里没有把单个楔实空间的交当作盘实空间。

取对纵向空间镜为偶、积分一的 $F_t$。由[纪录稿 (7)–(8)](record.md#直接在原列检出余项)，镜奇投影后的磁偶极估计仍为 $O(t^{\gamma-\eta})$，因为 $g_X(16t)$ 与 $g_X(t)$ 可比，系数可依赖 $t$。同稿末段在**原列**的 $M\le L_0$、$0\le k\le1$、$2L_0+2\le b\le2L_0+3$ 读到 $a\le b/2$，镜像后的逆三角不等式给出与 (4) 矛盾的共同正下界。故 (3) 成立。逐倍比较投影系数，给实轴上 (1) 的最佳实系数版，余幂为 $\eta$。

## 正轴两侧的延伸

对固定 $X$ 写 $G_X(d)=W_{X,1}(d)$，$B_t$ 是 $P_t$ 减去到 $P_t\Phi_X$ 的复正交投影。实轴最佳实系数的上盖也适用于复距离。对序列 $X_i,\ t_i\downarrow0$，在 $d=e^w$ 的对数平面，考虑
$$
       f_i(w)=\frac1{\log(1/t_i)}
              \log\frac{\|B_{t_i}G_{X_i}(e^w)\|}{h_{X_i}(t_i)} .
$$
在每个闭子带 $|\Im w|\le a<\pi$，由磁质量和分母的下界，
$$
          \|G_X(e^w)\|\le C_a (1+e^{-\Re w}),\qquad
          f_i(w)\le\delta+
                  \frac{C_a+|\Re w|}{\log(1/t_i)}.
$$
实轴上逐点有 $\limsup f_i\le-\eta$。在 $0\le\Im w\le a$ 对次调和函数 $\max(f_i,-1-\eta)$ 作条带比较。水平边的调和测度有指数尾，故可先在有限矩形上使用，竖边的线性增长乘指数小量趋零。再由反向 Fatou，
$$
                \limsup f_i(w)\le-\eta+(\delta+\eta)\Im w/a .
$$
下半带同理，送 $a\uparrow\pi$。照 t16x [参数带 (3)][lens]，以圆平均及移动圆心给紧集一致上界，得到 (2) 的复距离版本。这里用了整条正实轴的估计。单有 $d>1$ 时这个条带的实边并不完整。

记 $a_{X,t}(d)=\langle P_t\Phi_X,P_tG_X(d)\rangle/\|P_t\Phi_X\|^2$，为全纯函数。将 $t$ 和 $t'\in[t/2,t]$ 的近似一起投到 $P_{t'}$，用 $\|P_{t'}\Phi_X\|\asymp h_X(t')\asymp h_X(t)$ 得 $|a_{X,t}-a_{X,t'}|\le C_{K,\epsilon}t^\epsilon$。对二幂求和，$t\downarrow0$ 得局部一致的全纯极限 $a_X$，并保 (2)。在实轴由最佳实系数估计，它的虚部趋零，正弦时还可用横镜严格消去。由换元得 (1)。在先前的公共复邻域有 $a_X(d)=b_X(1-d)$，因而在 $d=1$ 的 $1-d$ 幂级数系数正是 02 [全倍率系数][coeff]。若同一 $X$ 的各阶余弦系数均为一，解析唯一性给 $a_X(d)=1/d$ 于整个 $\mathcal S$。这给 t16x [短长度 (B)][central] 所需的各紧段上盖，尚未否定该分支。

[dipole]: ../../20261211-ising-c4-08-even-spectrum/screen/dipole.md
[fan]: ../../20261211-c4-06-exterior-response/jet/fan.md
[glue]: ../../20261212-ising-11-scale-rigidity/glue.md
[below]: ../../20261211-ising-c4-08-even-spectrum/screen/below.md
[cut]: ../../20261211-ising-kac-fold/generator/cut.md
[tube]: ../../20261211-c4-06-exterior-response/jet/below.md
[radius]: ../../20261211-ising-kac-fold/modular/radius.md
[soften]: ../../20261211-tangent-uniqueness/harnack/rotation/soften.md
[cross]: ../../20261211-ising-c4-08-even-spectrum/screen/cross.md
[half]: ../../20261211-ising-c4-08-even-spectrum/screen/half.md
[suffix]: ../../20261211-ising-c4-08-even-spectrum/screen/suffix.md
[scan]: ../../20261211-c4-06-exterior-response/jet/scan.md
[lift]: ../../20261211-ising-kac-fold/mirror/lift.md
[outside]: ../../20261211-conformal-locality/light/exterior.md
[column]: ../../20261211-ising-kac-fold/mirror/column.md
[bank]: ../../20261211-ising-kac-fold/mirror/bank.md
[tail]: ../../20261211-ising-kac-fold/mirror/tail.md
[tomita]: ../../20261211-tangent-uniqueness/shell/ground/tomita.md
[compact]: ../../20261211-c4-06-exterior-response/jet/compact.md
[contact]: ../../20261212-ising-11-scale-rigidity/contact.md
[homotopy]: ../../20261211-ising-kac-fold/mirror/homotopy.md
[net]: ../../20261211-conformal-locality/escape/clock/local.md
[lens]: ../../20261211-ising-kac-fold/generator/lens.md
[coeff]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[central]: ../../20261211-ising-kac-fold/generator/central.md
