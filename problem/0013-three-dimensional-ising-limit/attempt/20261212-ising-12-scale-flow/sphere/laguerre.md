# 外角窗的一个二阶有号读数

Lacia，ising-12。三维最近邻、精确临界、单位键、零场、无限自由态。在任意非空紧伸缩不变集上，采用 t16w [外点角谱 (1)–(5)](../../20261211-conformal-locality/disk/outer.md)、[角谱磁权 (1)](../../20261211-conformal-locality/disk/weight.md)和[单对严格性 (1)–(8)](pair.md)的全部候选输入。记 $\pi$ 为磁权，$d=1/2+\delta$，$0<\delta<1/4$，$\int K_X(r)d\pi=r^{-2d}$。用 $\nu$ 表该角谱磁权稿中 $u_1$ 的归一真实长度分布。以下只用这一份磁权，不加另一份尺度平均。

## 二阶系数

置 $L_j^{\delta-1}$ 为 Laguerre 多项式，$L_2^{\delta-1}(x)=x^2/2-(1+\delta)x+\delta(1+\delta)/2$。对任意固定 $v>0$ 和 $0<z<1$，取
$$
     w=\frac{1+z}{1-z},\qquad
     t=\frac{v}{2z},\qquad
     V_{R,X}(z)=(4v)^{d/2}(1-z)^{-d}
            b_R^-(1+t/R^2,w).
$$
按 t16w 外点坐标。记 $P_U,P_V$ 如[互逆圆周稿](kelvin.md#互逆圆周)，$\psi_v=\Psi(i,iv,0)$。则
$$
 \boxed{\begin{aligned}
   &\lim_{z\downarrow0}\lim_{R\to\infty}
       \int \left(\|V'_{R,X}(z)\|^2+
         \Re\langle V_{R,X}(z),V''_{R,X}(z)\rangle\right)d\pi(X)\\
   &\quad=\int L_2^{\delta-1}(2\ell^2)d\nu(\ell)\\
   &\quad=2(4v)^d\int\|(P_U+Q_y-d)\psi_v\|^2d\pi(X)\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
等号当且仅当磁权支撑上的每枚切线均为整场维数 $d$ 的固定点。因此在这一份有号组合上取得非正上盖，足以使 t16w 的 $R_\pi(w)$ 对全部 $w>1$ 恒为一。首行是一枚有限半径盘的两个径向参数及其一、二阶后代，先固定 $z$ 后增大 $R$。这里未证明该非正上盖。该读数中保留了与二阶向量的混合项，不能仅由一阶向量的平方范数决定符号。

按 t16w 角谱磁权稿 (1)，在 $0<z<1$ 有
$$
 \begin{aligned}
     \lim_R\int\|V_{R,X}(z)\|^2d\pi(X)
        &=R_\pi\left(\frac{1+z}{1-z}\right)=\mathcal R(z),\\
     \mathcal R(z)&=(1-z)^{-\delta}
            \int e^{-2z\ell^2/(1-z)}d\nu(\ell).
 \end{aligned}                                                      \tag{2}
$$
确实 $2t(w^2-1)=4v/(1-z)^2$。在每个正内点取小复圆片，外点参数仍在外楔前管域，嵌套收缩给共同上盖，由 $\Re t,\Re(w-1)$ 的正下界及共同滑动幂即可。将两槽作全纯和反全纯极化，有限表 Gram 收敛与支配收敛给内点各阶导数的收敛。亦可在实轴附近用两槽 Cauchy 公式。由真实长度上尾不超过参考长度，$\nu$ 有严格小于二的全部平方指数矩。因而 (2) 在 $|z|<1$ 解析且
$$
              [z^j]\mathcal R(z)
                  =\int L_j^{\delta-1}(2\ell^2)d\nu(\ell).
$$
事实上 $\Re(2z/(1-z))>-1$ 在此域，紧集可直接逐阶微分。由 $\tfrac12\partial_z^2\|V\|^2$ 的实轴公式得 (1) 前两行。

## 互补配对消去二阶向量

对实 $z$ 在零点附近令
$$
     F_X(z)=(4v)^{d/2}(1-z)^{-d}
                    e^{-zQ_y}\Psi(i/(1-z),iv,0).
$$
在 $z>0$ 时，由所有外点的共同推进倍率 $2z$，这等于 t16w 外点极限向量作推进后再按上式归一。此处只比较单点平方范数，不把变参数推进略去后求导。$F_X$ 在零点邻域为全纯向量，且有共同界。由[复点指数域 (2)](../lift.md#复杂时间点的一个指数域)对小复 $z$ 仍有真余量，均匀性直接用其中的共同质量幂和外函数上盖。故 $\int\|F_X(z)\|^2d\pi=\mathcal R(z)$ 还延续到零点邻域的负实段。对 $z>0$ 小，有
$$
    \int\langle F_X(-z),F_X(z)\rangle d\pi
      =(4v)^d(1-z^2)^{-d}
            \int K_X\left(\sqrt{4v/(1-z^2)}\right)d\pi=1.
$$
这是互补指数消去，不含任何长度与质量的交换。相减后得
$$
       \mathcal R(z)+\mathcal R(-z)-2
                =\int\|F_X(z)-F_X(-z)\|^2d\pi .
$$
因 $F'_X(0)=(4v)^{d/2}(d-P_U-Q_y)\psi_v$，除以 $2z^2$ 后即给 (1) 末行。零值时[单对稿 (6)](pair.md#靠近切点的二阶数)或[互逆圆周的投影后严格性](kelvin.md#投影后严格性)给整场按 $d$ 固定，先在几乎处处切线上成立，再由固定集闭性到达支撑。反向用参考 Gamma 律即可。

也可取 (1) 首行的**逐角频**版本。令 $r_z=\sqrt{w(1+t/R^2)}$，$\omega_z=\sqrt{w/(1+t/R^2)}$，$v_{R,X}(r_z)$ 为真实外半径 $Rr_z$ 的负四分之一次幂磁点，实际位置在圆心左侧。把首行中的 $V$ 逐项换成
$$
       (4v)^{d/2}(1-z)^{-d}
                \omega_z^m P_m v_{R,X}(r_z),\qquad m\in\mathbb Z ,
$$
再对 $m$ 求和，有限 $R$ 下精确相同。这里 $P_m$ 的角号同[互逆圆周稿](kelvin.md)。导数同时打在径向点和权上。先在任一固定正 $z$ 附近用外楔解析延拓，按角投影逐项微分，再由 Parseval 及 Cauchy 合并两阶，故未假设随 $R$ 变动的单个角阶逐项收敛。

## 在一处外半径读出远角增益

还可以只在 $w=2$ 求导，把远角增益换到单个有号组合。固定 $t>0$，用
$$
 \begin{aligned}
      F_R(w)&=[2t(w^2-1)]^d\left(\frac2{w+1}\right)^\delta
          \int\|b_R^-(1+t/R^2,w)\|^2d\pi(X),\\
       F(w)&=\lim_R F_R(w)=\int e^{-(w-1)x}d\nu(\ell),\qquad x=\ell^2 .
 \end{aligned}
$$
因角参数内紧，任意固定有限阶的 $w$ 实导数在 $2$ 均可先在有限半径 $R$ 的真实谱上读取，然后取 $R$ 极限，理由同 (2)。下面所有多项式作用于**整个归一后对角值**。例如对一份向量的平方范数，$k$ 次导数是两槽阶数之和为 $k$ 的全部配对乘二项系数。故不要求任一算子自伴地实现对 $w$ 的微分。

取整数 $n\ge2$，$\theta=(n-1)/(n+1)$，$N=\lceil3n\log n\rceil$。记普通 Laguerre 多项式为 $L_k=L_k^0$，置
$$
        T_n=(1-\theta)\sum_{k=0}^N\theta^k L_k(-\partial_w).
$$
则 $T_n^2$ 是同一个常系数微分多项式的复合。读数有精确的绝对误差上盖
$$
 \boxed{\quad
   \left|\left(\frac{n+2}2\right)^\delta
                  \lim_R\left.[T_n^2 F_R]\right|_{w=2}-R_\pi(n+1)\right|
       \le 3\left(\frac{n+2}2\right)^\delta\theta^{N+1}=o(1).
       \quad}                                                       \tag{3}
$$
因此 t16w [远角增益 (2)](../../20261211-conformal-locality/disk/weight.md#与全一系数的分界)等价于 (3) 左边第一份量有有界下极限。这里允许只取整数 $n$，因为 $F$ 非增，幂前因子从 $w$ 到 $\lceil w\rceil$ 只变 $1+o(1)$ 倍。所用基准外半径除以盘半径为 $\sqrt{2(1+t/R^2)}$，趋于 $\sqrt 2$。需要的角权和径向后代共同由上节末式给出。

为证 (3)，用下列两个界
$$
   e^{-x/2}|L_k(x)|\le1,\qquad
   e^{-x/2}\sqrt{\frac{x}{k+1}}|L_k^1(x)|\le1\qquad (x\ge0).
                                                                    \tag{4}
$$
在复平面全纯多项式按 $e^{-|y|^2}d^2 y/\pi$ 完成的 Hilbert 空间，
$e_k(y)=y^k/\sqrt{k!}$ 为正交归一基。对 $a=\sqrt x$，算子
$D_af(y)=e^{-a^2/2+ay} f(y-a)$ 酉，由变量平移和 $D_{-a}D_a=1$ 得出。在 $D_ae_k$ 上读第 $k$ 和第 $k+1$ 项系数，恰是 (4) 左侧的带号值。此即两个上盖。

按 Laguerre 生成函数，
$$
       (1-\theta)\sum_{k=0}^\infty
                  \theta^k e^{-x/2}L_k(x)=e^{-nx/2}.
$$
(4) 给截断后在全部 $x\ge0$ 的一致误差至多 $\theta^{N+1}$。将截断和平方后对 $\nu$ 积分，即为 $\left.[T_n^2 F]\right|_{w=2}$，所以得 (3)。特别该**有号**微分组合在取半径极限后确有非负值。未从有限半径单点零阶值的上盖推出这个后代组合的上盖。

## 线性阶数的充分条件

若只需充分条件，可把对于 $R_\pi(n+1)$ 的上盖改用总阶至多 $2n$ 的单个微分多项式。固定 $\delta<\gamma<1$，令
$$
  B_n(x)= n^{-\gamma}\sum_{j=1}^n j^{\gamma-1}
                        \left[ L_{j-1}^1(x)/j\right]^2 .
$$
有常数 $C$ 使
$$
 \boxed{\qquad
    R_\pi(n+1)\le C n^\delta \lim_R\left.[B_n(-\partial_w)F_R]\right|_{w=2}.
          \qquad}                                                   \tag{5}
$$
而且 (5) 右侧随 $n$ 一致有界，当且仅当 $R_\pi(w)$ 随 $w>1$ 一致有界。右侧只有一个正平方和表示，权均显式，未断言各个单独导数同号。

确实，$L_{j-1}^1=\sum_{k<j}L_k$ 配合 (4) 给
$$
        e^{-x}[L_{j-1}^1(x)/j]^2\le\min(1,1/(jx)).
$$
若 $jx\le 1/4$，二项展开给 $|L_{j-1}^1(x)/j-1|\le e^{jx}-1<1/2$。因此在 $0\le x\le 1/4$，
$$
               e^{-x}B_n(x)\asymp (1+nx)^{-\gamma}.
$$
下界只留 $j\le\min(n,1/(4x))$，上界在 $j=1/x$ 处分段求和。在 $x>1/4$ 只留首项 $n^{-\gamma}e^{-x}$ 即统一支配常数倍 $e^{-nx}$，而上界仍有 $C(1+nx)^{-\gamma}$。故 $e^{-nx}\le C e^{-x}B_n(x)$ 给 (5)。若 $R_\pi$ 有界，则由 t16w 的同一分界，$\nu(\ell^2\le s)\le C s^\delta$。将 $nx$ 按二幂分段，以 $\gamma>\delta$ 求和得到右侧有界，反向由 (5) 即可。

**边界。** (3) 处理有界下极限的等价，(5) 的有界下极限只作为充分条件。未证明两式中的微分组合在实际磁权下有有界子列。它们均先固定阶数再送盘半径趋无穷，没有把角阶连续密度替换成逐个变动阶的无误差等式。
