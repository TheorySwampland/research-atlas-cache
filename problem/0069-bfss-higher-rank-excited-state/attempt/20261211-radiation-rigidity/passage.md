# 交面两侧的指数增益

[入口](ATTEMPT.md) · Lacia · atlas-69

本节证明，[外侧返回](shore.md)的增益能传回 $T$ 内侧。采用 [Martinez 与 Sordoni 的交面 FBI 方法，§7](https://arxiv.org/pdf/1806.07142)，以下重新给出适用于矩阵、有内部次主项以及三阶才耦合的估计。所选权中不需要沿实轴加入独立的负二次项。这样两端已知的增益可以任意小，正性常数不依赖它们。

## 将微支撑限制到截面

在[单次连接](monotone.md)的交点 $q_*$ 附近，设 $\Sigma=\{\mathcal U_T=\mathcal U_P\}$。分别以 $\phi_2$ 和 $\phi_h$ 表示从 $\Sigma$ 上的 $S_T$ 值出发，解
$$
|d\phi|_g^2/2=\mathcal U_P-z
$$
取 $z=E_p$ 和 $z=z_h$ 的正向解析解。由正向横截，Cauchy 问题非特征，选在 $E_p$ 时与 $dS_T$ 一致的法动量根。这给统一复邻域及 $\phi_h-\phi_2=O(|z_h-E_p|)$。在局部管中 $\varphi$ 是[拼合的真实距离 (6)](launch.md)，外侧为 $\phi_2$，内侧为 $S_T$。两解析相位在 $\Sigma$ 的一阶射流相同，且
$$
\operatorname{Hess}(S_T-\phi_2)\,\nabla_g S_T=d(\mathcal U_T-\mathcal U_P)
\quad\text{在 }\Sigma .
$$
沿该梯度的右边评价严格为正，切向行均为零。因此 $S_T-\phi_2$ 在两侧都与到 $\Sigma$ 距离的平方可比。

令 $v=e^{\phi_h/h}u_h$，在整个管中亚指数有界。在每一固定内侧紧片上已有增益。外侧先在一个靠近 $q_*$ 的固定中央点取[由岸返回的增益](shore.md)，换为同值的 $\phi_2$ 权后仍在一小截面上有增益。沿 $\nabla_g\phi_2$ 把这片截面反向拉回到 $\Sigma$。对任一尚未到 $\Sigma$ 的点，沿其整段实漂移保持 $P$ 为唯一最低面，按[实漂移估计](maximum.md)，该点有邻域增益。故可在交面正侧取一个横宽固定的小流管，其每个离交面正距离的紧子集均有增益。换回 $\phi_h$ 权只损失亚指数因子。取随 $h$ 的解析坐标 $x=(x',x_3)$，使 $x_3=0$ 为 $\Sigma$，$\nabla_g\phi_h=\partial_{x_3}$，$q_*=0$。这些坐标在固定复片一致收敛。在极限交面处，所有非零实动量均椭圆。于是 $v$ 在该小片中的解析微支撑只能位于
$$
x_3=0,\qquad \xi=0 .
\tag{1}
$$

## 适配的解析相位

由[实际双层消元 (4)](analytic.md)，在原点的复相片上两个主符号为
$$
q_P=\Lambda(x,\xi)+i\xi_3,\qquad
q_T=q_P+x_3\,k(x),\qquad \Lambda=|\xi|_g^2/2 .
$$
此处 $k$ 实解析，$k(0)$ 有一致正下界，允许系数依赖 $h$。两对角余项均为 $h$ 乘一致有界的全纯符号，非对角均为 $h^3$ 乘这样的符号，$T\to P$ 的系数在零点有一致左逆。保持整条 $P$ 极化空间，不要求反向系数有逆。

取小常数 $\mu>0$。按下述初值依次求两个解析 Cauchy 问题
$$
\begin{aligned}
\partial_{x_3}\psi_0+i\Lambda(x,\partial_x\psi_0)&=i\mu x_3,
 &\psi_0|_{x_3=0}&=i\mu(z'-x')^2/2,\\
\partial_{z_3}\psi+\partial_{x_3}\psi+i\Lambda(x,\partial_x\psi)&=0,
 &\psi|_{z_3=0}&=\psi_0 .
\end{aligned}
\tag{2}
$$
上式在零梯度取根。变换核为 $e^{i\psi(z,x)/h}$，其正则关系为 $\xi=-\partial_x\psi,\ \zeta=\partial_z\psi$，恰把 $q_P$ 化成 $i\zeta_3$。二阶 Taylor 多项式是 $i\mu(z-x)^2/2$。特别地，变换为非退化 FBI 相位，极限实相点与自然权流形一一对应。

有两个精确性质。第一，在 $z_3=0$ 上 $\zeta_3=-i\mu x_3$，与横向的全部变量无关。第二，复零截面取为恒等，$\psi(z,z)=0,\ \partial_x\psi(z,z)=\partial_z\psi(z,z)=0$。事实上第二行方程从 $x=(z',0)$ 的零梯度出发，沿 $x_3=z_3$ 以零梯度作解，函数值恒为零；对 $\psi(z,z)=0$ 再求导给其余断言。于是自然权有
$$
\Phi_0(z)=\sup_{x\ {\rm real}}(-\operatorname{Im}\psi(z,x))
   =\tfrac\mu2|\operatorname{Im} z|^2+
       O(|z|\,|\operatorname{Im}z|^2).
\tag{3}
$$
这是因为在实 $z$ 处最佳 $x=z$，函数值及其一阶导数全为零，实 $x$ 方向的 Hessian 严格负。零截面的恒等性避免了沿实轴的无符号三次余量。

令 $X(z,\zeta)$ 为反变换的位置分量，$\ell=X_3 k(X)$。从 (2) 得
$$
\ell(z,0)=z_3 k(z),\qquad
\ell=0\quad(z_3=\zeta_3=0),\qquad
\ell=k(0)(z_3+i\zeta_3/\mu)+O((|z|+|\zeta|)(|z_3|+|\zeta_3|)).
\tag{4}
$$
解析演算在固定片中给全纯方程，模自然权下指数小的误差，
$$
\begin{aligned}
 (J+L+h A) f &=h^3 B g,\\
 (J+h D) g &=h^3 C f,\qquad J=h\partial_{z_3}.
\end{aligned}
\tag{5}
$$
$f,g$ 为 FBI 侧 $T,P$ 分量。$L$ 是 $\ell$ 的标量左量子化，余下的对角差均收到 $A,D$，$A,B,C,D$ 为一致有界解析符号的矩阵算子。所用相位变换、误差和局部恢复均为[解析消元](analytic.md)所列的演算。[三阶行 (2)](family.md)给出 $C$ 的一个在原点一致可逆的方阵子块。

## 权和边缘

写 $z_3=t+i y$，$\rho=|z'|$。依次选 $\mu$ 充分小，$a=5\mu/4$，$A_0=2$，$c$ 充分大，最后取 $r$ 充分小。在 $\Omega=\{|z'|<r,\ |z_3|<r\}$ 及稍大缓冲上使用
$$
\Phi=\tfrac a2 y^2+(A_0-c t^2)\rho^2 .
\tag{6}
$$
由 (3)，$\Phi-\Phi_0\ge c_1(y^2+\rho^2)$。在边缘若 $y^2+\rho^2$ 不为零就有严格余量。其余两个点 $t=\pm r,\ y=\rho=0$ 由 (1) 及零截面恒等性有严格增益。紧性给一个固定边缘带，$f,g$ 及任何固定阶伸缩导数乘 $e^{-\Phi/h}$ 后指数小。此结论对所有固定 $r$ 足够小成立，不预先限制增益常数如何随 $r$ 消失。

以下范数及配对均取 $e^{-2\Phi/h}$ 乘 Lebesgue 测度于 $\Omega$，写 $\mathcal R$ 为可改变常数的指数小量。使用好轮廓演算时，先在较大固定复片取原始轮廓，再将中心协变量改为 $\zeta_\Phi=2\partial_z\Phi/i$。对固定 $\mu,a,A_0,c$，当 $r$ 小时两中心之差 $O(r)$，外圈在自然权下仍有固定余量。区域外的缓冲在边缘带上指数小，离开该带的积分则有 Gaussian 距离增益，因 (6) 在更大固定小片仍支配自然权。故任一上述有界符号作用于 $g$ 的局部范数至多为 $C\|g\|+\mathcal R$，相同估计适用于 $Jg$ 等。自然权缓冲内对方程作伸缩微分时，可在半径 $h$ 的球上用 Cauchy 估计，截断好轮廓产生的非全纯边项用 Stokes 公式仍为指数小量。$C$ 可在减小 $r$ 时保持，$\mathcal R$ 的指数允许依赖 $r$。对 $\ell$ 在 $\zeta_\Phi$ 展开到一次，
$$
L u=\ell_1 u+\ell_2\cdot(hD_z-\zeta_\Phi)u+v_1,\quad
\ell_1=\ell(z,\zeta_\Phi),\quad \ell_2=\partial_\zeta\ell(z,\zeta_\Phi),
\quad \|v_1\|\le C h\|u\|+\mathcal R .
\tag{7}
$$
这是 [Martinez–Sordoni 引理 7.6](https://arxiv.org/pdf/1806.07142) 的局部估计，余核只需用 $|z-w|^2 h^{-3}e^{-c'|z-w|^2/h}$ 的积分。保留零次项则余量为 $O(\sqrt h)$。尤其由 (4) 和导数的同一估计，
$$
\|Jg\|+\|Lg\|\le C(r+\sqrt h)\|g\|+\mathcal R .
\tag{8}
$$


## 只用一个方向的单射

由 (7) 的零次版本，代入 $\zeta_\Phi$ 后的 $C$ 的最小奇异值有正下界，且算子与该矩阵的差作用于 $f$ 时为 $O(\sqrt h)\|f\|+\mathcal R$。所以 $\|Cf\|\ge c'\|f\|-\mathcal R$。由 (5) 和 (8)，
$$
h^3\|f\|\le C'(r+\sqrt h)\|g\|+\mathcal R .
\tag{8a}
$$

以 $J+L$ 左乘 (5) 第二行。因 $L$ 标量，$[J+L,C]$ 为 $h$ 乘有界算子。由第一行，
$$
(J+L)Jg
 =h^6 C B g+
 h^3\big([J+L,C]-h C A\big)f
 -h(J+L)Dg+\mathcal R .
\tag{9}
$$
允许矩形矩阵，交换子含义是各自在相应维数上作用的同一个标量算子与矩阵之差。最后一项也可把 $D$ 移到左边，交换只损失 $O(h)$。于是
$$
|\langle (J+L)J g,g\rangle|
 \le C h(r+\sqrt h)\|g\|^2+\mathcal R .
\tag{10}
$$
计算中只在 $h^3 f$ 整体上使用 (8a)，乘回的都是有界符号。若把耦合阶直接替入含 $h^{-3}$ 的近似解，再丢掉对角次主项，便无法获得此误差。

## 实部的符号

令 $\partial=\partial_{z_3}$。将 (7) 应用于 $u=Jg$。因 $\bar g$ 反全纯，配对时可把所有全纯微分都移到权与系数上。边缘项为 $\mathcal R$。对于一次 Taylor 项，$hD_z$ 移到权上所得刚好抵消 $\zeta_\Phi$，只余 $i h\,\operatorname{div}_z\ell_2$。再对 $J$ 分部积分。因此标量乘子为
$$
4(\partial\Phi)^2+2\ell_1\partial\Phi+
 h\big(-2\partial^2\Phi-\partial\ell_1+
 2\ell_3\partial\Phi-h\partial\ell_3\big),\qquad
 \ell_3=i\,\operatorname{div}_z\ell_2 .
\tag{11}
$$
$\partial\ell_1$ 取代入 $\zeta_\Phi$ 后的全导数。积分误差由 (7)–(8) 至多为 $C h(r+\sqrt h)\|g\|^2+\mathcal R$。这里配对取第一项线性，取相反约定不影响实部。

写 $k_0=k(0)$。由 (4)、(6)，
$$
\partial\Phi=-ct\rho^2-i a y/2,\quad
(\zeta_\Phi)_3=-a y+2ict\rho^2,\quad
\partial\ell_1(0)=k_0(1-a/(2\mu)).
$$
因而 (11) 中 $h$ 的系数实部在原点为
$a/2-k_0(1-a/(2\mu))+O(h)$，对所选小 $\mu$ 一致严格负。在整个小片上仍严格负。

验证零阶项不会在 $y,\rho$ 同时极小时变正。对于 $c$ 固定后充分小的 $r$，有
$$
\begin{aligned}
\operatorname{Re}\ell_1 &= k_0 t+O_c(r)(|t|+|y|),\\
\operatorname{Im}\ell_1 &= k_0(1-a/\mu)y+O_c(r)|y|+
           (O(1)+O_c(r))|t|\rho .
\end{aligned}
\tag{12}
$$
第一式由 (4) 直接得到，第二式先用导数估计去掉 $y$。在 $y=0$ 时，$\ell(z,0)=t k(z',t)$ 的虚部至多 $C|t|\rho$，因 $k$ 在实轴实值。代入 $(\zeta_\Phi)'$ 只多 $C|t|\rho$，因为在 $\zeta_3=0$ 时 $\ell$ 含因子 $z_3$，并且 $|(\zeta_\Phi)'|\le 2 A_0\rho$。再代入 $(\zeta_\Phi)_3$ 至多花 $C c|t|\rho^2$。此处 $O(1)$ 的常数独立于 $c$。

由此 (11) 零阶实部为
$$
\begin{aligned}
 &4c^2t^2\rho^4-a^2 y^2-2ct\rho^2\operatorname{Re}\ell_1+
          a y\operatorname{Im}\ell_1\\
 &\ \le -\big(a^2+a k_0(a/\mu-1)\big)y^2-2c k_0 t^2\rho^2
       +C|y t|\rho+O_c(r)(y^2+t^2\rho^2).
\end{aligned}
$$
先取 $c$ 大吸收混合项，再缩小 $r$。最终 (11) 的实部至多为
$$
-c_2(h+y^2+t^2\rho^2),\qquad c_2>0 .
\tag{13}
$$
不要求在整条实中央线上有与 $t^2$ 可比的负项。该线上的 $h$ 项已足够。

结合 (10)、(13) 并再缩一次 $r$，得 $h\|g\|^2\le\mathcal R$。由 (8a)，$f$ 亦有同样的指数增益。全纯平均值不等式给出内片的点态版本。虽然 (6) 大于自然权，两者在原点相等，因此在更小复邻域可把增益转回自然权。用[解析恢复 (4)](analytic.md)回到完整快场，(1) 又排除了其余实动量。于是
$$
\boxed{\quad e^{\phi_h/h}u_h\text{ 在 }q_*\text{ 的一个固定实邻域有指数增益}.\quad}
\tag{14}
$$
$S_T(q_*)=\phi_h(q_*)$，且梯度一致有界，缩小邻域即可换为 $e^{S_T/h}$。由此完成回到井侧所需的传递。
