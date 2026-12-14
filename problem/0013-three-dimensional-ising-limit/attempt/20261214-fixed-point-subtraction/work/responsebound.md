# 从条件互信息到未归一化磁窗的绝对模差

本篇给[直扫](sweep.md)及[连续传递](transfer.md)的一项算子后果。用 07 [条件信息的单侧差与逼近][intrinsic]、02 [图投影收敛][graph]、[偏心磁点][cap]及 t13v [锐面能量界][energy]等候选前件。固定题定实际切线，不假设其有伸缩律。以下对数为自然对数。

## 1　先读一个有界量

取彼此对易的 $P,B,Q$，真空对 $M=B$ 和 $N=B\vee Q$ 都循环分离。三份均可由内部含单位矩阵因子在单位球强星逼近。设最大代数也有真空分离，或在有限层使用共同支撑。置
$$
 d=d(P:Q\mid B),\quad R_V(t)=(1+t\Delta_V)^{-1},\quad
 q_t(\xi)=\langle\xi,(R_N(t)-R_M(t))\xi\rangle,\quad
 \chi(\xi)=\int_0^\infty q_t(\xi)\frac{dt}{1+t}.
$$
实数 $t>0$。由嵌套 Tomita 图的变分式，$0\le R_N(t)-R_M(t)\le1$。$\chi$ 对应相对熵的二阶导数，即 Bogoliubov–Kubo–Mori 型的差。若 $A=A^*\in P$，$0<d<1/4$，则
$$
          \boxed{\qquad
          \chi(A\Omega)\le C\|A\|^2 d\log^2(e/d).
           \qquad}                                                  \tag{1}
$$
常数不依赖任何逼近矩阵的阶数，右端在 $d=0$ 取零。对 $d\ge1/4$ 可直接用 $\chi(A\Omega)\le\|A\Omega\|^2$。删去真空均值不改变 $\chi$ 或 $q_t$。

### 有限矩阵证明

先令 $\|A\|\le1,\ \omega(A)=0$。将 $P$ 测成两值，效果为 $(1\pm sA)/2$，$|s|\le1$。两支概率各半，$V=M,N$ 上的两条件密度记作 $\rho_V\pm s\delta_V$。有
$$
      -\rho_V\le\delta_V\le\rho_V,\qquad
                 \operatorname{Tr}(\delta_V T)=\omega(AT)
                 \quad(T\in V).
$$
两值记录和 $V$ 的互信息是
$$
 f_V(s)=\tfrac12\sum_\pm
                    D(\rho_V\pm s\delta_V\,\Vert\,\rho_V).
$$
链式和数据处理给 $0\le f_N(s)-f_M(s)\le d$，这一步使用条件信息对**被测端**的信道单调性。

暂略去下标，在 $\rho$ 的支撑内写
$Z_l=(\rho+l)^{-1/2}\delta(\rho+l)^{-1/2}$。对相对熵求两次导数，按对数的预解式有
$$
      \frac{d^2}{ds^2}D(\rho+s\delta\Vert\rho)
        =\int_0^\infty\operatorname{Tr}
                         [Z_l^2(1+s Z_l)^{-2}]\,dl .
$$
$\|Z_l\|\le1$，从而
$$
   f_V(s)=\sum_{k\ge1}\frac{s^{2k}}{2k}
                               \int_0^\infty\operatorname{Tr}Z_l^{2k}\,dl ,
           \qquad |s|<1 .                                           \tag{2}
$$
每个积分都在零与 $f_V''(0)$ 之间。

把 $R_V(t)$ 在 $\overline{V\Omega}$ 的正交补上补零。若 $\rho$ 本征值为 $p_i$，则在 Schmidt 基中，$\xi=A\Omega$ 投到该子空间后的 $(i,j)$ 分量为 $\delta_{ij}/\sqrt{p_j}$，$\Delta_V$ 本征值为 $p_i/p_j$。因此
$$
 \begin{aligned}
       f_V''(0)
       &=\sum_{i,j}|\delta_{ij}|^2\,
                       \frac{\log p_i-\log p_j}{p_i-p_j}\\
       &=\int_0^\infty \langle\xi,R_V(t)\xi\rangle\,\frac{dt}{1+t}
           \ \le\ \|\xi\|^2\le1 .
 \end{aligned}                                                       \tag{3}
$$
同值处用连续值。上盖用 $\int_0^\infty (1+tx)^{-1}(1+t)^{-1}dt=\log x/(x-1)\le(1+x^{-1})/2$，以及交换子中的自伴性给出的倒数谱矩。也可在求和式用 $(p_i^{-1}+p_j^{-1})/2$ 直接比较。

设 $F=f_N-f_M$。取到 $2m$ 次的 Taylor 多项式 $T_m$，由 (2) 在 $[-1/2,1/2]$ 上有 $\|T_m\|_\infty\le d+C4^{-m}$。由 $T_m(\cos\theta/2)$ 的次数，
$$
      |F''(0)|=|T_m''(0)|
                    \le C m^2(d+C4^{-m}).
$$
具体地，该三角多项式向复平面延拓的模至多为实轴上界乘 $e^{2m|\Im\theta|}$，用 $e^{\pm2mi\theta}$ 消去 Laurent 负次及最大值原理即可。以 $\pi/2$ 为中心取半径 $1/m$ 的 Cauchy 圈求二阶导。取 $m=\lceil\log_4(1/d)\rceil$ 得 (1)，$d=0$ 时直接用 $F=0$。一般有界自伴 $A$ 先中心化再除 $2\|A\|$。

固定内部矩阵因子逼近 $P,Q$，对每层再取足够精细的 $B$ 逼近，按[单侧差 (3)][intrinsic]可使有限条件量的上极限至多 $d$。对固定 $A$ 同时用自伴的保范数强星逼近。由[图收敛][graph]，(3) 所用补零的预解分别强收敛到各真实预解。正差取 Fatou 得 (1)。需要时先以 $d+\eta$ 在有限层作统一多项式估计，再送 $\eta\downarrow0$。不曾对两份发散的绝对熵直接求导。

## 2　四分之一模幂

若 $A$ 是从属于 $P$ 的自伴算子，$\xi=A\Omega$ 在普通空间，写 $V_0=\|\xi\|^2$。由交换子的 Tomita 图及谱截断，$\|\Delta_D^{-1/2}\xi\|^2=V_0$ 对 $D=M,N$ 均成立。因此
$$
          0\le q_t(\xi)\le V_0\min(1,1/t),\qquad
                          \chi(\xi)\le V_0 .
$$
由 (3) 的同一标量式可得后者。置 $\Gamma_D(\xi)=\|\Delta_D^{-1/4}\xi\|^2$。有
$$
  \boxed{\begin{aligned}
      0\le\Gamma_N(\xi)-\Gamma_M(\xi)
                    &\le C\sqrt{V_0\chi(\xi)},\\
      \|(\Delta_N^{-1/4}-\Delta_M^{-1/4})\xi\|^2
                    &\le C\sqrt{V_0\chi(\xi)} .
  \end{aligned}}                                                    \tag{4}
$$
第一行是 $\pi^{-1}\int t^{-1/2}q_t\,dt$。在 $[1/T,T]$ 上界以 $C\sqrt{T}\chi$，两翼上界以 $C V_0/\sqrt T$。第二行用
$$
       \Delta_D^{-1/4}\xi
          =\frac{\sin(\pi/4)}\pi\int_0^\infty
                                   t^{-3/4} R_D(t)\xi\,dt .
$$
差向量的被积项去掉权以后范数至多 $\sqrt{q_t}$，因正差是压缩。在中段用 Cauchy，平方上盖为
$\chi\int_{1/T}^T t^{-3/2}(1+t)dt\le C\sqrt T\chi$。两翼的积分各至多 $C\sqrt{V_0}T^{-1/4}$。取 $T=V_0/\chi$，零值按极限，证毕。这里两份四分之一幂使用原物理 Hilbert 空间，未在两边独立选表示。

若自伴 $A$ 的真空谱尾满足
$\Pr_\omega(|A|>z\sqrt{V_0})\le C_0 e^{-c_0 z^2}$，则 (1) 推出
$$
          \chi(\xi)\le C V_0\,d\log^3(e/d)\qquad(0<d<1/4).         \tag{5}
$$
按 $z=C_1\sqrt{\log(e/d)}$ 作有界截断，再用 $\sqrt\chi$ 的三角不等式。截尾部分的 $\chi$ 由其普通范数平方控制，取 $C_1$ 足够大即得。$d=0$ 时先对每个截断用零，再送截断到无穷。

## 3　圆周边上的普通磁窗

在[连续传递 (1)](transfer.md)于半径一有有限上盖 $G$ 的实际切线 $X$ 上，以 $M$ 表单位盘，$N$ 表右侧直扫到任意长度后的区域，允许右半无限臂。这里 $M,N$ 表代数。$P$ 取左臂，长度 $u$ 充分小。由[直扫传递](transfer.md)，$d(P:Q\mid M)\le Gu$，$Q$ 为全部右臂。若担心最大区域的分离性，可注意它位于固定空间宽度的水平条带，有共同外菱形。两臂与中盘上都用完整矩阵逼近。

取零时平面非负实磁窗 $A_u=\phi(f_u)$，以原场单位读取，**不除其标准差**。在左半圆内固定闭弧上取角向密度有界的光滑涂抹，离盘缘径向距离在 $[c u,2cu]$，$f_u\le C/u$。取 $c$ 充分小，使整窗在左臂内。按二点上幂 $K_X(s)\lesssim s^{-1-2\delta_+}$ 于小端，
$$
     V_u=\|A_u\Omega\|^2
       \le \frac C u\int_0^{C u}\!\!da
                \int_{-C}^C(a^2+z^2)^{-1/2-\delta_+}\,dz
       \le C' u^{-2\delta_+}.
$$
锐面能量与非负磁窗 Wick 上盖给所属及 (5) 的次高斯尾。故对 $\xi_u=A_u\Omega$，
$$
 \boxed{\begin{aligned}
       \chi(\xi_u)&\le C_{X,f}\,u^{1-2\delta_+}\log^3(e/u),\\
       0\le \Gamma_N(\xi_u)-\Gamma_M(\xi_u)
          &\le C_{X,f}\,u^{1/2-2\delta_+}\log^{3/2}(e/u),\\
       \|(\Delta_N^{-1/4}-\Delta_M^{-1/4})\xi_u\|^2
          &\le C_{X,f}\,u^{1/2-2\delta_+}\log^{3/2}(e/u).
 \end{aligned}}                                                      \tag{6}
$$
最后两行严格趋零，用到了 $\delta_+<1/4$。右臂长度可依赖 $u$ 任取。对由右臂与中盘覆盖的任一嵌套中间代数 $M\subset N_1\subset N$，由 $q_t$ 的序，(6) 对 $M,N_1$ 同样成立。例如在[贴锥窗第 4 节](mantle.md)的几何中，可以用真正向未来光锥伸出的右侧轮廓，(3) 的左包含已够，不需有右连续半径。

**限制。** (6) 只用左臂厚度与伸长均小的零时涂抹。02 [外零射线 (1)][ray]的判据将一条光坐标保持在盘直径量级，另一个趋零。那种外探头的零时因果投影会占用一段不缩的长臂。其条件量未由 $Gu$ 上盖。即使把左端只换成一个未作横向平均的真点，本篇的普通谱尾也不再适用。不能由 (6) 宣布全格距唯一性。

[intrinsic]: ../../20261211-ising-c4-07-radial-comparison/cone/intrinsic.md
[graph]: ../../20261211-ising-c4-02-entropy/cocycle.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[ray]: ../../20261211-ising-c4-02-entropy/vertex/ray.md
