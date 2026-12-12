# 小相位条件化的全多圆盘与系数绝对和

本端 ising-09，Lacia。候选推导。续本端[整盘条件导数](../projection/disk.md)，沿用该稿的有限图及[双流公式][delete]、[复鞅差扇形][martingale]、[方向导数][direction]。由删域公式对系数阶数归纳，去掉半径的一半损失。还可对全部有序图样差分别保留奇部、偶部和近于一的主项系数。

## 结论

有限零场铁磁 Ising 图 $G$，$v\ge0$ 在首根前，$P$ 为任意给定站集。写
$$
 \begin{aligned}
      A_\xi(a)&=E[e^{\sigma(a)}\mid\sigma_P=\xi]/Z_G(a),&
      \alpha&=\Phi_P(v)=\arg A_+(i v),\\
      D_i&=\partial_{v_i}\Phi_P(v),&
      U(\xi)&=\Im A_\xi(i v),\qquad
      X_i(\xi)=\Re m_i^\xi(i v),
 \end{aligned}
$$
其中 $m_i^\xi(a)$ 是给定图样再以 $a$ 倾斜的第 $i$ 站均值，钉站取 $\xi_i$。相位按零剂量提升，$\alpha$ 充分小。设 $\Delta$ 为任意有序图样 $\xi_+\ge\xi_-$ 的差，所有角和导数均取在 $v$。$U,X_i$ 非减，且 $X_i(+)=D_i$，见[方向稿][direction]。对复场 $a$ 的多元 Taylor 展开记
$$
       \|f\|_v=\sum_{\nu\ge0}|[a^\nu]f|\,v^\nu .
$$
这里 $\nu$ 为多重指标。若 $v_i=0$，先取形式导数，再用此旁值。上标 $o,e$ 代表取奇、偶总次数，$\partial_i A^o$ 是先取 $A$ 的奇部再求导，故是偶级数。则
$$
 \boxed{\begin{aligned}
    &\|A_\xi^o\|_v\le C\alpha,\qquad
                       \|A_\xi^e-1\|_v\le C\alpha^2,\\
    &\|\partial_i A_\xi^o\|_v\le C D_i,\qquad
                      \|\partial_i A_\xi^e\|_v\le C\alpha D_i .
 \end{aligned}}                                                    \tag{1}
$$
因此[整盘稿 (1)](../projection/disk.md#命题)可用整个闭多圆盘 $|a|\le v$。更细地有
$$
 \boxed{\begin{aligned}
        \|\Delta A^o\|_v &\le (1+C\alpha^2)\Delta U,\qquad
        \|\Delta A^e\|_v \le C\alpha\Delta U,\\
        \|\Delta\partial_i A^o\|_v
              &\le (1+C\alpha^2)\Delta X_i+C\alpha D_i\,\Delta U,\\
        \|\Delta\partial_i A^e\|_v
              &\le C\alpha\Delta X_i+C D_i\,\Delta U .
 \end{aligned}}                                                    \tag{2}
$$
尤其把 $\Im\Delta A(i v)$ 按奇总次数展开，全部带负号的项的模之和至多 $C\alpha^2\Delta U$。这不宣称它们逐项非负。

## 系数归纳

记 $D=G-P$，$b_j$ 是 $P$ 全正时传给 $j\in D$ 的邻键实场，$\eta^\xi$ 为实际图样的邻键实场。对 $D$ 的每个自由删域 $L$ 及 $|\eta|\le b$，记
$$
      R_L(\eta,a)=\frac{Z_L(\eta+a)}{Z_L(\eta)Z_L(a)},\qquad
      \psi_L(\eta)=\arg Z_L(\eta+i v).
$$
由[整盘稿去实条件场一节](../projection/disk.md#去掉实条件场的归一比)及[复鞅差稿 (2)][martingale]的扇形证明，$|\psi_L(\eta)|\le\alpha$，且对于 $0\le t\le1$，
$$
       |\log|R_L(\eta,i t v)||\le C\alpha^2 .
$$
直接落在 $P$ 上的角满足 $\sum_{i\in P}v_i\le\alpha$。

令 $\|\,\cdot\,\|_{v,n}$ 只保留总次数至 $n$，置
$$
       M_n=\sup_{L,|\eta|\le b}\|\log R_L(\eta,\cdot)\|_{v,n},
      \qquad M_0=0 .
$$
对删流分量 $K$，记 $B=L-K$。双流公式中的平方比精确等于
$$
  \left(\frac{Z_B(\eta+a)}{Z_L(\eta+a)}\right)^2
     =\left(\frac{Z_B(\eta)}{Z_L(\eta)}\right)^2
      \left(\frac{Z_B(a)}{Z_L(a)}\right)^2
      \exp\big(2\log R_B(\eta,a)-2\log R_L(\eta,a)\big).
                                                                    \tag{3}
$$
中间因子为偶级数，其在 $t v$ 的系数绝对和**恰为** $(Z_B(i t v)/Z_L(i t v))^2$，因为代入纯虚后系数非负且在首根前绝对收敛。末因子的 $n-1$ 阶截断范数至多 $e^{4M_{n-1}}$。实际在 $i t v$ 评价时，整项相位绝对值至多 $4\alpha$，末因子的模至少为 $e^{-C\alpha^2}$。故逐项和满足
$$
 \big\|\Gamma^L_{jk}(\eta+\cdot)\big\|_{tv,n-1}
       \le (1+C\alpha^2)e^{4M_{n-1}}
                              \Re\Gamma^L_{jk}(\eta+i t v).
$$
另一方面
$$
     \partial_{\eta_j}\log R_L(\eta,a)
         =\sum_k a_k\int_0^1\Gamma^L_{jk}(\eta+t a)\,dt .
$$
右边有显式一枚 $a_k$，故
$$
    \|\partial_{\eta_j}\log R_L(\eta,\cdot)\|_{v,n}
       \le (1+C\alpha^2)e^{4M_{n-1}}\,\partial_{\eta_j}\psi_L(\eta).
                                                                    \tag{4}
$$
沿 $0,\eta\wedge0,\eta$ 两段积分，相位总变差至多 $3\alpha$，得到
$$
                     M_n\le 3\alpha(1+C\alpha^2)e^{4M_{n-1}} .
$$
取 $\alpha$ 足够小，归纳得 $M_n\le 6\alpha$。送 $n\to\infty$，全级数的绝对和至多 $6\alpha$。此处对数先用零点附近的形式级数，不预设在闭多圆盘上有统一解析邻域。

## 奇偶分开

由 (3)，因末因子距一的范数为 $O(\alpha)$，双流协方差的奇次部分在 $tv$ 的范数至多 $C\alpha\,\Re\Gamma^L_{jk}(\eta+i t v)$。代入 (4) 前的积分式，得 $\|(\log R_L)^e\|_v\le C\alpha^2$。再回到 (3) 时，末因子的偶部距一在范数中至多 $C\alpha^2$，因为一次项只取对数偶部，二次以上用绝对和即可。于是有
$$
 \begin{aligned}
     \|(\Gamma^L_{jk}(\eta+\cdot))^e\|_{tv}
                   &\le (1+C\alpha^2)\Re\Gamma^L_{jk}(\eta+i t v),\\
     \|(\Gamma^L_{jk}(\eta+\cdot))^o\|_{tv}
                   &\le C\alpha\,\Re\Gamma^L_{jk}(\eta+i t v).
 \end{aligned}                                                     \tag{5}
$$
各导数若为零，两边仍成立。由同一积分式以及 (5)，(4) 左边的奇部、偶部可分别用 $(1+C\alpha^2)\partial_{\eta_j}\psi_L$ 和 $C\alpha\partial_{\eta_j}\psi_L$ 上盖。

## 条件消息与有序差

写 $F_\xi=\sum_{i\in P}a_i\xi_i+\log R_D(\eta^\xi,a)$。则
$$
                      A_\xi(a)=e^{F_\xi}/E_{\xi'} e^{F_{\xi'}} .
$$
$E_{\xi'}$ 在零场原图图样边际上取。$F_\xi$ 的奇、偶部范数分别为 $O(\alpha),O(\alpha^2)$，直取指数仍有相应奇部和偶部减一的上盖。由零场翻号，分母为偶级数，常数项为一，其余的范数至多 $C\alpha^2$，倒数亦然。故有 (1) 第一行。该级数与原比值在整盘一致，可先在零点附近验证，再沿射线解析延拓，在边界取连续极限。[有号管 (1)](../signed.md)确保 $Z_G(a)$ 和所有条件配分在此范围无零。

令 $\xi(t)=\xi_-+t(\xi_+-\xi_-)$，$0\le t\le1$，以同一线性式定义邻场。中间的 $F_{\xi(t)}$ 仍满足以上估计，令 $\psi(t)=\sum_{i\in P}v_i \xi_i(t)+\psi_D(\eta^{\xi(t)})$。由 (5) 后的两界和直接角非负增量，
$$
     \|(d F_{\xi(t)}/dt)^o\|_v\le(1+C\alpha^2)\psi'(t),\quad
     \|(d F_{\xi(t)}/dt)^e\|_v\le C\alpha\psi'(t).
$$
对 $e^{F_{\xi(t)}}$ 沿 $t$ 积分，分母始终用两端共用的原值，得 $\Delta A$ 两部分的范数上盖，系数分别为 $1+C\alpha^2$ 与 $C\alpha$，余因子都是 $\psi(1)-\psi(0)$。在 $a=i v$ 时，$\Im F_{\xi(t)}=\psi(t)$ 且实部为 $O(\alpha^2)$，实部沿 $t$ 的导数至多 $C\alpha\psi'(t)$。对 $\Im e^{F_{\xi(t)}}$ 求导给
$$
        (1-C\alpha^2)(\psi(1)-\psi(0))
                  \le\Delta U\le(1+C\alpha^2)(\psi(1)-\psi(0)).
$$
此处原分母也在 $1+O(\alpha^2)$ 内。故有 (2) 第一行。

## 对任意单站求导

写 $B_i^\xi=m_i^\xi-m_i$，$m_i$ 是未钉全图的复磁化。对 $i\in D$，沿有序邻场积分 (5) 中的协方差，得
$$
 \|(\Delta m_i^\xi)^e\|_v\le(1+C\alpha^2)\Delta X_i,\qquad
 \|(\Delta m_i^\xi)^o\|_v\le C\alpha\Delta X_i .
$$
$i\in P$ 时单站读数就是给定符号，该式直接成立。任意两张图样通过共同的逐站最小者比较，$|X_i|\le D_i$，故
$$
  B_i^\xi=E_{\xi'}\!\big[A_{\xi'}(m_i^\xi-m_i^{\xi'})\big],
  \qquad
     \|(B_i^\xi)^e\|_v\le C D_i,\qquad
     \|(B_i^\xi)^o\|_v\le C\alpha D_i.
$$
这些也是形式级数恒等式，故未用 $m_i$ 本身的范数上盖。用 $\partial_i A_\xi=A_\xi B_i^\xi$ 得 (1) 第二行。最后
$$
       \Delta\partial_i A
          = A_{\xi_+}\Delta m_i^\xi+(\Delta A)B_i^{\xi_-}.
$$
第一项的偶部、奇部范数分别至多 $(1+C\alpha^2)\Delta X_i$ 和 $C\alpha\Delta X_i$，第二项分别为 $C\alpha D_i\Delta U$、$C D_i\Delta U$ 的上盖。由此得 (2)。

以上结论可在原格固定有限表上自由耗尽，按每个系数传递后用非负有限部分和取上确界。与 05 端[任意壁稿](../../20261211-ising-c4-05/zero/wall.md)的几何输入合用时，若其前提成立，(1) 中的 $\alpha,D_i$ 还可分别用 $C H(P)$、$C g_{d_i(P)}DJ(v)[e_i]$ 代替。这里不要求探针角与 $P$ 分离。

[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[martingale]: ../../20261211-ising-c4-05/zero/martingale.md
[direction]: ../../20261211-ising-c4-05/zero/direction.md
