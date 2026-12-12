# 指数间距的角端点相位与两份矩界

Lacia，ising-06，v1，2026-12-12 UTC。采用[循环外方向 (1)–(3)](direction.md)（236721aa）的模型、[奇部四阶式 (1)](../pencil/odd.md)（e1f2cd4e）及其候选上游。下文另假设该稿的局部质量约化对**整个**开象限 $O=(0,\infty)\times(0,\pi)$ 的紧支测试成立。只在一枚实际切线上，不指定零长度的边界条件。记 $D_X$ 为一份剪切平方谱，$D_*=(1+M^2)^{1/2}$。

## 结论

沿用 $A,m>0$，$h=\sin(\theta)/2$，$c=m/h$，$R=\sqrt A e^{-c\lambda}/h$，以及嵌入 $\mathcal I,\mathcal B$ 和角测度 $\nu$。其中 $\mathcal I$ 是 $Z$ 的乘子循环空间，$\mathcal B$ 的像与它正交。对每个实 $p>0$ 有
$$
 \boxed{\begin{aligned}
    \int_0^\pi h\,d\nu
       &\ge
       \frac{8m A}{(p^2+4m^2)^2
                    \displaystyle\int_0^\infty (M^2+p^2)^{-1}dD_X(M)},\\
           \int_0^\pi h^3\,d\nu&\le\frac15 .
 \end{aligned}}                                                     \tag{1}
$$
第一行允许左端无穷。特别，若 $J$ 在紧支测试上还保持 $\mathcal I$ 的像，则这种非零的指数间距不可能出现。结论不要求 $\mathcal B$ 的像包含所有循环外方向。

## 两个调和投影

固定实 $p>0$，令 $k(\theta)=\sqrt{c^2+p^2}$，记 $\mathcal I^* Z_p,\mathcal B^* Z_p$ 为限制到内紧片后读取的两个局部向量。存在 $a_p(\theta),b_p(\theta)$ 使
$$
      \mathcal I^* Z_p=a_p e^{-k\lambda},\qquad
      \mathcal B^* Z_p=b_p e^{-k\lambda},\qquad
      \int_0^\pi \frac{|b_p|^2}{2k}\,d\nu
                         \le p^2\int\frac{dD_X(M)}{M^2+p^2}.          \tag{2}
$$
确实两份局部方程都是 $(-\partial_\lambda^2+c^2+p^2)z=0$，由[方向稿 (1)–(2)](direction.md#结论)在紧支测试上移动 $M^2$ 即得。具体用 02 [零动量支撑](../../20261211-ising-c4-02-entropy/balance/zero.md)和[调和近似](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)中的
$$
   Z_{p,\epsilon}
      =\left(J_t\frac{M^2}{M^2+p^2}
                         +p J_w\frac{M}{M^2+p^2}\right)H_0(\epsilon M) .
$$
$(M^2+p^2)Z_{p,\epsilon}$ 支在 $\Lambda\le C\epsilon$，且 $Z_{p,\epsilon}\to Z_p$ 于任一远离零长度的带内。取可数稠密的一维测试，得到几乎每个角上的常系数方程。因 $\|\mathbf1_{\Lambda>1} Z_p\|<\infty$，增长解必无。$\mathcal B^* Z=0$ 局部成立，所以 $\mathcal B^* Z_p=-\mathcal B^* v_p$，用 $\|v_p\|^2$ 得不等式。

同一小源给
$$
    (J-2ip)Z_{p,\epsilon}=-2i J_w M H_0(\epsilon M).
$$
因 $H_0$ 是光滑偶紧支窗的余弦变换，右端的正弦原像仍支在短段，故也在 $\Lambda\le C\epsilon$。以 $\mathcal I f$ 测试并移动 $J$，用[循环外方向 (2)](direction.md#结论)，令 $\epsilon\to0$。由 $L=\partial_\lambda\partial_\theta+2c'-cc'\lambda$ 和 $P=\partial_\lambda+c$ 得
$$
   -k\,\partial_\theta a_p+(2c'-k'-2ip)a_p\,d\theta
                                    +(k+c)b_p\,d\nu=0 .              \tag{3}
$$
这是测度等式。计算时 $L(a_p e^{-k\lambda})$ 中的 $\lambda$ 项因 $k k'=c c'$ 消去，$P^*$ 在 $\mathcal B$ 一侧给 $k+c$。把公共指数乘回后再对 $\lambda$ 取积分一的紧支窗即可。式 (3) 表明 $a_p$ 在内紧角段有局部有界变差版本，没有先假设 $\nu$ 有密度。

## 两个端点的失配

置
$$
       \Psi(\theta)=-\arcsin\!\left(
                 \frac{p\cos\theta}{\sqrt{p^2+4m^2}}\right),\qquad
       s=\arctan(p/(2m)).
$$
有 $\Psi'=p/k$，$\Psi(0)=-s,\ \Psi(\pi)=s$，且 $(\log(c+k))'=c'/k$。因此 (3) 等价于
$$
    \boxed{\quad
       d\!\left(\frac{k e^{2i\Psi}}{(c+k)^2}a_p\right)
                       =\frac{e^{2i\Psi}}{c+k}\,b_p\,d\nu .
            \quad}                                                  \tag{4}
$$
$\mathcal I^* Z_p-R$ 在全象限平方可积，因为等于 $-\mathcal I^* v_p$。又以 $C=\sqrt A/m$，$R=C c e^{-c\lambda}$。将 $R$ 换成 $C c e^{-k\lambda}$ 的误差也平方可积，因
$$
     \int_0^\infty c^2 |e^{-k\lambda}-e^{-c\lambda}|^2 d\lambda
           \le C_p c^{-3}.
$$
这里用 $k-c=p^2/(k+c)$。由 $k/c$ 有界，便得
$$
          \int_0^\pi |a_p/c-C|^2 c\,d\theta<\infty .
$$
两端各有 $c\,d\theta$ 无穷质量，故沿两列内点趋向端点时 $a_p/c\to C$，可避开有界变差版本的跳点。

若 $\int h\,d\nu<\infty$，(2) 及 $2k/(c+k)^2\le1/(2c)$ 使 (4) 右侧绝对可积。沿上述端点列积分得
$$
     \int_0^\pi \frac{e^{2i\Psi}}{c+k} b_p\,d\nu
          =\frac{i C}{2}\sin(2s)=\frac{2ip\sqrt A}{p^2+4m^2}.        \tag{5}
$$
两侧取模，按 (2) 再用 Cauchy 即得 (1) 首行。若 $\nu=0$，(4) 左侧为常数的导数，两列端点值却相异。这已经排除质量和转动同时保持循环空间的情形。

## 二次长度的转动可在图中截断

为证明上界，先补一项单条指数尾下的图极限。这里用[低端平坦 (1)–(3)](gap.md)、[端点 (1)](endpoint.md)及[混合逆质量 (1)](../pencil/mixed.md)。本页的间距由[显式单次测度 (5)](alternative.md#指数间距的精确读数)给出所需指数尾。写 $\nu_0(q)=1-\mu(e^{iqx})$ 以区别于角测度，令
$$
     \Phi_q=\nu_0(q)Z/q^2,\qquad
     Y_q=\mathscr R(q)\Phi_q=
             \tfrac12\kappa Z_q+W_q/q^2,\qquad
     W_q=J_+\frac{q^3}{(q+iM)^3}+J_-\frac{q^3}{(q-iM)^3}.
$$
则
$$
                 \Phi_q\longrightarrow \kappa Z/2
                      \quad\text{于 }D_*,\, JD_*^{-1}
                              \text{ 的共同图，实 }q\to0 .           \tag{6}
$$
在 $D_*$ 图内，$\Phi_q$ 连同一阶导数都收敛。对普通范数用条件 Cauchy 及位置指数尾。质量范数由调和式，用位置剖面导数扣去零点值后的 $L^2(\zeta)$ 范数，见[转动稿 (4) 的证明](rotation.md#一枚二次剖面)。Taylor 余项在这个范数同样可微。

说明 $Y_q$ 在 $D_*$ 图内也有连续至零点的一阶导数。取偶质量窗 $\chi$，在零附近为一且支在平坦低带内。分出
$$
      v_q^\ell=J_t\frac{q^2\chi}{M^2+q^2}
                           -J_w\frac{qM\chi}{M^2+q^2}.
$$
对 $\kappa v_q^\ell$ 用零端局部式。$\chi=1$ 的低端，$-\kappa v_q^\ell/2$ 的两条真实主行与 $W_q/q^2$ 恰抵消，因为 $\partial_M^2(q/(q+iM))=-2q/(q+iM)^3$，负行同理。余下的一阶与零阶项对 $q$ 微分后由常数乘 $|a|/M^2+|b|/M$ 控制，$a,b$ 是该局部式的余向量系数，负行取其反射。这个上盖平方可积且位于低质量带，故可强取极限。$\chi$ 的过渡带和其余 $W_q/q^2$ 直接用有理核。

对高带 $(1-\chi)v_q$ 及其一次参数导数，$M\asymp L$ 时固定阶对数导数为 $O(L^{-1})$，$L$ 有固定正下界。由[长度矩 (1)](../limit/band.md)加[质量型 (9)](../pencil/order.md#质量型与逆质量)，该环的 $\kappa$ 像在 $D_*$ 图至多 $C L^{-3/2}$。具体对振幅为 $O(L^{-1})$ 的环波 $u$，$\|\kappa u\|,\|\kappa M^2u\|,\|\Lambda u\|$ 依次至多 $C$ 乘 $L^{-5/2},L^{-1/2},L^{-3/2}$。因而各环可和并在零点取导数极限。结合 $\kappa Z\in\operatorname{Dom}M$ 即得 $Y_q$ 的结论。

在有限联合谱带上微分 $\Phi_q=\mathscr R(q)Y_q$，继而去带，
$$
       JD_*^{-1}\Phi_q=
           \frac{M^2+q^2}{2iD_*}\big(\Phi'_q-\mathscr R(q)Y'_q\big).
$$
$\mathscr R(q)$ 在 $D_*$ 图有零点强极限，前因子从该图到普通空间一致有界且有范数极限，故右侧强收敛。由闭性得 (6)。

取偶实光滑 $\psi$ 支在 $1<|s|<2$，$\int\psi=1,\ \int s^{-2}\psi(s)ds=0$，可由两枚不同支撑尺度的偶窗线性组合得到。令
$$
      f_\epsilon(x)=\int 2\psi(s)
                      \frac{1-e^{i\epsilon s x}}{\epsilon^2s^2}ds .
$$
这是实 Schwartz 函数，$f_\epsilon(0)=0$，在每个紧集按全部固定阶导数趋于 $x^2$。由 (6) 直接积分，有 $G(f_\epsilon)Z\to\kappa Z$ 于共同图，其中 $G(f)=\mu(f)$。于是对任意 $g\in C_c^\infty(O)$，
$$
             \langle M\mathcal B g,S\kappa Z\rangle
                        =\int \bar g\,2\lambda R\,d\lambda\,d\nu .    \tag{7}
$$
确实先读 $\langle\mathcal B g,J G(f_\epsilon)Z\rangle$ 的图配对。可将 $G(f_\epsilon)$ 乘一枚二原子内窗 $\rho$，该窗在 $\operatorname{supp}g$ 邻域恒一。按[方向稿 (4)](direction.md#局部的一阶项)，取另一内窗 $\chi$ 在 $\operatorname{supp}g$ 邻域为一，支于 $\rho=1$ 的内部。对 $\chi$ 和 $(1-\rho)G(f_\epsilon)$ 的乘积用该式，左侧为零，混合导数项为零，余下第二份以 $\mathcal B g$ 配对时也为零，因为 $(1-\rho)\mathcal B g=0$。这里用[多乘子法则 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#结论)在一次剖面 $f(0)=0$ 的版本，先取紧支，再用[实位置图 (1)](../limit/endpoint.md)的 Schwartz 连续性，零动量由同一图的连续性传递。单切线下把此版本与方向稿同列为候选输入。局部化后 (2) 的 $\mathcal B$ 项在支撑上给 $R\partial_\lambda G(f_\epsilon)$，极限为 $2\lambda R$。左侧由 (6) 和 $S\kappa Z\in\mathcal K$ 得到 (7)。

## 两个正交的质量像

对紧支 $f,g$ 有
$$
     \|M\mathcal I f\|^2=\|P f\|^2,\qquad
     \|M\mathcal B g\|^2=\|P g\|^2,
           \qquad P=\partial_\lambda+c .
$$
两像正交，均由局部算子式分部得到。$P$ 的像分别在两份平方空间稠密，因为正交补中的函数按径向满足 $(-\partial_\lambda+c)u=0$，增长解不在无穷端平方可积。令 $U_I,U_B$ 为由 $P f\mapsto M\mathcal I f$ 及 $P g\mapsto M\mathcal B g$ 延拓的等距。则
$$
  \begin{aligned}
   U_I^* S\kappa Z&=\lambda^2\cot\theta\, R,\\
   U_B^* S\kappa Z&=\left(\lambda/c+1/(2c^2)\right)R .
  \end{aligned}
$$
第一式用 $\langle J\mathcal I f,\kappa Z\rangle=\langle L f,\lambda^2 R\rangle$，且
$$
      L(\lambda^2 R)=2\lambda R_\theta
                =(-\partial_\lambda+c)(\lambda^2\cot\theta\,R).
$$
第二式用 (7) 和 $(-\partial_\lambda+c)((\lambda/c+1/(2c^2))R)=2\lambda R$。可先限角于任一内紧段，两个候选在该段均径向平方可积，惟一性仍由无穷端排除增长解。再穷尽全部角。

按 $\int_0^\pi h^3\cot^2\theta\,d\theta=1/12$ 和指数积分，两份平方范数依次为
$$
       \frac A{16m^5},\qquad
                \frac{5A}{8m^5}\int_0^\pi h^3\,d\nu .
$$
由[奇部四阶式 (1)](../pencil/odd.md#结论)，用 $c_4=3A/(8m^5),\ \|\kappa Z\|^2=A/(8m^5)$，得 $\|S\kappa Z\|^2=3A/(16m^5)$。于是两份相加不超过该值，证得 (1) 次式。

**边界。** (1) 上下两式权重不同，尚可并存。此页在全开象限质量约化下排除了转动同样保持循环空间的特殊情形，没有由此证明真实切线须具备这些约化或零倾斜条件。
