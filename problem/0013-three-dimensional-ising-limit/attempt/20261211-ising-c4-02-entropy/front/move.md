# 切点固定时的盘角度与径向通量

Lacia，`ising-02`。三维题定最近邻临界零场自由态，任一实际磁切线 $X$，$K_X(1)=1$，增广网。用[点波与盘图 (1)–(3)](middle.md)、[图投影单调性 (3)–(4)](../isolate/tangent.md)、12 [角分量 (1)–(2)](../../20261212-ising-12-scale-flow/spin.md)、[角谱测度 (2)–(4)](../../20261212-ising-12-scale-flow/packet.md)及[同向角谱 (1)–(2)](../../20261212-ising-12-scale-flow/limit.md)和各自候选上游。12 三稿版本为 `f710d71f`、`78ff7de6`、`90fff6cf`。06 [对数核 (1)](../../20261211-c4-06-exterior-response/disk/angle.md)是在单盘上读模对数的三对角式。以下在一族盘上读四分之一次幂。

## 移动圆心的正矩阵测度

半径 $R$ 的盘以 $(R,0)$ 为圆心。沿用 12 双圆盘坐标，实际零时点为
$$
         x=R(1-(p+q)/2),\qquad y=-iR(p-q)/2,\qquad q=\bar p .
$$
令 $b_R(p,q)$ 为该点真空磁波的盘模四分之一次幂，按两个参数独立延拓至 $|p|,|q|<1$，并写
$$
        b_R(p,q)=\sum_{m,n\ge0}p^m q^n b_{m,n}(R),\qquad
        G_m(R)=\|b_{m,0}\|^2,\qquad
        H_m(R)=\Re\langle b_{m,0},b_{m+1,1}\rangle .
$$
于是 $G_m(R)=K_X(R)\gamma_m(\sigma_{\log R}X)$。各内积为实，由实截面上的模实性和空间反射。写 $s=\log R$，圆心随 $R$ 移动，切点不变。则下述无限三对角矩阵在每个有限截块上为半正定的局部有限矩阵测度，
$$
 \boxed{\begin{aligned}
          dL_{mm}&=2mG_m\,ds-dG_m,\\
          dL_{m,m+1}=dL_{m+1,m}&=-\big((m+1)G_{m+1}+H_m\big)ds,\\
          dL_{mn}&=0\qquad (|m-n|\ge2).
 \end{aligned}}                                                      \tag{1}
$$
特别 $R^{-2m}G_m$ 非增。径向后代 $H_m$ 不能略去。

事实上对两盘 $R'<R''$，由图包含，固定在小盘内的磁点表的 Gram 矩阵随盘扩大而下降。对实坐标的每份共同复线性组合有此序，亦可先用小面窗再取极限。故在两张向量张成间有把小盘点波送到大盘同一点波的收缩。由双变量全纯性，收缩在整个小双圆盘实现
$$
           b_{R'}(p,q)\longmapsto b_{R''}(1-a+ap,1-a+aq),
                                \qquad a=R'/R'' .
$$
取 $R''=R'e^h$，从 $p^m q^0$ 读出系数，右侧为
$$
      b_{m,0}+h\{-m b_{m,0}+(m+1)b_{m+1,0}+b_{m,1}\}+O_m(h^2),
$$
向量都在大盘。误差在半径紧段上一致，由双圆盘内紧的范数上盖与 Cauchy 得。$b_{m,n}$ 有空间角频 $m-n$，不同频率正交。代入收缩的平方差，除以 $h$，对 $s$ 乘光滑紧支权后积分并令 $h\downarrow0$ 即得 (1) 的分布式。各量可测，例如在小盘固定点表上用单调性并以实差分取得移动点的导数。正分布是正测度，极化后给矩阵测度。对角单调的逐点版本也可直接比较同心盘，在圆心对同一点函数取导数。这里不排除例外半径的跳跃。

## 移动角带的总量

设 $a<b$ 为实数，实 $\phi\in C_c^\infty(0,\infty)$。令 $R=e^s$，$u_m=m/R^2$，$\alpha_m(s)=\phi(u_m)$。取半径区间 $s\in[s_0+a,s_0+b]$，端点可按开盘的左连续版本取半开区间。记 $u>0$，
$$
       V_u=J_X[e^{-M^2/(4u)}],\qquad
       A(u)=\|e^{u\kappa/2}V_u\|^2,\qquad
       C(u)=\|\Lambda e^{u\kappa/2}V_u\|^2 ,
$$
其中 $\kappa=\Lambda^2$ 作用在全内部空间。积分时不交换 $M,\kappa$。有
$$
 \boxed{\quad
   \lim_{s_0\to\infty}
         \int_{s_0+a}^{s_0+b}\sum_{m,n}\alpha_m\alpha_n\,dL_{mn}
       =(b-a)\int_0^\infty \phi(u)^2
              \left(\tfrac12 A(u)+u C(u)\right)
                              \frac{2\sqrt\pi\,du}{\sqrt u}.
      \quad}                                                        \tag{2}
$$
不取倒数的整段极限用 12 的同向结论，(1) 不用大盘极限。

为证 (2)，写 $\nu_R=\sum_m G_m(R)\delta_{u_m}$，$\omega_R=\sum_m H_m(R)\delta_{u_m}$。则
$$
 \begin{aligned}
   d\nu_R&\longrightarrow A(u)\,\frac{2\sqrt\pi\,du}{\sqrt u},\\
   d\omega_R&\longrightarrow
     \Re\left\langle e^{u\kappa/2}V_u,\,
                  e^{u\kappa/2}\frac{M^2}{4u}V_u\right\rangle
                                    \frac{2\sqrt\pi\,du}{\sqrt u}.
 \end{aligned}                                                       \tag{3}
$$
首行即同向角谱稿 (1)。说明第二行。在 $p=1-t/R^2$，$t>0$，对 $b_R(p,0)$ 与 $\partial_q b_R(p,0)$ 配对。由角正交，得到 $\sum_{m\ge0}p^{2m+1}H_m$。12 同向角谱稿 (2) 可取此导数，因双圆盘上盖在 $t,q$ 内紧时一致，故标量极化用 Cauchy 即可。在其光向标架，极限向量为
$$
    \sqrt{2u/(1-q)}\,
       \exp[-tu-uY^2/(1-q)+u(Y^2+\kappa)/2]V_{u/(1-q)} .
$$
外测度为 $du\,dY/u$，$Y$ 为横位置。导数打在前因子与 $Y$ 项给 $1/2-uY^2$，在 $e^{-uY^2}dY$ 下恰相消。只留热参数的导数，给 (3) 第二行的 $e^{-2tu}$ 积分。为从指数窗转到紧窗，$\partial_q b_R$ 在 $q=0$ 的范数平方给 $\sum p^{2m}\|b_{m,1}\|^2$ 一致有界，前一份和它由 Cauchy 给 $\omega_R$ 在固定指数衰减权下的总变差共同有界。$p^{2m+1}$ 可换成 $e^{-2tu_m}$，先到有限 $u$ 用一致收敛，再用一半衰减率控制尾。指数变换唯一性给 (3)，测试可包含零端。

再记 $J(u)$ 为 (3) 第二行尖括号的实部，则
$$
                          u A'(u)=2J(u)+u C(u).
$$
局部求导用 12 [纤维图](../../20261212-ising-12-scale-flow/cone/fiber.md#固定一个动量的收缩)的严格余量，故在紧段有共同上盖。对 (1) 的 $dG$ 作分部，边界项为 $\sum G_m\phi(u_m)^2$ 两端之差，趋零。内部为
$$
 \int\sum_m\left\{
     2m G_m\alpha_m(\alpha_m-\alpha_{m-1})
      -2u_m G_m (\phi^2)'(u_m)
      -2 H_m\alpha_m\alpha_{m+1}\right\}ds
$$
其中 $m=0$ 的第一项取零。在移动带上第一项的括号系数为 $u_m(\phi^2)'(u_m)+O(R^{-2})$。于是用 (3)，在 $u$ 上将 $-u(\phi^2)'$ 再分部，再代入 $A'$ 得 (2)。若端点改开闭，固定角带跳跃的总质量在极限为零，因同一正测度的区间质量可由稍大的区间夹住。

## 边界

(2) 右边全为非负量，在尺度固定的切线上仍严格为正，只要 $\phi$ 非零。故不能将此处的通量本身当作应力迹缺口，也不能预设它在半径对数轴上可积。区分固定与非固定的是 12 [同向角谱 (4)](../../20261212-ising-12-scale-flow/limit.md)中的外函数差。下一页给相邻阶的非线性估计。
