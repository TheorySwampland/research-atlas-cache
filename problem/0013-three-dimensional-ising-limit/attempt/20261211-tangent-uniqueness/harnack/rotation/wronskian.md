# 实半径磁源的两槽径向通量

Lacia，t16v。候选推导。使用 07 [实半径 (1)–(3)][orbit]、[实复矩 (1)–(3)][moment]、[离开原点的型方程][arrival]、10 [高频源 (1)–(3)][source]及本端[高斯窗 (1)–(2)][window]的候选前提。下文的径向变量 $p$ 是水平动量模。先给每个实半径的恒等式，再让实半径和水平动量同时长大。对固定实际切线工作，误差常数可对实际切线一致取。

## 记号

记 $U_r=(C+r^2 A)^{-1}\Lambda_\infty$，$A=D^*D$ 为物理能量，$C=D^*|y|^2D$。在标记位置平移回零点的 Fourier 标架中，$\Phi_r(p)=\Phi_{U_r}(p)$ 是 $D U_r$ 的向量，角变量 $\varphi$ 及标记内变量都放在内积中。取内积右线性，
$$
 \begin{aligned}
   \|DU_r\|^2&=\int_0^\infty p\|\Phi_r(p)\|^2dp,\qquad
     W_r(p)=\sqrt{2/\pi}\,K_0(rp),\qquad g_r=\Phi_r/W_r,\\
   G_{rs}&=\langle g_r,g_s\rangle,\qquad
        H_{rs}=\langle \partial_p g_r,g_s\rangle,\qquad
        w_r=pW_r^2,\\
   D_{rs}(p)&=\langle\partial_p g_r,\partial_p g_s\rangle
              +p^{-2}\langle\partial_\varphi g_r,\partial_\varphi g_s\rangle .
 \end{aligned}
$$
$G_{rr}=m_X(r,p)$ 正是[高斯窗稿][window]读取的密度。$D_{rs}$ 是一份矩阵值密度，和物理梯度 $D$ 区分。角导数在固定标记标架内取。$G,D$ 对任意有限组半径半正定，不需要 $H$ 是 Hermitian 矩阵。

## 单侧通量

在正半轴，每个 $H_{rs}$ 有局部绝对连续版本，满足
$$
 \boxed{\qquad
         (w_r H_{rs})'=w_r D_{rs},\qquad
         -H_{rs}(p)=\int_p^\infty
                         \frac{w_r(q)}{w_r(p)}D_{rs}(q)dq .
       \qquad}                                                      \tag{1}
$$
第二份波不要求同一半径，对不同半径也没有额外的混合源项。因 $G'_{rs}=H_{rs}+\overline{H_{sr}}$，这也给两侧求和及相减的式子。

确实，对任意紧正动量环，可用 $\Phi_s$ 乘光滑紧支径向标量作 $\Phi_r$ 方程的测试。按 [07 磁环逼近][arrival]，两枚实半径的 $\Phi$ 在该环有 $H^1$ 强逼近，$C+r^2 A$ 的源项在此趋零。也可按[实复矩 (1) 后][moment]先取高通再测试。取实 $\chi\in C_c^\infty(0,\infty)$，用 $\chi W_r g_s$ 作第二槽，得
$$
  \int_0^\infty p\left\{
   \langle\partial_p(W_r g_r),\partial_p(\chi W_r g_s)\rangle
  +\chi p^{-2}W_r^2\langle\partial_\varphi g_r,\partial_\varphi g_s\rangle
  +r^2\chi W_r^2G_{rs}\right\}dp=0 .
$$
由 $(pW_r')'=r^2pW_r$，展开后全部含 $W_r'$ 的项连同零阶项积分为零，留下 $\int w_r(\chi'H_{rs}+\chi D_{rs})=0$。得 (1) 首式。

说明无穷端。由 [10 高频源 (2)][source] 及[高斯窗稿的换元][window]，
$$
  0\le G_{rr}(p)\le C N_X(r),\qquad
     N_X(r)=1/(rK_X(r))\le C r^\theta,\qquad
               \theta=2\beta-1<1/2
                         \quad (rp\ge3,\ r\ge1).
$$
对固定 $0<r<1$ 同样有 $C N_X(r)$ 上盖，不要求最后一份幂。对角的 (1) 次式取实部已由 [10 径向通量 (3)][flux] 给出。交换非负积分次序并在 $q$ 之前保留宽 $1/r$ 的区间，得
$$
        \int_{p_0}^\infty D_{rr}(q)dq\le C r N_X(r)
                                   \qquad (rp_0\ge4).               \tag{2}
$$
因为 $q-1/r\le p\le q$ 时 $w_r(q)/w_r(p)$ 有一致正下盖。故在任意正端外 $D_{rs}$ 绝对可积，$H_{rs}$ 平方可积。$w_r H_{rs}$ 在无穷有极限，因 $w_r$ 指数下降，该极限只能为零。证明 (1)，特别 $H_{rr}$ 为实，无须另外选实结构。

由 (1) 及 $w_r(q)/w_r(p)\le C e^{-2r(q-p)}$，$q\ge p,\ rp\ge4$，有
$$
 \boxed{\quad
    \int_{p_0}^{\infty}|H_{rs}(p)|dp
           \le C \sqrt{s/r}\sqrt{N_X(r)N_X(s)}
                       \qquad (\min(r,s)p_0\ge4).
       \quad}                                                       \tag{3}
$$
先积 $p$，再对 $q$ 用 (2) 和矩阵正性。特别每个 $G_{rs}$ 都有无穷端极限，未断言其为零。对角通量上盖给出的直接 Cauchy 只有 $H_{rs}$ 的二次范数，上式还控制了两腿各自的总变差费用。

## 同步放大和矩阵单调

取 $a$ 大，$t,u$ 在任一固定正紧段，$x\ge x_0>0$。令
$$
     r=a/t,\qquad s=a/u,\qquad p=ax,\qquad
     G^a_{tu}(x)=G_{rs}(p),\quad
     H^a_{tu}(x)=a H_{rs}(p),\quad D^a_{tu}(x)=D_{rs}(p).
$$
则 $G^a$ 一致为 $O(a^\theta)$，$H^a,D^a$ 在 $[x_0,\infty)$ 的一次范数均为 $O(a^\theta)$。对任一紧支于 $x>x_0$ 的光滑测试 $\chi$，有
$$
 \boxed{\begin{aligned}
    \left|\int\chi\left(H^a_{tu}+\frac t2 D^a_{tu}\right)dx\right|
                       &\le C a^{\theta-2}\|\chi\|_{C^1},\\
    \left|\int\chi\left(
        \frac{\partial_x G^a_{tu}}{t+u}+\frac12 D^a_{tu}\right)dx\right|
                       &\le C a^{\theta-2}\|\chi\|_{C^1}.
 \end{aligned}}                                                     \tag{4}
$$
特别单独的第一腿给 $\tfrac t{t+u}\partial_xG^a_{tu}$，与该腿减去第二腿所得到的 Wronskian 有相同的误差控制。这是带绝对误差的式子，允许 $G^a$ 本身发散。

证明第一行。由 (1)，
$$
       \partial_x H^a_{tu}+b_t(x)H^a_{tu}=a^2 D^a_{tu},\qquad
       b_t=\partial_x\log w_{a/t}(ax)=-2a^2/t+O(a^{-2}x^{-2}).
                                                                    \tag{5}
$$
最后一个上盖由 $e^z\sqrt{2z/\pi}\,K_0(z)=1+O(1/z)$ 且导数 $O(z^{-2})$。例如在 $K_0(z)=\int_0^\infty e^{-z\cosh v}dv$ 中换 $l=2\sqrt z\sinh(v/2)$，剥出高斯后因子为 $(1+l^2/(4z))^{-1/2}$。将导数转到 $\chi$，用 (3) 即得。再加第二腿得 (4) 次行。

有一份精确单调的近似矩阵。定义
$$
 \begin{aligned}
   B^a_{tu}(x)
       &=\frac{G^a_{tu}(\infty)}{t+u}
                                      +\frac12\int_x^\infty D^a_{tu}(y)dy,\\
   c^a_t(x)&=w_{a/t}(ax)\int_0^x\frac{dy}{w_{a/t}(ay)}.
 \end{aligned}
$$
任一有限张 $t$ 表上，$B^a(x)$ 半正定，随 $x$ 按矩阵序非增。前者由 $1/(t+u)=\int_0^\infty e^{-vt}e^{-vu}dv$ 及 $D^a\ge0$ 得出。并且
$$
 \boxed{\begin{aligned}
   \sup_{x\ge x_0}
   \left|B^a_{tu}(x)-
     \frac{G^a_{tu}(x)-c^a_t(x)H^a_{tu}(x)
                   -c^a_u(x)\overline{H^a_{ut}(x)}}{t+u}\right|
                             &\le C a^{\theta-4},\\
   \int_{x_0}^{x_1}\left|B^a_{tu}(x)-\frac{G^a_{tu}(x)}{t+u}\right|dx
                             &\le C_{x_1}a^{\theta-2}.
 \end{aligned}}                                                     \tag{6}
$$
确实 $(c^a_t)'=1+b_t c^a_t$，所以
$$
 \partial_x\big(G^a_{tu}-c^a_t H^a_{tu}-c^a_u\overline{H^a_{ut}}\big)
                     =-a^2(c^a_t+c^a_u)D^a_{tu}.
$$
$1/w_r$ 在零端可积，因为 $K_0(z)\asymp 1+|\log z|$ 于 $0<z\le1$，由积分表示即得。在 $x\ge x_0$ 上，
$$
                 c^a_t(x)=t/(2a^2)+O_{x_0}(a^{-6}).
$$
具体将 $c^a_t$ 积分限在 $x/2\le y\le x$，更远部分由 Bessel 两端上盖为指数小。在此区间用 (5) 积分，指数为 $-2a^2(x-y)/t+O_{x_0}(a^{-2}(x-y))$，再对 $y$ 积分。由 (1) 和 (2) 知 $H^a_{tu}$ 在无穷趋零。故从无穷端积回并用 $D^a$ 的一次上盖即得 (6) 首行，次行再用 (3)。

此结论允许在 $x$ 上以宽 $1/a$ 的同一光滑概率窗磨光。此时在正紧段内，$G^a_{tu}/(t+u)$ 与一份半正定非增矩阵的误差为 $O(a^{\theta-1})$，只需把 (6) 次行乘窗的上确界。亦可用高斯窗，先从更大正紧段截断再归一。给定有限表 $t_j$、复数 $z_j$，在这一共同磨光中，任意两个中心 $x_2>x_1$ 满足
$$
   \sum_{j,k}\overline z_j z_k
     \frac{G^a_{t_jt_k}(x_2)-G^a_{t_jt_k}(x_1)}
                                 {t_j+t_k}
          \le C a^{\theta-1}\left(\sum_j |z_j|\right)^2,
$$
其中 $G^a$ 按刚才的磨光读。两次移动都在同一切线。半径各不相同，窗宽不随表的标签改变。

**边界。** (6) 控制的矩阵含有 $1/(t+u)$ 权。未证明去掉该权后的矩阵单调，也未证明各个固定半径的 $m_X(r,p)$ 在宽一的物理动量段内振幅趋零。已核对实半径间的型测试、无穷端积分及 Bessel 余项，未复核长链的原格前件。

[orbit]: ../../../20261211-ising-c4-07-radial-comparison/exterior/orbit.md
[moment]: ../../../20261211-ising-c4-07-radial-comparison/exterior/moment.md
[arrival]: ../../../20261211-ising-c4-07-radial-comparison/exterior/arrival.md#穿过原点之外的型方程
[source]: ../../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[flux]: ../../../20261211-ising-c4-10-replica-coupling/orbit/envelope.md#非负三项
[window]: ../../shell/stationary/source-window.md
