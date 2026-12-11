# 从记录半径到严格幂和分离四窗

本页合成固定有限程核的第一项结果。所有核假设、尺度记号见[尺度稿](scale.md)。证明的候选结论是
$$
 \boxed{\quad G(x)\ge c(1+|x|_\infty)^{-3/2+\epsilon}
                     \quad(x\in\mathbb Z^3),\qquad\epsilon>0 .\quad} \tag{1}
$$
所有常数可以依赖核。没有反射正性、临界连续性或预定指数假设。

## 假想记录

若 (1) 不成立，由[尺度 (4)](scale.md)的固定倍率比较，对每个小 $\delta>0$，二幂上的 $J_s s^{-\delta}$ 下确界为零。选 $\delta=\delta_R\downarrow0$ 及递增的二幂前缀新低 $R\to\infty$，使
$$
 J_R\le R^{\delta_R},\qquad J_R/J_s\le (R/s)^{\delta_R}
                  \quad(1\le s\le R,\ s\text{ 为二幂}).             \tag{2}
$$
于是 $q(R)\to0$，弱 MMS 给 $q(s)\to0$ 于全部半径，足够使用[厚板耗尽](fold.md)。同时 $q(s)/q(R)\ge(R/s)^{(3-\delta_R)/2}$，给出了[选壳假设 (1)](annulus.md)。取固定充分大的下截 $r_0$，选 $D,s_j,N$ 如该稿。则 $N\gtrsim_D \log R$，且
$$
                         J_R/J_{s_j}\le C D^{j\delta_R}.             \tag{3}
$$
常数对 $j$ 一致。

## 附板集的容量

固定正侧开半空间内的紧集 $E$。令 $A$ 为折叠附板集在[厚板稿](fold.md)中的任一指示场极限。按[近邻容量论证][cap]作如下移植。对 $S=A\cap RE$ 取非负平衡荷 $e$，即极小能量概率乘 $\operatorname{cap}(S)$，空集取零。第一变分给 $Ge=1$ 于正荷支撑，$Ge\ge1$ 于 $S$，故 $e\le1$。任意 $w$ 取离它最近的正荷点 $u$，对所有正荷点 $v$ 有 $|u-v|\le2|w-v|$。于是[尺度 (4)](scale.md)给 $Ge(w)\le C Ge(u)=C$。

选稍宽深度区间，增大 $D$ 使 $RE$ 外三倍最大壳厚度的邻域 $V_R$ 仍在该区间内，$|V_R|\le C_E R^3$。以下范数为最大范数。取 $0\le\widetilde\phi\le1$，在 $3/4\le|u|\le9/4$ 等于一，支在 $1/2\le|u|\le3$。设[壳稿](annulus.md)的原权 $0\le\phi\le1$。记加宽壳权和计数为 $\widetilde W_i^x,\widetilde Y_i$。有
$$
 \begin{aligned}
 |w-x|\le3s_i,\quad j<i&\ \Rightarrow\ Y_j(A,w)\le\widetilde Y_j(A,x),\\
 \widetilde W_i^x(w)&\le C J_{s_i}^{-1}G(x,w)
                             \mathbf1_{s_i/2\le|w-x|\le3s_i}.
 \end{aligned}                                                       \tag{4}
$$
因壳互斥，固定 $w$ 时对任意非空指标集 $I$ 有 $\sum_x e(x)\sum_{i\in I}\widetilde W_i^x(w)\le C/\min_{i\in I}J_{s_i}$。

取 $1\le n<N$，按以下三类估计总荷。$\alpha$ 取[壳尾 (3)](annulus.md)中的常数。

* 当 $\sum_{j\le n}\widetilde Y_j(A,x)\ge \alpha n$，乘这个和再除以 $\alpha n$。交换求和，得到这类总荷至多 $C |A\cap V_R|/(n\min_{j\le n}J_{s_j})$。
* 对其余点，取 $i>n$ 为首个 $\widetilde Y_i(A,x)\ge\alpha$ 的指标。若存在，乘 $\widetilde Y_i/\alpha$，每枚贡献站 $w\in A\cap V_R$ 均有 $\sum_{j<i}Y_j(A,w)<\alpha(i-1)$，由 (4)。故这类在第 $i$ 层至多为 $C/J_{s_i}$ 乘上述稀薄站数。
* 若无此指标，则 $\sum_{j\le N}Y_j(A,x)<\alpha N$，用 $e(x)\le1$。

用[首次入板 (1)](fold.md)及[壳尾 (3)](annulus.md)，取期望乘 $q(R)$，由 (3) 得
$$
 q(R)E\operatorname{cap}(S)\le C\left[
      \frac{D^{n\delta_R}}{n}+
      \sum_{i=n+1}^N D^{i\delta_R}e^{-c(i-1)}
                           +J_Re^{-cN}\right].                       \tag{5}
$$
末项用 (2) 及 $N\gtrsim_D\log R$ 趋零，其他项先令 $R\to\infty$ 再令 $n\to\infty$。因此左边趋零。[随机标点转移 (7)](fold.md)和反射给出
$$
                     q(R)E\operatorname{cap}(U_0\cap RE)\to0         \tag{6}
$$
对所有离开零面的紧集同时成立。跨两侧用容量次可加性，这是 $\operatorname{cap}(S)=\sup_{b\ge0,\mathrm{supp}\,b\subset S}(2\sum b-G(b))$ 和 $G\ge0$ 的直接推论。

## 第二次选尺度

(2) 没有控制 $R$ 以后的衰减。改在其过去极慢地缩小尺度。置 $E_j=\{z:|z|\le2^j,\ |z_1|\ge2^{-j}\}$。由 (6) 可选整数 $M=M(R)\to\infty$，$2^M\le\sqrt R$，使对 $0\le i\le M$ 同时有
$$
       q(2^{-i}R)E\operatorname{cap}(U_0\cap 2^{-i}R E_M)\le1/M .
$$
确实，固定 $M$ 只有有限多固定紧集和固定倍率的 $q$ 之比。取 $\alpha_0=5/4$，在 $0\le i\le M$ 上最大化 $2^{-i\alpha_0}q(2^{-i}R)$，取最大点 $i_R$，令 $T=2^{-i_R}R$。由 (2) 得 $i_R\to\infty$，因 $M$ 处的值除以 $q(R)$ 至少为 $2^{M((3-\delta_R)/2-\alpha_0)}$，而有界 $i$ 的比值有界。于是
$$
               q(2^j T)\le2^{-j\alpha_0}q(T)\qquad(0\le j\le i_R).
$$
弱 MMS 补到固定实倍率。$T\to\infty$ 同时满足[平面投影排除引理](projection.md)的两条假设，矛盾。这证明 (1)。

## 同一非高斯场与分离见证

由[尺度 (4)](scale.md)，$B_{2s}-B_s\asymp J_s$，$B_s\gtrsim J_s$。由 (1) 得 $B_s\gtrsim s^{2\epsilon}$。因
$$
      \log B_{2^n}-\log B_1\le C\sum_{j=0}^{n-1}J_{2^j}/B_{2^j},
$$
可取固定 $\tau>0$，使 $J_R/B_R\ge\tau$ 的二幂序号有正下密度。

对上述所有 $R$、任意固定 $L\ge1$ 和任意四枚格点 $z_i\in Q_{LR}$，允许重合，
$$
                  -\kappa_4(\sigma_{z_1},\dots,\sigma_{z_4})
                            \ge c_L q(R)^2 .                         \tag{7}
$$
用 t13h [固定四端][four]的有限图首碰换色及二矩式，其原始[首碰证明][first]对任意零场铁磁边成立。只需在收尾取外壳 $E=Q_{4LR}\setminus Q_{3LR}$。四端到壳的腿皆 $\asymp_L q(R)$。设负累积量为 $U$，固定四端式给
$$
                c_L R^3q(R)^4\le C_L\sqrt{U R^3 q(R)^4 B_{8LR}} .
$$
而 $B_{8LR}\lesssim_L B_R\le \tau^{-1}J_R$。固定测试域先自由耗尽即可，若有限盒不连通，可以增大宿主使有限批端点与外壳点同在连通分量内。(7) 随之成立。

对任意参考窗 $0\ne\psi\ge0$，$\psi\in\mathcal S(\mathbb R^3)$，令 $M_R(f)=\sum_x f(x/R)\sigma_x$，$V_R=E M_R(\psi)^2\asymp_\psi R^3\chi_R$。由[非零紧性及混合矩][field]在上述公共尺度上取一列，$M_R/\sqrt{V_R}$ 在强 $\mathcal S'$ 依律收敛到 $X$，任意有限组实 Schwartz 测试的全部混合矩同列收敛。$X$ 中心对称、平移不变、立方对称，$E X(\psi)^2=1$。对**任意四个**非零非负 Schwartz 测试，
$$
                      \kappa_4(X(f_1),\dots,X(f_4))<0.               \tag{8}
$$
事实上各取一枚有正下界的小立方，统一包含于某 $Q_L$ 的连续版本。负四累积量逐项非负，限制四重和到这些立方，由 (7) 得下界 $c R^{12}q(R)^2/V_R^2\gtrsim1$。所以一列同时见证所有正窗非高斯及任选四个互不相交的正窗的混合缺口。比如 $f_j(x)=\exp[-1/(1-16|x-j e_1|_2^2)]$ 于 $|x-j e_1|_2<1/4$，其余为零，$j=1,2,3,4$。同列对任意非零非负紧支测试的镜像二点严格正，由固定倍率二点下界。这里没有使用或证明多项式反射正性。

[cap]: ../20261211-critical-magnetic-path/paper/capacity.tex
[first]: ../20261211-critical-magnetic-path/paper/fourth.tex
[four]: ../20261211-tangent-uniqueness/paper/pointwise.tex
[field]: ../20261211-critical-magnetic-path/paper/field.tex
