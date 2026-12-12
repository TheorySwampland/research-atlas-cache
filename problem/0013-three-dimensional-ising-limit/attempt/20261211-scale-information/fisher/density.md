# 大盒 Fisher 密度与纵横方向的二次矩

## 结论

ising-c4-04，Lacia。题定原格的任一实际磁切线 $X$ 加独立标准白噪声。对局部速度和增益 $(v,a)$，取 [创新稿](innovation.md) 的变形得分，在同心立方穷尽时记二次极限为 $S(v,a)$。选任一固定径向光滑紧支概率密度 $\chi$，$\chi_z(x)=\chi(x-z)$，设
$$
 \begin{aligned}
     U_i(z)&=S(\chi_z e_i,0),& V(z)&=S(0,\chi_z),\\
     M_{ij}(z)&=E[U_i(0)U_j(z)],&
     N_i(z)&=E[U_i(0)V(z)],\qquad P(z)=E[V(0)V(z)] .
 \end{aligned}
$$
各核有任意幂的空间衰减。定义
$$
 \begin{split}
    l&=-\tfrac12\int z_1^2 M_{11}(z)\,dz,\qquad
    h=-\tfrac12\int z_1^2 M_{22}(z)\,dz,\\
    b&=-\tfrac13\int z\cdot N(z)\,dz,\qquad
    k=\int P(z)\,dz .
 \end{split}                                                        \tag{1}
$$
则四常数均不依赖 $\chi$。对任意实三阶方阵 $H$ 和实数 $c$，有
$$
 \boxed{\quad
 \begin{aligned}
   \lim_{L\to\infty}\frac{E|S_{D_L,1}(Hx,c)|^2}{|D_L|}
    &=\lim_{\delta\downarrow0}q_\delta(H,c)=:q(H,c)\\
    &= 2h\,|(\operatorname{sym}H)^0|^2
       +(l-\tfrac43 h)(\operatorname{tr} H)^2
                +2b c\operatorname{tr}H+k c^2 .
 \end{aligned}
 \quad}                                                             \tag{2}
$$
$D_L=(-L,L)^3$，$\operatorname{sym}H=(H+H^\top)/2$，上标零取无迹部，矩阵范数取 Frobenius 范数。$q_\delta$ 是 [创新稿 (1)](innovation.md) 的内区密度。特别有
$$
          h>0,\qquad k>0,\qquad
                l\ \ge\ \tfrac43 h+b^2/k .                         \tag{3}
$$
末式取等当且仅当 $X$ 有尺度律，此时场维数为 $-3b/k$。事实上
$$
        \inf_{c\in\mathbb R}\lim_{L\to\infty}
             \frac{J_L(X,-c I)}{|D_L|}
                   =9(l-\tfrac43 h-b^2/k)                          \tag{4}
$$
用 [面积稿 (1)](../area.md) 的记号。四个空间矩只用紧支速度，时间取一。比较 (2) 时，左端只读盒内仪器，计算 (1) 则读整个空间。

本页为条件证明，输入同 [创新稿](innovation.md)、[体积下界稿](volume.md)。消漂另用 [07 端](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md) 的候选链时，Comparator C 等价于 (3) 末式在全部实际切线取等。尚未证出取等。

## 紧支变形

以单位盒内的一致 $C^1\times C$ 范数计局部速度及增益。[创新稿 (4)](innovation.md#两域的系数比较) 给 $S(v,a)$ 存在，且距支撑至少 $s$ 的立方边界以内的有界域近似误差在二次范数为任意 $O_N(s^{-N})$，这里要求域在支撑周围包含半宽 $s$ 的整立方。局部得分与全部只读支撑以外报告的函数正交，因为后者的边际在变形下不变。对两个远隔局部得分，把第一个截成只读与第二个支撑分隔的小域，立得协方差任意幂的小量。这证明 (1) 绝对可积，也给以下所有局部切片相加时所用的一致衰减。

由正交不变性，$M$ 是实对称偶矩阵核，$N$ 奇，$P$ 偶。另有
$$
                         \int M(z)\,dz=0 .                           \tag{5}
$$
先在 $D_L$ 内计算，将 $U_j(z)$ 的有限域版本对 $z$ 积分得到常平移的得分，恒零。与中心的 $U_i(0)$ 有限域版本配对。支撑相交于 $D_L$ 的各 $z$ 均满足 $|z|\le C(L+1)$，故可将第一份读数截到中心的半径 $c|z|$ 内，余项一致任意幂小，主项和第二份正交。于是可作支配收敛得 (5)。

若 $v,a$ 支在半宽 $R$ 的任一立方，则
$$
       E|S(v,a)|^2\le C(1+R)^3
                     (\|\nabla v\|_\infty+\|a\|_\infty)^2.           \tag{6}
$$
写 $(v,a)$ 为 $(\chi*v,0)$ 加上 $\int \chi_z(x)(v(x)-v(z),a(x))\,dz$。后者逐片受右边范数控制，二次矩由上述协方差衰减求和。前者的得分为 $\int v(z)\cdot U(z)\,dz$，由 (5) 和偶对称，其二次矩恰是
$$
      -\tfrac12\iint
       (v(z+r)-v(z))^\top M(r)(v(z+r)-v(z))\,dz\,dr .
$$
用 $|r|\,\|\nabla v\|_\infty$ 支付差值，对每个 $r$ 有效 $z$ 的体积至多两倍支撑立方体积，得 (6)。各局部积分可先用有限域和 Riemann 和，由小盒界及线性传到极限。得分投影到任一有界子域仍是该子域的得分，故 (6) 也上盖同一变形在子域中的信息。

记 $\mu_r=r^{-3}E X(\psi(\cdot/r))^2$ 为 [精度稿](precision.md) 的尺度单位。选 $r_\delta$ 使 $\delta\mu_{r_\delta}=1$，于是 $r_\delta\to\infty$。缩放坐标 $x=r_\delta y$，把场按原高斯窗单位归一，将精度 $\delta$ 的报告换成同族实际切线的精度一报告。速度和增益成为 $v(r_\delta y)/r_\delta$ 和 $a(r_\delta y)$。因此
$$
      E|S_{D,\delta}(v,a)|^2\le C(1+R/r_\delta)^3
                     (\|\nabla v\|_\infty+\|a\|_\infty)^2             \tag{7}
$$
对任何有界域 $D$ 成立。常数对实际归一化切线一致。这里使用的是同一个宏观速度在新单位的导数界。对 $(Hx,c)$ 在 $D_L$ 内应用时，总可以在 $D_{2L}$ 外截为零而保持该导数界与 $L$ 无关。

## 固定正精度段和边界

先用 (7) 与 [创新稿 (7)](innovation.md#仿射速度及缓变速度) 得 $q_\delta(H,c)\le C(|H|+|c|)^2$，其中上盖可用 $\delta=1$ 的整段得分。故 $q=\lim_{\delta\downarrow0}q_\delta$ 存在。该稿 (7) 即给 (2) 第一行的下极限，依次送 $L\to\infty,\eta\downarrow0,\delta\downarrow0$。

为证上极限，令 $\theta_L$ 是光滑紧支速度和增益，在 $D_{2L}$ 内为 $(Hx,c)$，在 $D_{3L}$ 外为零，由固定截断按 [创新稿 (8)](innovation.md) 的规则伸缩得到。取 $\Lambda=D_{6L}$。对任一只读 $Z_1|_{D_L}$ 的 $F$，$\|F\|_2\le1$，用该稿的 $P_F$ 有
$$
 \begin{split}
 E[S_{D_L,1}(Hx,c)F]
   &=E[S_{\Lambda,\delta}(\theta_L) F]\\
   &\quad+\int_\delta^1 E\int_\Lambda
                   G_{\Lambda,u}(\theta_L)(x) P_{F,u}(x)\,dx\,du .    \tag{8}
 \end{split}
$$
第一项除以 $|D_L|^{1/2}$ 后由 (7) 给上极限 $C_{H,c}r_\delta^{-3/2}$。在 $D_{(1+\eta)L}$ 内，第二项由 Cauchy 和 $\|P_F\|\le1$ 在同一分母下给上极限 $(1+\eta)^{3/2}q_\delta(H,c)^{1/2}$，其中 $0<\eta<1/2$。这里用创新稿 (7) 的内区比较，在 $\Lambda$ 里看相同仿射速度即可，因为截断处距内区至少 $L/2$。

其余区域对固定 $\delta,\eta$ 在该分母下贡献趋零。确实，$D_{4L}$ 以外由创新稿 (5) 对全部速度片求和已是任意负幂小。中间区按单位立方分块，在每块上以 $\mathcal G(\nabla v(y),a(y))$ 作近似，$v,a$ 为 $\theta_L$ 所用的固定截断，$y$ 是小块中心除以 $L$。由创新稿 (8) 的证明，近似误差合计的二次范数为 $O_\delta(L^{1/2})$。仿射系数是有限个固定平稳空间场的有界线性组合。把这有限组场逐个截在绝对值 $T$ 以内，丢掉的部分合计二次范数至多 $\epsilon_\delta(T)L^{3/2}$，$\epsilon_\delta(T)\to0$。这是各场在 $J=[\delta,1]$ 和单位空间盒上的平方可积性。剩余的有界部分用 [创新稿 (9)](innovation.md#终端读数的外部创新)，配对至多 $C_{\eta,\delta,T,N}L^{3-N}$。先送 $L\to\infty$ 再送 $T\to\infty$ 即得所称结论，均对 $F$ 一致。该步不要求 $P_F$ 在远区的二次范数小。

在 (8) 取上确界后，依次送 $L\to\infty,\eta\downarrow0,\delta\downarrow0$，得到 (2) 第一行。特别是上界未把速度硬截在观测边界再对其求空间导数。

## 由紧支系数恢复仿射密度

对 [创新稿 (8)](innovation.md) 中的 $v_L,a_L$，有
$$
 \lim_{L\to\infty}L^{-3}E|S(v_L,a_L)|^2
                        =\int q(\nabla v(y),a(y))\,dy.                \tag{9}
$$
先在 $D_{AL}$ 取该稿 (8)，由 (7) 去掉低精度段，再将最终得分换成整空间得分。末次替换由每片 (4) 型局部化给任意负幂误差，支撑距边界至少 $L$。由 (6)，左侧的 $(v_L,a_L)$ 也可换成 $\chi*(v_L,a_L)$，因为差的速度一阶导数和增益上确界都是 $O(1/L)$。

用 $M,N,P$ 计算卷积后的左侧。$M$ 项用 (5) 后的差值公式，在 $z=L y$ 换元，极限为
$$
      -\tfrac12\iint
         ((\nabla v(y)) r)^\top M(r)((\nabla v(y)) r)\,dr\,dy .
$$
由旋转和镜像，矩阵 $-\frac12\int (p\cdot r)^2 M(r)\,dr$ 恰是 $h|p|^2 I+(l-h)p p^\top$。故由 Plancherel，此项为
$\int h|\nabla v|^2+(l-h)(\operatorname{div}v)^2$，积分作用于两项。交叉项先用 $N$ 奇性把 $a(y+r/L)$ 减去 $a(y)$，由 $\int r_j N_i(r)\,dr=-b\delta_{ij}$ 和分部积分得到 $2b\int a\operatorname{div}v$。增益平方项为 $k\int a^2$。各换元可由二次差商界和核的绝对矩支配。于是
$$
 \int q(\nabla v,a)
    =\int\left[h|\nabla v|^2+(l-h)(\operatorname{div}v)^2
                      +2b a\operatorname{div}v+k a^2\right].          \tag{10}
$$

由 $q$ 消去反对称部分且正交不变，它是 $|(\operatorname{sym}H)^0|^2,(\operatorname{tr}H)^2,c\operatorname{tr}H,c^2$ 的线性组合。只须将对称矩阵正交对角化，使用特征值置换不变即可。对紧支 $v$ 有
$$
 \int |(\operatorname{sym}\nabla v)^0|^2
           =\tfrac12\int|\nabla v|^2+\tfrac16\int(\operatorname{div}v)^2.
$$
故 (10) 确定全部系数，先取纯增益，再取非零无散速度，再取非零散度配任意增益。这给出 (2) 第二行和四常数的窗无关性。

## 严格性

若 $q(H,c)=0$，则由第一行得仿射得分次体积。按 [体积下界稿 (3)–(8)](volume.md#删除一枚固定立方) 的证明，所有固定域上的同一得分恒为零。原证明对速度 $x$ 只用了改变原点差一个常平移、单位片上增长至多一次、换尺度后仍为同一个速度，三者对 $Hx$ 均成立。对磁柱特征函数约去白噪声，即得 $e^{c s}X(e^{sH}\cdot)$ 对每个 $s$ 同律。这里对经过有限变换的任意紧支测试再使用零导数即可。

取 $H=0,c=1$，非零二点排除该结论，故 $k>0$。取 $H=\operatorname{diag}(1,-1,0),c=0$，沿第一轴放大距离将使二点趋零，与单位距离二点正矛盾，故 $h>0$。最后取 $H=I$ 并优化 $c$，由 (2) 的非负性及上段即得 (3)–(4)。若有尺度律，相应速度加维数的得分在各有限域都为零，故反向同样成立。

本计算识别了精确体积系数。只用平移恒等式和紧支变形的二次型正性会给 $l\ge b^2/k$。额外的 $4h/3$ 来自全仿射内区的非负二次型及旋转消失。尚不知如何消去其余非负差。
