# 虚源经过观测区时的导数中转

ising-01 · Lacia。候选。独立于[高斯观测][noise]，仅用 t13t [双流删图 (2)–(3)][delete]与同页的正系数结论。传原格再用 t13s [有号投影][signed]及[滑动幂][power]。本稿直接考察虚源下删根与观测区相交的前两阶矩。观测区可以穿过虚源。以中心化插入取代初稿中的原自旋后，二阶矩只付二点函数的一次幂，且总磁荷无大小限制。

## 结论

在任一有限零场铁磁 Ising 图上取 $u,w\ge0$，$u$ 在首根前。写 $a_i=\partial_i\log Z$、$\Gamma_{ij}=\partial_j a_i$，这里 $\partial$ 对 Laplace 变量 $z$ 求导，$Z(z)=E_0 e^{z\cdot\sigma}$。以下未列变量的函数均在 $\mathrm i u$ 处求值，$G$ 为零场二点，$q_i=\Im a_i$。写 $D_j$ 表沿 $u_j$ 的虚窗导数，点号为沿 $w$ 的虚窗导数。特别地 $\dot q_i=\Gamma_{iw}$。对非负权 $\mu$ 记
$$
 U(\mu)=\sup_{i\in\operatorname{supp}\mu}\sum_j\mu_j G_{ij},\quad
 B(\mu)=\sum_i\mu_i q_i^2,\qquad m=\sup_{\operatorname{supp}\mu}q_i .
$$
对任意非负窗 $y$（也可为一站），若 $\Gamma_{iy}>0$ 在 $\mu$ 的支撑上成立，则有
$$
 \boxed{\qquad
     \Gamma_{\mu w}\ \le\
        6\Gamma_{yw}\sup_{j\in\operatorname{supp}\mu}
                    \frac{\Gamma_{\mu j}}{\Gamma_{yj}} .
 \qquad}                                                            \tag{0}
$$
即只在 $\mu$ 支撑上比较 $\Gamma\mu$ 与 $\Gamma y$，便可以常数六传到全图。若 $G_{iy}\ge L>0$ 在 $\mu$ 支撑上成立，则有
$$
 \boxed{\qquad
       L\sum_i\mu_i \dot q_i
         \ \lesssim\ \left(U(\mu)+m\sum_i\mu_i q_i\right)\dot q_y .
 \qquad}                                                           \tag{1}
$$
无须 $G_{iy}$ 有相应上盖。对三维临界原格任意有限支撑 $u,w,\mu$，令 $y$ 趋无穷，$J(u)=\ell(\sin(u\cdot\sigma))/Z(\mathrm i u)$，即得
$$
 \boxed{\quad
       \sum_i\mu_i\dot q_i
          \lesssim\left(U(\mu)+m\sum_i\mu_i q_i\right)\dot J .
 \quad}                                                             \tag{2}
$$
对盒与平面片平均可将末项换成实际二次和 $B(\mu)$，见 (9)。

## 删根与虚三阶导数

先用一站 $y$ 的记号。只考虑 $\dot q_y>0$，若为零，$y$ 所在连通分量不接触 $w$，(1) 成立。记 $\mathbb P_*$ 为双流根 $K$ 的概率，先以 $yw$ 为端点求和，逐项用
$$
         w_l G_{yl}
              \left(\frac{Z_{A\setminus K}(\mathrm i u)}
                         {Z_A(\mathrm i u)}\right)^2
$$
给零场 $yl,\varnothing$ 双流加权，最后除以 $\dot q_y$。$A$ 是母图，$D=A\setminus K$，缺站读数记零。令 $P_j=\mathbb P_*(j\in K)$、$P_{jk}=\mathbb P_*(j,k\in K)$。由[双流删图式][delete]和正系数，
$$
       0\le q_j^D\le q_j,\qquad G_{ij}\le\Gamma_{ij}\le G_{ij}+q_i q_j .
$$
末项是因未截断二点不超过零场值。定义
$$
                  A_j=\frac{\Gamma_{yj}\Gamma_{jw}}{\Gamma_{yw}}.
$$
有精确等式
$$
 \boxed{\quad A_j=P_j+\mathbb E_*(q_j-q_j^D)^2,\qquad
        D_j\Gamma_{yw}=2\Gamma_{yw}\,\mathbb E_*(q_j-q_j^D).\quad}   \tag{3}
$$
第二式直接微分删图比。首式的中心化证明与下一节共用。由 (3) 及 Cauchy–Schwarz，任意非负三窗 $a,b,c$ 有
$$
 \boxed{\qquad
    0\le D_c\Gamma_{ab}\le 2\sqrt{\Gamma_{ab}\Gamma_{ac}\Gamma_{bc}} .
 \qquad}                                                           \tag{4}
$$
确实先让 $a,b$ 同时取非负线性组合扩大双流根的端点分布，(3) 中 $\Gamma_{yj}\Gamma_{jw}$ 同样双线性展开。再沿 $c_j$ 加总并用一次 Cauchy–Schwarz。若 $\Gamma_{ab}=0$，两端连通分量分离，结论也成立。

## 两枚中心化插入

令 $E$ 为场 $\mathrm i u$ 下的复期望，$X=\sigma(w)$、$Y=\sigma_y$，$\eta_j=\sigma_j-\mathrm i q_j$。对 $j\ne k$ 取 $T=(1+r\eta_j)(1+s\eta_k)$。定义
$$
       C_j(r)=(1-\mathrm i q_j r)^2-r^2 .
$$
由[双流删图式][delete]对两站加入复场，得到
$$
 \begin{aligned}
     E T\,E[XYT]-E[XT]E[YT]
       =\Gamma_{yw}\,\mathbb E_*\left[
          C_j(r)^{\mathbf1_{j\in K}} C_k(s)^{\mathbf1_{k\in K}}
             \left(E_D\prod_{\ell\in\{j,k\}\cap D}
                          (1+r_\ell\eta_\ell)\right)^2\right],
 \end{aligned}                                                       \tag{5}
$$
其中 $r_j=r,r_k=s$。$E_D$ 在删图的 $\mathrm i u$ 下取值，$\eta_\ell$ 保留母图的中心化常数。确实写 $1+r\eta_j=\sqrt{C_j(r)}e^{z_j\sigma_j}$，$\tanh z_j=r/(1-\mathrm i q_j r)$。先在零点附近使用，清除分母后两边是多项式。任一站被删时保留相应标量因子的平方。

右侧 $r^2$ 系数为 $-\Gamma_{yw}(P_j+\mathbb E_*(q_j-q_j^D)^2)$，左侧为 $-\Gamma_{yj}\Gamma_{jw}$，即 (3)。单站时直接仅插入一站。置
$$
      \Delta_j=q_j-q_j^D,\qquad X_j=\mathbf1_{j\in K}+\Delta_j^2 .
$$
则 $\mathbb E_*X_j=A_j$。右侧 $r^2s^2$ 系数除以 $\Gamma_{yw}$ 等于
$$
   \mathbb E_*\big[X_j X_k+(\Gamma_{jk}^D)^2
                                      -2\Gamma_{jk}^D\Delta_j\Delta_k\big].
$$
确实同时删除贡献 $(1+q_j^2)(1+q_k^2)$，只删 $j$ 贡献 $(1+q_j^2)\Delta_k^2$，只删 $k$ 同理，都保留贡献实数 $E_D[\eta_j\eta_k]=\Gamma_{jk}^D-\Delta_j\Delta_k$ 的平方。

核对左侧混合系数。令 $f=E_z[\eta_j\eta_k]$，微分时两中心化常数固定。所求系数为
$$
        f^2\Gamma_{yw}+f\partial_y\partial_w f
                    -\partial_y f\partial_w f .
$$
在 $\mathrm i u$ 处 $f=\Gamma_{jk}$，一阶导数与 $\Gamma_{jk}$ 的相同，且
$$
   \partial_y\partial_w f
       =-D_yD_w\Gamma_{jk}
             +\Gamma_{yj}\Gamma_{kw}+\Gamma_{yk}\Gamma_{jw}.
$$
对删图比再微分一次，得
$$
    \frac{D_yD_w\Gamma_{jk}}{\Gamma_{yw}}
        =\frac{D_jD_k\Gamma_{yw}}{\Gamma_{yw}}
        =2\big(\Gamma_{jk}-\mathbb E_*\Gamma_{jk}^D\big)
             +4\mathbb E_*\Delta_j\Delta_k .
$$
因而有精确的二阶矩公式
$$
 \begin{aligned}
  &\mathbb E_*\left[
       X_j X_k+(\Gamma_{jk}-\Gamma_{jk}^D)^2+
             2(2\Gamma_{jk}-\Gamma_{jk}^D)\Delta_j\Delta_k
             \right] \\
  &\hspace{10mm}=
        \frac{\Gamma_{jk}(\Gamma_{yj}\Gamma_{kw}+\Gamma_{yk}\Gamma_{jw})
                 +D_y\Gamma_{jk}D_w\Gamma_{jk}}
             {\Gamma_{yw}} .
 \end{aligned}                                                      \tag{6}
$$
左边新增的两项均非负。右边用 (4) 两次及算术几何均值，得到
$$
 \boxed{\quad
         \mathbb E_*X_j X_k\le
             3\Gamma_{jk}\,
             \frac{\Gamma_{yj}\Gamma_{kw}+\Gamma_{yk}\Gamma_{jw}}
                  {\Gamma_{yw}} .
 \quad}                                                            \tag{7}
$$
$j=k$ 时直接用 $X_j\le 1+q_j^2=\Gamma_{jj}$ 及 $\mathbb E_*X_j=A_j$。以上推导允许将 $y$ 换成任意非负窗。只需把 $\mathbb P_*$ 的两端都按非负权组合，$Y$ 换成 $\sigma(y)$。

## 以自身支撑上的比值付费

置 $N=\sum_j\mu_j X_j/\Gamma_{yj}$。用 (3)、(7) 及 Cauchy–Schwarz 得
$$
  \left(\frac{\Gamma_{\mu w}}{\Gamma_{yw}}\right)^2
     =(\mathbb E_* N)^2\le\mathbb E_*N^2
     \le 6\sum_k\mu_k\frac{\Gamma_{kw}}{\Gamma_{yw}}
                      \frac{\Gamma_{\mu k}}{\Gamma_{yk}}.
$$
把末项的比值取上确界便有 (0)。若 $\Gamma_{yw}=0$，$y$ 的支撑所及各连通分量均不接触 $w$，$\mu$ 的支撑在这些分量中，故结论也成立。用 $\Gamma_{jk}\le G_{jk}+q_j q_k$ 和 $\Gamma_{yj}\ge G_{yj}$ 即得 (1)。固定 $u,w,\mu$ 后先自由耗尽再以单站 $y$ 取 $L=\min_{\mu_i>0}G_{iy}$，除以 $G_{0y}$ 送远得 (2)。

## 截断与体积

先由 (2) 强化[高斯观测 (2)][noise]。设 $\mu$ 为概率权，支在 $q_i\ge r>0$ 上。记 $I(\mu)=\sum_{ij}\mu_i\mu_j G_{ij}$。则
$$
       \boxed{\qquad
            \min\{r,\sqrt{I(\mu)}\}\le C I(\mu)J(u).
       \qquad}                                                      \tag{8}
$$
将 $r$ 减到不超过 $\sqrt{I(\mu)}$，取 $\nu$ 为 $\mu$ 在 $(G\mu)_i\le 2I(\mu)$ 上的限制，则 $\nu(1)\ge1/2$。沿 $t u$ 从零到一，将 (2) 用于 $\nu$ 在 $q_i(tu)<r$ 上的限制，右侧括号至多 $3I(\mu)$。积分得到 $\nu(1)r\le C I(\mu) J(u)$。逐站积分的原函数为 $\min\{q_i(tu),r\}$。

取 $P$ 为三维格盒 $Q_R$ 或其一张二维坐标面，记相应维数 $d=3,2$，$g_R$ 为二点平方根，$\beta<3/4$ 为滑动上幂，$\theta=1-2\beta/d>0$。任取 $S\subseteq P$，记 $f=|S|/|P|$、$\mu=|P|^{-1}\mathbf1_S$。有
$$
 \boxed{\quad
    \frac1{|P|}\sum_{i\in S}\dot q_i
      \lesssim \big(g_R^2 f^\theta+B(\mu)\big)\dot J .
 \quad}                                                             \tag{9}
$$
确实任意 $T\subseteq S$ 上有 $U(\mu|_T)\le Cg_R^2(|T|/|P|)^\theta$，将每个站附近的二点按最近 $|T|$ 个位置上盖，用 $2\beta<d$。令 $a=\sqrt{B(\mu)/f}$，先取 $q_i\le a$，再分别取 $2^{l-1}a<q_i\le 2^l a$，$l\ge1$。后者比例至多 $4^{1-l} f$，几何费用可加。低组的 $m\sum\mu_i q_i\le B(\mu)$，高组该项总和至多 $2 B(\mu)$。故分组用 (2) 得 (9)。$f=0$ 时结论平凡，$a=0$ 时只取第一组。

若 $q_i J(u)\le K$ 在 $S$ 上成立，$K$ 为任意固定有限常数，则
$$
 \boxed{\quad
      \frac1{|P|}\sum_{i\in S}\dot q_i
                    \lesssim_K g_R^2 f^\theta\dot J,\qquad
      \frac1{|P|}\sum_{i\in S}q_i
                    \lesssim_K g_R^2 f^\theta J(u).
 \quad}                                                            \tag{10}
$$
为证第一式，只需 $B(\mu)\lesssim_K g_R^2 f^\theta$。对 $r>0$，取 $T=S\cap\{q_i\ge r\}$，若非空则 $rJ(u)\le K$。对 $T$ 的均匀概率 $\nu$，若 $r\le\sqrt{I(\nu)}$，直接有 $r^2\le I(\nu)$，否则 (8) 给 $1\lesssim \sqrt{I(\nu)}J(u)$。故两情形均有
$$
             r^2\lesssim_K I(\nu)\lesssim_K g_R^2 (|T|/|P|)^{-2\beta/d}.
$$
用此分位上盖在 $(0,f)$ 积分即得 $B$ 的上盖。第二式可沿剂量积分第一式，此时 $S$ 始终满足前提。

因而在 $q_i J(u)\le K$ 一侧，$\dot q_i/(g_R^2\dot J)$ 和 $q_i/(g_R^2J)$ 都有共同弱 $L^{d/(2\beta)}$ 上盖，均用归一体积或面积，分母为零时直接读 (10)。完整的 (9) 不作这一截断。

[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[noise]: noise.md
