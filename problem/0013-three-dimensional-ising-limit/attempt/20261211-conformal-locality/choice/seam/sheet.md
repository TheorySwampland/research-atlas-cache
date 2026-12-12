# 完整格上单张键片的热扰动

沿用[近短键稿](charge.md)记号。在直径 $C_0r$ 内取一批最近邻键 $E_r$，每个半径 $1\le s\le r$ 的盒内至多 $C_0s^2$ 枚。允许权 $|u_e|\le1$。记
$$
       S=\sum_{e\in E_r}u_e\varepsilon_e,\qquad
       \mathcal D_r=r^2p_r,\qquad
       W(z)=\frac{e^{zS/\mathcal D_r}}{E e^{zS/\mathcal D_r}}.
$$
取离这批键至少 $c_0r$ 的任意一组自旋记录 $\mathcal A$，可含无限个站。存在 $a>0$ 使
$$
   \boxed{\quad
      E[W(z)\mid\mathcal A]\text{ 在 }|z|<a\text{ 解析},\qquad
                \|E[W(z)\mid\mathcal A]-1\|_\infty\le C |z|.
          \quad}                                                     \tag{1}
$$
结论不控制 $W$ 自己的二次范数。$\mathcal D_r$ 由[热臂全宽下界](../../../20261211-tangent-uniqueness/scale/boundary.md)满足
$$
   \frac{\mathcal D_s}{\mathcal D_r}\le C(s/r)^{\eta},\qquad
              \frac{p_s}{p_r}\le C(r/s)^d,\qquad d=2-\eta<2.       \tag{2}
$$

## 在二维支集上作累积量扣除

这是对[热级数估计 (4)–(9)](../../../20261211-tangent-uniqueness/scale/thermal-series.md)的变动。选定整数 $m$ 使 $d(1+1/m)<2$。令
$$
   L(z)=\sum_{k=1}^m\frac{z^k}{k!}\kappa_k(S/\mathcal D_r).
$$
证明归一化前的条件均值 $E[e^{zS/\mathcal D_r-L(z)}\mid\mathcal A]$ 在小圆盘为 $1+O(|z|)$，再除以无条件版本。只用纯热标签，允许重复。沿热级数稿的 (4) 定义 $H_A$，将收缩组大小改成 $2$ 至 $m$。固定大小至多 $m$ 的组，所有局部累积量仍在完整无限格上计算，$E H_A=0$ 对非空的这些组成立。其 (5) 前两项的有限归纳原样适用，阈值个数从固定的十个点对改成 $\binom m2$。小组在直径 $s$ 处由相隔充分远的子组作条件平均，跨收缩块各付 $C p_s$ 乘其树权。剩下的非空子组各付同样的附加因子，补齐树后还留有一枚 $p_s$。若从 $s$ 传到 $l\gg s$，中心化偶传递再给 $Cp_l/p_s$。

取 $n$ 枚标签，$R_i$ 为第 $i$ 枚至其第 $m+1$ 个近邻的距离，计入自身，距离均加一。截在 $r$ 以内，标签不足时取 $r$。按上述稿的 (6)，
$$
 |E[H_A\mid\mathcal A]|\le C^n
        \sum_{\mathcal F}\prod_{ij\in\mathcal F}p_{1+|x_i-x_j|_\infty}
                         \prod_{i\text{ 为根}}p_{R_i} .             \tag{3}
$$
森林中每棵树至多 $m$ 个点。补充两处细节。按点距小于 $\delta\min(R_i,R_j)$ 的关系分组，$\delta$ 取足够小，连通的 $m+1$ 枚会落在首枚的 $R_i$ 内，矛盾。分组后再作固定次空档细分，所有条件小盒均可取半径为 $R_i$ 的充分小固定倍数，保证不碰已给记录。若 $R_i$ 有界则在上界中直接支付常数。固定跨组收缩块时，每块直径至少为其任一标签 $R_i$ 的固定倍数，故额外的 $p$ 因子可分配给树根。剩余组归并为相应 $H$ 在各自小盒中条件平均。这些估计对小盒外的每个图样成立，所以 (3) 仍可条件于 $\mathcal A$。

令 $b=r n^{-1/2}$，固定森林，将根与子按父在先的次序排列。以 $D_i$ 表至先前各点的最小距离加一。对 $t<b$，满足 $R_i\le t$ 而 $D_i>3t$ 的各根相距超过 $3t$，每一枚在 $t$ 内有至少 $m$ 枚后标，且不同根用到的后标不交。对 $dt/t$ 积分，正如热级数稿 (7)，
$$
    \prod_{i\text{ 为根}}\max(1,b/R_i)^d
       \le C^n\prod_{i\text{ 为根}}\max(1,b/D_i)^d
                    \prod_i\max(1,b/D_i)^{d/m}.
$$
若有 $k$ 枚根，提取 $p_r^n$ 后由 (2) 另付 $C^n n^{dk/2}$。对每个位置以 $r^{-2}$ 乘计数测度反向积分。在余下的先前位置固定时，$D_i\le bv$ 的可用点质量至多 $C v^2$，$0<v\le1$。若 $i$ 不是根，将父边权 $\max(1,r/(1+|x_i-x_{\rm par}|))^d$ 计入测度，任意这样大小的点集的权质量至多 $C v^{2-d}$，按距父点 $rv$ 内外分开求和即可。故根与非根分别由 $d+d/m<2$ 和 $d/m<2-d$ 保证可积，统一常数与 $n$ 无关。

森林总数至多 $C^n n!/k!$，因为各有根树大小固定有界。由 $n\le mk$ 及 $d/2<1$ 得 $n^{dk/2}/k!\le C^n$。最终
$$
              \sum_{(e_1,\dots,e_n)\in E_r^n}
              \|E[H_A\mid\mathcal A]\|_\infty
                           \le C^n n!\,\mathcal D_r^n .
$$
带编号标签的组合公式恰给所需级数的各阶导数，故 (1) 成立。

## 处于磁插入外侧的平面环

现在取 $E_r$ 为底端在 $\{x_3=0,\ r\le |x|_\infty\le 2r\}$、方向向上的跨面键，$u_e=1$。有
$$
             A_r(z):=\ell(\sigma_0 W(z))
                  =1+c_r z+O(z^2),\qquad 0<c_*\le c_r\le C_* .     \tag{4}
$$
$O(z^2)$ 和解析圆盘均与 $r$ 无关，$r$ 取充分大。

取两张格面 $\Sigma_-,\Sigma_+$，半径分别为 $\lfloor r/2\rfloor$ 与 $4r$。令
$$
    M=E[\sigma_0\mid\Sigma_-],\qquad
    N=\lim_{|y|\to\infty} E[\sigma_y\mid\Sigma_+]/G(0,y).
$$
$\|M\|_\infty\le Cg_r$，$\|N\|_\infty\le C/g_r$，后者来自有号磁投影。先取固定 $r$，对每个外面图样取极限即可。于是
$$
                    A_r(z)=E[MN\,E(W(z)\mid\Sigma_-,\Sigma_+)] .
$$
这是两次最近邻分隔。由 (1) 可在小圆盘用 Cauchy 展开。常数项由 $\ell(\sigma_0)=1$，一阶项为
$$
          c_r=\mathcal D_r^{-1}\sum_{e\in E_r}
                             \ell(\sigma_0(\varepsilon_e-E\varepsilon_e)).
$$
用[近短键稿 (1)](charge.md) 和 $|E_r|\asymp r^2$ 即得两侧界。特别地，足够小的同一 $a_0>0$ 和某个 $\delta>0$ 对所有大 $r$ 给出 $A_r(-a_0)\le1-\delta$，$A_r(a_0)\ge1+\delta$。可以要求 $\delta<1/10$，且两数均在 $[1/2,2]$ 内。
