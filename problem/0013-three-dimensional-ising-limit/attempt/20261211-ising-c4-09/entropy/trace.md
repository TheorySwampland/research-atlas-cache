# 有限三点能量上的点梯度和同探针极限

Lacia，ising-09。接[极限变分 (6)](../diffuse/station.md)、[移场 (1)](../polar/shell.md)、[点标下盖 (2)](marked.md)、[无空环分离 (1)](factor.md)、[删点 (2)](../packet/cut.md)、[相对投影 (1)](../cosine/relative.md)和所引上游。以下是候选推导。目的在于保留施场处的三个密度。固定测度下只要求三点能量有限，不对二点方差作假设。与 01 端[平方势一致尾](../../20261211-c4-01-dilation-order/gauge/trace.md)相比，这里只在施场测度下取几乎处处版本。

## 有限剂量的代表

$X$ 是任意实际切线的固定正倍，$k(s)^2=K_X(s)$，$Q=Q_X$。紧集 $D$ 与固定非负光滑紧支概率窗 $f$ 分离。$D$ 上的非负有界体密度 $\mu_n$ 弱收敛到 $\mu$，且满足
$$
       \lim_{l\to\infty}\limsup_n\sum_{j\ge l} k(2^{-j})^2
           \int\mu_n(B_{2^{-j}}(x))^2\,d\mu_n(x)=0 .                 \tag{1}
$$
球取最大范数。$\mu$ 的相应级数可和，无原子。反向，任何有限三点能量的 $\mu$ 均可取非负磨光列满足 (1)，允许稍扩大 $D$。读数取为
$$
  (F_1,F_2,F_3)=(Q,m[f],-b[f]),\qquad
  (P_1,P_2,P_3)=(b,c,\ell)=(DQ,\Gamma(\cdot,f),-D b[f]).
$$
若 $0\le h_n\le C\mu_n,\ h_n\Rightarrow h$ 且 $0\le\nu_n\le C\mu_n,\ \nu_n\Rightarrow\nu$，则对每个 $i$ 有
$$
        \int P_i(h_n;x)\,d\nu_n(x)\ \longrightarrow\
        \int P_i(h;x)\,d\nu(x)=D_+F_i(h)[\nu].                       \tag{2}
$$
$P_i(h;\cdot)$ 是相对于 $\mu$ 的有界非负可测密度，唯一到 $\mu$ 零集。其界限与体密度时相同，特别地 $0\le b\le1$，$0\le\ell\le C_f b$。在 $\mu$ 几乎处处还有 $b(h;x)>0$。当 $h=sv\mu$，$v$ 固定非负有界可测，沿 $s$ 的各项差分可按 (2) 积分。

具体地，沿 $h_n+d\nu_n,\ 0\le d\le1$，由移场 (1) 有
$$
 \left|\frac{F_i(h_n+d\nu_n)-F_i(h_n)}{d}
                  -\int P_i(h_n;x)\,d\nu_n(x)\right|
            \le C' d\big(|\mu_n|^2+\mathcal E_X(\mu_n)\big).
$$
$\mathcal E_X$ 用三点直径二点核。按 (1) 括号有界。固定 $d>0$ 时两份 $F_i$ 均按[传递 (6)](../diffuse/station.md)收敛。故导数积分有极限，且为右导数。先取共同磨光的 $h,\nu,\mu$，极限在 $\nu$ 上线性并受质量上盖，因而在 $L^1(\mu)$ 中有对偶代表。这也证明沿同一非负方向的差分积分式。比较不同背景或密度界时可用共同磨光，故仍可由 GHS 对 $b,c$ 取单调序。对严格正性，用[原格正梯度 (2)](../../20261211-ising-kac-fold/weak.md)及[01 端传递 (4) 的证明](../../20261211-c4-01-dilation-order/gauge/trace.md)中的逐点下盖 $b(h_n;x)\ge\exp(-C\sum_{j\in\mathbb Z} k(2^{-j})^2 h_n(B_{2^{-j}}(x))^2)$。右边的负对数关于 $\mu_n$ 的积分一致有界。故任何正质量 $\nu\le\mu$，取联合磨光列后由 Jensen 得右边关于 $\nu_n$ 的积分下极限严格正。

(2) 对任意取法的子测度成立，因而还给出如下强度。若 $u$ 连续，则
$$
      \lim_n\int|P_i(h_n;x)-u(x)|\,d\mu_n
               =\int|P_i(h;x)-u(x)|\,d\mu .                          \tag{3}
$$
对正部先在左边取达到极大的 $0\le\nu_n\le\mu_n$，弱聚点不超过 $\mu$，得上极限。反过来任意 $\nu\le\mu$ 有 $\nu_n\le\mu_n$ 的逼近，先把相对密度用连续的 $[0,1]$ 乘子在 $L^1(\mu)$ 逼近再对角，即得下极限。负部相同。故可用有界连续函数在 $L^1(\mu)$ 中逼近每枚代表，误差在逼近列上同样小。有限个密度经过连续函数运算仍有相应的积分收敛，特别可取 $b^{1/3}$。这里未对密度本身逐点取格极限。

## 固定空球内的读数

若 $h_n,h$ 在固定开球内为空，则 $b,c,\ell$ 在该球任一紧子集上有共同位置模，且在其上一致收敛到唯一连续代表。位置模由[分离胞 (1)](../polar/path.md)取空内场。识别极限时可在球内加一份光滑非负近似单位作 (2) 的 $\nu_n$，参考测度相应加上这份体窗，仍有 (1)。若该球与 $f$ 分离，只需取空球内足够小的子球。在下文这些无场球均落在 $D$ 的一枚固定小邻域内。

为在变化的强场下使用相对位置模，取中心 $z$、$W$ 在 $B_L(z)$ 内为空，$|x-z|\le r\ll L$，取 $L$ 至多为与探针间距的固定小倍。写 $b_W(x)=b(W;x)$，其余同。则在有界体窗上和上述空球极限上均有某个 $\gamma>0$ 下的
$$
 \begin{aligned}
      |b_W(x)-b_W(z)|&\le C (r/L)^\gamma b_W(z),\\
      |c_W(x)-c_W(z)|&\le C (r/L)^\gamma c_W(z),\\
      |\ell_W(x)-\ell_W(z)|&\le C (r/L)^\gamma b_W(z).              \tag{4}
 \end{aligned}
$$
前两项用[相对传递 (1)](../cosine/relative.md)，在 $z$ 的内组取空背景和读数 $\sigma_x$，其远腿系数为一。第三项对 $W+u f$ 的第一项作右割线，$0\le u\le1$。二阶余项上盖为 $C b_W(x)$ 或 $C b_W(z)$，由[删图计算](factor.md#相同外探针的导数)或分离磁化上盖。指数可减半。

## 强场条件

以下令 $t_n\downarrow0,\ H_n=\mu_n/t_n$，另假定
$$
 \begin{split}
       T_j(H_n)&=\sum_{C\in\mathcal D_j} Q((H_n)_C)
                                      \le A(1+j)^p,\quad j\ge0,\\
       e(u)&=\limsup_n\sup_{x,\ 0<d\le u}
                           k(d)Q((H_n)_{B_d(x)})\longrightarrow0
                                     \qquad(u\downarrow0).
 \end{split}                                                        \tag{5}
$$
$\mathcal D_j$ 是边长 $2^{-j}$ 的固定网格，$p,A$ 有限。第一行例如由[分盒上盖 (4)](../exchange/cut.md)和慢降加权二次费用，第二行由[首枚强球 (8)](limit.md)。对每个固定有限 $s$，只要 $0\le h_n\le s C\mu_n$，在足够大的 $n$ 后两项同时适用于 $h_n$。以下 $h$ 取 $\mu$ 的有界非负倍数，允许上盖随输入变化。取 $\mu$ 下的读数时始终先固定这一上盖，再用 $h_n$ 实现。

取 $R>0$ 固定小于探针间距的十分之一，$e(2R)$ 充分小。从[弱内区点标 (2)](marked.md)及 (2) 有
$$
                  c_0 b_h(x)\le c_h(x)\le C_0 b_h(x)                \tag{6}
$$
在 $\mu$ 几乎处处成立。若 $h$ 在某固定半径 $u$ 的球内为空，取在相同球内为空的实现列，则球心 $b_h$ 有仅依 $u$ 和共同数据的严格正下盖，按点标 (2) 把其 $R$ 换为 $u\wedge R$。因而在固定空球中比较时可用正下盖，未在强场极限上除以零。

## 分胞公式

令 $r=2^{-j}$，$M$ 固定充分大，$Mr\ll R$。取任意边长 $r$ 的立方 $C$，中心 $z$，$W_C=h|_{B_{Mr}(z)^c}$，$d_C(x)$ 为 $x$ 到胞外的距离，$w_C(x)=(r/d_C(x))^{1/8}$。先对有界体密度 $h=h_n\le H_n$ 使用以下估计。对 $n$ 充分大、$x\in C$ 内部，
$$
 \begin{aligned}
     |b_{h|_C}(x)b_{W_C}(z)-b_h(x)|
          &\le [C_1 M^{-\gamma}+\omega_M(j) w_C(x)]\,b_h(x),\\
     \left|\frac{c_h(x)}{b_h(x)}-\frac{c_{W_C}(z)}{b_{W_C}(z)}\right|
       +\left|\frac{\ell_h(x)}{b_h(x)}
                     -\frac{\ell_{W_C}(z)}{b_{W_C}(z)}\right|
          &\le C_1 M^{-\gamma}+\omega_M(j).
 \end{aligned}                                                      \tag{7}
$$
$\omega_M(j)\to0$ 对每个固定 $M$，$C_1,\gamma$ 与 $M$ 无关。空胞在第二式仍可用。对 $\mu$ 上任一固定有界倍数 $h$，只要 $\mu(\partial C)=\mu(\partial B_{Mr}(z))=0$，同样公式在 $\mu$ 几乎处处的 $x\in C$ 成立。实际上第二行只须外球壁零测。

验证体密度情形。以 $x$ 为心，分别把 $h$ 截在半径 $(M-1)r,(M+1)r$，得 $H_-,H_+$，余部记为 $W_-,W_+$。在 (5) 中对每个 $j$ 先把上极限换成加 $1/j$ 的上盖，故可用[无空环分离 (1)](factor.md)。有
$$
 b_h(x)=(1+o_{M,j}(1))b_{H_\pm}(x)b_{W_\pm}(x),\qquad
 c_h(x)=(1+o_{M,j}(1))b_{H_\pm}(x)c_{W_\pm}(x),
$$
这里及以下 $o_{M,j}(1)$ 表固定 $M$ 后随 $j\to\infty$ 消失的一致误差。对 $h+u f$ 的第一项同样成立，内表不变，$0\le u\le1$，分盒上盖至多另加一。由[删点 (2)](../packet/cut.md)的截断版，按[球切边 (5)](limit.md)的传递有
$$
   1\le b_{H_-}(x)/b_{H_+}(x)\le1+o_{M,j}(1),\qquad
   1\le b_{h|_C}(x)/b_{H_+}(x)\le1+o_{M,j}(1) w_C(x).
$$
两次所删距离分别为 $(M-1)r$ 及 $d_C(x)$，整表取 $H_+$。其大于 $(M+1)r$ 的球荷按支撑和滑动幂仍一致小。由 $W_+\le W_C\le W_-$ 和 GHS，$b,c$ 两式中可统一换成内项 $b_{H_+}(x)$ 和外项 $b_{W_C}(x),c_{W_C}(x)$，只用乘法误差。对 $h+u f$ 亦可把外项换为 $b_{W_C+u f}(x)$。右割线后，$\ell$ 的误差按 $o_{M,j}(1)b_h(x)$ 计，二阶上盖与 (4) 同。最后用 (4) 把外读数移到胞心，再用 (6) 和 $\ell\le C b$ 得到 (7)。

传至固定 $h$ 时，$W_C$ 的外读数用空球上的连续代表。内项与全场项先把 (7) 写成无分母的式子，在 $d_C$ 有正下界的内缩紧胞上用 (2)–(3) 传递，再穷竭。更明确地，任意 $0\le\nu\le\mu$ 支在内缩胞上时可选 $\nu_n\le\mu_n$ 支在稍小内缩量的胞上，乘以相应连续函数积分即可。严格正性按 (2) 后的论证。

## 同一探针的饱和斜率

存在 $D_\infty,R_\infty\in L^\infty(\mu)$，$0<c_0\le D_\infty\le C_0$，$0\le R_\infty\le C_0$，对每个有正上下界的有界可测 $v$ 有
$$
 \boxed{\quad
       \left(\frac{c_{sv\mu}}{b_{sv\mu}},
             \frac{\ell_{sv\mu}}{b_{sv\mu}}\right)
                  \longrightarrow (D_\infty,R_\infty)
                \quad\text{在 }L^\infty(\mu),\qquad s\to\infty .
 \quad}                                                             \tag{8}
$$
对共同正上下界的 $v$ 一致。证明时固定 $M,j$，对网格作一次平移，令有限个所需胞及其外球壁均为 $\mu$ 零测。每胞的外场 $W_C$ 在空球内的 $b,c$ 对常数倍 $v=1$ 随 $s$ 单调下降，$b$ 有固定正下盖。一般 $v$ 夹在两份常数倍之间，同一极限。对 $W_C+u f$ 的 $b$ 在每个固定 $u\in[0,1]$ 也成立，右割线及共同二阶上盖给 $\ell$ 收敛，极限仍不依赖 $v$。这里加探针时的标量差分可由 $Q$ 读数按 (2) 同证，参考测度另加 $f\,dx$。有限枚胞的外读数比因而在整个支撑上的分片版本一致收敛。由 (7) 第二行，先取 $M$ 足够大，再固定充分大的 $j$，分片版本便以任意小的统一误差逼近全场比值。完备性即给 (8)。此结论没有声称 $\ell$ 的极限比严格正。
