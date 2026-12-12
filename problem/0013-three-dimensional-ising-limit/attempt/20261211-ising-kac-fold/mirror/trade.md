# 两侧实涂抹与二阶横矩之间的误差

固定单位距二点为一的实际切线。按[实核 (1)–(6)](real.md)及 t16w [相反调制 (1)–(9)][beat]，采用其[角带估计 (1)–(6)][diagonal]和[热波增益 (4)–(7)][gain]的候选输入。取任一 $\beta<3/4$ 的严格滑动上幂和 $\alpha>1/2$ 的严格滑动下幂。写
$$
      g(r)=\sqrt{K_X(r)},\qquad m_R=R^{-1/2}g(1/R),\qquad
      j_R=J[F(N^2/R^2)],\quad
      F(z)=\int_0^\infty\frac{\chi(d)}{d+z}\,dd ,
$$
其中 $\chi$ 实光滑紧支在严格正轴，$N$ 是输入磁质量。实核稿和相反调制稿的 $K$ 均为横向频率。下文 $R\ge2,1\le K\le cR$，固定 $0<c<1$ 且 $\operatorname{supp}\chi\subset(c^2,\infty)$。

## 结论

对任意 $0<\theta<1/4$ 有普通内部 Hilbert 范数估计
$$
 \boxed{\qquad
   \left\| \frac{R^2}{K^2}\big(1-\mu(\cos Kx)\big)j_R
                            -\frac{R^2}2\Lambda^2j_R\right\|
                \le C_\theta m_R (K/R)^\theta .
 \qquad}                                                           \tag{1}
$$
$x$ 是去掉横质心的内部位置。这里容许 $K$ 随 $R$ 变动。右侧严格小于磁波的标度还不意味着绝对趋零。

取实光滑紧支横窗 $f$ 和纵窗 $h$，后者消去[相反调制 (4)][beat]中所需的有限个矩。设 $C_+,C_-$ 是该稿 (3) 的两枚有界平移光滑紧局域测试。定义
$$
           z_R^{(2)}(b,Y)= ib\,\widehat h_+(b) f(Y)
                                      \frac{R^2}2\Lambda^2 j_R.
$$
则对每个 $\eta>0$ 可先选消矩数，得到
$$
 \boxed{\quad
       \left|\langle z_R^{(2)}, C_+^* C_-\Omega\rangle
                   -\langle C_-^* C_+\Omega,z_R^{(2)}\rangle\right|
                  \le C_\eta R^{-5/9+\eta}g(1/R) .
 \quad}                                                            \tag{2}
$$
所以若沿一列有 $g(1/R)\le C R^{5/9-\zeta}$，某个固定 $\zeta>0$，就可在该列使此差绝对趋零。不预设常数磁维数。现有 $\beta<3/4$ 尚未给出这个更小的上盖。下文另给允许以输出测试付余量的版本。

## 对角处保留真实磁幂

先将[角带稿 (1)][diagonal]右端的速度换成
$$
                         C \tau^{3/4} K_X(\sqrt\tau) .               \tag{3}
$$
$\tau$ 表该稿的 $\epsilon$，是真实纵坐标的偏移。对固定严格类空单位磁对，角带稿 (2) 的 $\sqrt u$ 增益在对任一端作一次位置导数后仍成立，$u$ 表横动量半宽。确实在 $H\le\rho\le1$ 上，原中心化对的范数为 $O(\rho^{2\alpha})$，任一固定阶位置导数在稍大同类紧集上一致有界。以步长 $\rho^{2\alpha/n}$ 作 $n$ 点差分，首导数的范数便至多 $C_n\rho^{2\alpha(1-1/n)}$。取 $n$ 使指数大于一。对推进后的一次导数波仍有同样的界，沿实推进参数再微分一次只需一致有界。代入角带稿 (3) 后的一维 Sobolev 证明，$\rho$ 的小端平方和由指数严格大于一支付。$\rho\ge1$ 只增加固定多项式次数。中心化始终连同常数项一起微分。

相对横距 $l$ 在 $\sqrt\tau\le l\le1$ 时，固定按 $l$ 换长度单位，并按角带稿 (6) 纵推。两枚归一磁点的相对纵坐标沿路径只改动 $O(\tau/l^2)$，横频衰减测试在新单位只需宽 $O(l)$ 和各二幂尾。两侧共用同一幅度 $g(l)^2$。因此带着横频测试的差可用
$$
                           C\tau l^{-3/2} K_X(l)
$$
上盖，常数含应力波所需能量阶数。该稿末节中应力端的阶跃梯度固定，不随 $\tau$ 改动。在 $0<l<\sqrt\tau$ 以原来的单项估计，用 $C r^{1/2} K_X(r)$，其中 $r$ 分别为 $l$ 或 $\asymp\sqrt\tau$。积分时小端只需 $3/2-2\beta>0$，大端从 $\sqrt\tau$ 起按二幂段用滑动下幂。$l\ge1$ 的固定余段付 $O(\tau)$。相加即为 (3)。固定支撑上所需测试半范数的阶数仍有限。

## 外环的质量

对热向量 $j^{\rm heat}_R=J[e^{-N^2/R^2}]$，任意 $\sigma>0$，有
$$
   \|\mu\{1\le |x|\le2\}^{1/2} j_R^{\rm heat}\|
        \le C_\sigma g(1/R) R^{-7/4+\sigma}.                        \tag{4}
$$
具体地，在[热波稿 (5)][gain]中按 (3) 将右端换为
$C B^{-3/4}K_X(B^{-1/2})\|\psi\|_{C^m}^2$。同页的消矩解平均直接给出在 $s=1,b=B$ 的范数上盖 $C_\sigma B^{-7/8+\sigma/2}g(B^{-1/2})$。为核对，解平均步长 $B^{-v}$ 损失固定幂 $B^{(m+3/2)v}$，先令 $v$ 充分小，再增大消矩数。余量所需的各固定阶导数仅付 $C_n B^{(\beta-1/2)/2}$，因此可取余量任意小。去掉外部横频热因子时费用为 $C B^{-1} \|J[e^{-N^2/(2B)}]\|\le C B^{-5/4}g(B^{-1/2})$，直接由单磁质量上盖 $\rho_X([0,T])\le C g(1/T)^2/T$。取 $2B=R^2$，常数倍率用滑动幂。最后取横窗支在零点附近，非负通量窗覆盖所需外环的各小平移，得 (4)。

对 $\ell\ge1/R$ 用单位 $\ell$ 和相应的归一切线，(4) 给
$$
 \left\|\mu\{\ell\le|x|\le2\ell\}^{1/2}j_R^{\rm heat}\right\|
      \le C_\sigma m_R (R\ell)^{-5/4+\sigma}.
                                                                    \tag{5}
$$
这里磁波变回原单位的因子是 $\sqrt\ell\,g(\ell)$，归一切线上的磁因子为 $g(1/R)/g(\ell)$。在 $R\ell$ 有固定上盖时直接用普通范数。此式对 $j_R$ 也成立。确实用[实核 (4) 之前](real.md)的 Laplace 权，在 $s\le (R\ell)^2$ 处代入 $R/\sqrt s$，$m_{R/\sqrt s}/m_R$ 至多为 $C(s^{-(\beta-1/2)/2}+s^{-(\alpha-1/2)/2})$。乘 $s^{(5/4-\sigma)/2}$ 后在零端可积。大端有指数尾，$s>(R\ell)^2$ 处按普通范数即可。

## 换回二次项

在内部交换谱上记
$$
        T_K=\int x^2\min(1,K^2 x^2)\,\mu(dx).
$$
由 (5) 的平方逐段求和，
$$
                  \|T_K^{1/2}j_R\|
                       \le C_\sigma R^{-1} m_R (K/R)^{1/4-\sigma}
                              \qquad(0<\sigma<1/4).                 \tag{6}
$$
在 $|x|\le1/R$ 直接用 $x^2\min(1,K^2x^2)\le K^2/R^4$。余段的开方代价为 $C m_R R^{-1}(R\ell)^{-1/4+\sigma}\min(1,K\ell)$，在 $K\ell\asymp1$ 处最大，两边均可和。

对 $A\ge1$ 和任一固定 $n$，另有
$$
              \|\mathbf1_{\Lambda>A/R}\Lambda^2 j_R\|
                              \le C_n R^{-2}m_R A^{-n} .            \tag{7}
$$
按[单磁余弦支撑 (2)][scalar]将热 Gaussian 的长度原像按半径 $1/R$ 及二幂环分割。第 $l$ 环的余弦反变换由 $C_p e^{-c4^l}(1+N/R)^{-p}$ 上盖，长度至多 $C 2^l/R$。质量二次范数所费为 $C m_R$ 乘上述指数因子。对 $2^l\gtrsim A$ 求和得到热版本，随后同样对 $s$ 的 Laplace 权积分，因 $s\to\infty$ 快降而可任意增幂。此证明还给出 (7) 去掉谱投影并删去 $A^{-n}$ 的版本。

Taylor 不等式给出
$$
        0\le \tfrac12\Lambda^2-K^{-2}(1-\mu(\cos Kx))
                                  \le C T_K\le C\Lambda^2 .
$$
在 $\Lambda\le A/R$ 由 (6) 付 $C A m_R(K/R)^{1/4-\sigma}$，已乘回 $R^2$。在其余部分用 (7)。取 $A=(R/K)^\sigma$，再增大 $n$，即得 (1)。

## 配平及可替代前提

[相反调制 (4)、(9)][beat]中的高转移代价可写成
$$
                C_\eta R^{1+\eta} g(1/R)/K^2 .
$$
只需在该稿 (8) 后保留实际磁因子。对纵频 $G$，$r=\sqrt G/R$，$g(r)\le Cg(1/R)\max(G^{-\beta/2},G^{-\alpha/2})$，多项式损失仍由消矩和两槽普通能量图付清。$L>c_0R$ 用原来的粗界及 $g(1/R)\gtrsim R^\alpha$。其 (2) 的真空误差 $O(R^{\beta-1/2}/K)$ 在以下选择中更小。取 $K=R^{7/9}$，将 (1) 的 $\theta$ 取到充分接近 $1/4$。两项误差的上盖正是 (2)。

也可令 $K=R^a$，$(1+\beta)/2<a<1$。若在 (2) 中的两枚测试波 $w=C_+^* C_-\Omega,C_-^* C_+\Omega$ 上有
$$
       \|\mathbf1_{\{b>0,\ \Lambda\le u\}} w\|=O(u^\lambda),
                         \qquad \lambda>(9\beta-5)/8,\quad\lambda\ge0,
                                                                    \tag{8}
$$
则可令 (2) 左边趋零并有严格幂速率。事实上将 $A$ 改成 $R^\sigma$，把 $\Lambda\le A/R$ 的一侧再付 $(A/R)^\lambda$，另一侧用 (7)。由 $\beta-1/2-\lambda<(1-\beta)/8$，可先取 $a$ 充分接近 $(1+\beta)/2$，再取 $\sigma$ 充分小。这里零长度空间为零只给 $o(1)$，尚未给出所需的幂。即便二次波对这些测试的虚部消去，也还需要控制波的极限以及接回整场的步骤。

## t16w 的半阶改进

t16w 在 23:46 PST 给出可直接加在[相反调制 (7) 后][beat]的因子 $K/R$。确实当两端 $E\le L\le c_0 R$ 时，核差在保留的 $b\le L$ 带上只读 $a\ge c_1 R^2/L$，于是另一槽只需
$$
      \|\mathbf1_{\{a\ge c_1 R^2/L\}}H_{\exp(iK y)}\mathbf1_{\{E\le L\}}\|
                      \le C(1+L)^m K/R .
$$
按该稿 (5) 前的半阶保图式与 $K\ge1$ 即得。$L>c_0 R$ 仍用任意增幂的图上盖。所以 (2) 推导中的高转移代价可减为 $C_\eta R^\eta g(1/R)/K$。取 $K=R^{3/5}$，得到
$$
 \boxed{\quad
       \left|\langle z_R^{(2)}, C_+^* C_-\Omega\rangle
                   -\langle C_-^* C_+\Omega,z_R^{(2)}\rangle\right|
                  \le C_\eta R^{-3/5+\eta}g(1/R) .
       \quad}                                                       \tag{9}
$$
在 (8) 中相应只需 $\lambda>(5\beta-3)/4$，取 $a>\beta$ 且充分接近 $\beta$。这是替代 (2)、(8) 的较强版本。$\beta<3/4$ 仍不蕴含 $\beta<3/5$。

[beat]: ../../20261211-conformal-locality/light/beat.md
[diagonal]: ../../20261211-conformal-locality/shellflux/diagonal.md
[gain]: ../../20261211-conformal-locality/shellflux/gain.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
