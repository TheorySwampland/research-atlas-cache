# 扣掉交叉密度后的高侧角矩穿过实右端

使用[显式交叉密度 (1)–(5)](cross-density.md)、[交叉曲线 (1)–(4)](production-curve.md)及 t13y 的[有限围道矩 (5)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#cancellation-on-the-circle)（research-task@65b7b49）的候选输入。固定 $q=10,\ \varepsilon=10^{-8},\ R=16$，写
$$
       F(v,t)=vt+\varepsilon(v+t-10)^2,\qquad
       F(v,\tau(v,z))=z,\quad X(v,z)=v+\tau(v,z).
$$
根按所引稿的小支取。令 $J=J_h$ 为以八为中心的足够小闭区间，$u(w)$ 为将它保向仿射变至 $[-1,1]$ 的坐标。$T_k$ 在本页为 Chebyshev 多项式，曲线 $T(x)$ 仍如前。记
$$
    \begin{aligned}
       b(w)&=\gamma(U(w),w),\qquad \beta(w,z)=\gamma(\tau(w,z),w),\\
       E_j(w)&=I_j(w)-I_j^0(w),\\
       \mathcal E(w,\lambda)&=\sum_{j\in 2\mathbb Z} E_{|j|}(w)e^{j\lambda}.
    \end{aligned}
$$
在 $|\operatorname{Re}\lambda|<b(w)$ 的严格内带按局部可积上盖理解，来自[真实右端 (1)](production-curve.md)及[比较角核 (4)](cross-density.md)。具体对任意 $\delta>0$ 有
$$
        \sum_{j\in2\mathbb Z}\int_J |E_{|j|}(w)|
                               e^{|j|(b(w)-\delta)}\,dw<\infty
 \tag{1}
$$
由有限覆盖得出。可将 $\lambda$ 换为随 $w$ 变的可测函数，只要有共同余量。对 $z<R$ 且近 $R$ 定义
$$
              M_k(z)=\int_J T_k(u(w))\,\mathcal E(w,\beta(w,z))\,dw .
$$
则存在与 $k$ 无关的 $d_0,C>0$，
$$
 \boxed{\qquad
       M_k\text{ 全纯延拓至 } |z-R|<d_0,\qquad
                 \sup_{|z-R|<d_0}|M_k(z)|\le C e^{Ck}.
                 \qquad}
 \tag{2}
$$
这里 $J$ 可预先取任意足够小的固定区间，随后选 $d_0,C$。并不需要在 $z=R$ 处对每个实 $w$ 逐点相减边缘值。

## 转移密度使两侧极点抵消

先以任意多项式 $p$ 证明
$$
       \int_J p(X(w,z))X_v(w,z)\,\mathcal E(w,\beta(w,z))\,dw
 \tag{3}
$$
在 $R$ 的固定圆盘全纯延拓，模至多 $C\sup_{|S|\le130}|p(S)|$。所引[交叉积分 (5)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#a-finite-contour)已对 $1<v\le64$ 的整份 $p(X)X_v D(v,\tau(v,z))$ 积分给出此结论。模上盖来自半径 $128$ 的外圆及第三通道积分，外圆上出现的 $p$ 取值与第三通道的 $p(1-v)$ 均在上述盘内。对 $z$ 可用稍小的共同邻域。$1$ 附近用阈值统一估计。

取 $J_\ell$ 为二旁的小闭段。在两段以外，$z=16$ 时 $\tau(v,z)<16/v$ 有严格余量，故这些积分可单独全纯延拓，见[角矩的证明](production-moment.md#两侧的首项必须抵消)。在低段用[交叉密度 (2)](cross-density.md)，在高段减去 (3) 型比较函数。所需的是说明以下两份极点的积分之和全纯，
$$
 \iint_{J_\ell\times J}\rho(x,w)
           \left(\frac{p(X(x,z))X_v(x,z)}{w-\tau(x,z)}
              +\frac{p(X(w,z))X_v(w,z)}{x-\tau(w,z)}\right)\,dx\,dw .
 \tag{4}
$$
高侧的另一分母 $x+w-1+\tau$ 远离零，低侧的余项已有可积全纯上盖。若低侧 (2) 只覆盖二旁更小区域，则其余低段的原积分及所减密度积分均各有严格余量。确实在密度支撑内
$F(x,w)\ge F(x,T(x))\ge16$，
等号只在 $(2,8)$，因为 $xT(x)=16+4(x-2)^2/(x-1)$。$\rho$ 可取支在这一闭集，不论按哪一坐标先积分。

在 (4) 中利用
$$
     F(x,w)-z=(w-\tau(x,z))\big[x+\varepsilon(x+w+X(x,z)-20)\big] .
$$
使两项具有共同分母 $F(x,w)-z$。当 $z=F(x,w)$，$X(x,z)=X(w,z)=x+w$，且
$$
            X_v(x,z)=\frac{x-w}{x+2\varepsilon(x+w-10)} .
$$
两项分子之和正是
$p(x+w)((x-w)+(w-x))=0$。因此所得差商在共同小复域全纯有界，模上盖用 $\sup|p|$ 及内域 Cauchy 导数界。若局部只在 $F(x,w)$ 近十六时这样作，其余分母有距即可。所有等式可先在实 $z<16$ 作绝对积分，再用该差商延拓。由此得 (3)。此处没有交换两个未经定义的双跃度。

## 更换多项式权

$X_v(8,16)=3/4$，故在 $X=10,z=16$ 旁有解析的高侧逆支 $v=V(X,z)$。令
$$
           p_{k,z}(S)
                =\frac{T_k(u(V(S,z)))}{X_v(V(S,z),z)} .
$$
在 $S$ 近十、$z$ 近十六的共同闭复盘上，模至多 $C e^{Ck}$。取 $J$ 足够小，使所用的 $X(w,z)$ 在前一盘内半径的四分之一处以内，必要时再缩 $z$ 盘。作 $S-10$ 的 Taylor 多项式至 $n$ 次。相邻近似之差在这些 $X$ 上至多 $C e^{C k-c n}$，在 $|S|\le130$ 上至多 $C e^{C k+C n}$。将各 Taylor 多项式代入 (3) 的全纯延拓，系数随 $z$ 全纯，所得相邻差在 $R$ 的固定邻域上有后一种界。

在 $|z-(R-d)|<d/4$，$d>0$ 任意充分小且固定，由[曲率 (4)](production-curve.md)及复解析性，
$$
               b(w)-\operatorname{Re}\beta(w,z)
                             \ge c_0(d+(w-8)^2)
                                  \qquad(w\in J).
$$
确实实轴上先用正的 $\partial_z\beta$，小虚部代价为 $O(d^2)$。故 (1) 使相邻差在该盘有 $C_d e^{C k-c n}$ 上盖。以 $R-d$ 为心，在半径 $d/4,2d,d_1$ 用三圆，$d_1$ 先在原固定域内选取，与 $d$ 无关。取 $d$ 充分小，中间半径对内盘的对数权趋于一，故差在半径 $2d$ 上仍为 $C_d e^{C' k-c' n}$。级数正常求和给出 (2)，因为原权在内盘恰将 $X_v$ 约掉。由唯一性在所取盘内 $\operatorname{Re}\beta(w,z)<b(w)$ 对全部 $w$ 成立且与左侧相通的开区，(2) 仍由原积分读出。
