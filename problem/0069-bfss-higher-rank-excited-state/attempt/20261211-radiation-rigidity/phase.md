# 井相位在短根尺度上的解析半径

[入口](ATTEMPT.md) · Lacia · atlas-69

取[短根局部坐标](thin.md)。本节证明三角主式的正复相位
$$
 p_T(x,i\,dS(x))=0,\qquad S(0)=dS(0)=0
$$
在 $|x|<\rho=c\epsilon^{5/2}$ 有一致有界的二阶导数，$\operatorname{Re} S''(0)\ge c I$。更精确地，在任意固定倍 $r=\epsilon^{13/4}$ 的球，
$$
 \boxed{\qquad \|S''(x)-S''(0)\|=O(\epsilon^{3/2}).\qquad}
\tag{1}
$$
这里坐标 $x=(X,Y)$ 包括所有截面位置。若不区别最慢的那一对变量，仅用 $\rho$ 作 Cauchy 估计会损失一个所需幂次。

## 线性分解

沿用[正定 Hessian](thin.md)，$B=p_T''(0)$。除 $X_1,Y_2$ 两径向正则对外的部分为独立正定块，特征值在固定正区间。径向动量系数为 $1,\epsilon$，位置二阶矩阵对角系数分别 $\asymp1,\asymp\epsilon$，非对角 $O(\epsilon^{7/2})$。可以以一致有界且有界可逆的实辛变换将二次 Hamiltonian 化为独立振子，快频率 $\asymp1$，唯一慢频率 $\asymp\epsilon$。

对横向块，在有界可逆的 $B$ 上将 $B^{1/2}\mathbb J B^{1/2}$ 作正交标准分解即可。径向块先按动能平方根作位置伸缩，位置二次矩阵的非对角变成 $O(\epsilon^4)$、两个对角分别 $\asymp1,\asymp\epsilon^2$。以 $O(\epsilon^4)$ 转角对角化，再按频率的平方根归一。合成变换在长径向的两次伸缩抵消至固定正因子，混合系数至多 $O(\epsilon^{7/2})$。因此上述一致性成立，慢振子平面与原长径向平面只差 $O(\epsilon^{7/2})$。快振子可能有相同频率，这里不需在 $\epsilon$ 上光滑选基。

把 $H_{p_T}/i$ 的线性作用分为增长和衰减两半 $\dot a=D a,\ \dot b=-D b$，$D$ 为正频率对角矩阵。线性正 Lagrange 空间的实位置投影复化后有一致逆，且对应 $S''(0)$ 的实部有统一正下界。理由是单位振子图 $\xi=i x$ 的 $\operatorname{Im}(\bar x\cdot\xi)$ 控制两分量平方和，实辛变换保持这个量，且两侧有界。

## 不稳定图及其二次项

由[全纯球 (4)](thin.md)，变换后的非线性向量场在小球内为 $O(\epsilon^{-3/2}|(a,b)|^2)$，微分为 $O(\epsilon^{-3/2}|(a,b)|)$。在半径 $c\epsilon^{5/2}$ 内后一个界可取到远小于慢频率。用[负时间积分方程](touch.md)，在带权范数 $\sup_{\tau\le0} e^{-\gamma\epsilon\tau}|(a,b)(\tau)|$ 中，$\gamma$ 小固定，卷积范数至多 $C/\epsilon$，得到一致压缩。故 $b=B_*(a)$ 的全纯图在此半径取值不超过常数倍半径，一阶导数在稍小球可取为小常数。负时间极限和辛性使之为 Lagrange 图，能量为零。转回位置时用一致逆和小一阶改动，得到所述 $\rho$ 上的相位及二阶界。

为改进变化率，把向量场的二次束写成 $F_2^\pm$。不变图的二次项 $B_{*,2}^k$ 在单项式 $a_i a_j$ 上满足
$$
 (D_i+D_j+D_k)(B_{*,2}^k)_{ij}=(F_2^-(a,0)^k)_{ij}.
$$
只要三指标之一为快，右侧 $O(\epsilon^{-3/2})$ 已足够。三个都是慢时，只涉及纯慢的三次 Hamiltonian。沿原长径向平面，(2) 的 $T$ 主式就是 $\epsilon$ 乘长轴径向动能、$1/(2(v+Y_2)^2)$ 和三角周长加常数，角正项恒零，三次系数 $O(\epsilon)$。转到新慢平面只多 $O(\epsilon^{-3/2}\epsilon^{7/2})$。所以除以慢频率仍有界。这证明 $B_{*,2}=O(\epsilon^{-3/2})$。改回位置图后 $S'''(0)$ 有同一界，因线性投影逆一致有界且使用固定次数合成。更高阶直接用 $\rho$ 上 $S''$ 有界，
$$
 \|S''(x)-S''(0)\|
 \le C\big(\epsilon^{-3/2} r+\epsilon^{-5} r^2\big)
   =O(\epsilon^{3/2})
$$
在固定倍 $r$ 球成立。

## 相位变换

令 $\Lambda=\operatorname{Re}S''(0)$，取[直接变换 (1)](contacttest.md)的 $L=2\Lambda$。自然权写为
$$
 \Psi(z)=\max_{x\ {\rm real}}\operatorname{Re}
            \big(-(z-x)^t\Lambda(z-x)+S(x)\big).
$$
实位置缓冲的宽度取 $\rho$ 的小固定倍数，使负实 Hessian 一致正定。$\Psi$ 在固定倍 $r$ 球二阶导数与 $\bar z^t\Lambda z$ 相差 $O(\epsilon^{3/2})$。实取样中心为
$$
 \mathcal X(z)=(x_0,-2\Lambda\operatorname{Im}z-\operatorname{Im}dS(x_0)),\qquad
 2\Lambda(x_0-\operatorname{Re}z)=\operatorname{Re}dS(x_0).
\tag{2}
$$
该映射和逆的微分一致有界。记 $a_T$ 如[原微分式 (3)](contacttest.md)，则 $a_T(z,0)=0$。其二次项只含 $z\zeta$，理由同[自然图 (4)](touch.md)。在 $\zeta=2\partial\Psi/i$ 上主值实且二次部分控制 $c\epsilon |z|^2$。

对 $0\le\alpha<1$，取 $\zeta=(1-\alpha)2\partial\Psi/i$。由 (1) 和 $p_T$ 的三阶界，在 $O(r)$ 球内 $a_T$ 的一次导数与二次首项的相应导数之差为 $O(\epsilon^{3/2}|z|)$，这里 $|\zeta|=O(|z|)$。确实 $p_T'(0)=0$，复坐标映射一次导数的改动为 $O(\epsilon^{3/2})$，原符号 Hessian 改动为 $O(\epsilon^{-3/2}r)$。沿 $\zeta$ 线段从零积分得
$$
 \operatorname{Re}a_T(z,\zeta)\ge
   (1-\alpha)(c\epsilon-C\epsilon^{3/2})|z|^2 .
\tag{3}
$$
若有短根单边 $a_N=0$，则
$$
 |a_{N,\zeta}|\asymp\epsilon^{-1/2},\quad
 |a_{N,z}|\lesssim\epsilon^{-1/2},\quad
 |a_N''|\lesssim\epsilon^{-2}.
\tag{4}
$$
因为 $a_N-a_T$ 是位置势之差，改变量 $x=z+i(2\Lambda)^{-1}\zeta$ 为线性，梯度支配 $a_T'$。$a_T''$ 有界，含 $S'''$ 的一项至多 $O(r(\epsilon^{-3/2}+\epsilon^{-5}r))$。所有这些判断只在指定的小片内使用。
