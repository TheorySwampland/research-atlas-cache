# 等虚度系数要求同号严格异点的近距质量

Lacia，ising-06，v1，2026-12-12 UTC。采用 t16w [右团方差](../../20261211-conformal-locality/marginal/cluster.md)（12a5d902）、[等虚度方差检验](../../20261211-conformal-locality/marginal/probe.md)（dd318b20）、[两团定位](../../20261211-conformal-locality/marginal/capture.md)（b73a4938）及[临界域 (5)](../../20261211-conformal-locality/marginal/compact.md#按真实磁幂计的临界域)（42187f65）的逐切线候选输入。极点首项采用本端[等虚度 (1)–(2)](../jet/pole.md)（9b82abd3），高阶可另用 07 [固定阶 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)（032579ad）。标量系数的协变与连续性用 02 [系数 (1)](../../20261211-ising-c4-02-entropy/front/coefficient.md)（63058a65）和末节。目的是去掉 02 [同号两次取样 (4)](../../20261211-ising-c4-02-entropy/isolate/density.md#少用一次剖面信息)中的精确同点，同时将 t16w 方差检验里的远处分散改为两枚严格异点的距离读数。

## 结论

固定任一实际切线 $X$，$K_X(1)=1$，$m_q=\sqrt{K_X(1/q)/q}$。$\tau$ 为正长度 $\Lambda>0$ 上 $Z$ 的平方给内部位置概率 $\mu$ 的测度；$\mu$ 的质心为零，方差 $\Lambda^2$。$\rho$ 是把 $\mu$ 除以 $\Lambda$ 的单位方差概率。令
$$
 \rho_t=(1-t)\delta_{-\sqrt{t/(1-t)}}+
                           t\delta_{\sqrt{(1-t)/t}},\qquad
  Q(\mu)=\inf_{t\in U} W_2(\rho,\rho_t),\qquad
                 k(s)=\frac{s^2}{(1+s^2)^2}.
$$
取非空开段 $I_0\Subset(0,\infty)$，以及开段 $L\Subset(0,\infty),\ U\Subset(0,1)$，使某个 $(\lambda,t)\in L\times U$ 满足 $\lambda\sqrt{(1-t)/t}\in I_0$。写
$$
     D_q(\mu)=\iint_{I_0^2} k(q(x-z))\,d\mu(x)d\mu(z).
$$
$k(0)=0$，$k(s)\asymp\min(|s|^2,|s|^{-2})$ 在 $s\ne0$ 成立。因此这里的两个样本一定互异，而且只计算同号点。

用 $X^{[q]}=\sigma_{-\log q} X$ 表单位长度换成 $1/q$。按 02 的编号取 $j\ge1$，$c_j(X^{[q]})$ 为 $\mu(\cos qx)J[(1+N^2/q^2)^{-j}]$ 的磁首项系数。$j=1$ 只需本端的极点式。设线段内段缺陷 $D_X(r,w)=r\Lambda_{X,a}(r,rw)$ 不恒为零。则存在 $\gamma,c>0$，对任意实 $\varphi\in C_c^\infty((1/2,2))$，有
$$
 \boxed{\quad
 \left|\int\varphi(s)\big(1-c_j(X^{[sq]})\big)\,ds\right|^2
       \le C_\varphi\left[
            q^{-\gamma}
            + m_q^4\!\!\int_{\{\Lambda\in L\}}
                        e^{-cqQ(\mu)} D_q(\mu)\,d\tau(\mu)\right]
                \qquad(q\ge2).
        \quad}                                                       \tag{1}
$$
常数可依赖切线、所选盒和固定阶。对 $I_0\Subset(-\infty,0)$ 以反射使用同一结论。

特别对每个固定 $\varepsilon>0$，在满足 $|1-c_j(X^{[q]})|\ge\varepsilon$ 的所有充分大的 $q$ 上，有
$$
 \boxed{\qquad
    \int_{\{\Lambda\in L\}}e^{-cqQ(\mu)}D_q(\mu)\,d\tau(\mu)
                                 \ \ge\ c_\varepsilon m_q^{-4}.
           \qquad}                                                 \tag{2}
$$
这由 $c_j$ 对紧切线空间连续和伸缩作用连续，取支在一附近的固定非负积分一的 $\varphi$ 得到。若
$$
     \int_{\{\Lambda\in L\}}
         (\mu\otimes\mu)\{x,z\in I_0:0<|x-z|\le r\}\,d\tau=O(r)
                                   \quad(r\downarrow0),             \tag{3}
$$
则缺陷非零时所有所用固定阶都有 $c_j(X^{[q]})\to1$。确实按 $q|x-z|$ 二幂分段，(3) 给 (2) 左边至多 $C/q$，而滑动磁幂给 $m_q^4\le C q^{4\beta-2}$，$4\beta-2<1$。同样可将 (3) 改成 $o(m_{1/r}^{-4})$，按滑动上幂求和。式 (3) 完全允许二原子谱有正质量。尚未对实际切线证明它。

## 一条中心化估计

先给概率论步骤。实随机变量 $X_0$ 均值零，方差 $\sigma^2<\infty$，$X_1$ 为其独立副本。写
$$
        \mathcal K=\mathbb E k(X_0-X_1),\qquad
          h(x)=\frac{x^4}{(1+x^2)^3}.
$$
有
$$
                 \mathbb E h(X_0)\le (1+\sigma^2)^3\mathcal K .     \tag{4}
$$
事实上固定 $x$，$|x|\le\mathbb E|x-X_1|$。因 $|u|\le k(u)^{1/4}(1+u^2)^{3/4}$，Hölder 给
$$
          |x|^4\le \mathbb E k(x-X_1)(1+x^2+\sigma^2)^3 ,
$$
除去 $(1+x^2)^3$ 积分即得。

若实函数 $f$ 的界为
$$
       |f(x)|\le C_f\min(1,x^2),\qquad
       |f'(x)|\le C_f |x|/(1+x^2),\qquad |f''(x)|\le C_f ,
$$
则有
$$
 \begin{aligned}
  |\mathbb E f(X_0)|^2+\operatorname{Var} f'(X_0)
                       &\le C C_f^2(1+\sigma^2)^4\mathcal K ,\\
  \mathbb P(|X_0|\ge a)\,|\mathbb E f'(X_0)|^2
                       &\le C_a C_f^2(1+\sigma^2)^4\mathcal K
                                            \qquad(a>0).
 \end{aligned}                                                       \tag{5}
$$
首项由 $|f|^2/(1+x^2)\le C C_f^2 h(x)$ 与加权 Cauchy。对方差，以 $u=X_0-X_1$ 表差，$|u|\le1$ 用 $f'$ 的 Lipschitz 界；在 $|u|>1$，两枚导数的平方分开。例如
$$
  \mathbb E[\mathbf1_{\{|u|>1\}}|f'(X_0)|^2]
     \le C\mathcal K^{1/2}
             \big(\mathbb E |f'(X_0)|^4 (X_0^2+\sigma^2)\big)^{1/2}.
$$
这是对 $|u|^{-1}$ 和 $|u|\,|f'(X_0)|^2$ 用 Cauchy，再条件于 $X_0$。由 $|f'(x)|^4(1+x^2)\le C_f^4 h(x)$ 和 (4) 即得。第二行由
$$
  \mathbb P(|X_0|\ge a)\le C_a
       \big((1+\sigma^2)\mathbb E h(X_0)\big)^{1/2},\qquad
  |\mathbb E f'(X_0)|^2\le C_f^2(\mathbb E h(X_0))^{1/2}
$$
相乘。第一式用 $h(x)\ge c_a/(1+x^2)$ 在 $|x|\ge a$ 上成立。估计对复 $f$ 逐实虚部使用。

## 右团只付严格异点

沿用[右团读数](../../20261211-conformal-locality/marginal/cluster.md#两团的读数)的几何。外横坐标 $Y$ 加回后的位置概率记为 $p$。插入窗在左，外磁窗在右，$\theta$ 是支在右窗稍大邻域、在该窗邻域为一的光滑非负平台，$|\theta'|^2\le C\theta$。取小盒和输入横窗使
$$
                x-Y\in I_0\quad(x\in\operatorname{supp}\theta).
$$
这可由所给 $(\lambda,t)$ 的开条件及 $D_X$ 的实解析非恒零性实现，见[两团定位稿](../../20261211-conformal-locality/marginal/capture.md#一组固定的测试)。令
$$
 \begin{gathered}
      W=p(\theta),\quad v=p(x\theta)/W,\qquad
      V_R=p(\theta(x)(x-v)^2),\\
      V=V_R+p((1-\theta(x))(x-u)^2),\qquad
       u=p(x(1-\theta))/(1-W).
 \end{gathered}
$$
在定位窗 $\chi$ 的支撑上 $W,1-W$ 离零，$v$ 落在 $\theta=1$ 的开段内部，与 $\operatorname{supp}\theta'$ 有正距，$\Lambda\in L$。用 $P_h=\chi\eta(V/h^2)$ 如该稿，使 $Q(\mu)<h$ 在 $P_h$ 及其导数的支撑上成立。其梯度平方 $\mathcal G(P_h)\le C h^{-2}$，梯度由把位置以速度 $l(x)$ 搬动时的导数在 $L^2(p)$ 中的表示给出。外部的 $Y$ 已一并计入。

对满足 (5) 前件的 $f$，考虑
$$
          B_f=p\big(\theta(x) f(q(x-v))\big),\qquad q\ge1 .
$$
取 $X_0=q(x-v)$ 在 $\theta p/W$ 下的分布，则 $\sigma^2=q^2 V_R/W$，且 $\mathcal K\le C D_q(\mu)$。写 $m'=\mathbb E f'(X_0)$，则梯度为
$$
     d_f(x)=\theta'(x)f(X_0)
                  +q\theta(x)(f'(X_0)-m')-\theta'(x)X_0 m' .
$$
此处在函数式中 $X_0=q(x-v)$。这是直接微分 $v=p(x\theta)/W$ 得到的。第二项除以 $q$ 后的平方积分由 (5) 的方差控制。第一项除以 $q$ 后，在 $\theta'$ 支撑上 $1+X_0^2\le C q^2$，故平方积分至多 $C C_f^2\mathbb E h(X_0)$，这里 $h(X_0)$ 仍指 (4) 中的函数。末项除以 $q$ 后只需 $\mathbb P(|X_0|\ge a)|m'|^2$，因在 $\theta'$ 支撑上 $a\le |x-v|\le C$。于是由 (4)–(5)，
$$
    |B_f|^2+q^{-2}\mathcal G(B_f)
             \le C C_f^2(1+q^2 V)^4 D_q(\mu) .
                                                                    \tag{6}
$$
若 $q h\ge1$，乘上 $P_h$ 后，右侧可换成
$C C_f^2 (1+qh)^8\mathbf1_{\{\Lambda\in L,\ Q(\mu)<h\}}D_q(\mu)$。这一步使用的是中心化后的导数方差。单独以 $p(|f'|^2)$ 估计会把远处极轻的第三点也按它对组内方差的贡献计入。

## 横频平均和余弦时间分离

固定 t16w [极点检验 (3)](../../20261211-conformal-locality/marginal/probe.md#从磁主方向到固定配对)的入射波 $\psi=i_0(b,Y)S_e$、严格降频的磁窗 $T$、外磁窗 $j_0(b',Y')$。有
$$
 \begin{aligned}
  \langle j_0(1-\mu(\cos(sq x)))J[(1+N^2/(sq)^2)^{-j}],T\psi\rangle
    &=(1-c_j(X^{[sq]}))\,\langle j_0\Phi,T\psi\rangle+O(q^{-\epsilon}),\\
                     \langle j_0\Phi,T\psi\rangle&\ne0 ,
 \end{aligned}                                                       \tag{7}
$$
对 $1/2\le s\le2$ 一致。$N$ 表单磁质量，$\Phi=J1$ 按负图使用。用 $\varphi(s)ds$ 平均。不能只磨光余弦而固定磁波，下面保留它对 $s$ 的全部依赖。

在 $N/q$ 的余弦变换中，$(1+N^2/(sq)^2)^{-j}$ 的时间原像为 $s e^{-s t}P_{j-1}(s t)$，$t\ge0$，其中 $P_{j-1}$ 是固定多项式。按[时间分片 (4)](../../20261211-conformal-locality/marginal/probe.md#极点的余弦原像)，把 $t$ 作二幂分割，首片 $t\le\epsilon_0$，随后第 $i$ 片有 $t\le\epsilon_0 2^i$。所得磁波在乘 $j_0$ 后记为 $\xi_i(s)$。对任意固定 $n$，
$$
       \|\partial_s^n \xi_i(s)\|\le C_n e^{-c_1 2^i}m_q,\qquad
                 \operatorname{supp}_{\Lambda'}\xi_i(s)
                                  \subset[0,\epsilon_0 2^i/q] .
$$
分部两次的证明只需对 $s e^{-st}P_{j-1}(st)$ 先求固定次数导数。对 $s$ 乘一枚在 $\operatorname{supp}\varphi$ 邻域为一的紧支窗，在长度 $4$ 的环上展开
$$
       \xi_i(s)=\sum_{n\in\mathbb Z} e^{i\pi n s/2}\xi_{i,n},\qquad
       \|\xi_{i,n}\|\le C_N (1+|n|)^{-N}e^{-c_1 2^i}m_q              \tag{8}
$$
于所用 $s$ 段，系数仍有相同的长度支撑。这里 $C_N$ 的下标是任意固定衰减阶数。

若 $h_i=2^i/q\ge h_0$，用普通范数给任意幂小量。否则按[右团估计 (3)–(4)](../../20261211-conformal-locality/marginal/cluster.md#一次移槽)，先在输出端把 $1-\mu(\cos(sq x))$ 换为右团的 $p'(\theta(x)(1-\cos(sq(x-v'))))$。误差至多 $C q h_i^2\|\xi_i(s)\|\|T\psi\|$。随后把读数移到输入。具体在插入点 $y$，$b p(\theta)$、$b p(x\theta)$ 及 $\theta$ 乘两三角函数所得的荷都在该点取零剖面，故其光滑函数跨槽相移。用两团定位稿的四个守恒荷插 $P_{h_i}$，它在输出位置支撑所允许的输入上恒一。于是代 (8) 后，每一项的平均主部为
$$
             \left\langle (b')^{-1}\xi_{i,n},\
                              T\, b B_{f_n} P_{h_i}\psi\right\rangle ,
               \qquad
       f_n(x)=\int \varphi(s)e^{-i\pi ns/2}(1-\cos(sx))\,ds .
                                                                    \tag{9}
$$
取第二槽线性。固定 $q$ 时读数为光滑剖面函数，能在一阶图中积分；也可由原三角式先作光滑 Riemann 和再取极限。$f_n$ 满足 (5) 前件，$C_{f_n}\le C_\varphi(1+|n|)^3$。确实零附近用余弦 Taylor 余项，大 $x$ 时对导数的积分式分部两次即可。没有假设 $f_n$ 自身在无穷端衰减。

## 求和

对 $v_{i,n}=b B_{f_n} P_{h_i}\psi$，由 (6) 和[两团定位稿的输入型](../../20261211-conformal-locality/marginal/capture.md#输入乘子)，
$$
    \|v_{i,n}\|+q^{-1}\|D v_{i,n}\|
     \le C C_{f_n}(1+2^i)^4
             \left(\int_{\{\Lambda\in L,\ Q(\mu)<h_i\}}
                                     D_q(\mu)\,d\tau\right)^{1/2}.
$$
这里 $D=(1+2ab)^{1/2}$，在所需长度段 $S_e=-2Z$ 且 $M^2S_e=0$，故二次型中的普通项及梯度平方都只对 $\tau$ 积分。$b,Y$ 只在固定紧盒使用。按[临界图估计 (5)](../../20261211-conformal-locality/marginal/compact.md#按真实磁幂计的临界域)，$\|T v_{i,n}\|$ 至多为上式右侧乘 $C m_q$。用 (8)，先对 $n$ 求和，再对 $i$ 作加权 Cauchy，不含误差的配对平方至多
$$
           C m_q^4\sum_{i\ge0}e^{-c_2 2^i}
              \int_{\{\Lambda\in L,\ Q(\mu)<2^i/q\}}D_q(\mu)\,d\tau .
$$
固定 $\mu$，相应指示的加权和至多 $C e^{-c q Q(\mu)}$。所有换团误差之和至多 $C m_q/q$，由 $\delta_+=\beta-1/2<1/4$ 仍为严格幂小量。代回 (7) 即得 (1)。

**范围。** 本页要求线段内段缺陷非零。若 $c_j$ 不与一分开，所给下界相应减弱。若 $D_X\ne0$，则沿任何满足 $m_q^4\int_{\{\Lambda\in L\}}D_q\,d\tau\to0$ 的无穷大频率列均有 $c_j(X^{[q]})\to1$。未在实际模型中证明存在这样的频率列。
