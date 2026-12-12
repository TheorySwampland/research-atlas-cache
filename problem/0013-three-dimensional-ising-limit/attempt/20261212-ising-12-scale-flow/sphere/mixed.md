# 两个纤维的有号交叉上盖

Lacia，ising-12。沿用[横向差分 (1)–(6)](difference.md)的模型与候选输入，特别是本端[单纤维收缩 (1)–(3)](../cone/fiber.md)、02 [两光坐标 (1)–(3)](../../20261211-ising-c4-02-entropy/isolate/mixed.md)。固定同一条实际磁切线，$s,t>0$ 可不同。$g(s),l(s),j(s),q(s),R_X(s)$ 采用纤维稿的单位。以下所得交叉误差可由两份对角余项的几何平均上盖，未证明对角余项消失。

## 共同的实边参数

记 $u_s=J[e^{-M^2/(4s)}]$，$\kappa=\Lambda^2$，用
$$
 \begin{gathered}
    H(s,t)=\langle u_s,u_t\rangle
         =g(2st/(s+t)),\qquad
    A(s,t)=\Re\langle\Lambda u_s,\Lambda u_t\rangle,\qquad
    h(s,t)=\frac{H(s,t)}{\sqrt{g(s)g(t)}} ,\\
    v_s(y)=F_s(y/s)=\frac{e^{iy\kappa}u_{s+iy}}{o_s(y/s)},\qquad
    \gamma(s,t)=\frac{j(s)}{2s}+\frac{j(t)}{2t}.
 \end{gathered}
$$
此处 $F_s,o_s$ 是纤维稿 (2) 的解析向量及外函数。实边 $y$ 上 $v_s$ 是单位向量。定义只用二点的实对称量
$$
 \begin{aligned}
    U(s,t)&=\frac1\pi\int_{\mathbb R}
       \left[\Re\frac{\langle u_{s+iy},u_{t+iy}\rangle}
                 {\overline{o_s(y/s)}\,o_t(y/t)}-h(s,t)\right]
                                                   \frac{dy}{y^2},\\
    B(s,t)&=U(s,t)+h(s,t)
                 [\gamma(s,t)-(\partial_s+\partial_t)\log H(s,t)] .
 \end{aligned}                                                      \tag{1}
$$
实边上的两个指数完全相消。实部在 $y$ 上为偶函数，在原点实解析，故 $U$ 在零点绝对可积，远端用单位向量上盖。置
$$
 \boxed{\begin{aligned}
     \mathcal D(s,t)
       &:= B(s,t)-\frac{2A(s,t)}{\sqrt{g(s)g(t)}}\\
       &=\frac1\pi\int_{\mathbb R}
          \Re\langle v_s(y)-v_s(0),v_t(y)-v_t(0)\rangle
                                                      \frac{dy}{y^2}.
 \end{aligned}}                                                     \tag{2}
$$
因而 $\mathcal D$ 半正定，$\mathcal D(s,s)=R_X(s)/s$。不要求 $A$ 为某个标量质量乘子的矩阵元。$B$ 本身也半正定，因为 $A$ 与 $\mathcal D$ 都半正定。

证明 (2)。对下半平面的 $v_s$ 用边值 Poisson 积分，取与 $v_t(0)$ 配对的实部。$o_s(0)=\sqrt{g(s)}$，由对数外函数的 Poisson 积分，
$$
      \partial_x\log o_s(-ix/s)\big|_{0+}=j(s)/(2s).
$$
在 $x>0$ 的虚边取值有 $v_s(-ix)=e^{x\kappa}u_{s+x}/o_s(-ix/s)$。将 $e^{x\kappa}$ 移到 $v_t(0)$ 一侧求右导数是允许的，因纤维稿的正指数估计给 $u_t\in\operatorname{Dom}e^{x_0\kappa}$ 于 $0<x_0<t$。所以
$$
  \partial_x\Re\langle v_s(-ix),v_t(0)\rangle\big|_{0+}
     =\frac{A(s,t)+\partial_s H(s,t)}{\sqrt{g(s)g(t)}}
                                    -\frac{j(s)}{2s}h(s,t).
$$
该导数就是 $\pi^{-1}$ 乘实边实部减中心值后除 $y^2$ 的积分。原点附近同样将实指数移到固定槽，得实部为偶且二阶有界，故可支配收敛。交换 $s,t$ 再取一次，按 (1) 展开即得 (2)。对角的 $1/s$ 来自 $y/s$ 的换元。

## 两份阶数和同一分隔面

固定 $a_0\in\mathbb R$。原格分隔仍为 $m=\lfloor ca_0 N\rfloor$，取辅助实参数 $k\to\infty$。令 $n_s,n_t$ 分别为最接近 $k^2/(2s),k^2/(2t)$ 的偶整数，深度为 $d_s=n_s/k,d_t=n_t/k$。按[差分稿](difference.md#原格量及结论)取各自次数的中心差分自旋 $F_s^{\rm lat},F_t^{\rm lat}$，各额外乘 $(-1)^{n_s/2},(-1)^{n_t/2}$。下文简称 $F,G$。条件均值 $g_F,g_G$ 只给定 $\Sigma$，$f_F,f_G$ 给定 $\mathcal B$。定义
$$
   M_{a_0}(s,t)=\lim
       \frac{E[f_F f_G]-\operatorname{tr}(\sqrt{\rho_A}F\sqrt{\rho_A}G)}
                         {c k E[g_F g_G]} .
$$
极限的含义是先 $N\to\infty$，再 $c\downarrow0$，再差分间距 $\epsilon\downarrow0$，最后 $k\to\infty$，前两步以[差分稿 (1)](difference.md#原格量及结论)中误差绝对值上极限的方式读取。分子可换成有界压缩的 $2\langle g_F,Cg_G\rangle$，两组标记及各自镜像都列入投影的测试族。

则
$$
 \boxed{\quad
     M_{a_0}(s,t)=2a_0-\frac{2}{s+t}
                             -\frac{2A(s,t)}{H(s,t)} .
       \quad}                                                       \tag{3}
$$
结合 (2)，得到上述原格极限的双侧界
$$
 \boxed{\quad
  \left|M_{a_0}(s,t)-2a_0+\frac2{s+t}
                               +\frac{B(s,t)}{h(s,t)}\right|
         \le \frac1{h(s,t)}
                 \sqrt{\frac{R_X(s)R_X(t)}{s t}} .
   \quad}                                                          \tag{4}
$$
还可对任意有限组参数同时测试，(4) 绝对值内的核乘 $h(s,t)$ 后正是同一份半正定核 $\mathcal D$。

## 混合差分的计算

令 $d=d_s,e=d_t,r=d+e,w=d/r$，$u=y-z$，$D=\sqrt{r^2+u^2}$。对两枚标记的横位置 $y,z$，用[平移面 (6)](plane.md#恢复整条线段)及 02 [两光坐标 (1)](../../20261211-ising-c4-02-entropy/isolate/mixed.md#两条独立光坐标)得到分子除 $c$ 后对应核为
$$
      4r P_X(D,w)
        -2\left(d e+\frac{e y^2+d z^2}{r}-a_0\right) H_r(u).
$$
$H_r=-\partial_r k_r$ 同差分稿，$k_r(u)=K_X(D)$。令 $n=(n_s+n_t)/2$。对 $e^{-v(y-z)^2}$ 取两种横差分，按本文的附加符号，去间距后仍然给 $C_n v^n$，$C_n=(2n)!/n!$。带 $y^2$ 时给 $-n_s(n_s-1) C_{n-1}v^{n-1}$，带 $z^2$ 时换成 $n_t$。因此分母中的普通整面交叉读数在连续去间距后严格正。取[差分稿 (6)](difference.md#横向差分给同一个正权)的 $Z_n,E_n$，则两槽差分后 $H_r$ 对 $k_r$ 的比除 $k$ 为
$$
                \frac{2r}{k}\frac{Z_n}{Z_{n-1}}\longrightarrow1,
$$
其中 $r=2n/k$。两份 $E_n,E_{n-1}$ 均集中在 $v_*=st/(s+t)$。这由 $n/r^2=k^2/(4n)\to v_*$ 和同一 Gamma 权估计得到。$4rP_X(D,w)$ 对 $H_r$ 的比趋于
$$
       \frac{2D_X(1/(4s),1/(4t))}{g(2v_*)}
          = \frac{2l(2v_*)}{s+t}-\frac{2A(s,t)}{H(s,t)} .
$$
第一步用 $w/(4v_*)\to1/(4s)$ 及另一槽的对应关系。积分支配用混合型的 Cauchy，$w$ 留在固定内紧段。第二步按质量微分两枚热波直接积分。

几何项中 $d e+(e y^2+d z^2)/r$ 对 $H_r$ 的有效系数是
$$
  \begin{aligned}
      d e-\frac{n_s n_t(n-1)}{2n(2n-1)}
                          \frac{Z_{n-1}}{Z_n}
        &=d e\left(1-
             \frac{2n(n-1)}{(2n-1)(n+1/2+E_{n-1}l(2v))}\right)\\
        &\longrightarrow \frac{1+l(2v_*)}{s+t}.
  \end{aligned}
$$
这里 $d e/n\to1/(s+t)$。消去 $l(2v_*)$ 即得 (3)。

## 一阶精确抵消的后果

对某一 $s$ 取 $a_*=(1+j(s)-l(s))/(2s)$。若 $M_{a_*}(s,s)=0$，即该平面上一阶精确抵消，则由 (4) 对每个 $t$ 和**同一** $a_*$，
$$
     M_{a_*}(s,t)=2a_*-\frac{2}{s+t}-\frac{B(s,t)}{h(s,t)} .          \tag{5}
$$
这个推论仅用解析收缩，不需先证整场尺度律。再用[单纤维严格性 (1)](../cone/fiber.md)，实际切线此时整场固定。若其磁维数为 $\Delta=1/2+\delta$，则 $l=\delta$，$j=2\delta$，$A(s,t)/H(s,t)=\delta/(s+t)$，最后一式也可直接由纯幂质量导数型得到。于是
$$
           M_{a_*}(s,t)=(1+\delta)\frac{t-s}{s(s+t)} .
$$
因此即使一枚对角检验已精确抵消，**不同深度的交叉有号平方仍须随 $t-s$ 改号**。不能要求同一张平面上全部交叉余项不经补偿就同号。尚缺 (2) 或 (4) 给出的上盖足以使一份对角读数为零的实际模型输入。
