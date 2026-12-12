# 真长度负权与齐次质量图上的慢纵窗

Lacia。取三维立方最近邻、单位耦合、精确临界、零场、无限体积自由态的一族实际磁切线。引用 t16w [慢窗的带间交换率 (3)–(6)][band]、[零面共轭 (3)][shift]、[缓纵窗 (1)–(4)][slow]、[07 余弦传播 (3)][wave] 和 [02 内部质量型 (1)–(3)][form]，保留各自的候选前提。下文为[缩短纵窗](shorten.md)准备一个有界算子。与 t16w [两个零端][halve]的差别是允许未乘长度权的向量有任意大的普通范数。

## 两个权

固定 $0<\delta<s<1/2,\ 0<\theta<1,\ C_0>0$。在正质量磁翻号奇内部空间上记质量为 $M$，真长度为 $\Lambda$。令
$$
 \begin{aligned}
   W(\lambda)&=(1+\lambda^2)^{-\delta/2}/\log(3+\lambda^2),\\
   \rho(m)&=\int_0^1(1-\cos(tm))t^{-1-s}\,dt\\
       &\qquad +\int_1^\infty(1-\cos(tm))t^{-1-\delta}
                             e^{-C_0(\log t)^\theta}\,dt .
 \end{aligned}
$$
$W$ 也指 $W(\Lambda)$。$\rho(m)\asymp m^s$ 于 $m\ge1$，于 $0<m<1$ 有
$$
         \rho(m)\asymp m^\delta e^{-C_0(\log(1/m))^\theta}.
$$
确实大端直接换元，小端下盖只取 $1/m\le t\le2/m$，上盖按 $tm$ 分二幂，反向比值用 $(x+y)^\theta\le x^\theta+y^\theta$。特别对 $\delta<q\le s$ 有 $m^q\le C_q\rho(m)$。

加外部纵变量 $b$，测度为 $db/b$，普通空间记为 $\mathcal H$。在 $\operatorname{Dom}M^s$ 上取
$$
     \|w\|_{\mathcal G}^2
             =\|Ww\|^2+\|\rho(M)w\|^2
$$
并作完备化。等价地用两个坐标的闭图像，不要求每个完备化向量均有普通代表。以 $\mathcal R$ 表第二坐标。另取一枚光滑实窗 $p_0(b)$ 紧支于正轴，$0\le p_0\le1$，及实窗 $\chi_0(\lambda)=\chi(\lambda/L_0)$，$L_0\ge1$ 固定。$\chi$ 是实偶光滑非负窗，在 $[-1,1]$ 恒一，支在 $[-2,2]$ 且至多一。置
$$
    Jw=p_0(b)\chi_0(\Lambda)Ww,\qquad
    D_\epsilon=\mathcal R^*\mathcal R
                         +\epsilon(1-J^*J),\qquad 0<\epsilon\le1 .
$$
$J:\mathcal G\to\mathcal H$ 为收缩，$D_\epsilon$ 为 $\mathcal G$ 上有界非负算子。

## 慢窗与结论

光向相位 $au+bv-ky$，$2ab=k^2+M^2$。固定 $f\in C_c^\infty(\mathbb R_k)$ 为单位向量，$\iota w=f(k)w(b)$。取 $p\in C_c^\infty(0,\infty)$ 实，$0\le p\le1$，在 $\operatorname{supp}p_0$ 邻域恒一。取实偶 Schwartz 函数 $j$ 的 Fourier 变换支在 $[-1,1]$，$j(0)=1,\ |j|\le1$。写
$$
 \begin{aligned}
    C_N(h)&=T_{vv}\big(\delta_0(u)h(v/N)\gamma(y/N^\sigma)\big),\\
    T_N(h)&=\iota^* p(b)b^{-1/2}j(M/N^p)\ C_N(h)\
                              j(M/N^p)b^{-1/2}p(b)\iota,\\
    K_N(h)&=\chi_D T_N(h)\chi_D,\qquad
                 \chi_D=\chi(\Lambda/D),\qquad D=N^d .
 \end{aligned}                                                       \tag{1}
$$
这里指数 $p>0$ 与有自变量的纵带窗 $p(b)$ 区分。$N\ge2$，$h$ 是固定实光滑紧支窗，$\gamma$ 为[带间稿][band]的横截断。选充分小的 $\sigma>0$，再选充分小的 $p>0$，最后选 $d>0$。指数可独立于 $C_0$。有 $\nu>0$ 及
$$
          e_N=\exp\{-c(\log N)^\theta\},\qquad
            c=C_0 d^\theta/4
$$
使对一切实际切线、
$$
 \boxed{\begin{aligned}
  &\|T_N\|_{\mathcal H}+\|K_N\|_{\mathcal H}
             +\|K_N\|_{\mathcal G}\le C,\\
  &\|WK_N-K_N W\|_{\mathcal G\to\mathcal H}
       +\|JK_N-K_N J\|_{\mathcal G\to\mathcal H}\le C N^{-\nu},\\
  &\|\mathcal R K_N-K_N\mathcal R\|_{\mathcal G\to\mathcal H}
       +\|[D_\epsilon,K_N]\|_{\mathcal G}\le C e_N .
 \end{aligned}}                                                     \tag{2}
$$
右边常数允许依赖 $C_0$，对 $h$ 的固定有界光滑紧支族一致。纵中心任意平移对上盖无影响，因为沿 $v$ 平移就是共轭以 $e^{itb}$。下文的算子范数下标若为单一空间，表示在该空间上的范数。

## 真长度截断

在普通空间中，
$$
 \boxed{\quad
    \|[\rho(M),\chi_D]w\|
        \le C(1+\log D)^3 e^{-C_0(\log D)^\theta}\|Ww\|
                      \qquad(D\ge2).
       \quad}                                                       \tag{3}
$$
由余弦传播，$[\cos(tM),\chi_D]$ 只用输入 $\Lambda\le2D+t$，算子范数至多 $C\min(1,t/D)$。后式对 $t\le D$ 只须按宽 $t$ 的谱格，把各块上的 $\chi_D$ 换成一个常数，再按有限条带求和。故在 (3) 右边积分前的费用为
$$
            C\min(1,t/D)(2D+t)^\delta\log(3+2D+t).
$$
$t<1$ 积分后为 $O(D^{\delta-1}\log D)$。$1\le t\le D$ 以 $t/D$ 分二幂和，指数因子的额外损失至多为 $\exp(C_0|\log(t/D)|^\theta)$，可由几何幂支付。$t\ge D$ 直接积分 $\int_{\log D}^\infty (1+x)e^{-C_0x^\theta}dx$。这给 (3)。将 $\rho(M)$ 改成 $M^q$，$\delta<q<1$，同证有
$$
      \|[M^q,\chi_D]w\|\le C_q D^{\delta-q}\log(3+D)\|Ww\|.         \tag{4}
$$
特别若 $w\in\mathcal G$，每个固定正紧 $b$ 窗上的 $\chi_D w$ 都有通常代表及 $s$ 阶质量图。证明可先在原图使用，再由 (3) 与 $\|\chi_D w\|\le C D^\delta\log(3+D)\|Ww\|$ 延到完备化。

## 两端带和质量

在两槽的 $b$ 都留在固定正紧带时，[带间稿 (4)–(5)][band] 给
$$
 \begin{aligned}
    \|E_A C_N E_A\|&\le C(1+A^{3/7}N^{-1/7}),\\
    \|E_A [a,C_N] E_A\|+\|E_A[k,C_N]E_A\|
        +\|E_A[b,C_N]E_A\|&\le C(1+A)^m N^{-\sigma}.
 \end{aligned}                                                       \tag{5}
$$
$E_A$ 截到 $a\le A$ 并截上述 $b$ 带。取 $q_0=40p$ 使 $3q_0<1,\ (m+3)q_0<\sigma/2$。凡两槽已乘 $j(M/N^p)\iota$，均可将 $a$ 截到 $N^{q_0}$，先后乘任意一份 $M^2$ 也只有任意逆幂的误差。确实 $k$ 受限，在 $a>N^{q_0}$ 时 $M/N^p\gtrsim \sqrt a/N^p$，按二幂用 Schwartz 衰减与 (5)。从而 $\|T_N\|\le C$，且用 $M^2=2ab-k^2$ 有
$$
            \|[M^2,T_N]\|+\|[p_0(b),T_N]\|\le C N^{-\sigma/2}.
$$
在第二项用 Fourier 积分即可。于是
$$
          \|[\rho(M),T_N]\|\le C N^{-\nu_0}
                                                                    \tag{6}
$$
对某个固定 $\nu_0>0$。具体以 $A=M^2$，从
$\|\sqrt{A+\lambda}\,T_N-T_N\sqrt{A+\lambda}\|
\le\|[A,T_N]\|/(2\sqrt\lambda)$ 及去掉 $\lambda$ 的 $O(\sqrt\lambda)$ 误差，取 $\lambda=N^{-\sigma/2}$。平方根交换式可先在紧谱带由两个根号的 Sylvester 积分求得。故余弦交换子上盖为 $C\min(1,tN^{-\sigma/4})$，在 $\rho$ 中积分即得 (6)。

## 两端长度窗的费用

还需下式，$F$ 为 $W$ 或 $\chi_0 W$，
$$
              \|\chi_D [F,T_N]\chi_D\|\le C N^{-\nu_1}
                         \qquad(0<d\le d_0)
                                                                    \tag{7}
$$
其中 $d_0,\nu_1>0$ 可先取定后再缩小 $d$。以下避免把质量窗移过真长度锐投影。

将 $F$ 穿过一份 $j(M/N^p)$ 的普通误差为 $O(N^{-p})$，由 $F$ 对 $\Lambda$ 的 Lipschitz 上盖及余弦传播。此误差作用于单位向量，质量图至多 $C(1+N^p)$，因为 $F$ 保质量图，费用由[内部型][form]的径向链式给出。与另一槽配 $C_N$ 时，$a\le N^{q_0}$ 用 (5) 首行，超出该带的误差槽按二幂至多付
$$
           C(1+N^p) N^{-q_0/14}
$$
及另一槽的任意逆幂尾。此处用了 $3/7-1/2=-1/14$。因此两边都可把 $F$ 移到 $C_N$ 旁，只需 $O(N^{-p})$。

现在两槽的真长度都支在 $\Lambda\le2D+1$，因为所取 $j$ 的余弦逆像紧支，未把 $j$ 先换成质量硬截断。外波 $f$ 在 $Y=i\partial_k$ 的表中是 Schwartz，可先乘光滑窗截至 $|Y|\le 2D$，以 (5) 及半阶图付任意 $D^{-1}$ 幂乘 $C(1+N^p)^2$。在余下两槽上
$$
                      G=bY,\qquad Q=b(Y^2+\Lambda^2)
$$
分别在 $O(D),O(D^2)$ 带内。故 $F$ 可按联合演算写成 $\mathcal F_D(b,G,Q)$，在所用谱盒上取 $F(\sqrt{Q/b-G^2/b^2})$。精确地，$F(\sqrt x)$ 在 $x\ge0$ 光滑，取负端的光滑延拓再加盒截断，所有固定 Fourier 加权一次范数至多 $C D^m$，幂允许随阶数增大。

令 $U_z=\exp i(z_0 b+z_1G+z_2Q)$。按[零面共轭 (3)][shift]，
$$
 U_z C_N U_z^*-C_N
      =R_N\left(\left[h\left(\xi-
          (z_0+z_1y+z_2y^2)/N\right)-h(\xi)\right]\gamma(y/N^\sigma)\right),
$$
$\xi=v/N$，$R_N$ 为[慢窗稿][slow]的零面应力。右侧的每个固定阶 Schwartz 半范数指**测试函数**的半范数，至多 $C N^{-1+m\sigma}(1+|z|)^m$。用[带间稿 (3)][band]或将展开的测试分格，得 $E_A$ 两槽间至多再付 $C(1+A)^{3/7}$。两槽有法向半阶图时，按 (5) 同一二幂和即可。在其中一槽还需施 $U_z$，该槽的半阶图至多
$$
                 C\big(1+N^p+(1+|z|)(1+D)\big)
$$
由 $Q$ 上盖及二次剖面相位链式。故代入 Fourier 积分后的代价至多
$$
                            C N^{-1+m'\sigma+2p} D^{m'} .
$$
这里 $m'$ 只用固定应力估计所需的阶数，与取小的 $\sigma,p,d$ 无关。按上述次序选取指数即证 (7)。对 $\chi_0 W$ 也可先取 $p_0(b)$ 的交换，使用 (5) 后的一式。

## 回到图上

用 (7) 配 $\|\chi_D w\|\le C D^\delta\log(3+D)\|Ww\|$ 时，可把 (7) 中的两个 $\chi_D$ 先换成稍宽的窗，保留真正的 $\chi_D$ 在外层，因而第二行 (2) 成立。质量交换分解为
$$
   [\rho,K_N]=[\rho,\chi_D]T_N\chi_D+
             \chi_D[\rho,T_N]\chi_D+\chi_D T_N[\rho,\chi_D] .
$$
中项用 (6)。第一项不能径直乘 $\|\chi_D w\|$ 的粗界。对 $\Lambda\le 4D$，有
$$
  \|W\mathbf1_{\Lambda\le4D}T_N\chi_D w\|
                  \le C\|Ww\|,
$$
由 (7) 的稍宽版本及 $\|T_N\|\le C$。这段用 (3)。对 $\Lambda>4D$，从 $T_N\chi_Dw$ 进入 $[\rho,\chi_D]$ 只用余弦参数 $t\ge2D$，故额外费用至多 $CD^{-\delta}e^{-C_0(\log D)^\theta}\|T_N\chi_Dw\|$。代入普通范数上盖即可。末项直接用 (3)。缩小 $d$ 使 $d\delta<\min(\nu_0,\nu_1)/2$，得到 (2) 的质量交换。

在两份普通图坐标中，$K_N$ 已经有界且与取坐标交换到 $O(e_N)$。因 $K_N$ 在普通空间自伴，在图上与其图伴随相差 $O(e_N)$。由 $\mathcal R K_N=K_N\mathcal R+O(e_N)$、$J K_N=K_N J+O(e_N)$ 分别取伴随，即得 $D_\epsilon$ 的交换上盖。这个证明允许完备化中有非普通波。

[band]: ../../20261211-conformal-locality/horizon/window.md
[shift]: ../../20261211-conformal-locality/horizon/descending.md
[slow]: ../../20261211-conformal-locality/horizon/slow.md
[halve]: ../../20261211-conformal-locality/horizon/halve.md
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
