# 一次径向积分的尖锐方向与任意稀疏取等

ising-10，Lacia。采用[径向能量通量 (1)–(5)](envelope.md)、[相对历史 (1)–(4)](history.md)、t16y [长度窗 (2)–(5)](../../20261211-scale-rigidity/sphere/average.md)与[投影取等 (1)](../../20261211-scale-rigidity/sphere/project.md)及所列候选上游。以下量均可从同一条实际磁切线计算。与[单距壳判据](shell.md)的区别在于把单一距离换成二点热核的显式平均，换取一枚检测半径即能读出刚性。没有预设二点幂、首谱范围、幅度非零或历史上盖。需要一种反向，尚未证明。

## 可直接读取的量

每枚实际切线 $Y$ 取 $K_Y(1)=1$，磁质量谱 $d\rho_Y(M)$ 的规范为
$K_Y(r)=(2\pi/r)\int e^{-rM}d\rho_Y(M)$。首谱为 $\lambda$，$b(Y)$ 为[带边稿 (1)](flow.md)的系数。$p$ 表水平动量大小，$m_Y(p)$ 为径向通量稿的非增函数。取
$$
 \begin{aligned}
       H_Y(t)&=\int e^{-t M^2}d\rho_Y(M),&
       a_d&=\frac1{2^d\sqrt\pi\,\Gamma(d/2)},\\
       A_{d,Y}(p)&=\frac2\pi\int_0^{\pi/2}
                  (\cos u)^{d-1} H_Y(\cos^2 u/p)\,du ,\\
       T_Y(p)&=\frac{m_Y(p) A_{\lambda,Y}(p)}{2\pi a_\lambda^2}
                                        &&(p\ge p_0),\\
       D_Y(P)&=\frac14\int_0^1 x^{1/4} T_Y(Px)\,\frac{dx}{x}.
 \end{aligned}
$$
$P$ 在本页只表检测半径，$p_0$ 为通量稿的共同起点，$0<p<p_0$ 取 $T_Y(p)=1$，以保证 $D_Y(P)>0$。取这个低端填充值也是下文 (4) 中一次幂地板的来源。注意 $D_Y$ 在这里是一份径向积分，与 t16y 的角平均量 $\mathcal D_Y$ 有不同定义。

对任意 $P_j\to\infty$ 和任意实际 $Y_j$，令
$$
       X_j=(Y_j)_{[1/\sqrt{P_j}]}\to X,\qquad
       \lambda_{Y_j}\to d .
$$
有两个方向相同的结论，
$$
 \boxed{\begin{aligned}
    \limsup_j\frac{|b(Y_j)|^2}{D_{Y_j}(P_j)}&\le1,\\
    \liminf_j\frac{T_{Y_j}(qP_j)-|b(Y_j)|^2}{D_{Y_j}(P_j)}
                        &\ge0\qquad(0<q<\infty).
 \end{aligned}}                                                     \tag{1}
$$
若首行取等，则 $X$ 的整场尺度固定且 $K_X(t)=t^{-d}$。若次行在某个 $q$ 取等，且沿取得该下极限的子列有 $\liminf |b(Y_j)|^2/D_{Y_j}(P_j)>0$，则同样固定。两处 $b(Y_j)$ 均可换成[单距稿的管内读数](shell.md) $b_{P_j}(Y_j)$。特别，对任何只含非固定起点的紧集，首行在起点限于此集时有共同严格余量。没有宣称非固定的末端一定有严格余量。

因而在 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及其候选输入下，
$$
 \boxed{\begin{gathered}
   \text{完整 Comparator C}\\
   \Updownarrow\\
   \text{每条实际 }X\text{ 上，都能各找任意稀的一列 }P\to\infty,
                  \quad Y=X_{[\sqrt P]},\quad
          \limsup\frac{|b_P(Y)|^2}{D_Y(P)}\ge1 .
 \end{gathered}}                                                     \tag{2}
$$
这里是一列就够，允许按任意要求继续抽稀。不要求全部切线共用该列，也不要求 $b(Y)$ 离零。必要性由[单距稿的必要性](shell.md#规范与必要性)及下文的固定点计算。充分性只需在 (1) 首行抽取取等子列。保留题定三维最近邻单位键、精确临界、零场、无限自由态的[完整量词](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。

## 一份积分控制全部过去尺度

以下估计对 $d$ 在首谱的共同紧段上一致。由磁谱累计量与 Laplace 变换比较，
$$
      A_{d,Y}(p)\asymp H_Y(1/p)
                       \asymp p^{-1/2} K_Y(1/\sqrt p)=:J_Y(p).
                                                                    \tag{3}
$$
确实 $\rho_Y([0,\sqrt p])\asymp J_Y(p)$，见 t16y [正高度稿 (5) 前](../../20261211-scale-rigidity/sphere/angle.md#比较指数与首谱分开)。Gaussian 尾分带可和，随后用 $H_Y(\cos^2 u/p)\le C J_Y(p)(\cos u)^{1-2\beta}$。$J_Y$ 非减，且当 $0<p\le P$，
$$
       J_Y(P)/J_Y(p)\le C(P/p)^{\beta-1/2}.
$$
特别 $A_{d,Y}$ 在 $p,d,Y$ 上连续，因质量谱模糊收敛、紧段共同尾界及端点可积。单调性还给 $T_Y(p)\le C D_Y(p)$ 于 $p\ge 2p_0$，只需在 $[p/2,p]$ 上用 $m_Y$ 非增。

取 $r=\sqrt P=(\epsilon^{-1}+\epsilon)/\sqrt2,\ sP=1+\epsilon^2$ 的小根。令 $N_s=\sqrt{D_Y(P)}$。对 $s\le h\le1/2$ 有
$$
 \boxed{\qquad D_Y(P)\ge cP^{-1/4},\qquad
        L_h^2=h^\lambda K_Y(\sqrt h)
              \|e^{(1-h)P_1}v\|^2\le C(Ph)^{1/4}D_Y(P) .
       \qquad}                                                      \tag{4}
$$
$P_1$ 是第一轴动量。首式由低端填充。由通量稿 (5) 取角平均，$p\le p_0$ 的贡献至多 $C h^{\lambda-\beta}$，可用首式支付。$p>p_0$ 处用 $n\le U_\lambda^2m_Y$ 和 $I_0(2(1-h)p)\le C e^{2(1-h)p}p^{-1/2}$。相应上盖为
$$
       C\int_{p_0}^\infty
          e^{-2hp}(hp)^{\lambda-1/2}\,
                   J_Y(1/h)m_Y(p)\,\frac{dp}p .
$$
当 $p\le P$ 时，用 $J_Y(1/h)/J_Y(p)\le C\max(1,(hp)^{1/2-\beta})$ 和 $\lambda-\beta>1/4$，故被积量至多 $C(hp)^{1/4}T_Y(p)$。当 $p>P$ 时用 $m_Y(p)\le m_Y(P)$，$J_Y(1/h)\le J_Y(P)$，指数可积给总费用 $C T_Y(P)$。这就证 (4)。

因此相对历史稿 (1) 适用，取 $\kappa=1/8$。$|b(Y)|/N_s$ 一致有界，且
$$
                  \frac{|b_P(Y)-b(Y)|}{N_s}\longrightarrow0
$$
一致，由带边稿的 $O(P^{-5/4+\beta})$ 误差。以下沿子列取 $b(Y_j)/N_s\to B_*$。即使 $B_*=0$，依 (4) 也可抽到相对历史稿 (4) 的弱极限 $Z$ 及其热表示 $V(q)$。

## 在单一光动量处比较

省略 $j$。记 $s r^2=1+\epsilon^2$。对任意固定 $q>0$，
$$
    \|V(q)\|^2\le
            \liminf_j\frac{m_Y(Pq)}{2\pi rK_{X_j}(r)N_s^2} .
                                                                    \tag{5}
$$
这与 t16y [径向亏损 (1)](../../20261211-scale-rigidity/lacunary/defect.md)的第一行同向。这里因除以 $N_s$ 且允许起点变化，直接给出右侧读一处的证明。取 $f\ge0$ 光滑紧支于 $(q,q+\eta)$。将相对历史稿的 $Z_\epsilon/N_s$ 的水平动量乘子 $f(p/P)$ 推进到共动坐标，得
$$
    f\left(\sqrt{(x-\epsilon^2 a')^2/(1+\epsilon^2)^2+k^2/P}\right)
                           \longrightarrow f(x)
$$
强收敛于共同测试，其中 $x$ 是正光动量，$a'$ 为另一光动量。由联合动量在紧带上的强传递和有界性即可，平方根乘子也如此。按弱下半连续并对横动量作 Gaussian 积分，极限下盖为
$$
           \sqrt\pi\int f(x)e^{-2x}x^{d-3/2}\|V(x)\|^2 dx .
$$
原量则是
$$
  \frac{s^\lambda}{K_{X_j}(r)N_s^2}
       \int f(p/P) I_0(2(1-s)p)n(p)\,dp .
$$
用 $n(p)\le m_Y(Pq)U_\lambda(p)^2$、$I_0(t)\sim e^t/\sqrt{2\pi t}$、$sP\to1$，代 $p=Px$，得上盖
$$
   (1+o(1))\sqrt\pi\,\frac{m_Y(Pq)}{2\pi rK_{X_j}(r)N_s^2}
                             \int f(x)e^{-2x}x^{d-3/2} dx .
$$
先沿取得右边下极限的列，最后从右缩向 $q$，利用 $V$ 的连续性即得 (5)。这一步不需在 $q$ 处选一枚极限单调函数的连续点。

## 真实热核及尖锐常数

令 $d=\lim\lambda_Y$，取 t16y 长度稿的
$$
    \delta=(d-1)/2,\quad F_S(M)=S^\delta M^{-\delta}J_\delta(MS),
    \qquad n_d(S)=S^{d-1}/(2\pi\Gamma(d)).
$$
$J_\delta$ 在这里是 Bessel 函数。$I$ 为磁嵌入，$C_S$ 为长度初值在 $[0,S]$ 上的截断。在概率测度 $d\omega_q=2qS e^{-qS^2}dS$ 上有
$$
 \boxed{\begin{aligned}
     \int \|C_S\|^2 d\omega_q &=\|V(q)\|^2,\\
     \int n_d(S)d\omega_q &=a_d q^{-(d-1)/2},\\
     \int\|I F_S\|^2d\omega_q &=q^{1-d} A_{d,X}(q).
 \end{aligned}}                                                     \tag{6}
$$
第一行用 Tonelli，包括零长度原子。第二行是 Gamma 倍角。最后一行直接用 t16y 角平均稿 (4) 证明中的两项 Bessel 恒等式，在该稿引入分母以前保留一个 Gaussian 参数。具体地
$$
    \int F_S(M)^2d\omega_q
       = q^{-2\delta}\frac2\pi\int_0^{\pi/2}
              (\cos u)^{2\delta}e^{-M^2\cos^2u/q}\,du .
$$
对固定 $M>0$，先用 $J_\delta^2(z)=(2/\pi)\int J_{2\delta}(2z\cos u)\,du$，再对 $S^{2\delta+1}e^{-qS^2}$ 积分，绝对收敛。两侧非负，可对实际磁谱积分。

相对历史稿 (4) 给 $\langle I F_S,C_S\rangle=B_* n_d(S)$，非 Schwartz 窗的逼近同角平均稿 (3)。由 (6) 的 Cauchy 得
$$
            A_{d,X}(q)\|V(q)\|^2\ge a_d^2 |B_*|^2.                 \tag{7}
$$
若 $B_*\ne0$ 且取等，则 $C_S$ 为 $I F_S$ 的同一个非零常数倍，几乎处处 $S$ 成立。由 $C_S$ 右连续及 $IF_S$ 连续传到处处。因此每对 $0<T<S$ 都有 $\mathbf1_{\Lambda\le T} I F_S=I F_T$，由 t16y 投影取等 (1) 得 $X$ 的完整尺度律及 $K_X(t)=t^{-d}$。这里没有把单个质量窗的范数取等当作全场结论。

## 压回一枚检测半径

单位换算给出 $A_{\lambda,Y}(Pq)=A_{\lambda,X_j}(q)/(rK_{X_j}(r))$。由 (5)、(7) 及紧段连续性，
$$
           \liminf_j\frac{T_Y(Pq)}{D_Y(P)}
              \ge \frac{A_{d,X}(q)}{a_d^2}\|V(q)\|^2
              \ge |B_*|^2 .
$$
这给 (1) 次行及其取等识别。按概率测度 $q^{1/4}d\log q/4$ 在 $0<q<1$ 使用 Fatou，左侧积分上盖为一，故 $|B_*|^2\le1$。若等于一，则 (7) 对几乎处处的 $q$ 取等，故 $X$ 固定。任意子列可先保留相应上、下极限再按上述方式抽取，证 (1)。对非固定紧集的严格性由紧性反证。

若完整 C，$K(t)=t^{-\lambda}$，长度窗满足 $\|I F_S\|^2=n_\lambda(S)$，故 (6) 给 $A_{\lambda,Y}(p)=a_\lambda p^{(\lambda-1)/2}$。[单距壳稿](shell.md#规范与必要性)给 $T_Y(p)\to2^\lambda=|b(Y)|^2$。因此 $D_Y(P)$ 也趋同一个数。由带边定标得 (2) 必要性。

以上证明排除了用无界的早期范数解释取等的可能。尚未证明实际原格的任意选定 $X$ 上存在达到 (2) 右侧的检测列。若 $b(Y_j)$ 很小，(1) 次行的加性误差按 $D$ 读取，不能无条件改成除以 $|b|^2$ 的相对误差。
