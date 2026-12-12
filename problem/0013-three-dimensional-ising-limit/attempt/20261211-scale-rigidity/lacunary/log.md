# 首态梯度的倒数位置权

固定实际归一磁切线，沿用[径向单频](frequency.md)、[带权联合型](hodge.md)、07 [Picone 公式 (1)–(5)][picone] 与[首态单重][strong]各自候选输入。另用 07 [远端比较 (4)–(5)][majorant]、t13v [全平面行和 (3)–(4)][smooth]、03 [小片质量 (1)][mass]、[积分梯度 (1)][regular]、05 [两点核 (1)–(4)][kernel]。本页只用单位半径，所有常数对切线一致。$k(y,z)$ 表两位置核，和时间导数向量 $k_r$ 无关。

## 记号与结论

$A=D^*D$ 为物理时间，$D$ 取固定正磁窗 $h$ 的预测为参考，$D h=1$，$A h$ 有界。置
$$
 \begin{gathered}
       q_y=1+|y|^2,\qquad B=D^*qD,\qquad
       Bv=\lambda v,\quad E v=0,\quad \|v\|=1,\qquad G=Dv>0,\\
       M=M_2^{h},\quad d\mu=\pi(d\xi)M(dy),\qquad
       d\nu(y)=M(dy)/q_y,\quad m=\nu(\mathbb R^2),\quad F_y=q_y G_y .
 \end{gathered}
$$
$B$ 用最大型域，$\lambda$ 是非真空谱底，$v$ 是递增首态。按 t16v [二次权共同图 (1)][domain]，$v\in\operatorname{Dom}A$，故 $G$ 在无权联合型域 $\mathscr V$。下面的 $D_z\log G_y$ 始终指 $D_z G_y/G_y$，或先在有限对数值区间截断后得到的记录导数。令
$$
 \begin{aligned}
    W={}&\iint q_z |D_z\log G_y|^2\,\nu(dy)M(dz)\\
        &+\iint k(y,z)
          \left(\frac{F_y}{F_z}+\frac{F_z}{F_y}-2\right)M(dy)M(dz),\\
              \Gamma_q(\psi)&=\int q_z |D_z\psi|^2\,M(dz).
 \end{aligned}
$$
则存在一份记录量 $Y\ge1$，$E Y^p\le C_p$ 对所有固定 $p<\infty$，使对下述实标量测试成立
$$
 \boxed{\qquad
       E[\psi^2 W]\ \le\
                  C E[\psi^2 Y + m\,\Gamma_q(\psi)] .
       \qquad}                                                     \tag{1}
$$
测试取 $\psi$ 有界、在 $B$ 型域，且 $E[m\Gamma_q(\psi)]<\infty$。特别 $EW\le C$。$W$ 的第二项同时控制梯度比和倒数的线性增长，强于单用对数差的平方。参照向量用 $1/q_y$，这样主散度只花有界 $A h$。这也让 (1) 可用于[记录平均的高次截断](logarithm.md)。

## 两个位置的随机上盖

下文可将 $Y$ 扩大有限次，仍要求所有固定高矩一致。由[小片负矩][mass]和 [07 全平面尾][tail]，$m^{-1}$ 及 $\int q\,dM$ 都有全部固定高矩。另有
$$
 \boxed{\begin{aligned}
      \sup_z\int q_y \sqrt{k(y,z)}\,M(dy)&\le Y,\\
      \iint \frac{(q_y-q_z)^2}{q_y q_z}\,
                       k(y,z)M(dy)M(dz)&\le Y,\\
                          k(y,z)&\ge c>0\qquad(y\ne z).
 \end{aligned}}                                                     \tag{2}
$$
首行在标记边际几乎处处的版本已足够。核对如下。按 $1+|y|\asymp R,\ 1+|z|\asymp S$ 作二幂档。用[远端比较 (4)–(5)][majorant]的单位换元。设 $R\ge S$，$a_R$ 是尺度一与尺度 $R$ 参考窗的条件协方差，小档取一，则
$$
    a_R\le C R^{-p_*},\qquad a_R/a_S\le C(S/R)^{p_*},
        \qquad M|_R\lesssim a_R^2 M_R|_R,\qquad p_*>1 .
$$
$M_R$ 用尺度 $R$ 的参考，其在半径 $4R$ 内的总量至多 $Y_R/R$，$Y_R$ 有统一高矩。在距 $d=|y-z|\ge c_0 R$ 时 $k\asymp a_S^{-2}$，在 $d<c_0R$ 时两半径相当且 $k\asymp a_R^{-2}k_R$。后者换成单位尺度时 $k_R$ 无额外尺度因子。单位紧集上 $k_R$ 有正下盖，依[两点核 (4)][kernel]及 05 [小片比较 (1)][cell]。这给末行。

首行的远离档，在任一固定 $z$ 处，积分变量半径 $R$ 的费用至多 $C R a_R Y_R$。若 $R<S$ 直接用 $k\asymp a_R^{-2}$ 亦同。近距离档换参考到 $R$，在单位尺度上用[全平面行和 (3)][smooth]后费用同样至多 $C R a_R Y'_R$，$Y'_R$ 有统一高矩。这里近处各 $z$ 的上盖是共同的。二幂求和即得。

次行的远离档按 $R\ge S$，费用至多
$$
 C (R/S)^2 a_R^2 Y_R Y_S/(R S)
                       \le C R^{1-2p_*} S^{-3}Y_R Y_S .
$$
近距离档的比值至多 $C(d/R)^2$。按同一参考换元，用[跳项上盖 (2)][majorant]于单位紧集的截断坐标窗，得该档费用至多 $C a_R^2 Y''_R/R^2$，$Y''_R$ 亦有全部固定高矩。这里可将所有 $d<c_0 R$ 同时算入。求和即证 (2)。下文亦用 $|c_h|\le C\sqrt k$，见[全平面行和稿][smooth]。

## 参照向量的型

令 $p_N$ 为光滑封顶 $1+\int_0^{|y|^2}\chi(t/N^2)dt$，$\chi$ 非负光滑非增，近零为一、远处为零。记 $p=p_N$，则 $1\le p\uparrow q$。用[带权联合型 (3)](hodge.md)的 $\mathfrak h_p$。以
$$
                                V_y=\psi/q_y
$$
作标记测试，有
$$
     \limsup_{N\to\infty}\mathfrak h_p(V)
            \le C E[\psi^2 Y+m\,\Gamma_q(\psi)] .
                                                                    \tag{3}
$$
先在合法的测试上计算。$\delta=D^*$，故
$$
 \begin{aligned}
     \delta(pV)&=\psi L_{p/q} h-\int(p_y/q_y)D_y\psi\,dM_y,\\
     d V&= D_z\psi/q_y-D_y\psi/q_z+
                    c_h(y,z)\psi(1/q_y-1/q_z).
 \end{aligned}
$$
第一行的积分平方至多 $m\Gamma_q(\psi)$。$L_{p/q}h\to A h$ 二次强收敛，因差的权仅在半径 $\gtrsim N$，每个半径 $R$ 的二幂档的尺度范数为 $O(1)$，由 [07 参考窗 (1) 的远环证明][reference]有费用 $O(R^{-1-p_*})$。$A h$ 有界，$N\to\infty$ 先固定 $\psi$。第二行在 $p_y p_z M M$ 的平方积分由 $C m\Gamma_q(\psi)$ 和 (2) 次行乘 $C\psi^2$ 控制。

补充域的说明。$a_y=1/q_y$ 属于 $\mathscr V$，位置跳差可由 (2) 次行、紧截断及[全平面尾][tail]控制。对紧截断新增的跳差，也可按 $|\chi_R(y)-\chi_R(z)|\le C\min(1,|y-z|/R)$ 和该稿的 $\iint |y-z|^2 k\,d\pi M M<\infty$ 去掉。对有界 $\psi$ 的乘积，唯一需额外处理的是记录梯度部分，因为 $\pi M$ 的记录边际不是 $\pi$。先将 $\psi$ 乘光滑 $\theta(m/L)$，$\theta$ 近零为一，支在 $[0,2]$。$m\in\operatorname{Dom}\sqrt A$，有
$$
                    D_z m=2\int c_h(y,z)\nu(dy).
$$
这是[积分梯度 (1)][regular]及[全平面积分 (6)][smooth]的特例，截断权后取极限，梯度按 (2) 有全部固定高矩的共同上盖。该计算也给 $m$ 的预测代数逼近，在记录梯度的 $L^4(\mu)$ 收敛。具体先用紧支位置积分，按[积分梯度][regular]的有限宽度逼近，再将固定宽度的光滑磁窗条件矩用有限位置和逼近；各步可在固定紧片逐窗作有界正高度壳替换。撤位置截断用 (2) 及支配收敛。故 $a_y\theta(m/L)$ 入 $\mathscr V$，可先将 $\theta$ 作用在上述逼近上，利用 $E[m(\int |D b|^2dM)]\le (E m^3)^{1/2}\|D b\|_{L^4(\mu)}^2$。接着以共同有界的预测代数在物理型域逼近 $\psi$，固定 $\theta(m/L)$ 时新增记录导数差按 $\int a^2dM\le m$ 至多付 $2L$ 倍原型误差。其余各项用共同有界性和收敛子列。最后撤 $\theta$，由 $E[m\Gamma_q(\psi)]<\infty$ 及 $D m$ 的高矩收敛。因此 $V\in\mathscr V$。按[带权联合型](hodge.md)对有界向量的逼近段，$V$ 属各 $\mathfrak h_p$ 的域，前述公式也能按分部或有界截断传递。这证明 (3)。

## 同一参照下补正分母

只须证明 $\psi\ge0$，因可换成绝对值。令
$$
          v_N=(1+\lambda)(1+T_p)^{-1}v,\qquad G_N=D v_N .
$$
由[保序 (5)](report.md)或 07 [预解式逼近 (4)][strong]，
$$
       G_N\ge0,\quad G_N\to G\ \text{于 }L^2(\mu),\quad
                   e_N=\|(T_p-\lambda)v_N\|\to0 .
$$
$v_N$ 在 $A$ 图中有界。可先用 t16v [共同图 (1)][domain]的折角封顶 $1+(|y|\wedge N)^2$ 代上述光滑封顶，(3) 仍成立，远环只用一阶尺度范数且可由光滑逼近。也可直接在共同图证明中用 $p_N$，因 $p_N$ 与该折角封顶一致可比，$\sqrt{p_N}$ 的一阶斜率共同有界，且该证明的近档和远档乘子估计不变。故 $G_N$ 在 $\mathscr V$ 中有界。对固定 $N$，$G_N,V$ 均在[07 Picone 式][picone]所用的域内。前者按[正权域稿 (3)](elliptic.md)，后者因有界。这里 $v_N$ 亦可取任意固定有限高矩，由[首谱高矩][power]及预解式压缩。

固定 $b>0$，先可把 $V$ 换成 $V+\epsilon$，令 $U=G_N+bV$，以 $r=V/U$ 用 [07 Picone (3)][picone]，写
$$
       \mathcal L=\mathfrak h_p(V)-\mathfrak h_p(U,V^2/U)\ge0 .
$$
分母为正时下式是等式，送 $\epsilon\downarrow0$ 后可按非负积分下极限解读，
$$
 \begin{aligned}
 \mathcal L
    =E\iint p_y p_z \bigg[
       &|D_z V_y-V_y D_z U_y/U_y|^2\\
       &+k(y,z)U_y U_z(V_y/U_y-V_z/U_z)^2\bigg]\,dM_y dM_z .
 \end{aligned}
$$
由 $b V/U\le1$ 与 [07 Picone (4)][picone] 在参照 $V$ 上的估计，
$$
           b^2\mathfrak h_p(V^2/U)
                 \le 4\mathfrak h_p(V)+C\mathcal L .
$$
确实乘子的记录梯度和跳差分别用 $V_y^2\le U_y^2/b^2$、$V_y V_z\le U_y U_z/b^2$。另一方面 $\mathfrak h_p(G_N,V^2/U)$ 的主项是 $\lambda\int p G_N V^2/U\,d\mu\ge0$，误差至多 $e_N\sqrt{\mathfrak h_p(V^2/U)}$。因此
$$
       \mathcal L\le \mathfrak h_p(V)+
         (e_N/b+\sqrt{\mathfrak h_p(V)})
                    (4\mathfrak h_p(V)+C\mathcal L)^{1/2}
                \le C'\mathfrak h_p(V)+ C'(e_N/b)^2+\mathcal L/2 .
$$
补正是 $bV$，所以右侧没有 $\|\psi\|_\infty$ 的额外因子。

先固定 $N,b$ 撤 $\epsilon$，在 $V=G_N=0$ 处只取零下盖。固定 $b$ 再送 $N\to\infty$。记录梯度项中 $V_y/U_y\le1/b$，且 $G>0$，可取几乎处处收敛子列。$D_zG_N(y)$ 在无权二次空间弱趋 $D_zG(y)$，由共同的联合型上盖和闭性。故在每个固定紧位置域上先用弱下半连续，跳差用 Fatou，再穷尽两位置。最后令 $b\downarrow0$，两项再用 Fatou，得
$$
 \begin{aligned}
 &E\iint q_z |D_z\psi-\psi D_z\log G_y|^2\,\nu(dy)M(dz)\\
 &\quad+E\left[\psi^2\iint k
              (F_y/F_z+F_z/F_y-2)dM_y dM_z\right]
         \le C E[\psi^2 Y+m\Gamma_q(\psi)] .
 \end{aligned}
$$
首项用平方三角不等式移去 $D_z\psi$，得到 (1)。这里没有得到 $G$ 在同一位置关于记录概率的负幂矩。

[picone]: ../../20261211-ising-c4-07-radial-comparison/ground/picone.md
[strong]: ../../20261211-ising-c4-07-radial-comparison/ground/strong.md
[majorant]: ../../20261211-ising-c4-07-radial-comparison/review-heat/majorant.md
[smooth]: ../../20261211-ising-kac-fold/path/smooth.md
[mass]: ../../20261211-ising-c4-03-even-channel/mass.md
[regular]: ../../20261211-ising-c4-03-even-channel/regular.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
[domain]: ../../20261211-tangent-uniqueness/harnack/rotation/radial.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[cell]: ../../20261211-ising-c4-05/evolution/cell.md
[reference]: ../../20261211-ising-c4-07-radial-comparison/review-heat/regular.md
[power]: ../../20261211-ising-c4-07-radial-comparison/ground/power.md
