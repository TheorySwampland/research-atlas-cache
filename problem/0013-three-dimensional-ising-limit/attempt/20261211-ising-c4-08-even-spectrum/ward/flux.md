# 三维有界剖面的应力通量

采用[模平移](algebra.md)与[推进荷](charge.md)的候选前提。以下推导依 [OpenAI 第 3 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/03-null-current.tex) 的变分方法。重做三维估计，尤其远盖在本维有直接范数界。只用直积分的酉伸缩，以及各切线共同的应力量纲。记 $\mathcal I(\xi,\eta)=\langle\xi,\eta\rangle-\langle\eta,\xi\rangle$。

**结论。** $g\mapsto H_g$ 在 $C_b^\infty(\mathbb R)$ 上按型实线性。取紧含在右、左楔的有界 Hermitian 局域算子 $A,C$，先作足够小的光滑紧支 Poincaré 群卷积。对实 Schwartz 剖面 $g$，
$$
 \langle C\Omega,H_g A\Omega\rangle
       =\int g(y)\rho_0(v)\mathcal I(T_{vv}(0,v,y)\Omega,CA\Omega)
                                                            \,dv\,dy. \tag{1}
$$
$\rho_0$ 是从零到一的光滑阶跃，导数位于两楔测试在 $u=0$ 上的因果交之间的空隙。右端按加权真空向量理解。对紧支实应力涂抹 $A,C$ 同样成立，不需群卷积。计算两光线只需此种推广。

## 代数变分

设 $d=\|g\|_\infty$。$A,C$ 的支撑分别含于某个 $W_{\alpha y^2+2c}$ 及其楔反射内，其中 $\alpha,c>0$ 足够小。写 $A_s=\operatorname{Ad}(e^{isH_g})A$，$C_s$ 同理。在 $|s|d<c$ 时，它们仍在 $W_{\alpha y^2+c}$ 和相应反射区的代数内。事实上对 $s>0$，由 [algebra (2)](algebra.md) 的代数共轭和 $-sd\le sg\le sd$ 有
$$
 \mathcal M(W_{sd})\subset
    \operatorname{Ad}(e^{isH_g})\mathcal M(W)\subset\mathcal M(W_{-sd}).
$$
左边共轭回去并用 $[H_g,b]=0$ 得负参数的上包含。再用 $H_g$ 与抛物线的强对易及 $J_W H_gJ_W=H_g$ 即证。特别 $A_s,C_t$ 在小参数下相互对易。

写 $Z=CA\Omega$。$A,C$ 的群卷积使各真空向量和 $Z$ 平移光滑。只对向量取导，得到
$$
   Z_{C'}=A\,iH_g C\Omega,\qquad Z_{A'}=C\,iH_g A\Omega,\qquad
             Z_{C'}+Z_{A'}=iH_g Z .                                 \tag{2}
$$
例如 $C_sA\Omega=AC_s\Omega$，再对 $C_sA_s\Omega$ 加减 $C_s A\Omega$ 即得乘积式。[algebra (6)](algebra.md) 给 $Z_{A'}\in\operatorname{Dom}\sqrt{1+a}$，因为 $C$ 有有界的法向平移交换子，从 Hilbert 空间和 $\operatorname{Dom}(1+a)$ 的有界性插值得半阶。推进的仿射关系还给
$$
 i(\langle B\xi,H_g\eta\rangle-\langle H_g\xi,B\eta\rangle)
             =\langle\xi,H_g\eta\rangle
   \quad(\xi,\eta\in\operatorname{Dom}B\cap\operatorname{Dom}H_g).
$$
可先对 $B e^{isH_g}\eta=e^{isH_g}(B+sH_g)\eta$ 的矩阵元求导，左端把 $B$ 移到 $\xi$。

以 [charge (6)](charge.md) 的记号取 $F_R=\chi_R\,d\rho$，$\chi_R=\chi(u/R,y/R)$。令 $\theta_-(u)=\vartheta(u/\delta)$，$\vartheta$ 在 $(-\infty,-2]$ 为一，在 $[-1,\infty)$ 为零，光滑单调。$\theta_+(u)=\theta_-(-u)$。选 $\rho=\sigma((u+v)/(\epsilon w(u,y)))$，使 $F_R$ 的负、正 $u$ 半部与 $C_s,A_s$ 的固定反射截锥、截锥分别类空。确实写 $R_0=1/(2\alpha)$，$u=-l<0$ 时，只要
$$
                      v>-c-y^2/(2(R_0+l))
$$
即与反射截锥类空，由反射锥顶的因果条件或完成平方得到。$l+c+y^2/(2(R_0+l))$ 控制 $1+l+|y|$，故取足够小的 $\epsilon$ 即可。正半部对称。$\rho$ 在各紧支的因果交附近取同一常宽的时间阶跃，$u=0$ 附近薄层与两份原紧支均有类空间隙，见 [charge (6)](charge.md) 的选取。因 $A,C$ 紧含于楔，时间层够薄时与各自有因果交的部分离 $u=0$ 有正距。

于是 [charge (5)](charge.md) 及其左右反向版给
$$
 \begin{aligned}
  \langle C_s\Omega,B A\Omega\rangle
       &=\mathcal I(j_{\theta_- F_R}\Omega,C_s A\Omega),\\
  \langle BC\Omega,A_s\Omega\rangle
       &=-\mathcal I(j_{\theta_+ F_R}\Omega,C A_s\Omega).
 \end{aligned}
$$
对 $s$ 在零点求导并相加，以 (2) 代入，
$$
 \begin{aligned}
 \langle C\Omega,H_g A\Omega\rangle
    &=\mathcal I(j_{\theta_- F_R}\Omega,iH_g Z)
           -\mathcal I(j_{F_R}\Omega,Z_{A'})\\
    &\quad+\mathcal I(j_{(1-\theta_--\theta_+)F_R}\Omega,Z_{A'}).
 \end{aligned}                                                      \tag{3}
$$
中项在 $R\to\infty$ 弱消失。以下先在固定 $R$ 处理另两项。

## 三维薄层

采用[应力谱](../average.md)的有限偏振，略去共同常数。范数平方的测度有两种写法，
$$
       \frac{db\,dk\,dM}{b}
        =\frac{da\,db\,dk}{\sqrt{2ab-k^2}},\quad
        |k|<\sqrt{2ab},\qquad
       \int_{-\sqrt{2ab}}^{\sqrt{2ab}}\frac{dk}{\sqrt{2ab-k^2}}=\pi.    \tag{4}
$$
$a,b>0$，$M^2=2ab-k^2$。每个 $u,y,v$ 指标的偏振权分取 $O(a),O(\sqrt{ab}),O(b)$，由 $L_{\mu\nu}=p_\mu p_\nu-M^2\eta_{\mu\nu}$ 的对角元和二点上界得出。薄层 Fourier 系数有 $\delta$ 乘 $(\delta a,b,k)$ 的迅降，含 $u$ 的项多一因子 $\delta$。所以 (3) 末项的流向量施以 $(1+a)^{-1/2}$ 后范数平方由
$$
          C_R\int_0^\infty(\delta^2(1+a)+\delta^4(1+a)^3)
                                  (1+\delta a)^{-6}da
$$
上盖。用 (4) 先积 $k$，再用 $b$ 的迅降即可。此界一致，任何紧动量集上趋零，故加权后弱趋零。$Z_{A'}$ 的半阶域恰够。

## 负半层的边界

(3) 首项可把 $iH_g$ 移为第一槽的 $-iH_g$。用守恒和分部，流向量变为 $B_{R,\delta}-E_{R,\delta}$，其中
$$
 \begin{aligned}
 B_{R,\delta}&=\int(-\theta_-')\,\chi_R\rho\,j_v\Omega\,du\,dv\,dy,\\
 E_{R,\delta}&=\int\theta_-\rho
           ((\partial_u\chi_R)j_v-(\partial_y\chi_R)j_y)\Omega\,du\,dv\,dy.
 \end{aligned}                                                      \tag{5}
$$
两式至少在乘 $b$ 后取 Hilbert 极限，然后作用 $h_g$。具体先乘 $v$ 方向长度为 $S$ 的光滑截断。固定 $R,\delta$，该截断的导数项在乘 $b$ 后由
$$
          C_{R,\delta,N}\, b(Sab+a^2)(1+Sb+a+|k|)^{-N}
$$
上盖，因其支在远处，$\rho$ 已为常数。按 (4) 其范数平方为 $O(S^{-3})$。$\rho,v\rho$ 的 Fourier 系数在 $b>0$ 分别有 $b^{-1},b^{-2}$ 乘大 $b$ 迅降界，由一次、二次分部分别得到，$S$ 截断时也有同一上盖。其余 $u,y$ 微分保持此界。固定 $\delta$ 时有任意阶的 $a,k$ 衰减，用各偏振权及 (4) 积分即给乘 $b$ 后的收敛。此步骤先送 $S\to\infty$。

对法向面，写 $m=M^2$ 并沿用[截锥](../parabola.md)的 $c_T,w$ 标签，此处 $w$ 作下式的偏振名。守恒给
$$
    T_{vv}=b^2 c_T,\qquad T_{yv}=b(Mw-kc_T),\qquad
    T_{uv}=(k^2-ab)c_T-kM w .
$$
在 (5) 首式令 $u=\delta s$，用前述 $v$ 变换，$B_{R,\delta}$ 的系数为如下三类的和，
$$
       f_\delta c_T,\qquad
       \frac{\delta}{b}(k^2-ab) f_\delta c_T,\qquad
       \frac{\delta}{b}k M f_\delta w,\qquad
 |\partial_m^j f_\delta|\le C_{R,N}(\delta/b)^j
                  (1+b+|k|+\delta a)^{-N}\quad(0\le j\le2).
$$
各项 $f_\delta$ 可不同，导数只作用于 $e^{i\delta s (M^2+k^2)/(2b)}$。用参考算子 $h_j$ 的三维微分式
$$
 h_j(M^j f(m))=-M^j\big((4j+2)f'(m)+4m f''(m)\big),\qquad j=0,1.
$$
$c_T$ 用 Neumann，$w$ 用 Dirichlet，边界由偶、奇性保证。每类系数作用 $b h_j$ 后均至多为 $C_{R,N}\delta(1+b+|k|+\delta a)^{-N}$，因 $\delta k M/b$、$\delta m/b$ 受 $2\delta a$ 控制。该上盖的范数平方至多为
$$
       C_R\delta^{3/2}
                 \int_0^\infty\!\int_{\mathbb R}
                          b^{-1/2}(1+b+|k|)^{1/2-2N}\,dk\,db .
$$
这一步用 $dM$，包含 $b\downarrow0$。由 [截锥 (7)](../parabola.md) 的谱尾比较及 [algebra (4)](algebra.md) 分标签相加，
$$
            \|(H_g-bg(Y))B_{R,\delta}\|
                        \le C_R \|g''\|_\infty\,\delta^{3/4}.          \tag{6}
$$

主项取 $W_0=1+b+M^2/b$，它与 $g(Y)$ 强对易。$W_0^{-q} b B_{R,\delta}$ 对 $q>1/4$ 强收敛至平面值，因为未加权系数由 $C_{R,N} b(1+b+|k|)^{-N}$ 上盖，$\int_0^\infty W_0^{-2q} dM=C_q\sqrt b(1+b)^{1/2-2q}$。含 $u$ 的项逐点趋零。$W_0\le 1+b+2a$，所以能与 $Z$ 配对。$e^{-iky}$ 的 $Y=i\partial_k$ 值为 $y$，故 $g(Y)$ 插入 $g(y)$。$-ib$ 对真空波是 $-\partial_v$，分部得到
$$
 \int \chi_R(0,y)g(y)\big(\rho(0,y,v)+v\partial_v\rho(0,y,v)\big)
                  \mathcal I(T_{vv}(0,v,y)\Omega,Z)\,dv\,dy .         \tag{7}
$$
过渡带与原测试均类空，含 $\partial_v\rho$ 的部分为零，其余阶跃可换成 (1) 的 $\rho_0$。此处的类空性可先把 $u=0$ 换为窄光滑窗再以上述加权界取极限。对任何固定 $R$，过渡带的差支在紧集内。

## 远盖

(5) 第二式整体按 $R$ 换元，流向量的量纲为零，$b$ 换为 $R^{-1}b$。因 $\partial\chi$ 在固定环上且 $w$ 在原远处齐次，除 $\theta_-$ 的宽度 $\delta/R$ 外所有形状固定。半空间的 $u$ 步骤给 $(1+a)^{-1}$，带 $u$ 给 $(1+a)^{-2}$，对宽度一致。分别对 $u$ 分部一次和两次，用 $\|\theta_-'\|_1$、$\|u\theta_-''\|_1$ 一致有界。$v$ 方向照用 $b^{-1},b^{-2}$，$b,k$ 的大频率有任意衰减。于是乘 $b$ 前，$j_v,j_y$ 两部分分别受
$$
       C_N \frac{\tau_N}{1+a},\qquad
       C_N \frac{\sqrt{a/b}\,\tau_N}{1+a},\qquad
                    \tau_N=(1+b+|k|)^{-N}
$$
上盖。例如 $u T_{yu}$ 的权为 $a\sqrt{ab}$，再乘 $b^{-1}(1+a)^{-2}$ 即可。乘 $b$ 后两项的范数平方之和由
$$
 C_N\int \tau_N^2\frac{b+a}{(1+a)^2}\,dM\,dk\,db
 \le C'_N\int \tau_N^2 (1+b)\sqrt b\,dk\,db
$$
控制，用 $a\ge M^2/(2b)$。这正是三维 $dM$ 的改进。因此只需 $H_g$ 的 $b$ 界，
$$
              \|h_g b E_{R,\delta}\|\le C\|g\|_\infty/R .             \tag{8}
$$
无需假设 $h_g$ 保持质量，亦无需对 $h$ 的导数估计。

合并 (3)–(8)，先 $\delta\downarrow0$ 再 $R\to\infty$，得到 (7) 去掉过渡项后的极限。对任意 $g\in C_b^\infty$，每个有限 $R$ 的读数已线性，故极限线性。用 [charge 末节前的图稠密性](charge.md) 及
$$
 |\langle\xi,H_g\eta\rangle|
       \le\|g\|_\infty\|\sqrt b\,\xi\|\|\sqrt b\,\eta\|
$$
即得全域线性。这里可先对两端 Hermitian 测试线性组合，再对其复张成取闭包。$g$ 为 Schwartz 时 $\chi_R(0,\cdot)g\to g$ 于 Schwartz 拓扑，半阶跃的加权真空向量界由 $T_{vv}=b^2 c_T$ 和 $\widehat{\rho_0}=O(b^{-1})$ 乘大频率迅降直接给出。故得 (1)。

## 两端均为应力

取 $A=T(f),C=T(h)$，实紧支窗先各在一个小菱形。令 $L=\overline A$，$P_N=\mathbf1_{[0,N]}(|L|)$，$A_N=(LP_N+P_N L^*)/2$ 取有界延拓。在 $\mathcal D_\infty$ 上，
$$
 \|(L-LP_N)\psi\|\le N^{-2j}\||L|^{2j+1}\psi\|,\qquad
 \|(L^*-P_N L^*)\psi\|\le N^{-2j}\||L|^{2j}L^*\psi\|.
$$
$L,L^*$ 均在此域上等于 $A$ 并保持该域，右端用应力幂积估计，对紧参数族一致。$C_N$ 同理。先对两者分别作固定小群卷积。单个真空向量快于任意逆幂逼近卷积后的原应力向量。乘积也如此，因
$$
          C_N A_N\Omega-CA\Omega
             = C_N(A_N-A)\Omega+(C_N-C)A\Omega
$$
中第一项多付一个 $N$，第二项用同一尾界在 $A\Omega$ 上。各因子独立群平移时仍有相同上盖，故共同时间平移的导数移至两卷积核后，任意固定图范数也收敛。代入 (1) 后再去群卷积，用两端应力测试和乘积的图连续性。一般紧支按小片相加。整个延拓没有对极截断求导，也没有要求应力本质自伴。
