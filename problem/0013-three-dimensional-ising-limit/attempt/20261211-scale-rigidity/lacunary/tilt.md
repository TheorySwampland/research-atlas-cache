# 真面改变密度后的保序性

固定实际磁切线。沿用[有界正权 (1)–(4)](elliptic.md)、[带权传递 (3)–(5)](hodge.md)及其输入。另用 t13v 的[随机乘子 (4)][weight]和[积分梯度 (3)、(6)][smooth]、03 [标记正则 (1)][reg]。均保留候选状态。这里的密度只乘在**真面边际**上。

## 条件与结论

$D$ 是以固定正磁参考 $F_*$ 为准的物理梯度，$D^*D=H$，$M=M_2^{F_*}$，$k$ 与 $c_{F_*}$ 是两根核。写 $d\mu=\pi(d\xi)M(dy)$，$\mathcal B$ 表示 $\pi M M$ 上的二次空间。$p$ 为实常数加紧支光滑函数，有严格正下界。取正高度紧支有界读数 $F$ 的零面预测
$$
          h=u_F,\qquad C^{-1}\le h\le C,\qquad E h=1 .
$$
允许 $F$ 含其支撑内的面迹，或该紧集的全部场资料。对 $h$ 用 $b_h=D h$ 和 $c_h=c_F$，定义
$$
 c_{\log h}(y,z)=\frac{c_h(y,z)}{h}
                           -\frac{b_h(y)b_h(z)}{h^2}.
$$
假设
$$
                2 k(y,z)+c_{\log h}(y,z)\ge0
                   \qquad \pi M M\text{ 几乎处处}.                  \tag{1}
$$
令 $T_{p,h}$ 为 $L^2(h\pi)$ 中闭型 $E[h\int p |D u|^2 dM]$ 的算子，型域仍为 $\operatorname{Dom}H^{1/2}$。则
$$
 \boxed{\begin{aligned}
       &\operatorname{Dom}T_{p,h}=\operatorname{Dom}H,\\
       &Du\ge0\quad\Longrightarrow\quad
                           D e^{-sT_{p,h}}u\ge0 \qquad(s>0),\\
       &Du,Dv\ge0\quad\Longrightarrow\quad
                   E[h u v]\ge E[h u] E[h v] .
 \end{aligned}}                                                     \tag{2}
$$
两项符号结论取实型域向量，梯度序均按 $\mu$。后文将 (1) 用在[正距白报告](report.md)给出的后验。

## 共同算子核

记 $m=M(\mathbb R^2)$，对某个 $\rho<1$，由[随机乘子 (4)][weight]取 $d=1$、$Z=m$ 后在物理能量的二幂频带内求和，
$$
                E[m\int |Du|^2 dM]\le C\|(1+H)^\rho u\|^2 .
                                                                    \tag{3}
$$
确实先对截止 $N$ 的向量用 $C N^{2r}\|u\|^2$，再取 $r<\rho<1$。有限频带之和的极限可由梯度收敛后的逐点子列辨认。$D\log h$ 全局有界，按 [07 联合型的全局比较][form]及链式法则。因此对正高度预测 $u$，
$$
              T_{p,h}u=T_p u-\int p D\log h\,D u\,dM .
$$
右端末项的二次范数由 (3) 右边的平方根控制。公式先对有界型核向量配对，对 $h$ 用乘法法则，再按型稠密延拓。由[有界正权 (1)](elliptic.md)，这些预测为 $T_p$ 和 $H$ 的同一算子核，故该公式延到 $\operatorname{Dom}H$。把右边末项作用于 $(\lambda+T_p)^{-1}$，由图范数等价及谱插值，算子范数为 $O(\lambda^{\rho-1})$。于是在大 $\lambda$ 时 $\lambda+T_{p,h}$ 从此域满射，证明 (2) 首项及共同算子核。

## 联合型

在 $L^2(h p\mu)$ 取[带权传递](hodge.md)的初始测试 $\mathscr C$。记 $D_{p,h}$ 为改变两边测度后的同一梯度，$\delta_{p,h}=D_{p,h}^*$，$d$ 保留同一个反对称微分。取
$$
       \mathfrak h_{p,h}(v)=\|\delta_{p,h}v\|_{h\pi}^2
                 +\tfrac12\|\sqrt{h p(y)p(z)}\,d v\|_\mathcal B^2 .
                                                                    \tag{4}
$$
因为 $\delta_{p,h}$ 闭且 $d$ 可闭，该型可闭。其闭包算子记为 $K_{p,h}$。有界向量 $v$ 若在无权联合型域中，就在 (4) 的闭包中。事实上取[带权传递](hodge.md)中同一份共同有界的型逼近，可使 $d v_n\to d v$、$\delta(p v_n)\to\delta(p v)$。对额外项
$$
           \delta_{p,h} v_n=\delta(p v_n)
                           -\int p v_n D\log h\,dM
$$
取 $\mu$ 几乎处处的收敛子列，因 $m$ 有二次矩，支配收敛即可。这里 $\delta=D^*$ 是无权伴随。

对正高度预测 $u$ 有 $Du$ 有界且入无权联合型，$d Du=0$。由共同算子核，对所有 $u\in\operatorname{Dom}T_{p,h}$ 同样有 $Du$ 入 (4) 的型域，$d Du=0$。故
$$
     e^{-sK_{p,h}}D u=D e^{-sT_{p,h}}u
                           \qquad (u\in\operatorname{Dom}H^{1/2}).
                                                                    \tag{5}
$$
这是[带权传递 (4)](hodge.md)的同一证明，在 $u\in\operatorname{Dom}T_{p,h}^{3/2}$ 时对 (4) 任意型域向量配对，得到 $K_{p,h}D u=D T_{p,h}u$，再解热方程。

## 绝对值的代价

对实 $v\in\mathscr C$，置 $w=\sqrt h\,v$，$A_y=D_y\log h/2$，$I(w)=\int p_y A_y w_y M(dy)$。$w$ 仍在 $\mathscr C$，因为 $\sqrt h$ 可在值域外作光滑延拓。写 $p_y=p(y)$，下列双重积分一律取同一面记录并对记录平均。由链式法则，
$$
  \mathfrak h_{p,h}(v)=
   \|\delta(pw)-I(w)\|^2+\tfrac12
      \|\sqrt{p_y p_z}\,[d w-A_z w_y+A_y w_z]\|_{\mathcal B}^2 .
                                                                    \tag{6}
$$
先看展开中的两项纯平方。无 $A$ 项为 $\mathfrak h_p(w)$。纯 $A$ 二次项之和为 $E\iint p_y p_z A_z^2 w_y^2\,dM_y dM_z$，换绝对值不变。

交叉项为
$$
  -2 E[\delta(p w) I(w)]
          -2 E\iint p_y p_z (d w)_{yz} A_z w_y\,dM_y dM_z .
$$
首项分部时使用
$$
 \begin{aligned}
 D_y I(w)&=\int p_z[(D_y A_z+2c_{F_*}(y,z) A_z)w_z
                                      + A_z D_y w_z]\,dM_z,\\
 D_y A_z+c_{F_*}(y,z)A_z&=\tfrac12 c_{\log h}(y,z).
 \end{aligned}
$$
第一式的积分是型域导数。$w$ 是位置窗与光滑预测函数的有限和，所以只须对 $\int f b_h dM$ 用 [03 标记正则 (1)][reg] 再作乘积微分。第二式是[积分梯度 (6)][smooth]的第一行配链式法则。$|c_{F_*}|+|c_h|\lesssim\sqrt k$，[同稿 (3)][smooth]给 $\sqrt k$ 行和的任意有限阶矩，因此这里涉及的线性核都绝对可积。

将 $(d w)_{yz}=D_z w_y-D_y w_z+c_{F_*}(w_y-w_z)$ 代回，含 $D_y w_z$ 的项相消。余下
$$
 \begin{aligned}
   &-E\iint p_y p_z\, c_{\log h}(y,z)\, w_y w_z\,dM_y dM_z\\
   &\quad-2 E\iint p_y p_z A_z
                [w_y D_z w_y + c_{F_*}(y,z)w_y^2]\,dM_y dM_z .
 \end{aligned}
$$
第二行在换绝对值时不变。可先用 $\sqrt{w^2+\epsilon^2}-\epsilon$，再用有界一阶导数和上述行和支配收敛。这个平滑属于无权联合型域，可将确定的位置变量与有界预测坐标作光滑分离逼近，乘 $h^{-1/2}$ 后亦可如此。记录梯度及跳差收敛用[带权传递](hodge.md)的绝对值逼近，$I$ 和额外乘法项再用 $m$ 的二次矩。故 (6) 的比较可在 (4) 的闭包内使用。

最后 $\mathfrak h_p(w)$ 的记录导数项在取绝对值时不增，跳差的变化量按[带权传递的计算](hodge.md#取绝对值)恰为
$$
        -2 E\iint p_y p_z k(y,z)
                    (|w_y w_z|-w_y w_z)\,dM_y dM_z .
$$
该差可积，由原跳差平方支配。合并得
$$
 \mathfrak h_{p,h}(|v|)-\mathfrak h_{p,h}(v)
   \le - E\iint p_y p_z(2k+c_{\log h})
                        (|w_yw_z|-w_yw_z)\,dM_y dM_z\le0 .
$$
闭型下半连续延到整个域。由非负输入预解式的极小元比较，$e^{-sK_{p,h}}$ 保持非负。于是 (5) 给 (2) 第二项。$p,h$ 有上下界，$T_{p,h}$ 的零空间仍只有常数。对 $\langle u,e^{-sT_{p,h}}v\rangle_{h\pi}$ 求导得 $-E[h\int p\,Du\,D e^{-sT_{p,h}}v\,dM]\le0$，送 $s\to\infty$ 即为末项。

[weight]: ../../20261211-ising-kac-fold/mirror/weight.md
[smooth]: ../../20261211-ising-kac-fold/path/smooth.md
[reg]: ../../20261211-ising-c4-03-even-channel/regular.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
