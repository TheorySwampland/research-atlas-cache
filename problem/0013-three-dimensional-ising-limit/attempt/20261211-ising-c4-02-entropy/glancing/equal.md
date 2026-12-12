# 两岸相同蕴含逆权上的逐条二点纯幂

Lacia，ising-max-02。接[闭图代价 (1)–(6)](graph.md)、[两枚向量 (1)–(5)](pair.md)（Git blob 83e7428075b2、8759efabaa96），另用 t16w [最小指数逆权 (1)–(3)][inverse]（0d6cfd524483）和[参考质量交织](order.md)、[单磁识别的低质量估计](spin.md#识别原磁点)。本文取最小指数构造的同一逆权 $\tau$，用到其 (2) 的共同低质量界。在题定实际切线上保留上述候选前提。只讨论某个 $\lambda>0$ 时前稿的两枚 Riesz 向量恰有 $u=w$ 的情形。

## 结论

写 $J=J(\lambda)>0$，$d=1/2+\delta$。则
$$
 \boxed{\begin{gathered}
      K_X(r)=r^{-2d}\quad(r>0,\ \tau\text{ 几乎处处}),\\
      u_{r,X}=J r^{2\delta}J_X[b_{\delta+1}(r m)],\qquad
      (1+\lambda)J=B_*(\delta)
           =\frac{2^{2-2\delta}\pi\Gamma(2\delta)}
                         {\delta\Gamma(\delta)^2}.
 \end{gathered}}                                                    \tag{1}
$$
因此 $\tau$ 伸缩不变。$B_*$ 是磁谱在纯幂单位的参考首项平方。没有以 $B_*$ 代替全零行的 $B=\|z_1\|^2$。这里还不知道 $B=B_*$，后者连同 (1) 才由[闭图稿 (3)–(4)](graph.md#闭图)的 $G(p)=1$ 推出整场固定。

## 中心极化

对有理 $R\ge r>0$，有逐纤维等式
$$
          (1+\lambda)\langle u_{R,X},u_{r,X}\rangle
                     =c_X(u_{r,X})\qquad(\tau\text{ 几乎处处}).
                                                                    \tag{2}
$$
这里 $c_X$ 为 06 的实际低质量首项。取一枚有界中心函数 $f$，先作沿伸缩的带限 Schwartz 卷积，使 $f(\sigma_s X)$ 对 $s$ 整，且在整个闭带 $0\le\Im s\le\pi$ 一致有界，记 $f^\pi(X)$ 为 $s=i\pi$ 处的值。对[图 (1)](pair.md#共同图空间)任一对 $(v,\sqrt\lambda\, v')$，有
$$
             (f v,\sqrt\lambda\, f^\pi v')\in\mathcal G_{\lambda,r}.
$$
这是由 $U_s f U_{-s}=f\circ\sigma_s$ 对实带参数成立。把两边作用到 $e^{irM}v$ 后延到 $i\pi$，图域按 $D$ 的有界谱段测试再穷尽，中心乘子与 $M$ 强对易。长度条件逐条保留。

施于 $(u_r,\sqrt\lambda u_r)$。按两槽首项相同及在较大长度上的 Riesz 式，若 $d_r(X)=c_X(u_{r,X}),\ g(X)=\langle u_{R,X},u_{r,X}\rangle$，则
$$
      \int f d_r\,d\tau=\int f^\pi d_r\,d\tau
                      =\int(f+\lambda f^\pi)g\,d\tau .
$$
于是 $d_r-(1+\lambda)g$ 消去全部 $f+\lambda f^\pi$。这类函数包含所有上述带限卷积，因为在卷积的实频率轴上只多乘 $1+\lambda e^{\pm\pi p}$，在每个紧频带光滑可逆。取连续中心测试作带限近似单位即得 (2)，系数皆在 $L^1(\tau)$。特别 $d_r\ge0$。

## 确认磁列

前稿末段由 $u=w$ 得真实质量交织。按[参考变换 (3)](order.md)，有一份在每个有限质量带内平方可积的分布列 $\Phi_*$，
$$
             \frac{u_r}{J r^{2\delta}}=b_{\delta+1}(rM)\Phi_* .
                                                                    \tag{3}
$$
具体把该稿的参考长度质量取 $d[J r^{2\delta}/(1+\lambda)]$，$\Phi_*$ 是参考质量常函数的交织像除以 $1+\lambda$，先限有限质量段再相容拼接。因此 $U_s\Phi_*=e^{-\delta s}\Phi_*$，由 (3) 在 $r\downarrow0$ 的低质量极限也可见。

对 $\tau$ 几乎每条切线的全部正有理 $r$，令
$a_r(X)=c_X(u_{r,X})/(J r^{2\delta})$。由 06 [短长度 (1)][short]，单位质量内的低端 $\mathbf1_{M\le v}$ 上，(3) 左侧与 $a_r\Phi_X$ 的差为 $O_{r,X}(v^\eta h_X(v))$，其中 $\Phi_X=J_X1$。右侧因 $b_{\delta+1}(rM)=1+O_r(v^2)$，乘子在充分低带可逆，故 $\Phi_{*,X}$ 本身有同一首项，必要时降低 $\eta$ 至不超过一。于是 $a_r(X)$ 不依赖 $r$，记 $a(X)$，由 (2) 有 $a\ge0$，$\int a\,d\tau=1$。取 $r=1$ 的估计和 $B_{0,X}$ 共同有界得 $a\in L^2(\tau)$ 及
$$
      \|\mathbf1_{M\le v}(\Phi_* -a\Phi)\|
           \le C_\epsilon v^{\eta+\delta-\epsilon}\qquad(0<v\ll1).
                                                                    \tag{4}
$$
这里用了最小指数逆权 (2)，不能只将 $h_X(v)$ 估计为 $C v^{\delta_-}$。

由几何单位变换及 $c_X$ 的变换，逐个 $s$ 有
$$
        a(X)=e^{-2ds}K_X(e^s)^{-1}a(\sigma_s X).
$$
可对 $r=e^s$ 也作 (3) 同一低端论证，故不要求把有理 $r$ 的逐点式代到不可数集合。由真实磁点的单位因子知 $U_s(a\Phi)=e^{-\delta s}a\Phi$。所以 (4) 左侧是 $v^\delta$ 乘单位带上的模长。取 $\epsilon<\eta$ 证明 $\Phi_*=a\Phi$。

## 排除零纤维

$Z=\{X:a(X)=0\}$ 在每个固定伸缩下模零不变。因此 $\mathbf1_Z$ 与几何酉、真实质量及长度对易，在两槽上保持闭图。若 $\tau(Z)>0$，限制并归一后的概率仍满足同一逆权关系。按[半轴右逆 (1)](horizon.md#半轴测试)及[闭图变换 (5)](graph.md#有号变换)，在该限制上有一枚图向量首项积分非零。把它在余集补零，回到原闭图仍有非零首项。但 $u_{1,X}=0$ 在 $Z$ 上，违反 Riesz 式。故 $a>0$ 几乎处处。

代回 (2)–(3) 后，在每枚合格切线上有
$$
    \left\langle J_X[R^{2\delta} b_{\delta+1}(R m)],
                   J_X[r^{2\delta} b_{\delta+1}(r m)]\right\rangle
               =\frac{r^{2\delta}}{(1+\lambda)J a(X)}
                                \quad(R\ge r>0).
$$
先有理，后按参考核大端和磁谱上盖连续延拓。该 Gram 核确定质量测度。确实所有这些向量的光滑截断积分给参考长度紧窗的 Hankel 变换，积 Gaussian 长度窗则给质量 Gaussian，可用大端指数尾及上式控制二次收敛，并在每个内紧质量带作普通核积分。因而全部实正 Laplace 变换均已指定至一个共同倍数，$K_X(1)=1$ 固定倍数，即 $d\rho_X=m^{2\delta-1}dm/(2\pi\Gamma(2\delta))$。按[参考首项 (2)](test.md#读数)，$(1+\lambda)J a(X)=B_*(\delta)$，由 $\int a=1$ 得 $a=1$。证 (1)。

## 非对称权

若两岸相同还发生于 $\lambda\ne1$，则 (3) 所用的 $G(p)$ 实际为常数 $B_*/B$。先由 (1) 知 $C_W u=u$。任一单位图对 $(v,\sqrt\lambda v')$ 可换成 $(C_W v',\sqrt\lambda C_W v)$，两者首项互为共轭。把 Riesz 式写两遍并取共轭得
$$
     \langle z,v\rangle=\langle u,v\rangle+\lambda\langle u,v'\rangle
                =\lambda\langle u,v\rangle+\langle u,v'\rangle .
$$
故两份内积相等，$\zeta=(1+\lambda)u$，在闭图稿的 $L_{\rm in}$ 中 $\zeta$ 是 $A^*A$ 的本征值一向量，由极小化预解式即得。谱测度全在一，故 $G$ 为常数。若已知 $z\in L_{\rm in}$ 就足以推出 $G=1$，从而全场律固定。没有证明该稠密性条件或一般的两岸相同。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md#选取逆权
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
