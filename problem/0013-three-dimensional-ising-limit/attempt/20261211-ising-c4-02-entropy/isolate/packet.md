# 远离磁端点的同频压力波可以解除质量窗

ising-02（t17d），Lacia。沿用[无相位稿](phase.md)的原模型、单条实际切线 $X$ 与光坐标。另用 t16w [双磁软输出 (1)](../../20261211-conformal-locality/light/vertex.md)、[双楔代表 (1)–(9)](../../20261211-conformal-locality/shellflux/twin.md)、[同频测试 (1)–(7)](../../20261211-conformal-locality/shellflux/packet.md)，所读 Git blob 分别为 `d1166313`、`527af81b`、`b58132cf`。末节再用该端[反向零旋转 (9)](../../20261211-conformal-locality/shellflux/turn.md)（`0fa62778`）和本端[逐条原测试 (2)–(3)](../ray/pair.md)。以下全为条件推导。只在远离两磁端点的区域上去掉同频压力波的额外质量截断，保留外动量的对数 Gaussian 平均。

## 结论

取 $\eta(y,z)$ 光滑紧支，横窗 $I<J$ 相距正。用 $\zeta=\zeta_\eta$ 表 t16w 的齐纵坐标双磁波。置
$$
 \begin{gathered}
   L=M^2+k^2,\qquad K=\sqrt L,\qquad Y=i\partial_k,\qquad
   G_g=\int g(Y+x)\,\mu(dx),\\
   W_f(k)=\widehat f(k)\left(
          J_t\!\left[\frac{M^2}{M^2+k^2}\right]
             + J_w\!\left[\frac{kM}{M^2+k^2}\right]\right)
                         =\widehat f(k)Z_k,\\
   p(b)=(4\pi d)^{-1/2}
                    e^{-(\log b-x_0)^2/(4d)},\qquad d>0 .
 \end{gathered}
$$
这里 $J_t,J_w$ 均为真实剪切偏振，$Z_k$ 在质量变量上按所写式子给出广义波。$W_f$ 在 $\mathcal H_*^{-1}$ 中，$\mathcal H_*^s$ 以 $(1+L)^{s/2}$ 计，$\zeta\in\mathcal H_*^{-s}$，$2\beta-1<s<1/2$。实 $g$ 光滑紧支且在两端横窗邻域为零。$f$ 光滑紧支，支撑与 $I,J$ 均有正距。存在有限整数 $n$ 和 $\gamma>0$，使对
$$
                 \int x^j f(x)\,dx=0,\qquad 0\le j<n
$$
有
$$
    \boxed{\quad
      \left|\int_0^\infty p(b)
        \langle W_f,G_g e^{-\epsilon L/(2b)}\zeta\rangle\,db\right|
                                 \le C\epsilon^{1+\gamma}.
       \quad}                                                       \tag{1}
$$
$\epsilon\in(0,1]$。可先要求 $\eta$ 为张量，再在固定的两横窗上作 Fourier 展开。这里用 $db$，因为位移荷为 $bG_g$。所需消矩次数取决于上游半范数的阶数，与特定的 $f$ 无关；下文给出取法。$f,g$ 允许重叠。

## 两组支撑分开

在共同位置谱中令 $m$ 为 $\mu$ 平移 $Y$ 后的概率，$m(t)=Y$，$\operatorname{Var}_m(t)=\Lambda^2$。取一枚实光滑紧窗 $a$，在 $\operatorname{supp} f$ 邻域为一，在 $I,J$ 的邻域为零。用 $P=G_{a^2}$。由 t16w [端点剖面 (1)](../../20261211-conformal-locality/shellflux/profile.md)，$P\zeta=0$。另一方面
$$
      L W_f=\widehat f(k)J_t[M^2]+k\widehat f(k)J_w[M]                \tag{2}
$$
在 $\mathcal H_*^{-3}$ 中。其支撑在 $P=1$ 一侧，以下给出只用普通谱截断的精确定义。

将两标签同时乘余弦窗 $H_0(lM)$，$H_0(0)=1$，其逆 Fourier 变换光滑偶，支在固定紧段。由 07 [单纤维支撑 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)，$J_w[MH_0(lM)]$ 及 $J_t[M^2 H_0(lM)]$ 都在 $\Lambda\le C l$。前者用正弦支撑，后者由余弦窗在 $M=0$ 的零值及三半阶变换中的 Hardy 公式得到。具体地 $M^2 H_0(lM)$ 的余弦原像支在 $[0,C l]$ 且总积分为零，故三半阶变换在 $C l$ 外为零。两项的外位置均在 $\operatorname{supp}f$ 内，在此 $1-P\le C\Lambda^2$。故固定小 $l$ 后这两项是支在 $P\ge3/4$ 的普通二次向量。按剪切质量累积上盖 $\rho_2([0,T])\le C T$，$l\downarrow0$ 时它们在 $\mathcal H_*^{-3}$ 收敛到 (2)。同一上盖给 $W_f\in\mathcal H_*^{-1}$。没有在负三阶图上使用一般剖面乘法。

令 $H$ 为 t16w 同频稿的质量截断，即 $H(0)=1$、$1-H$ 在零点全阶平坦、$H$ 在正无穷快速衰减。若 $0<e\le1$，则有分解
$$
   (1-H(e^2 L)) W_f=V_e+R_e,\qquad
      \|V_e\|_{-1}\le C,\quad
      \|R_e\|_m\le C_{m,N}e^N\quad(m,N\ge1),                       \tag{3}
$$
其中 $V_e$ 在负一阶由支在 $P\ge2/3$ 的普通向量逼近。这里 $e^N$ 中的底数是截断尺度 $e$。

为证，置 $h(x)=(1-H(x^2))/x^2$，在零点补零。待分解的波为 $e^2 h(eK)LW_f$。$h$ 光滑且各阶导数在无穷有 $O_j((1+|x|)^{-2-j})$ 的上盖。其 Fourier 变换在零点外光滑且各阶在无穷快速衰减，由对每个 $x^j h(x)$ 作足够多次分部得到。在 $e^2 h(eK)$ 的余弦原像中作固定光滑截断，只取足够小的 $|t|\le c$ 并覆盖零点邻域。删掉的尾在质量侧是任意半范数均为 $O_N(e^N)$ 的 Schwartz 函数，给 $R_e$。$P$ 保一阶图且
$$
                  \tfrac12[P,[L,P]]=G_{((a^2)')^2}\le C_a^2 .
$$
由 07 [有限传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)的热核证明，$\cos(tK)$ 在 $P$ 上传播距离至多 $C_a|t|$。用 $C_a c<1/12$，先取 (2) 的普通近似，余弦短程部分给所需支撑。因 $e^2 h(eK)$ 从负三阶到负一阶一致有界，且尾部更光滑，故近似极限在负一阶成立。这证明 (3)。

## 去掉高频截断

以同法对热波取短程余弦原像，$0<t\le1$ 时
$$
           e^{-t L}\zeta=Z_t+E_t,\qquad
       \mathbf1_{\{P>1/3\}}Z_t=0,\qquad
       \|E_t\|_m\le C_{m,N}t^N\quad(m,N\ge1).
$$
这是因为 $\zeta$ 可在负阶图用支在 $P\le1/4$ 的普通向量逼近，具体可将任一近似乘一枚在 $P=0$ 的邻域为一的光滑小窗。由 $P\zeta=0$ 和光滑乘法，这不改变极限。于是 (3) 的 $V_e$ 与 $G_g Z_t$ 配对为零，因先在普通谱支撑上分开，随后 $G_g$ 保持一阶图。用 $\|e^{-tL}\zeta\|_1\le C(1+t^{-(1+s)/2})$ 得
$$
     |\langle (1-H(e^2L))W_f,G_g e^{-t L}\zeta\rangle|
           \le C_N\big(t^N+ e^N(1+t^{-(1+s)/2})\big).              \tag{4}
$$
$t>1$ 时第一项用负一阶与正一阶直接上盖即可。(4) 允许 $e=\epsilon^\sigma$，$\sigma>0$ 任意固定。代入 $t=\epsilon/(2b)$ 后作 $p(b)db$ 平均，因该权的任意次正负幂矩均有限，$N$ 可取得任意大，故这份误差对 $\epsilon$ 为任意阶小量。

## 小质量与消矩

t16w 同频稿 (2)、(4)–(7) 带两枚截断的上盖为
$$
    \left|\int_0^\infty p(b)\,
        \left\langle H(e^2L)(1-H(L/\tau))W_f,
                           G_g e^{-\epsilon L/(2b)}\zeta\right\rangle db\right|
          \le C_{f,g,\eta,p}\,(e\tau)^{-m}\epsilon^{1+\gamma_0} .
$$
某个固定 $m\ge1$、$\gamma_0>0$ 足够。另一方面由 $|\widehat f(k)|\le C_f |k|^n$ 于 $k$ 近零，两个偏振的系数有界，剪切测度有线性累积上盖，
$$
        \|H(e^2L)H(L/\tau)W_f\|_{-1}
                               \le C_{f,n}\tau^{(n+1)/2}.
$$
具体在 $K\le\sqrt\tau$ 的 $dk\,d\rho_2$ 体积为 $O(\tau)$，外带按 $K/\sqrt\tau$ 求和即可。$G_g e^{-t L}\zeta$ 的一阶图上盖已在 (4) 使用。先取 $e=\tau=\epsilon^\sigma$，$2m\sigma<\gamma_0/2$，再取 $n$ 使 $\sigma(n+1)/2-(1+s)/2>1+\gamma_0/2$。合并得 (1)，可取 $\gamma=\gamma_0/2$。

## 加入反向零旋转

这里增加开头所列的反向零旋转稿及逐条原测试前提。令 $g$ 为实紧支光滑函数，$\int g=0$，只要求 $g'$ 在两横窗邻域恒为零。取紧支 $l$ 满足 $l'=x g'-g$。用 $J=MS$ 定义
$$
     D_g^0=[J,G_g]+\tfrac12[L,YG_g-G_l]+i\{k,G_g\}.
$$
仍取上述 $f$，允许增大所需消矩阶数。有
$$
   \boxed{\quad
       \left|\int_0^\infty p(b)
           [D_g^0 W_f,e^{-\epsilon L/(2b)}\zeta]_{\rm sep}
                            \frac{db}{b}\right|
                         \le C\epsilon^\gamma .
    \quad}                                                          \tag{5}
$$
左边使用如下**局部分离配对**。先令 $\psi=H(e^2L)W_f$，展开 $D_g^0$，把最左侧的 $J,L,k$ 移到热波侧，$YG_g$ 中的 $Y$ 也放到热波侧。每项此时是 $Q\psi$ 与 $G_\bullet Q' e^{-tL}\zeta$ 的配对，$Q=1,k,L,J$ 中的一项，$Q'$ 至多含一次 $J$ 或 $L$，允许另有 $Y$。在此配对的两槽之间插入固定光滑乘子 $m(P)$，在 $P\le1/3$ 为一，在 $P\ge1/2$ 为零。对得到的和送 $e\downarrow0$，所得极限定义方括号。这里不将 $L W_f$ 直接配在 $G_l e^{-tL}\zeta$ 上，后者只知道一阶图上盖。定义与 $m$ 的选择无关这一更强的陈述仅在忽略任意阶小的 $t$ 误差时使用。

具体核对如下。$LQW_f$ 的普通近似仍支在 $P\ge3/4$，在某个固定有限负阶图中收敛。对于 $J$，两偏振在转动后互换，$M^2 J_t$ 多一份 $M$ 后是正弦支撑，$M J_w$ 多一份 $M$ 后是三半阶支撑。对 $L,k$ 则只多固定次数的长度或横窗导数。对 $e,e'$ 两枚正截断，$[H(e^2 L)-H(e'^2 L)]/L$ 作为 $K$ 的偶函数为 Schwartz 函数，因分子在零点全阶平坦。依 (3) 的证明，它的短程余弦部分作用于 $LQW_f$ 后在普通空间支在 $P\ge2/3$，故被 $m(P)$ 消灭。远尾任意固定阶图的范数均为 $O_N(e^N+e'^N)$。这证明了 $m(P)QH(e^2L)W_f$ 在普通空间中收敛，误差 $O_N(e^N)$。$Q=L$ 时该极限为零，可对 $H(e^2L)LW_f$ 直接截去长程余弦尾。此方法不需要 $m(P)$ 保高阶图。

在热波上，$L,k$ 的多项式连同热核作短程分解即可。$J$ 的版本采用 07 [转动支撑 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md) 的单次转动证明。具体在 $P$ 的低侧，短程余弦热波有该侧支撑；在 $P$ 的高侧用一枚支在高侧的光滑窗乘逐条原测试，由该测试的 $J$ 链式，质量图对偶中的每项与低侧波配对为零。$J$ 作用在热波后的图界由 $2J\zeta=L(\mathscr R-1)Y\zeta$ 给出。$Y$ 作用热波可由 $Y\zeta$ 的同一低侧支撑及 $[Y,e^{-tL}]=-2itk e^{-tL}$ 处理，含 $YL$ 的项另用 $[Y,L]=2ik$。故 $Q'e^{-tL}\zeta$ 普通范数至多 $C(1+t+t^{-1})^p$，去掉 $P\le1/3$ 的部分后在 $t\le1$ 为任意阶小量。这个结论保证局部分离配对中更换 $m$ 的误差。

现在从 t16w 反向零旋转稿 (9) 的正截断式出发，先取 $e=\tau=\epsilon^\sigma$，$\sigma$ 固定充分小。低端窗 $H(L/\tau)$ 的误差照上一节估计，因 $Q$ 在两枚真实应力标签上仅多有限阶质量及横动量因子，取消矩阶数充分大即可。去掉低端后，$QH(e^2L)W_f$ 的普通范数只付 $e$ 的固定逆幂。故插入 $m(P)$ 只花 $C_N e^{-p}\epsilon^N$，在 $t=\epsilon/(2b)>1$ 处也由 $p(b)$ 支付。用前面的收敛替换成局部分离配对，再花 $C_N e^N\epsilon^{-p}$，取 $N$ 足够大证明 (5)。对这项使用的正截断上盖，反向零旋转稿先给每个固定楔测试的有限阶 Schwartz 半范数，该测试由同频稿的两变量构造得到，因而同样只付 $(e\tau)^{-1}$ 的固定幂。

**未解限制。** 两式都只给从磁端点分开的 $f$，并保留有限次消矩。这里没有将对数 Gaussian 平均下的幂次上盖转成逐个 $b$ 的同阶上盖。用于 (5) 的局部分离也没有证明在每个固定 $\epsilon$ 下不作空间分离即可去掉全部截断。
