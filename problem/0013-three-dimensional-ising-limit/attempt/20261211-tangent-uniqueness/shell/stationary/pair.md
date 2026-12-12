# 二次位置首态的混合分割恒等式

沿用[封顶 (1)](cap.md)、[单磁窗 (1)](probe.md)、[短时间 (7)](short.md)、[二次位置图估计 (1)][radial]、[标记闭型 (1)、(2)][form]、[位置乘法 (3)][axis]、[三点核延拓 (2)][affine]、[随机上盖 (1)、(2)][major]、[加权分部 (5)][graph]、[首态高矩 (1)][moment]及所引上游的候选输入。记号在单枚实际切线上使用，涉及常数时对切线一致。

## 记号

$A=D^*D$ 是物理生成元，$K$ 是标记生成元，$\mathscr H=L^2(\mu)$，$\mu=\pi(d\xi) M_\xi(dy)$，$\mathscr V=\operatorname{Dom}\sqrt K$，$\mathfrak h(v)=\|\sqrt K v\|^2$，$\delta=D^*$，$\mathrm d$ 为[标记闭型 (2)][form]的反对称微分。下文 $d=|y-z|$，$\langle\!\langle E_0\rangle\!\rangle=E\iint E_0\, M_y M_z$ 是同一随机面的双标记积分。

固定 $0<r\le1$。$v_x=v_{r,x}$ 为递增实单位首态的平移，$b_x=Dv_x\ge0$，$c_x$ 为[三点核延拓][affine]给出的对称核，
$$
     \rho_x(y)=r^2+|y-x|^2,\qquad L_{\rho_x}v_x=r\lambda_r v_x,
                          \qquad 1<\lambda_r\le C .
$$
令 $S$ 为固定单位方片，中心在原点。实面权 $f$ 支于 $S$，$|f|\le1$。下文 $[\,\cdot\,]_f=a_r(1)^{-1}\int f(x)(\,\cdot\,)\,d^2x$，$a_r(1)$ 如[单磁窗稿](probe.md)。写
$$
  \begin{aligned}
        U_f&=[v_x]_f,\qquad b_f=[b_x]_f,\qquad c_f=[c_x]_f,\\
        R_f(y)&=[(y-x)b_x(y)]_f,\qquad W_f(y)=[\rho_x(y)b_x(y)]_f,\\
        C_{f,y}(y,z)&=[\rho_x(y)c_x(y,z)]_f,\qquad
        C_{f,z}(y,z)=[\rho_x(z)c_x(y,z)]_f .
  \end{aligned}
$$
$R_f$ 有两个分量，范数与型值按平方和。$\mathfrak h(R_f)<\infty$ 由二次位置图估计后乘 $(y-x)/\sqrt{\rho_x}$ 得到。对每个固定 $r$ 有一致上盖，$r$ 离零时可统一。并有
$$
          \mathrm d R_f=(y-z)c_f,\qquad
           \langle\!\langle d^2 |c_f|^2\rangle\!\rangle
                                      \le 2\mathfrak h(R_f).          \tag{1}
$$
乘位置的求导式可先在紧集由有界乘法和 $D v_x$ 在联合型域得到，再穷尽。对 $x$ 的积分按二次或型域的 Bochner 积分，$x$ 连续平移的无权向量和闭图的弱可测性已足够。带 $c$ 的积分均先限于离对角的紧集再作相容延拓。

## 结论

写 $P_y=(1+|y|^2)^{1/2}$。取任意实位置函数 $\psi$，满足
$$
         |\psi_y|\le B/P_y,\qquad
              |\psi_y-\psi_z|\le B d/(P_y P_z) .
$$
允许固定紧支 Lipschitz 函数，也允许在固定大圆外等于 $y_i/|y|^2$、内部光滑的函数。有
$$
 \boxed{\begin{aligned}
     \|\delta(\psi W_f)\|_2^2
        +\tfrac12\langle\!\langle(\psi_y-\psi_z)^2 C_{f,y}C_{f,z}\rangle\!\rangle
       &=r\lambda_r\int \psi^2 W_f b_f\,d\mu\\
       &\quad+\langle\!\langle k(y,z)(\psi_y-\psi_z)^2
                                 W_f(y)W_f(z)\rangle\!\rangle .
       \end{aligned}}                                                 \tag{2}
$$
两边每个积分绝对收敛。$W_f$ 自身不要求在 $\mathscr H$。对每个 $\epsilon>0$，(2) 右边的两个绝对值积分之和至多 $C_\epsilon B^2 r^{1-\epsilon}$。

另对任意固定一组有限的实 Lipschitz 位置函数 $\chi_j$，每枚在固定大圆外恒定，且 $\sum_j\chi_j^2=1$，有
$$
       \left|\mathfrak h(R_f)-\sum_j\mathfrak h(\chi_j R_f)\right|
                                                \le C_{\epsilon,\chi}r^{1-\epsilon}.
                                                                    \tag{3}
$$
常数不要求在网格数目趋无穷时统一。下游先固定网格再缩小 $r$。

## 分割代数和封顶极限

先设 $\psi$ 紧支，所有 $\rho_x$ 用 $\rho_{x,n}=r^2+(|y-x|\wedge n)^2$ 代替，$v_x$ 用
$$
           v_{x,n}=(1+L_{\rho_{x,n}})^{-1}(1+r\lambda_r)v_x
$$
代替。当 $n$ 固定，$W=W_{f,n}$ 属于 $\mathscr V$，且 $\delta W=[(1+r\lambda_r)v_x-v_{x,n}]_f$。由乘法展开，
$$
 \mathfrak h(\psi W)-\mathfrak h(W,\psi^2 W)
               =\langle\!\langle k(\psi_y-\psi_z)^2 W_y W_z\rangle\!\rangle .
$$
在左边两项中取[闭型分解 (2)][form]。因为 $\mathrm d(\psi W)=\psi_y C_{f,n,y}-\psi_z C_{f,n,z}$，两份反对称差的组合恰等于
$\tfrac12\langle\!\langle(\psi_y-\psi_z)^2 C_{f,n,y}C_{f,n,z}\rangle\!\rangle$。这是离对角的逐点恒等式，组合前各反对称差均有二次上盖。余下的两份散度给出 (2) 的第一项及 $\langle\delta W,\delta(\psi^2 W)\rangle$。本步允许 $f$ 有号。

现在送 $n\to\infty$。$r$ 固定，由[封顶 (1)](cap.md)及 $x$ 在紧片内的一致上盖，$\psi W_{f,n},\psi^2 W_{f,n}$ 在 $\mathscr V$ 强收敛，$\delta W_{f,n}\to r\lambda_r U_f$ 于二次空间。因而末个散度配对趋于 $r\lambda_r\int\psi^2 W_f b_f\,d\mu$。在任一固定位置紧集，反对称积分用 $d c_{x,n}\to d c_x$ 的二次强收敛，见[三点核延拓 (2)][affine]的有限尺度版本。跳项由[两端跳率 (2)][rate]对紧截断后的型域输入作连续双线性配对，亦可通过。详细地，对固定 $\psi$，用该估计作用于归一后两输入的模之和，得带绝对值的混合上盖。

还须处理一端 $y$ 在 $\psi$ 支撑而 $z$ 很远。在三点乘积项，第一因子只含有界 $\rho_{x,n}(y)$，第二因子有 $\rho_{x,n}(z)$。所需的尾一致性来自
$$
    \lim_{L\to\infty}\limsup_{n\to\infty}
       \langle\!\langle\mathbf1_{\{y\in\operatorname{supp}\psi,\ |z|>L\}}
                       \rho_{x,n}(z)|c_{x,n}|^2\rangle\!\rangle=0 .
$$
确实 $\sqrt{\rho_{x,n}}D v_{x,n}\to\sqrt{\rho_x}D v_x$ 于 $\mathscr V$，对其取反对称差便是 $(\sqrt{\rho_{x,n}(y)}-\sqrt{\rho_{x,n}(z)})c_{x,n}$ 的强收敛。在该区域取 $L,n$ 足够大，位置差的平方下盖 $\rho_{x,n}(z)/4$。把两份 $c$ 各配一份根号并作 Cauchy，因 $\sqrt{\rho_{x,n}(z)}$ 对各 $x\in S$ 双向可比，便可通过。对 $x$ 积分用共同上盖及支配收敛。

跳项也可直接处理。在一端 $y$ 固定有界、另一端 $z$ 很远时 $k(y,z)\le C$，见[随机上盖 (5)][major]。由 $|W_{f,n}(z)|\le C P_z[\sqrt{\rho_{x,n}(z)}|D_z v_{x,n}|]_{|f|}$，在固定记录下用 Cauchy，所得两份加权梯度的乘积还带随机因子
$$
        \left(M(\operatorname{supp}\psi)
                    \int_{|z|>L} P_z^2 M_z\right)^{1/2}.
$$
下段给出更直接的统一截尾方法，避免在这里假设梯度有高矩。对全部 $n$ 有
$$
     \int Y^q\,|W_{f,n}/P|^2\,d\mu\le C_{q,r}
$$
其中 $Y$ 为下段的随机上盖，也可增大到控制各个远环质量的相应二幂和。由下段的行上盖，含 $\psi$ 差的跳项在任一端超出 $L$ 的绝对值直接被
$$
 C B^2\left(\int \mathbf1_{|z|>L}Y |W_{f,n}/P|^2\,d\mu\right)^{1/2}
                    \left(\int Y |W_{f,n}/P|^2\,d\mu\right)^{1/2}
$$
的固定倍控制。首项由无权强收敛与 $q=2$ 的界趋零，这里 $W_{f,n}/P$ 的无权强收敛由封顶 (1) 和 $\sqrt{\rho_{x,n}}/P$ 一致有界逐点收敛得出。于是紧支 $\psi$ 的 (2) 成立。

对一般 $\psi$ 取乘上半径 $L$ 的标准光滑截断。截后仍有同形的两条上盖，常数只多固定倍，近比用斜率，远比用振幅。$\psi W_f,\psi^2W_f$ 属于 $\mathscr V$，因为 $\psi\sqrt{\rho_x}$ 和 $\psi^2\sqrt{\rho_x}$ 是有界 Lipschitz 乘子，输入是 $\sqrt{\rho_x}b_x$。位置截断在 $\mathscr V$ 强趋一。三点乘积由 $C B^2 d^2 [|c_x|]_{|f|}^2$ 支配，因 $\rho_x\le C P^2$，其积分按 (1) 对单中心的版本和 Minkowski 有限。跳项用下段行上盖，第一项用互测，得 (2)。

## 误差的幂

[随机上盖 (1) 及末段][major]中可取 $Y\ge1$ 对所有 $q\ge1$ 满足
$$
   E\left[Y^q+\left(\int P_y^2|D_yY|^2 M_y\right)^q\right]\le C_q,
       \qquad \int k(y,z)|y-z|^2 M_z\le C P_y^2 Y .                \tag{4}
$$
所引稿的半径差在证明的近端已用 $|y-z|$ 上盖，远端只用了两端最大半径。故同一证明给 (4)。对每个固定位置分割再加上该稿 (2) 给的有限个 $Y_{\chi_j}$，可令
$\int k(y,z)\sum_j|\chi_j(y)-\chi_j(z)|^2 M_z\le Y$，此时常数允许依分割。

由[加权分部 (5)][graph]，对任一固定 $q\ge1$，
$$
       \int Y^q\rho_{x,n}|D v_{x,n}|^2d\mu
                 +\int Y^q\rho_x |b_x|^2d\mu\le C_q .
$$
取该式的辅助变量为 $Y^q$，其带权梯度仍有各阶矩。速度 $\rho_{x,n},\rho_x$ 均至多 $C P^2$，两份生成元像二次有界，输入的一致略高于二阶矩由[首态高矩 (1)][moment]及 Markov 预解式压缩性。故以 $a_r(1)^{-1}\le C r^{-\beta}$ 作粗上盖得
$$
       \int Y^q\left(|R_f|^2+|W_f/P|^2+|W_{f,n}/P|^2\right)d\mu
                                                      \le C_q r^{-2\beta}.
$$
另一方面由 $b_x\ge0$ 和两中心本征式互测，
$$
 \begin{aligned}
       \int (|R_f|^2+|W_f/P|^2)\,d\mu
          &\le C\int W_{|f|} b_{|f|}\,d\mu
                   =C r\lambda_r \|U_{|f|}\|_2^2\le C' r .
 \end{aligned}                                                       \tag{5}
$$
第一步为逐点 Cauchy，最后用[短时间 (7)](short.md)或该稿上盖部分。两界按标记空间 Hölder 插值得
$$
          \int Y(|R_f|^2+|W_f/P|^2)\,d\mu\le C_\epsilon r^{1-\epsilon}.
$$
于是 (2) 中跳项以 $\bar b=|W_f|/P^2$ 代入，按 $2\bar b_y\bar b_z\le \bar b_y^2+\bar b_z^2$ 和 (4) 即得所需误差。第一项由 (5) 中的互测至多 $C B^2 r^2$。最后 (3) 来自[位置乘法 (3)][axis]证明中的分割等式，余项按分割所增的行上盖和最后的插值式即可。

[radial]: ../../harnack/rotation/radial.md
[form]: ../../../20261211-ising-c4-07-radial-comparison/shell/form.md
[axis]: ../../harnack/rotation/axis.md
[affine]: ../../harnack/rotation/affine.md
[rate]: ../../harnack/rotation/rate.md
[major]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/majorant.md
[graph]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/graph.md
[moment]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/moment.md
