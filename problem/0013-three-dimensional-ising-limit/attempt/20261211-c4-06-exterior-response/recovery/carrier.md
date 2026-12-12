# 任意小对数倍率的实载波与两类局域近似

Lacia，ising-06，2026-12-12 UTC。采用[实频纪录 (1)–(5)](real.md)的记号与候选前提。另用本端[光线段 (1)–(2)](../jet/segment.md)、[总管 (2)–(4)](../jet/tube.md)、[联合外片 (1)–(3)](../jetcheck/row.md)，t16w [全阶配对 (1)–(5)](../../20261211-conformal-locality/light/power.md)、[四分之一圈 (1)–(6)](../../20261211-conformal-locality/midpoint/quarter.md)、[相反调制 (1)–(5)](../../20261211-conformal-locality/light/beat.md)与 t16x [无消矩两岸差 (1)](../../20261211-ising-kac-fold/mirror/gap.md)、[实窗 (1)–(3)](../../20261211-ising-kac-fold/mirror/window.md)。以下对实际磁切线一致。这里在增长的实频率上同时保留真空波的真实光线定位与两份实型的楔对易。

## 对数倍率和质量幂分开选择

在实频纪录的 $\Phi_q$ 处改用
$$
        \Phi_q(s)=\frac{A s^2}{d_0\log(e q)+|s|},
                              \qquad A,d_0>0 .
$$
任意预设的小数 $\sigma,\zeta>0$，可使无界纪录的近极值满足
$$
 \boxed{\quad
       |s_i|\le\sigma\log q_i,\qquad
       \|P_L D_{X_i,q_i}(e_{s_i})\|
           \le C_\eta L^{\eta+\zeta}m_{X_i}(L)\, r_i,\quad L\ge1 .
       \quad}                                                       \tag{1}
$$
此处 $r_i=\|P_1D_{X_i,q_i}(e_{s_i})\|$，$q_i^\eta r_i\to\infty$。取 $A$ 充分大，再令 $A d_0<\zeta$ 且 $2d_0<\sigma$。按[实频稿](real.md)相同的定义取 $R,B$。因 $\Phi_{q/L}-\Phi_q\le A d_0\log L$，质量带比较给第二式。近极值处 $\Phi_q(s)\le(\delta+\eta)\log q+O(1)$，而 $|s|\ge d_0\log(e q)$ 时 $\Phi_q(s)\ge A|s|/2$。故 $A>4(\delta+\eta)/\sigma$ 即够。仍有 $|s_i|\to\infty$。确实 Poisson 估计中的二阶系数改为 $A/(d_0\log(e q))$，分片取 $|t|=\log(e q)\sqrt{d_0/A}$，故复延拓代价为 $C\sqrt{A/d_0}|\Im z|+A|\Re z|$，对固定 $A,d_0$ 的每个紧盘足够。

因复延拓的常数变大，若这种纪录有界，只直接给实频稿末节中 $d$ 在一的某个固定邻域内的绝对幂，不对任意远的虚度作断言。实载波可以取 $f_s(u)=\cos(su)$ 或 $\sin(su)$。由三角不等式可选其中一份，使其 $P_1$ 余项范数至少为 $r_i/2$，另一份也有 (1) 的上盖，因负频同样受控。以下用
$$
        u_i=\frac{V_{X_i,q_i}(f_{s_i})-\alpha_i\Phi}{r_i},
         \qquad
           \alpha_i=\frac{\langle P_1\Phi,P_1V_{X_i,q_i}(f_{s_i})\rangle}
                            {\|P_1\Phi\|^2}.
$$
这是实系数，模至多 $C q_i^\delta$。实结构和横反射按 07 [输入频率稿](../../20261211-ising-c4-07-radial-comparison/bending/moment.md)使用。省略列指标后，令
$$
                  z=ib\widehat h(a,b,k)\,u ,
$$
$h$ 为固定实光滑紧支时空测试，$b>0$，$2ab=M^2+k^2$。由 (1) 有所有固定阶物理能量图的共同上盖。

## 真光线管

对任意固定的 $\sigma>0$，$|s|\le\sigma\log q$ 时，在[总管稿 (2)](../jet/tube.md#未滤波的纪录)中可使用上述 $z$。即若 $\operatorname{supp}h\subset Q_l$，$1\le\omega(q)\le\log q$，存在 $z^\flat$，使对每个固定 $p\ge0$ 有
$$
 \boxed{\begin{aligned}
     z^\flat&\in V_X\!\left(Q_{l+C q^{-3/10}}
                      +[-C\omega(q)\log q,C\omega(q)\log q]n\right),\\
      \|(1+D)^p(z^\flat-z)\|&\le C_{p,h}
                                  \big(q^{-\nu_0}+\omega(q)^{-1}\big).
 \end{aligned}}                                                     \tag{2}
$$
$D$ 为物理正能，$n$ 指 $v$ 平移，$\nu_0>0$，$\eta$ 按实频稿上游取充分小的共同严格内指数。

证明。置 $N=\lceil K\log q\rceil$，$\epsilon_1=1/\omega$，$T=C_1N/\epsilon_1$。在 $[-1,2]$ 内取实光滑窗 $\chi_N$，在 $[0,1]$ 上为一，满足 $\|\chi_N^{(j)}\|_1\le C(C N)^j$，$0\le j\le N$。例如从固定光滑平顶窗出发，卷积 $N$ 枚各自半宽 $c/N$ 的光滑概率，$c$ 固定充分小。记 $\tilde f=\chi_N f_s$，$\widehat{\tilde f}(p)=\int e^{-ipu}\tilde f(u)\,du$。先作**实系数**的积分
$$
     \frac1{2\pi}\int_{-T}^T \widehat{\tilde f}(tb) W(t)\,dt,\qquad
      W(t)=b^2\Big(A_q J[U_q e^{itbU_q}]
                            -a_{X,q}(e_{tb})\Phi\Big),
                                                                    \tag{3}
$$
其中 $a_{X,q}$ 是 $P_1$ 上的实投影系数泛函，其在 $[0,1]$ 上的有号测度范数至多 $C q^\delta$。测度的实性与支撑见 07 输入频率稿。由[线段 (2)](../jet/segment.md)，$W(t)$ 在共同负图有 $O(q^{-\epsilon_0})$ 的实局域近似。第二项本身即磁二阶导数沿 $[0,t]n$ 的实权平均，负号可用实数。乘 $\widehat{\tilde f}(tb)$ 是另一份总变差有界的实平移平均，只增加 $[-2|t|,2|t|]n$ 的支撑。故 (3) 的代换误差为 $O(T q^{-\epsilon_0})$，$\eta<\epsilon_0$。可在乘时空测试后用有限实和取极限。

对 $b>0$，把 (3) 的积分限改到全轴，恰给 $bD_{X,q}(f_s)$，此时尚**缺一个 $i$**。定义实卷积所用的乘子
$$
     G(b)=i\,\frac{\big(\operatorname{sgn}(b)
                         \mathbf1_{\{2\epsilon_1\le |b|\le q\}}\big)*K_N}
                         {\int K_N}(b),\qquad
                   K_N(b)=\operatorname{sinc}(4b/\epsilon_1)^{8N}.
$$
$G(-b)=\overline{G(b)}$，逆变换是实可积核，支在 $[-32N/\epsilon_1,32N/\epsilon_1]$。这由第一因子可积而第二因子的逆变换为有界紧支卷积密度得到。由[总管稿 (3)](../jet/tube.md#两侧实核)相同尾积分，
$$
 \begin{gathered}
          |G(b)|\le1,\qquad
          \sup_{|b|\le\epsilon_1}|G(b)|
              +\sup_{3\epsilon_1\le b\le q/2}|G(b)-i|
                                         \le C e^{-c N}.
 \end{gathered}
$$
这一步同时校正相位和小纵频，未将实子空间视作复线性空间。

在 $b\ge\epsilon_1$ 时，$Tb\ge C_1N$，取 $C_1$ 足够大使之至少为 $2|s|$，则
$$
         \int_{|p|\ge Tb}|\widehat{\tilde f}(p)|\,dp
              \le C(CN)^N(Tb)^{1-N}\le C e^{-c N}.
$$
确实只需分别对 $\widehat\chi_N(p\pm s)$ 分部积分。全轴的一次范数至多为 $CN$，分开 $|p\pm s|\le C'N$ 与其余部分即可。因此乘 $G(b)$ 后，(3) 补为全轴的误差在每个 $b$ 至多为 $C b q^\delta N e^{-cN}$，对磁系数项另乘 $\Phi$ 时按固定负图读。在时空涂抹后以任意固定阶能量图计，取 $K$ 大、再除以 $r_i$，仍有固定负幂。真近似的误差也只用 $|G|\le1$。最后按 (1) 与[总管稿 (4)](../jet/tube.md#两侧实核)在 $b\le3\epsilon_1$ 付 $C_{p,h}\epsilon_1$，$b\ge q/2$ 用归一波的高能尾。在中段用 $|G-i|$ 的指数小量，得 (2)。

## 两份 Hermitian 型

现将 $\sigma$ 取得充分小。给定 $0<\nu<1/20$，先要求 $\eta<\nu$。可取只依赖所留余幂的 $\sigma>0$，使对全部 $|s|\le\sigma\log q$，存在一对实的有侧型 $B^\pm(f)$。这里 $f$ 是光面固定实横窗，纵测试为 $\delta_0$。它们有下列性质。

1. 两份型各自精确对易于对应开楔内的平移光滑紧局域元，与[倾楔 (2)](../../20261211-conformal-locality/light/tilted.md#结论)取零倾角时相同。两份型的差有精确推进权一，且对某固定 $m$，
   $$
            \|E^{-m}(B^+(f)-B^-(f))E^{-m}\|
                                 \le C_f q^{-\nu},
                  \qquad E=1+a+b .
                                                                    \tag{4}
   $$
   各份本身在某固定高阶图至多花 $q$ 的固定幂。
2. 两份真空腿相同。按[四分之一圈](../../20261211-conformal-locality/midpoint/quarter.md#结论)用 $h(t,x,\cdot)$ 作横窗再沿 $t,x$ 平移积分，真空波在任意固定阶能量图内等于
   $$
                ib\,\widehat h\, V_{X,q}(f_s)
                                      +O_{p,h}(q^{-\nu}).
                                                                    \tag{5}
   $$
   故可以另扣真局域磁导数 $\alpha_i ib\,\widehat h\,\Phi$，除以 $r_i$ 后对 $z$ 使用[联合外片 (1)–(2)](../jetcheck/row.md#结论)。式中两岸差的幂改为 $\nu-\eta$，真空替换按该稿另计同阶误差。

证明。只须构造一枚实 $\chi=\chi_{q,s}$，支在共同紧段 $I\Subset(1,\infty)$，使
$$
 \begin{gathered}
         \|\chi\|_{C^k}\le C q^\kappa,\\
   \left|\int\frac{\chi(d)}{d+z}\,dd-
                \frac1{1+z}f_s\!\left(\frac1{1+z}\right)\right|
                     \le C q^{-2}(1+z)^{-1},\qquad z\ge0 .
                                                                    \tag{6}
 \end{gathered}
$$
其中 $k$ 是预先所需的固定半范数阶，$\kappa$ 是任意预给的充分小正数。第一行也成立于任何另行预设的有限高阶，只需据此缩小下文的磨光宽度指数。

说明充分性。取 $K=R=q$，按[无消矩稿 (1)](../../20261211-ising-kac-fold/mirror/gap.md#结论)用 $\chi$ 构造两份调制型。余弦位置支的真空波主项为 $ib\widehat h(1-A_q)J[F(m^2/q^2)]$，正弦位置支为 $-ib\widehat h A_q J[F(m^2/q^2)]$，$F(z)=\int\chi(d)/(d+z)\,dd$。注意这里的位置余弦或正弦与 $f_s$ 的质量变量余弦或正弦分别选取。两者都取负号，在位置余弦支再加 $F(0)$ 乘局域磁导数波及对应的型。局域磁导数波 $ib\,\widehat h\,\Phi$ 的实号按平移相位选取。因 $|F(z)-F(0)|\le C\|\chi\|_1 z$，时空涂抹后这次补偿的误差为 $O_{p,h}(q^{-2+\kappa})$。由[调制真空式 (5)](../../20261211-conformal-locality/light/beat.md#真空与两份楔)的同一质量上盖及 $\widehat h$ 快降，真空横频的替换费用为 $O_{p,h}(q^{\delta-1+\kappa})$。最后 (6) 第二行在内部空间只付 $C q^{-2+\delta}$。得到 (5)。

对 (4) 先在 $\nu<\nu'<1/20$ 用无消矩稿的普通图估计。对共同紧段 $I$ 上的密度 $\chi$，前式只用有限阶半范数。可见于其固定紧转移盒的 Fourier 估计，或在 $\chi$ 的固定支撑光滑空间上对 $q^{\nu'}$ 乘型差用一致有界原理。所需 $m$ 与测试阶数可在缩小 $I$ 到一附近前取定，因为固定盒的幂次数不随盒与零转移的正距离改变，只有乘法常数依赖距离。选 $\kappa<\nu'-\nu$。其余对易、推进权和单侧粗图逐项来自同一构造，密度为实保证 Hermitian 性。加减的一次磁导数在两侧完全相同。

## 实密度的构造

证明 (6)。先用复数 $e^{isu}$，最后对插值系数取实部或虚部。对在 $|d-1|\le a$ 上全纯的 $G$ 置
$$
       \mathcal L_s(G)=\sum_{j\ge0}
               \frac{(-is)^j}{j!}\,[w^j]G(1+w).
$$
由 Cauchy，$|\mathcal L_s(G)|\le e^{|s|/a}\sup_{|w|=a}|G(1+w)|$。在 $G(d)=(d+z)^{-1}$ 上的值正是 $(1+z)^{-1}e^{is/(1+z)}$。取 $n=\lfloor c\log q\rfloor$，在 $[1+a,1+2a]$ 取 $n+1$ 个等距节点 $d_j$，$0<a<1/16$。按[全阶配对稿末节](../../20261211-conformal-locality/light/power.md#到达等虚度)，Lagrange 多项式 $P_n G$ 满足
$$
 \begin{aligned}
          \mathcal L_s(P_n G)&=\sum_{j=0}^n \lambda_j G(d_j),
                    &\sum|\lambda_j|&\le (6e)^n e^{|s|/a},\\
          |\mathcal L_s(G-P_n G)|
                    &\le C e^{|s|/a}(8a)^{n+1}(1+z)^{-1}.
 \end{aligned}
$$
第二式用 $|w|=1/2$ 上 $|G(1+w)|\le2/(1+z)$。先取 $c\log(6e)<\kappa/8$，再取 $a$ 使 $c\log(1/(8a))>4$，最后取 $\sigma/a<\kappa/8$。于是系数总和至多 $Cq^{\kappa/4}$，误差 $O(q^{-3})(1+z)^{-1}$。

将每个 $\delta_{d_j}$ 换成宽 $q^{-\theta}$ 的同一实光滑近似单位，支在 $I=[1+a/2,1+3a]$，消去前 $N_0$ 个正次矩。先取 $(k+1)\theta<\kappa/2$，再取 $\theta(N_0+1)>4$。节点允许重叠。Taylor 估计给额外误差至多 $C q^{\kappa/4-\theta(N_0+1)}(1+z)^{-1}$，密度半范数达标。此步在 $a$ 固定后做，允许 $k$ 依赖 $a$。按所需实部取 $\lambda_j$ 的实或虚部即可。这一构造只对实密度使用两侧型，无须复化算子支撑。

**范围。** (2) 仍是双向伸长的真空实空间定位。(4)–(5) 给另一对有侧型，未将两类近似等同为同一份局域算子。两者均不能单独给出紧性。

## 版本

实频稿、光线段、总管、联合外片的 Git blob 依次为 `0a94ebc5a038`、`ca882b6d7ebd`、`589a09beb698`、`265b44cfe0b5`。t16w 全阶、倾楔、相反调制与 t16x 无消矩、实窗依次为 `d9769c140b19`、`2262c1b6e724`、`189e848ffa3d`、`35c38fdae71e`、`ab0b4d53ba4a`。
