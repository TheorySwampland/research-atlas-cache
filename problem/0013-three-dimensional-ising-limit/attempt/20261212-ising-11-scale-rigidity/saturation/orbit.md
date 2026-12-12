# 刚体运动与伸缩下并源磁荷增量的全部负矩

* **目标**　检验 [并源判别 (1)][union] 的距离能否用测试参数的位移或变分值差控制。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态，$X$ 是一条实际磁切线的固定正倍数。
* **结论**　对 [紧化稿][compact] 的任一份极限源，平移、伸缩以及轴外有正质量的旋转产生的并源增量都有全部负矩。旋转轨道在并源距离下有无穷 Hausdorff 维数。[环带变分][angular] 还能让整条旋转轨道共用同一探针、同一价格和同一正极值。沿等分角段的逐对增量和发散，但全部源并起的总荷有界，见 (6)。
* **输入**　沿用 09 端 [体积负矩 (1)–(2)][volume] 的本机工作稿，内容标识为 `826b6ba47d0a`。关键原格输入是 [弱内区点标 (2)][marked] 的 `d2eddd0d` 和 [小环带 (2)][ledger] 的 `5c3f0bba`，另用 [固定剂量传递 (6)][station] 的 `d2eddd0d`。10 端 [吸收判据 (1)、(4)][capacity] 的 `fd7526c7` 已给零增量的逐点判别。这里直接估计增量的负矩，全程不把强表的原质量当作有共同上盖。新增步骤经本端自审，所引候选上游未全部重验。

## 条件及断言

写 $r_j=2^{-j}$，$g_j=\sqrt{K_X(r_j)}\le C2^{\beta j}$，滑动上幂 $\beta<3/4$。用欧氏球，改为最大范数球只需固定倍数。令 $u_n$ 为共同紧支的非负有界体密度，$u_n\,dx\Rightarrow\mu\ne0$，三点直径能量尾紧。设 $t_n\downarrow0$，$h_n=u_n/t_n$，对固定正数 $C,p$ 有
$$
 T_j(h_n)=\sum_{P\in\mathcal D_j}Q_X(h_n|_P)\le C(1+j)^p,\qquad
 \lim_{j\to\infty}\sup_{n,x,0<r\le r_j}
     \sqrt{K_X(r)}Q_X(h_n|_{B_r(x)})=0 .
 \tag{1}
$$
$\mathcal D_j$ 是任一预定二进格。只在充分晚的 $n$ 有共同小球上盖也足够，固定的先头体源在小球上各自趋零。

记 $C_X(\sigma)=\lim_{s\to\infty}Q_X(s\sigma)$，$\mathcal D_X(\sigma,\nu)=2C_X(\sigma+\nu)-C_X(\sigma)-C_X(\nu)$。按 [并源稿][union]，这是伪距离。设 $L$ 是下列任一种运动参数化，$I$ 是任意有界闭参数区间。

* $L_a x=x+a e$，$e$ 为单位向量。
* $L_a x=o+a(x-o)$，其中 $I\Subset(0,\infty)$，$o$ 任意。
* $L_a$ 为绕固定直线转角 $a$ 的旋转。要求 $\mu$ 在轴外有正质量。

对 $\mu_a=(L_a)_\#\mu$，每个固定 $A>0$ 都有
$$
 \boxed{\quad
  \int_I [C_X(\mu+\mu_a)-C_X(\mu)]^{-A}\,da<\infty .
 \quad} \tag{2}
$$
约定零的负幂为正无穷。若恒等参数 $a_0$ 位于 $I$，对任意 $\eta>0$，在 $|a-a_0|\le r$ 中增量至多 $r^\eta$ 的参数长度为 $O_{A,\eta}(r^{A\eta})$。这允许任意给定的正幂次，未给出每个非零位移上的共同下盖。

## 将体积估计换到运动曲线

取 $\chi$ 为非负连续截断，$0\le\chi\le1$，$\int\chi\,d\mu>0$。伸缩时截去中心的固定小邻域，旋转时截去轴的固定小邻域。伸缩可如此选取是因为有限三点能量使 $\mu$ 无原子。在共同紧支与 $\operatorname{supp}\chi$ 的交集上，
$$
 \big|\{a\in I:L_a x\in B_r(y)\}\big|\le C_I r
 \quad(0<r\le1)
 \tag{3}
$$
一致于 $x,y$。前两种运动为直线，速度有正下盖。转动只须把角段切为长度不超过 $\pi$ 的有限段，再用弦长下盖。

对任意共同紧支正体源 $h$ 满足 (1) 的同类上盖，记
$$
 q_j(h;z)=g_j Q_X(h|_{B_{r_j}(z)}),\qquad
 V_h(z)=\sum_{j\ge j_0}q_j(h;z)^2 .
$$
$j_0$ 固定充分大。因一个球仅碰固定数目胞，单调性和次可加给
$$
 \int_I q_j(h;L_a x)^2\,da
 \le C\int_I q_j(h;L_a x)\,da
 \le C_I 2^{-j}g_j T_j(h)
 \le C_I(1+j)^p2^{-(1-\beta)j}.
$$
第二步对每枚胞用 (3) 支付球碰该胞的参数长度。任取 $B>0$，使 $B\sup_z q_j(h;z)^2\le (1-\beta)\log(2)/2$ 于充分细层一致成立。将指数逐层相减，第 $j$ 层的正差至多 $C_B 2^{(1-\beta)j/2}q_j^2$。于是
$$
 \sup_{h,x}\int_I \exp(B V_h(L_a x))\,da<\infty .
 \tag{4}
$$
这里使用三维中的一条曲线，故所需条件为 $\beta<1$。若参数曲线改为满足 (3) 右边为 $C_I r^b$ 的推前，只须 $b>\beta$。

## 先读有限增量

先取固定大常数 $B_0$，大于各个 $L_a^{-1}$ 的 Lipschitz 常数的四倍。由三点尾紧及滑动幂的几何求和，可取逐增 $J_l$ 使
$$
 \sup_n\int\sum_{j\ge J_l} g_j^2 u_n(B_{B_0 r_j}(x))^2\,u_n(x)\,dx
       \le \epsilon 2^{-l}/l,\qquad l\ge1,\qquad
       0<\epsilon<\tfrac14\int\chi\,d\mu .
$$
令 $F_n$ 为所有括号内尾和同时至多 $1/l$ 的点集，$\chi_n=\chi\mathbf1_{F_n}$。Markov 界给 $u_n(F_n^c)\le\epsilon$。取 $v_{n,a}=(L_a)_\#(\chi_n u_n\,dx)$，则
$$
   \sup_{n,a,z}g_j v_{n,a}(B_{r_j}(z))\longrightarrow0.
   \tag{5}
$$
确实只要球内这份测度非零，可取一个落入球内的 $L_a x$，其中 $x\in F_n$。原像包含于 $B_{B_0 r_j}(x)$ 给出上盖。固定 $s\ge1$，对充分大的 $n$ 有 $s u_n\le h_n$，故 $s u_n+v_{n,a}$ 由 (1)、(5) 和 $T_j(v_{n,a})\le |u_n|$ 仍有 (1) 的同类上盖，常数和取用的弱半径独立于 $s,a$。这里没有从三点积分尾紧直接推出所有位置的归一化质量上盖。

由 [体积稿 (2)][volume] 在 $s u_n+v_{n,a}$ 上取点下盖，结合沿正方向的凹性，
$$
 \begin{aligned}
 Q_X(s u_n+v_{n,a})-Q_X(s u_n)
 &\ge \int b_X(s u_n+v_{n,a};L_a x)\chi_n(x)u_n(x)\,dx\\
 &\ge c\int e^{-C V_{h_n}(L_a x)}e^{-C U_n(x)}\chi_n(x)u_n(x)\,dx,\\
 U_n(x)&=\sum_{j\ge0}g_j^2 u_n(B_{B_0 r_j}(x))^2 .
 \end{aligned}
$$
这里 $V_{s u_n+v_{n,a}}(L_a x)\le 2 V_{h_n}(L_a x)+2 U_n(x)$ 由磁荷次可加及荷至多质量。$\int U_n u_n$ 由三点能量共同上盖。故 $d\rho_n=e^{-C U_n}\chi_n u_n\,dx$ 的质量在充分晚时有共同正下盖，直接对 $\chi_n u_n$ 归一后用 Jensen。对 $\rho_n$ 再归一，按凸函数 $z^{-A}$ 用 Jensen 及 (4)，得到
$$
 \int_I [Q_X(s u_n+v_{n,a})-Q_X(s u_n)]^{-A}\,da\le C_{I,A}.
$$
将被积式中的 $v_{n,a}$ 增大为 $(L_a)_\#(\chi u_n\,dx)$ 只会减小左端。现在对固定 $s$ 用 [传递 (6)][station] 和 Fatou 送 $n\to\infty$，混合三点尾由两份的胞质量立方和及定倍几何比较控制。随后送 $s\to\infty$，因为 $s\mu+(L_a)_\#(\chi\mu)\le s(\mu+\mu_a)$，上式亦上盖 (2)。这一步只把有限倍的移动源加给已在加大的第一份源，不要求第二份先饱和。

## 刚体轨道的维数

平移和旋转时 $C_X(\mu_a)=C_X(\mu)$，因实际切线欧氏不变，单腿归一的远端读数亦然。在并源伪距离的零距离商上，
$$
 \mathcal D_X(\mu_s,\mu_t)=2[C_X(\mu+\mu_{t-s})-C_X(\mu)] .
$$
轨道连续。对每个有限剂量用 [传递 (6)][station]，然后以 GHS 把并源的未饱和余量上盖为两份分量未饱和余量之和，后者对刚体运动不变。对任一非退化有界角段或平移段，将其长度测度推到轨道上得 $\pi$，则 (2) 给
$$
 \iint \mathcal D_X(\sigma,\nu)^{-A}\,d\pi(\sigma)\,d\pi(\nu)<\infty
 \qquad(A>0).
$$
在正 $\pi$ 质量的一块上单点积分有共同上盖 $L$，故以该块内任一点为心的 $r$ 球有 $\pi$ 质量至多 $Lr^A$。按任意覆盖逐个取相交点，相同直径的球即可罩住相交部分。于是轨道的 Hausdorff 维数至少 $A$。任意 $A$ 给无穷维，特别没有有限长度。

取该段任一网格宽度趋零的有限分割 $a_{n,0}<\cdots<a_{n,k_n}$，令 $\nu_j=\mu_{a_{n,j}}$，暂省 $n$。则
$$
 \boxed{\begin{aligned}
  &\sum_{j=1}^{k_n}[C_X(\nu_{j-1}+\nu_j)-C_X(\nu_{j-1})]
                           \longrightarrow\infty,\\
  &\sum_{j=1}^{k_n}\left[C_X\left(\sum_{i=0}^{j}\nu_i\right)-
                        C_X\left(\sum_{i=0}^{j-1}\nu_i\right)\right]
                           \le C_0 .
 \end{aligned}} \tag{6}
$$
第一行恰是分割长度的一半。连续曲线的任一固定分割都能以细格上的节点逼近，三角不等式给细格全长的下极限至少为该固定分割长度。对固定分割取上确界即可。第二行望远镜后用共同有界支撑的磁荷容量上盖，亦可将各份输入共同磨光后先取有限剂量。两者相差在加入第 $j$ 份源时保留多少已经饱和的背景。即使每对的增量都由同一个外部读数判别，也不能把逐对费用直接算进全体并源的预算。

[union]: union.md
[compact]: compact.md
[angular]: angular.md
[volume]: ../../20261211-ising-c4-09/diffuse/volume.md
[marked]: ../../20261211-ising-c4-09/entropy/marked.md
[ledger]: ../../20261211-ising-c4-09/cosine/ledger.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
