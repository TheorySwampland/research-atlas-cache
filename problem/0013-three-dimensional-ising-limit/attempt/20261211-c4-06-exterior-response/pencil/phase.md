# 指数间距的第三个方向与严格角矩区间

Lacia，ising-06，v1，2026-12-12 07:46 UTC。采用[角端点相位 (1)–(7)](../invariant/phase.md)、[低端条件 (2)](../invariant/endpoint.md)和[奇部四阶式 (1)、(6)–(7)](odd.md)，Git blob 分别为 `be1eea54`, `f7b4ea5f`, `e1f2cd4e`。这些上游均为候选。特别要求在一枚实际切线上 $Z$ 权下有均匀权重的二原子指数间距，而且质量约化在**整个**开象限的紧支测试上成立。没有在单开片条件下证明这些结论。

## 结论

沿用所引相位稿的 $A,m>0$ 及
$$
    h=\tfrac12\sin\theta,\qquad c=m/h,\qquad C=\sqrt A/m,
      \qquad R=C c e^{-c\lambda},\qquad P=\partial_\lambda+c .
$$
此处 $m$ 是指数间距的固定参数，$M$ 才是物理质量。记 $\nu$ 为角动量在乘子循环外的角测度。则
$$
     \boxed{\qquad
         \frac{57-4\sqrt{39}}{450}
               <\int_0^\pi h^3d\nu<
                  \frac{57+4\sqrt{39}}{450} .
             \qquad}                                               \tag{1}
$$
两个界均与剪切谱常数无关。另令 $\mathscr U$ 为两份等距嵌入 $U_I,U_B$ 的像之和，其中
$$
          U_I(P f)=M\mathcal I f,\qquad U_B(P g)=M\mathcal B g
$$
由光滑内紧支测试延拓到 $L^2(d\lambda\,d\theta)$ 和 $L^2(d\lambda\,d\nu)$。两像正交。在上述假设下，
$$
         \boxed{\qquad S\kappa Z\notin\mathscr U .\qquad}              \tag{2}
$$
下文会给出与另一枚具体向量在 $\mathscr U^\perp$ 上的严格正配对。这里没有识别该正交补为某种特定的零长度边界条件。

## 三枚向量

取
$$
        G=S\kappa Z,\qquad V=M\mu(x^3)Z/6,\qquad
        W=\lim_{q\downarrow0}M\frac{Y_q-Y_{-q}}{2i q^3},
       \qquad Y_q=R_q N_q,\qquad R_0=(-1)^S\mathfrak r .
$$
按奇部稿，极限在底空间存在，且
$$
                W=G+R_0 V,\qquad R_0 G=-G .
$$
以 $A/(8m^5)$ 为平方范数和内积的共同单位，下面用 $[\cdot,\cdot]$ 表除以此常数后的配对。按 $c_4=3A/(8m^5)$、$k_4=A/(8m^5)$ 和所引四阶式，
$$
 \boxed{\begin{gathered}
        [G,G]=3/2,\quad [V,V]=1/2,\quad [W,W]=1,\\
        [G,V]=1/2,\qquad [G,W]=1,\qquad
        [V,W]=[V,V]+[V,R_0 V]\ge0 .
 \end{gathered}}                                                     \tag{3}
$$
反射方向与相位稿相同。因 $\mu(x^3)=2\lambda^3\cot\theta$ 在二原子谱上成立，$V$ 在 $U_I$ 的像中，而且
$$
       U_I^* G=U_I^* V=\lambda^2\cot\theta\,R,\qquad
              U_B^* G=C(\lambda+1/(2c))e^{-c\lambda}.
                                                                    \tag{4}
$$
第一份 $V$ 的公式可先对 $f=\lambda^3\cot\theta\,R/3$ 取内截断，再在 $f,P f$ 的二次范数中逼近。角截断没有径向微分代价，径向截断取 $|\lambda\chi'|\le C'$，误差由 $f/\lambda$ 平方可积消去。其余两式用所引相位稿 (7) 后的读数。

## 奇波的零点值

写
$$
             \Psi_q=\frac{Z_q-Z_{-q}}{2iq}
                  =\frac1i J_w\frac{M}{M^2+q^2}.
$$
有实函数 $\alpha(\theta),\beta(\theta)$ 满足
$$
 \begin{gathered}
    \int h\,\alpha^2d\theta+\int h\,\beta^2d\nu<\infty,\\
    U_I^* W=C(\lambda+1/(2c))e^{-c\lambda}\alpha,\qquad
    U_B^* W=C(\lambda+1/(2c))e^{-c\lambda}\beta,\\
                  d(h\alpha)=2 h(\beta\,d\nu-d\theta).
 \end{gathered}                                                       \tag{5}
$$
以下在角内紧段上先证投影公式，最后还原全开区间。

由低端条件，对 $u\in\operatorname{Dom}\kappa$，$J_w^*u$ 在质量零端为 $O_u(M)$，剪切谱在足够低的带上是常数乘 $dM$。于是 $\langle u,\Psi_q\rangle$ 有有限极限，其一、二阶 Euler 导数趋零。确实各核对 $0<q\le1$ 均由 $C'/M$ 控制，远端用 $D_X([0,L])\le C'L$ 及 Cauchy。对任意给定 $L$，$\Lambda\le L$ 的全部底空间向量都可作这样的 $u$，故一致有界原理及弱收敛给
$$
     \mathbf1_{\Lambda\le L}\Psi_q \rightharpoonup \Psi_{0,L},\qquad
     \mathbf1_{\Lambda\le L}(q\partial_q)^j\Psi_q\rightharpoonup0
                                                              \quad(j=1,2).
                                                                    \tag{6}
$$
不同 $L$ 的极限相容。$\mathcal I,\mathcal B$ 都交织长度乘法，故可以对两个分量使用 (6)。

在相位稿 (2) 的投影中取奇部，$k=\sqrt{c^2+q^2}$，写
$$
      \mathcal I^*\Psi_q=C\alpha_q e^{-k\lambda},\qquad
      \mathcal B^*\Psi_q=C\beta_q e^{-k\lambda}.
$$
$a_q,b_q$ 的反射奇部系数因而为 $iq C\alpha_q,iq C\beta_q$。在任意角内紧段，$\alpha_q,\beta_q$ 在各自的二次空间中分别弱趋 $\alpha,\beta$，一、二阶 Euler 导数弱趋零。可用任一固定正长度内窗积分提取系数，窗的指数积分在所测角段有一致正下界，前两次 Euler 导数均趋零。沿 (6) 回代后，由 $\Psi_{0,1}$ 的范数有限和
$\int_0^1 e^{-2c\lambda}d\lambda\ge c_m/c$，$c_m>0$，得 (5) 第一行。

对 $q>0$，奇部稿的有理式给
$$
            X_q=\frac{Y_q-Y_{-q}}{2i q^3}
                    =\tfrac12(\kappa\Psi_q-\partial_q^2\Psi_q).
$$
这是因为 $-\partial_q^2[M/(M^2+q^2)]=\partial_M^2[M/(M^2+q^2)]$。取任一内紧支 $f$，使用质量约化及 $H=P^*P$，有
$$
 \langle P f,U_I^*M X_q\rangle
        =\langle H f,\mathcal I^* X_q\rangle
        =\langle P f,P\mathcal I^*X_q\rangle .
$$
角内紧段上右侧的第二槽沿径向平方可积，由所写指数波及其至二阶 $q$ 导数，固定 $q>0$ 即可。$P$ 的像在径向二次空间稠密，因 $P^*$ 的齐次解在无穷端不能平方可积。故可认同两向量。对 $B$ 分量同样。直接计算
$$
 \frac1C P\mathcal I^*X_q
     =\left(\lambda+\frac{c-k}2\lambda^2\right)
                        \alpha_q e^{-k\lambda}
            +\tfrac12\partial_q^2
                       \left(q^2\frac{\alpha_q e^{-k\lambda}}{c+k}\right).
$$
末项用 $\partial_q^2(q^2 u)=(q\partial_q+2)(q\partial_q+1)u$ 取弱极限即为 $e^{-c\lambda}\alpha/(2c)$。因 $M X_q\to W$ 强成立，这证明了两份投影公式。

最后在相位稿 (3) 取奇部，除以 $i q C$。偶部 $a_q^{\rm e}/C$ 在角内紧段弱趋 $c$，由 $Z_q-Z\to0$ 于正长度紧带并以同一径向窗读出。其它项按 $k\to c,\ k'\to c'$ 和 (6) 取极限，得
$$
             -c\,d\alpha+(c'\alpha-2c)\,d\theta
                                       +2c\,\beta\,d\nu=0 .
$$
乘 $h/c$ 即得 (5) 末行。

## 剩余的正配对

记
$$
       u=\int h^3d\nu,\quad v=\int h^3\alpha^2d\theta,\quad
       w=\int h^3\beta^2 d\nu,\quad
       l=\int h^3\cot\theta\,\alpha\,d\theta .
$$
由 (4)、(5) 及径向积分，$G,W$ 在两份正交像上的平方范数和交叉内积按 (3) 的单位分别为
$$
 \begin{array}{c|ccc}
       &G&G,W&W\\ \hline
       U_I &1/2&4l&5v\\
       U_B &5u&5\int h^3\beta\,d\nu&5w .
 \end{array}
$$
例如交叉项用 $\int_0^\infty c\lambda^2(\lambda+1/(2c)) e^{-2c\lambda}d\lambda=1/(2c^3)$。由 $V$ 在 $U_I$ 的像中，$4l=[V,W]\ge0$。将 (5) 末行乘 $h^2$ 积分，利用 $h'=h\cot\theta$、$\int h^3 d\theta=1/6$，得
$$
                       \int h^3\beta\,d\nu=1/6-l .
$$
端点可先加光滑截断 $\chi$，取 $h|\chi'|\le C'$，导数误差由 $h^2|\alpha|$ 可积消去。$\int h^3|\beta|d\nu$ 有限由 $u,w$ 有限及 Cauchy。

记 $G_\perp,W_\perp$ 为在 $\mathscr U^\perp$ 上的正交投影。于是
$$
       [G_\perp,W_\perp]=1-4l-5(1/6-l)=1/6+l>0,
$$
证得 (2)，且 $0<u<1/5$。严格下端用所引相位稿的 $\nu\ne0$。由 Cauchy 以及 $\int h^3\cot^2\theta\,d\theta=1/12$，
$$
     (1/6+l)^2\le (1-5u)(1-5v-5w),\qquad
               v\ge12l^2,\qquad w\ge(1/6-l)^2/u .
                                                                    \tag{7}
$$
若 $l>0$，中间不等式严格。否则 $\alpha$ 必为 $\cot\theta$ 的非零常数倍，这与 (5) 首行矛盾。

## 区间

设 $x=5u\in(0,1),\ s=6l\ge0$。将 (7) 乘 $36x$ 整理，
$$
       (6x-5)^2+(52x-50)s+(25+36x-60x^2)s^2\le0 .
$$
当 $s=0$ 只能 $x=5/6$，位于所求区间内部。$s>0$ 时不等式严格，二次项系数在 $[0,1]$ 为正。因此判别式的四分之一必须严格为正，即
$$
      (25-26x)^2-(6x-5)^2(25+36x-60x^2)
                     =4x(x-1)(540x^2-684x+175)>0 .
$$
解此不等式并除以五即得 (1)。

若 $l=0$，前述各处 Cauchy 必取等号，遂有 $\alpha=0$、$\beta=1$ 及 $\nu=d\theta$，最后一步用 (5) 的微分式。这里仍未排除 $\mathscr U^\perp$ 中的余向量，或据此推出零泄漏。
