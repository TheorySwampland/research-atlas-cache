# 直接在快形式域上作二阶最大点检验

[入口](ATTEMPT.md) · Lacia · atlas-69

使用[短根局部坐标](thin.md)及其中的 $\epsilon,r=\epsilon^{13/4}$。这一节解决一个定量问题。固定 $\epsilon$ 后[局部解析增广](analytic.md)给出某个指数余量，但在 $\epsilon\downarrow0$ 时不能预设这个余量大于所需的 $O(r^2)$。在最大点只用**原微分式**，把冻结补逆放在最后，便不必对增广解析展开的截断指数给一致下界。

## 所用局部形式

令 $z$ 为十六维复位置，$x$ 为截面实位置 $(X,Y)$。取
$$
 W_h(z)=c_h\int e^{-(z-x)^t L(z-x)/(2h)+S(x)/h}\,u_h(x)\,dx,
\tag{1}
$$
$L$ 为一致正定有界实矩阵，$S=0$ 或[后文井相位](phase.md)；后一情形 $L=2\operatorname{Re}S''(0)$。$u_h$ 是实际循环截面场，含法变量固定截断及实位置缓冲。用[快形式域](analytic.md) $\mathcal V_h$，令 $I=\limsup_{h\to0,z'\to z}h\log\|W_h(z')\|_{\mathcal V_h}$，$\Psi$ 为 (1) 的自然权。归一前实际场有局部亚指数图界。归一时允许再乘不超过 $e^{C r^2/h}$ 的常数。要检验的权 $\Phi$ 在 $|z|\le C_1 r$ 处有一致 $C^2$ 界，梯度 $O(r)$，与自然权之差至多 $O(r^2)$。常数取在随后的两种具体用法中，均独立于 $\epsilon$。

设 $I-\Phi$ 在开片内有局部最大点，值及其与自然权的偏差在 $O(r^2)$ 内，且能在半径 $c\epsilon^{5/2}$ 范围的缓冲内用该最大值和一致的二次上界控制全纯场。更确切地，可在最大点附近对某一实现子列取实际加权最大点 $z_h$，且
$$
 \|W_h(z_h+t)\|_{\mathcal V_h}
 \le \|W_h(z_h)\|_{\mathcal V_h}
 \exp\big((2\operatorname{Re}(\partial\Phi(z_h)\cdot t)+C_2|t|^2)/h\big)
\tag{2}
$$
在 $|t|\le c\epsilon^{5/2}$ 成立。可以在 $C_1 r$ 之外用自然权界，因 $\Psi$ 二阶导数有界且梯度差 $O(r)$，在距离至少固定倍 $r$ 时可增大 $C_2$。两次使用均在有固定倍 $r$ 缓冲的闭片上总体最大化。若需接触严格，可加 $\eta |z-z_0|^2$，证完令 $\eta\downarrow0$。

写
$$
 a_j(z,\zeta)=p_j(x,\zeta+i\,dS(x)),\qquad x=z+i L^{-1}\zeta .
\tag{3}
$$
取 $\zeta=2\partial\Phi/i$。则至少有一个 $a_j=0$。若 $a_T\ne0$，由[短根式 (5)](thin.md)只有一个单边主式 $a$ 能为零，此时
$$
 \boxed{\qquad
 \operatorname{Re}(-i a_z\cdot a_\zeta)
      \le \operatorname{Hess}_{\mathbb R}\Phi[a_\zeta,a_\zeta].
 \qquad}
\tag{4}
$$
复方向作实切向量。这是[井底检验 (5)](touch.md)的原微分版本。

## 为什么可在这个半径计算

实际截面微分式的左系数在 $c\epsilon^{3/2}$ 复位置片内有界，常数可依赖 $\epsilon$。沿用[解析管](analytic.md)的固定正交法坐标，短根方向用定点的八维法空间投到当前位置的法空间再作正 Gram 归一。相对偏差 $O(c)$ 使其在整个复片可用。其它两根离零。去掉两循环角的逆含 (1) 型分母，均在此片非零。轨道和法部的逆取法宽充分小，可依赖 $\epsilon$；按 $hZ_{\rm nor}$ 作几何级数，有界的 $\mathcal V_h\to\mathcal V_h^*$ 系数及横向椭圆性同[解析消元第一节](analytic.md)。加角正项在实轴上非负至 $O_\epsilon(h)$。其零阶冻结值是纯慢标量，所有含法标架导数的项带 $hZ_{\rm nor}$ 或 $h$，高块比较可以再缩法宽。取 $S\ne0$ 时，只需在半径 $\rho=c\epsilon^{5/2}$ 的复片作共轭，后文会证明相位在此解析且 $S''$ 一致有界。

在 (1) 的实缓冲取半径为 $\rho$ 的小固定倍数，$|z|\le C_1r$。在 $S=0$ 的用法可以先用更大缓冲。$\operatorname{Re}S(x)-x^t Lx/2\le-c'|x|^2$ 在所用实片，故全部外实截断误差有 $e^{-c''\rho^2/h}$ 界，法门误差为 $O_\epsilon(e^{-c_\epsilon/h^2})$。由于 $r^2=o(\rho^2)$，可支付归一和所需权差。这里下标 $\epsilon$ 的常数可以任意依赖固定的 $\epsilon$，无下标的正指数系数取一致值。

## 从微分式到一次喷射

先对 $e^{S/h}u_h$ 的微分方程分部积分。得到
$\mathcal T_L[A_h(x,z)e^{S/h}u_h]$ 为上述指数小量，其中
$$
 A_h(x,z)=P_h^S(x,iL(z-x))+O_\epsilon(h)
$$
为全纯有界算子值系数，$P_h^S$ 是实际冻结左符号。按[最大点生成式 (1a)](maximum.md)，以 $x_h=z_h+i L^{-1}\zeta_h,\ \zeta_h=2\partial\Phi(z_h)/i$ 为中心，对 $x-x_h$ 展开。取 $N=\lfloor c_3\rho^2/h\rfloor$，$c_3$ 小且独立于 $\epsilon$，先使生成式 Cauchy 位移 $C\sqrt{hN}$ 低于新实缓冲半径的四分之一，以使所有位移上的外截断误差仍指数小。Cauchy 界的每阶常数为 $C_\epsilon(C/\rho)^j$。第 $j$ 个矩核花 $(C\sqrt{hj})^j$，可将 $C_\epsilon$ 整体提在和外。对
$$
 W_h(z_h+\sqrt h\,w)e^{-i\zeta_h\cdot w/\sqrt h}/\|W_h(z_h)\|_{\mathcal V_h}
       =U_h(w)
$$
在每个固定 $w$ 球上同样成立，因 (2) 在生成式中只额外给有界的 $C_w$ 及可增大的二次数常数。因此二次以上和为 $O_{\epsilon,w}(h)$，Taylor 余项是固定倍 $C_\epsilon 2^{-N}$ 乘自然权界，仍足够。对一次项使用 $x=z+iL^{-1}hD_z$ 的精确恒等式。因此
$$
 \mathcal A_h U_h+
 \sqrt h\,\big(\partial_\zeta\mathcal A_h\cdot D_w+
       \partial_z\mathcal A_h\cdot w\big)U_h=O_{\epsilon,w}(h)
\tag{5}
$$
在 $\mathcal V_h^*$ 中成立。这里 $\mathcal A_h=P_h^S(z+i L^{-1}\zeta,\zeta)$ 在 $z_h,\zeta_h$ 及实际参数取值。式 (5) 不是把全部真实系数替换成极限后丢掉 $o(1)$ 项。特别是 $\beta_h-\beta$ 与 $E/n^{2/3}-e_*$ 可以比 $\sqrt h$ 大。

## 冻结补及标量极限

说明在 (5) 可用稍离实轴的冻结振子。去掉 $O(h)$ 的固定低层修正后，冻结主式是三根振子、费米矩阵与共同慢标量的和。每根法振子只含各向同性频率，来自真实根长的解析平方根；频率实部正且相对虚偏差小。位置延拓的 Clifford 矩阵用复正交 spin 变换对角化。截断前的右、左 Hermite 本征列由实轴公式解析延拓，在实法积分上双正交。其独立完备性也可直接看出：右列和左列分别张成全部多项式乘相应复 Gaussian，正实部使正交于全部这些函数的向量的 Gaussian 生成函数全纯且所有 Taylor 系数为零。取 Fourier 值即得零向量。这不要求所有本征列组成一致 Riesz 基。

在固定 $\epsilon$ 取足够高的**实**低层截断。高补仍有严格正实部，快动能及二次势留固定比例；有界慢动量和能量只减 $C_\epsilon$ 倍零阶，含 $hZ_{\rm nor}$ 的高项由缩窄法宽吸收。角正项的法部同样用 $h Z_{\rm nor}$、$h$ 控制。故实低层外用形式强制性，有限部可用紧性。更明确地，若某个冻结增广逆无一致界，取单位形式范数的近核序列。法域扩张后零延拓，振子形式域紧嵌入 $L^2$，可取强极限。对固定 Schwartz 测试有极限冻结方程，高补下界使零 $L^2$ 极限不可能。用全部左本征列检验，若无共振则无核，若有则用共振的右列 $J_h$、左行 $\check J_h$ 增广，双正交仍消去极限核。转置同样给满射。这里低层列取实际位置和动量的解析延拓，法截断的误差远小于 $h$。这一逆可以完全依赖于 $\epsilon$，因在 Taylor 步骤之后才使用。

若有一个共振占据，则在其全部极化上冻结算子乘列是 $a_h J_h+O_\epsilon(h)$，左行同样，$a_h$ 是 (3) 用实际参数的值。导数左、右夹心后为相应的 $\partial a_h I+O_\epsilon(h)$，由双正交或对冻结等式求导可得。由 (5) 和增广逆，比较增广输入 $(U_h,0)$ 和 $(J_h f_h,-a_h f_h)$ 的像。第一分量之差为 $O_\epsilon(\sqrt h)$，第二分量之差为零至截断误差。故 $a_h f_h=O_\epsilon(\sqrt h)$，且
$$
 U_h=J_h f_h+O_{\epsilon,w}(\sqrt h),\qquad f_h=\check J_h U_h .
$$
此估计在任一稍大固定 $w$ 球也成立，故可对余项求固定阶导数。左乘 (5)，得[有限喷射 (6)](touch.md)同式。在原点 $U_h$ 的形式范数为一，故 $a_h=O_\epsilon(\sqrt h)$，$f_h$ 有非零全纯子列极限，得到
$$
 (a_\zeta D_w+a_z\cdot w+\ell)f=0 .
$$
在变动的形式范数中，$J_h$ 的 Gram 矩阵收敛到一个固定正矩阵。以该内积取模，最大点的二次上界无额外常数，因 $\|J_h f_h(0)\|=1+o(1)$。沿 $w=t a_\zeta$ 对正负实 $t$ 比较即得 (4)。若 $a_T$ 同时为零，本节只用第一层的非可逆条件。以上步骤给出的 $O_\epsilon(h)$ 界都只要求先固定行比、后取 $h\to0$。
