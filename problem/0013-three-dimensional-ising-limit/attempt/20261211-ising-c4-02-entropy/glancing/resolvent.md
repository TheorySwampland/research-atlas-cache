# 一次质量预解和三枚长度窗

Lacia，ising-max-02。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。先取任意**单枚**实际磁切线 $X$，轴距一的二点归一。使用[全族稿 (1)](family.md)（0f843977）的逐坐标部分、06 [有限自旋短长度 (1)][short]（Git blob 78a1551cde6d）、t16w [整数速度 (1)–(5)][integer]（f76b86f2c981）、[有限层闭包 (1)][match]和本端[零静止角 (1)–(2)](../origin/threshold.md)（773825c63544）所列候选输入。反向用[固定点计算](test.md#伸缩固定时可达)（cac43db934bb）。没有采用整锥标准性、全静止角的一致上盖、伸缩平均或幂律前提。

## 结论

取正质量、翻号奇、静止角 $S=0$ 的内部空间。$H=M^2$，$M$ 是真实质量。$R$ 是谱带
$$
     \mathbf1_{R\le r}\mathcal K
             =\mathbf1_{\Lambda\le r}\mathcal K_{\rm odd}\cap\ker S
$$
所给的长度，右侧均限正质量。绝不假定两个投影交换。记真交内低质量首系数 $c_X$ 的 Riesz 向量为 $z_r$，$\mu([0,r])=F(r)=\|z_r\|^2$。由相容性
$$
     \mathscr E:L^2(d\mu)\longrightarrow\mathcal K,\qquad
            \mathscr E\mathbf1_{[0,r]}=z_r
$$
是等距，交织长度乘法。定义
$$
 \begin{gathered}
      f(r)=(1+r^2)^{-1},\qquad u_n=\mathscr E f^n\quad(n=1,2,3),
                  \qquad u=u_1,\\
      N=\|u\|^2,\qquad
      J=4\big(\langle u,u_2\rangle-\|u_2\|^2\big)
                    =\int |f'|^2\,d\mu ,\qquad
      \gamma=\frac{3J}{4\langle u,u_2\rangle},\\
      y=2u+(4\gamma-8)u_2+8u_3,\qquad
      \mathcal D_X=\langle y,(2+M^2)^{-1}y\rangle-2N-J .
 \end{gathered}                                                     \tag{1}
$$
内积右线性。$0<\gamma<3$，且 $y=\mathscr E(2 f[(1-2f)^2+2\gamma f])$ 的标量窗为正。这些量都从本条切线取得。仅用 $M^2$ 的一份有界函数。
$$
 \boxed{\quad
      \mathcal D_X\ge0,\qquad
      \mathcal D_X=0
          \quad\Longleftrightarrow\quad
      X\text{ 的磁场全律伸缩协变}.
      \quad}                                                        \tag{2}
$$
取等时 $\gamma=d_X-1/2$，其中 $d_X$ 为该全律的伸缩维数。若取一张实际切线的可数稠密表，严格正加权，$\sum_i w_i\mathcal D_{X_i}=0$ 即等价于完整 C，见末节。**还未证明 (2) 取等。**

## 两个非负项

由全族稿 (1)，$F(r)\asymp 1/(rK_X(r))$，其中 $K_X(r)$ 为二点函数。特别 $F(0)=0$，$F(r)>0$ 于正轴且无穷端 $F(r)\le C r^{2\delta_+}$，$0<\delta_+<1/4$。故 (1) 的所有窗及所需的导数平方可积，常数可一致取。$\langle y,u\rangle=2N+J$ 由 $\gamma$ 的选取保证。由整数速度稿，存在与 $R$ 强对易的正收缩 $T$，实光滑紧窗 $g$ 保持 $\operatorname{Dom}M$ 且有
$$
   [g(R),[H,g(R)]]=2g'(R)^2T,\qquad
       \|M\mathscr E g\|^2=\langle z_b,g'(R)^2 T z_b\rangle
                                                                    \tag{3}
$$
为型等式，$b$ 大于窗的上端。窗可在零附近非零，取闭半轴上的光滑窗后延至实线。式 (3) 包含 $f$ 及其正整数次幂。第一式用光滑截断去尾，型域强收敛可用该稿 (5) 及 Fourier 积分，因为截断尾在实线 $H^2$ 中趋零，从而 Fourier 变换及其乘一次频率在 $L^1$ 趋零。第二式对两截断之差使用，质量图收敛。以下 $T$ 作用于 $\mathscr E g$ 不要求保持 $\mathscr E$ 的像。

配方得到
$$
 \boxed{\quad
     \mathcal D_X=
       \|(2+H)^{-1/2}y-(2+H)^{1/2}u\|^2+
         \|(1-T)^{1/2}\mathscr E f'\|^2 .
      \quad}                                                       \tag{4}
$$
第一项展开为 $\langle y,(2+H)^{-1}y\rangle-2(2N+J)+2N+\|Mu\|^2$，第二项为 $J-\|Mu\|^2$。因 $f'$ 在正轴不为零，(4) 为零即给
$$
        T\mathscr E=\mathscr E,\qquad
        u\in\operatorname{Dom}H,\qquad
        Hu=\mathscr E[(4\gamma-8)f^2+8f^3].
                                                                    \tag{5}
$$
首式用 $T$ 与 $R$ 的谱对易及 $\mu(\{0\})=0$。没有从型定义直接对 $u$ 施二次质量。

## 一枚窗确定所有窗

写 $L_\gamma=-\partial_r^2-(2\gamma-1)r^{-1}\partial_r$。式 (5) 的右端正是 $\mathscr E L_\gamma f$。以下证
$$
          H\mathscr E g=\mathscr E L_\gamma g                         \tag{6}
$$
对所有光滑偶紧窗及所有 $g=e^{-a r^2}$，$a>0$ 成立。

先令 $P=f(R)$，在 $\operatorname{Dom}M$ 到其对偶的意义，用 $[P,[H,P]]=2 f'(R)^2T$ 与 $P$ 对易，归纳得
$$
    H P^n
      = n P^{n-1} H P -(n-1)P^n H
                       -n(n-1)P^{n-2} f'(R)^2T\quad(n\ge2).
                                                                    \tag{7}
$$
有界 $P$ 保持质量图，故各次乘法在此意义下合法。取光滑实窗 $\chi$ 在 $[0,1]$ 为一，支于 $[0,2]$，置 $\xi_b=\mathscr E[\chi(r/b)]$。由 (3)
$$
       \|M\xi_b\|^2\le C b^{-2} F(2b)\longrightarrow0 .
$$
故 $H\xi_b$ 在质量图对偶中趋零，虽未必有普通范数界。并且 $P^n \xi_b\to u_n$ 在质量图成立，对导数用 (3)，窗口尾由 $f^n$ 的幂降支付。末项中 $T\xi_b=\xi_b$。在 (7) 送 $b\to\infty$，用 (5) 得
$$
    H u_n=\mathscr E\big[n f^{n-1} L_\gamma f
                             -n(n-1) f^{n-2}(f')^2\big]
                    =\mathscr E L_\gamma(f^n).
$$
右侧为普通向量，故左侧在算子域成立。

对于 (6) 中的 $g$，写 $g(r)=G(f(r))$。则 $G$ 在 $[0,1]$ 上为 $C^2$ 且 $G(0)=0$。零端由原窗快降或紧支，另一端由偶性。用零常数项多项式在 $C^2$ 中逼近 $G$，例如先逼近二阶导数再积分。函数误差有 $o(1) f$ 上盖。由
$$
       L_\gamma G(f)=G'(f)L_\gamma f-G''(f)(f')^2
$$
知右端误差为 $o(1) f^2$。故由 $H$ 闭性得 (6)。整个证明只用一个长度真交的型域，不需静止角与原长度强对易。

## 先识别谱测度再识别物理磁列

任取 $q\in C_c^\infty(0,\infty)$，在 (5) 与 $\mathscr E q$ 配对，按 (3)、$T\mathscr E=\mathscr E$ 及实窗极化得
$$
          \int q'f'\,d\mu=\int q L_\gamma f\,d\mu .
$$
即分布式 $(f'\mu)'=(f''+(2\gamma-1)f'/r)\mu$，在正开轴除以 $f'$ 得 $(r^{1-2\gamma}\mu)'=0$。因此
$$
                F(r)=B r^{2\gamma},\qquad B>0 .
$$
无零端原子。此步不预设 $F$ 绝对连续。由全族稿 (1) 及两端滑动幂，$\gamma\in[\delta_-,\delta_+]$。

现在用[参考变换 (2)–(3)](order.md)，以 $\gamma,B$ 代 $\delta,B$，令 $I=\mathscr E\mathcal B^{-1}$。按 Gaussian 公式，$\mathcal B e^{-a r^2}$ 是 $e^{-m^2/(4a)}$ 的常数倍，$L_\gamma$ 交织 $m^2$。这些 Gaussian 的张成在乘法 $m^2$ 的算子图中稠密。确实在 $(1+m^4)d\nu_*$ 中消去全部 Gaussian 的向量，乘一次固定 Gaussian 后为有限复测度，由其 $m^2$ 的 Laplace 唯一性即为零。由 (6)，$H I=I m^2$ 于全部源算子域，故预解和谱投影交织。

最后在每一质量带 $M\le L$，有
$$
       \mathbf1_{M\le L} z_r/F(r)
          =b_{\gamma+1}(rM) I\mathbf1_{m\le L}
                  \longrightarrow I\mathbf1_{m\le L}\quad(r\downarrow0).
$$
06 短长度 (1) 给同一极限为 $\mathbf1_{M\le L}\Phi_X$，$\Phi_X=J_X1$，因为 $c_X(z_r)=F(r)$ 且 $\sqrt{F(r)}h_X(1/r)\gtrsim1$。所以
$z_r=F(r)J_X[b_{\gamma+1}(rm)]$。若 $w\in L_a^0\cap\operatorname{Dom}H,\ a<r$，其中 $L_a^0$ 是本文的真交带，则 $2(1-\cos(tM))w/t^2$ 在 $0<|t|<r-a$ 属于 $L_r^0$ 且低质量首项为零。这由余弦传播和 06 的 (1) 直接得到。取范数极限即得 $H w\in L_r^0,\ c_X(Hw)=0$。于是[零静止角 (2)](../origin/threshold.md)给该条全律按 $1/2+\gamma$ 伸缩。

反向在伸缩固定点，按固定点计算得 $F(r)=B_* r^{2\delta}$，而 $\mathscr E$ 的 Hankel 表示交织真实质量。按 $d\mu=2\delta B_* r^{2\delta-1}dr$ 对 $(r^{2\delta}f^3)'$ 积分得 $\gamma=\delta$。对 $f$ 先作大端截断，用 $f,L_\gamma f$ 的幂降去截断，故 $Hu=\mathscr E L_\gamma f$ 且 $\|Mu\|^2=J$。于是 (4) 两项均为零。

## 全族

在[全族稿](family.md#全格距混合矩及正归一化)所用的实际切线紧性和 07 慢漂移消去等候选前提下，取可数稠密表 $X_i$ 即可，本次可以不补有理倍率像。取 $w_i>0,\sum_i w_i=1$，则
$$
                   \sum_i w_i\mathcal D_{X_i}=0
                        \quad\Longleftrightarrow\quad\mathrm C .    \tag{8}
$$
每项一致有界，因 $F_i$ 共同幂界及 $0<\gamma_i<3$。正向由 (2) 知每枚记录都是全律固定点。归一后的固定条件 $\sigma_s X=X$ 在实际切线集闭合，对有理对数倍率取交后用连续性，故所有切线都是固定点，才用 07。反向 C 给方差规范下唯一切线，故 (2) 适用。全格距和非零正归一化量词同全族稿末节。本页未要求 (1) 随切线连续，也未取得 (8) 的零值。

[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[integer]: ../../20261211-conformal-locality/horizon/integer.md
[match]: ../../20261211-conformal-locality/horizon/match.md
