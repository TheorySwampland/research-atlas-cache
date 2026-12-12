# 不除热谱的两份高频测度

Lacia，ising-max-09。候选。以下沿用[共同球壳的取等前提](sphere.md#条件和结论)，使用 01 [热核 (1)–(9)](../../20261211-c4-01-dilation-order/polar/thermal.md)（4bd22e4e）、[热频率 (1)、(5)](../../20261211-c4-01-dilation-order/polar/frequency.md)、[转动 (2)、(4)–(9)](../../20261211-c4-01-dilation-order/polar/rotation.md)及[高频极限非恒定](../../20261211-c4-01-dilation-order/polar/filter.md)（82eb19d0）和所列上游候选。用其中热谱的非负性、导数与重标解析极限。**不使用**热频率稿 (3) 的正下盖，也不限制固定倍率距一的大小。

## 结论

设 $0\ne h\in C_c^\infty$ 非负且在一对 $(U,V)$ 取得同窗三次等号。记 $N_Z=-\widehat A_Z$ 于非零频率，$Z=U,V$，令 $w(r)=r^{-3}A_U(1/r)$ 于高频。低频将 $N_Z$ 光滑改为非负有界，$w$ 光滑改为严格正，$w$ 与倒数均至多多项式增长。固定充分小 $\eta>0$，令
$$
             \theta^2=w\langle r\rangle^{-\eta},\qquad
             \|u\|_\theta=\|\theta(D)u\|_2 .
$$
有以下二分。

* 若 $B_V=\lambda B_U$，则对所有常系数微分多项式 $u=P(D)h$，
$$
       \int|\lambda N_V-N_U|\,|\widehat u|^2
                                      \le C\|u\|_\theta^2 .          \tag{1}
$$
* 若 $B_V,B_U$ 不成比例，存在固定整数 $a\ge0$，使对所有 $u=P(D)(-\Delta)^a h$，
$$
       \boxed{\quad
          \int (N_V+N_U)|\widehat u|^2
                                     \le C\|u\|_\theta^2 .
       \quad}                                                       \tag{2}
$$

两种情形都得到[消去旁带 (1)](filter.md)，取 $n_V^2=w$，窗为 $h_0=(-\Delta)^a h$，第一种可取 $a=0$。因此[二次门槛 (1)](quadratic.md)在本稿取等前提下成立。这里 $h_0$ 可以变号，它仅用作产生原 $h$ 的微分窗，并未用 $h_0$ 的同窗序。

## 负阶余项

写 $S=\operatorname{supp}h$，$O=\{h>0\}$，$W_Z^g=B_Z*g$。对固定实光滑紧支 $g$，在 $S$ 邻域取一枚光滑紧支截断使 $W_Z^g$ 紧支化，仍记同一符号。对任意光滑 $u$ 支在 $S$，有
$$
       6 P_Z(g,u,\bar u)
          =\Re\langle N_Z(D)u,W_Z^g u\rangle+O_g(\|u\|_\theta^2).
 \tag{3}
$$
01 转动 (4) 是空间余核估计，证明中只用热核展开与导数上盖。按其 (5) 前的二幂求和得到的右端为
$C_m\langle\xi-\zeta\rangle^{-m}\langle\xi\rangle^{-\eta_0} w(|\xi|)$，$\eta_0>0$。这是直接求和 $s^{3+\eta_0} A_Z(s)(1+s|\xi|)^{-k}$，用 $A_Z\asymp A_U$，尚未将 $w$ 与 $N_V$ 作比较。取 $0<\eta<\min(1/4,\eta_0)$，除以 $\theta(\xi)\theta(\zeta)$ 后用两侧行积分，因滑动幂使权的比至多为 $\langle\xi-\zeta\rangle$ 的固定次幂，得 (3)。光滑低频修改及截断余项同理。

令 $b$ 是非负光滑函数，高频 $b\le C w$、$|\nabla b|\le Cw/\langle r\rangle$。若 $n^2=b+\theta^2$，则对固定光滑紧支 $a_1$，
$$
     \|[n(D),a_1]u\|_2\le C_{a_1}\|u\|_\theta .                    \tag{4}
$$
同样适用于 $n^2\ge\theta^2$ 且 $n^2$ 本身满足上述上盖和一阶导数界。确实 $|\nabla n|\le C\theta\langle r\rangle^{-1+\eta}$，用线段积分及权的多项式比值，再与 $\widehat a_1$ 的快速衰减相乘。以 $n_Z^2=N_Z+\theta^2$，(3) 的主项可换成 $\langle n_Z(D)u,W_Z^g n_Z(D)u\rangle$，增添的误差至多
$$
            C_g\|u\|_\theta\big(\|n_Z(D)u\|_2+\|u\|_\theta\big).
 \tag{5}
$$
这里及下文将 $\theta^2$ 提出时，可用 $\|\theta(D)a_1u\|_2\le C\|u\|_\theta$，仍由权比。

## 比例情形

令 $b=\lambda N_V-N_U$。先取非零实 $\rho\in C_c^\infty(O)$，令 $u=e^{ix\cdot\xi}\rho$。由同窗取等的二阶变分，$(P_V-P_U)(h,u,\bar u)\ge0$。在 (3) 中合并主项为 $b(D)$ 与 $W_U^h$，后者在 $S$ 上有正下界。把频率乘子换成中心值，误差至多 $C\theta(\xi)^2$，近处用 $|\nabla b|\le Cw/\langle r\rangle$，远处用固定窗的快速衰减。故 $b\ge-C_0\theta^2$，低频调常数。令 $n^2=b+(C_0+1)\theta^2$，仍满足 (4)。

对 $u=P(D)h$ 有 $(P_V-P_U)(h,u,\bar u)=0$，用 01 转动 (2) 证明中的二阶型零空间。按 (3)–(5) 对合并的乘子作同样交换。因 $n(D)u$ 在 $S$ 的任一固定邻域外的范数为 $O(\|u\|_\theta)$（用取一截断和 (4)），$W_U^h$ 在足够小的邻域内有正下界，得到
$$
      \|n(D)u\|_2^2\le
            C\|u\|_\theta(\|n(D)u\|_2+\|u\|_\theta).
$$
由 $|b|\le n^2+C_0\theta^2$ 即得 (1)。

## 两份测度可以有不同权

若不存在 (2) 的任何 $a,C$，可选 $u_j=P_j(D)(-\Delta)^j h$ 满足
$$
         \sum_{Z=U,V}\|n_Z(D)u_j\|_2^2=1,\qquad
                                  \|u_j\|_\theta\to0 .              \tag{6}
$$
取 $\phi_{Z,j}=n_Z(D)u_j$，每份在有界频率集内的二次质量趋零，在 $S$ 的任意固定邻域外的质量也趋零。依 01 转动 (6) 的证明取两份位置方向测度 $\rho_Z$ 于 $S\times\mathbb S^2$，总质量之和为一。这里的测度构造只涉及 $\phi_{Z,j}$ 的二次范数、逃离有界频率集及位置集中。具体以固定光滑位置乘子和固定连续方向乘子的乘积检验，方向乘子在高频处和位置乘子交换误差趋零。先取光滑方向，用频率差有界时的一阶导数界及大差频处的位置 Fourier 尾，再一致逼近。由此可取平方根证明乘积测试的正性，按球面单位分割延至全部连续测试。未断言两份测度互相绝对连续。

写 $l=x\times\omega$。对任意 $P(\omega,l)$ 满足 $P(-\omega,-l)=P(\omega,l)$ 的实多项式，以及 $g\in C_c^\infty(O)$，有
$$
        \int |P|^2 W_V^g(x)\,d\rho_V
                  =\int |P|^2 W_U^g(x)\,d\rho_U .                   \tag{7}
$$
核实所需次数和低频。对 $P$ 的 $2k$ 次单项式，按 01 转动 (8) 的构造，将 $\omega,l$ 换成 $D,x\times D$，作用于 $(-\Delta)^{-k}u_j$。因 $j\ge k$ 时已可整除，仍是欧氏运动微分窗。加总后记为 $v_j$，支在 $S$。在结果外乘固定截断，展开后最高次是位置多项式乘方向乘子作用于 $u_j$，其余项多出至少一次 $|\xi|^{-1}$。在 $|\xi|\ge1$ 这些余项乘 $n_Z$ 后由 $n_Z/\theta\le C\langle\xi\rangle^{\eta/2}$ 控制至趋零。在 $|\xi|\le1$，任一固定阶导数 $\partial^\alpha\widehat u_j$ 都由 $C_{S,\alpha}\|u_j\|_\theta$ 上盖，这由对支撑取一的截断乘平面波作对偶测试得到。又 $\widehat u_j$ 在原点消去到 $2j$ 阶，Taylor 公式支付固定的逆幂。因而 $\|v_j\|_\theta\to0$。用 (4) 将 $n_Z$ 交换到 $\phi_{Z,j}$ 所在的一侧，得到的两份测度分别是 $|P|^2\rho_Z$。最后用 01 转动 (2) 的两槽零式和 (3)、(5)，即 (7)。

在 $\rho_U+\rho_V$ 的支撑内取一点 $(x_*,\omega_*)$，$l_*=x_*\times\omega_*$。取
$$
  P_m=\big(1-\epsilon[\|\omega\omega^t-\omega_*\omega_*^t\|^2
              +\|\omega l^t-\omega_*l_*^t\|^2]\big)^m
$$
使括号在紧集上非负。按 $|P_m|^2$ 同时改权，以**两份总质量之和**归一，取共同弱极限并投影到位置。所得 $\tau_U,\tau_V$ 支在同一条线 $x_*+\mathbb R\omega_*$，总质量之和仍为一。由 (7)
$$
                       B_V*\tau_V=B_U*\tau_U\quad\text{于 }O .
$$
按 01 转动 (9) 后的延拓，线外实解析且连通，卷积在整空间局部可积，故作为分布相同。对每个 $\xi\perp\omega_*$、$\xi\ne0$，两枚紧支测度的 Fourier 值是各自总量乘**同一个** $e^{-ix_*\cdot\xi}$。由热核的径向性和穿孔变换光滑性，
$$
           \|\tau_V\|\,B_V=\|\tau_U\|\,B_U .
$$
这里零频可能的多项式差由衰减排除。两份系数必均正，由热核正性及总量和为一。故若不成比例，(6) 不可能，证明 (2)。

## 得到统一窄管

在 (1) 取 $b=\lambda N_V-N_U$，在 (2) 取 $b=N_V+N_U$。每列 $R\to\infty$，$b(R t)/w(R)$ 可在正紧段提取光滑收敛的子列，极限实解析且不恒为零。和的情形用单份热谱的非负性和极限近腿非常数。差的情形若恒为零，将两条近腿按同一 $A_U(1/R)$ 重标，穿孔变换的比例强制 $A_U(t/R)/A_V(t/R)\to\lambda$，因严格次线性及原点值排除多项式差。由 $B_V=\lambda B_U$，两份 $A B$ 的比趋一。按 01 高频过滤 (4) 的论证，在 $1,\ell,\ldots,\ell^{k-1}$ 取值连乘，用 $A B\asymp K$ 和共同二点严格迭代于固定充分大 $k$ 矛盾。这一步仅比较差，允许穿孔变换同时为零。

故在每一高二幂环，$|b|\le w\langle r\rangle^{-\eta/2}$ 的点落在统一有限枚相对宽 $O(2^{-ck})$ 的管内。由极限非恒零和紧性有统一的有限阶导数下盖，按 04 [热谱窄带 (4)](../../20261211-scale-information/angle/peak.md)之后的一元差商证明即可。由 (1) 或 (2) 得[消去旁带 (1)](filter.md)，低频费用调常数。若 $h$ 在某列的对数范数为 $o(n^2)$，则 $h_0$ 在相应的 $n-2a$ 阶有同一性质。旁带稿选出的所有微分窗仍来自 $h$，故[二次门槛](quadratic.md)中的符号零式、紧支与体积估计原样可用。
