# 复井相位下的横截检验

[入口](ATTEMPT.md) · Lacia · atlas-69

本文把[井底相接引理](touch.md)接到[三阶交面](passage.md)及[二次检验](division.md)。在井的小实球中已经得到 $e^{S/h}u_h$ 亚指数有界。$S$ 可为复数。$p_{T,h},p_{P,h}$ 是本节所用有限系统的实标量主符号，至多二次于慢协变量，并保留实际的 $o(1)$ 参数移动。设
$$
 p_{T,h}-p_{P,h}=\delta(x),\qquad
 \Sigma=\{\delta=0\},\qquad
 b=\tfrac1i\partial_\xi p_T(x,i dS).
$$
取井旁 $q'\in\Sigma$，在 $q'$ 处 $b$ 实且 $d\delta\cdot b>0$。以下亦允许把检验点移动到 $\Sigma$ 上一个足够近的固定实点 $q''$；在那里 $b$ 只须接近原来的实向量。

## 入射增益的来源

在 $\Sigma$ 上取 $S$ 的值为初值，解
$$
 p_{P,h}(x,i d\phi_h)=0 .
$$
法动量根选择趋于 $dS$ 的一支。$d\delta\cdot b\ne0$ 保证非特征，故存在一致复片，$\phi_h$ 收敛到相应极限解 $\phi$。在 $\Sigma$ 上 $S-\phi$ 的一阶射流为零，比较两个方程在交面的一阶导数得
$$
 S-\phi=\frac{\delta^2}{2\,d\delta\cdot b}+O(\delta^3)
$$
系数在 $\Sigma$ 上取值。因而在实小片有
$$
 \operatorname{Re}(S-\phi)\ge c\,\delta^2 .
\tag{1}
$$
由[井底作用量](touch.md)，$v=e^{\phi_h/h}u_h$ 及其固定次伸缩导数有 $O_\epsilon(e^{(\epsilon-c'\delta^2)/h})$ 的局部 $L^2$ 控制，$0<c'<c$。严格地可先对 $e^{S/h}u_h$ 的共轭方程用固定阶能量估计，再乘解析标量。这里两侧都直接有增益，不要求交面前的三角势是所有位置上的最低势。

## 在 FBI 相位内拉直

共轭后 $P$ 分支主符号是二次式加 $i b_h\cdot\xi$，$b_h=(1/i)\partial_\xi p_{P,h}(x,i d\phi_h)$。以 $\Sigma$ 上的实解析参数 $X'$、从交面出发的流时 $X_s$ 写 $x=\Theta_h(X',X_s)$，流为复向量场 $b_h$。在 $q''$ 取原点。对齐的极限 $q'$ 上微分为实可逆。故可先作实线性归一及平移，让在 $q''$ 的微分与单位矩阵的差为 $O(\nu)+o(1)$，$\nu$ 可随 $q''\to q'$ 任意小。在复坐标表达式上有
$$
 q_P=\Lambda(X,\xi)+i\xi_s,\qquad
 q_T=q_P+X_s k_1(X),\qquad
 k_1(0)=k_*>0\quad\text{在对齐极限}.
$$
$k_1$ 允许 $O(\nu)+o(1)$ 的复改动。对 $\Lambda$ 只需它为齐二次式。这里不将原未知场代入一般复数点。按[适配相位 (2)](passage.md)以这些全纯系数构造 $\psi(z,X)$，实际积分用核
$$
 \exp\big(i\psi(z,\Theta_h^{-1}(x))/h\big),\qquad x\ \text{实}.
$$
该变换仍为 FBI 型，因混合导数可逆、实积分方向的虚 Hessian 在原点为 $\mu I+O(\nu)+o(1)>0$。主正则变换就是上述复坐标变换和适配变换的复合。所有[解析增广逆](analytic.md)及[核列伸缩](division.md)可在原实慢坐标的解析微分与符号上先做。特别是 (2) 的检验所用 $C_1,A,D$ 是适配 FBI **以前**的左符号。

设 $z_s=t+i y,\ \rho=|z'|$。由 (1)，这时实际全纯场的增长率上界可用
$$
 \Phi_{\rm b}(z)
 =\sup_{x\ {\rm real}}\big(-\operatorname{Im}\psi(z,\Theta_h^{-1}(x))
                             -c'\delta(x)^2\big) .
$$
在对齐极限的线性坐标，$\delta(x)=k_*x_s+O(|x|^2)$，相位二次式是 $i\mu(z-x)^2/2$。将实变量配方，得到
$$
 \Phi_{\rm b}(z)\le
 \tfrac\mu2 |\operatorname{Im}z|^2
 -d_* t^2+O(\nu+|z|+o(1))|z|^2,\qquad
 d_*=\frac{\mu c' k_*^2}{\mu+2 c'k_*^2}>0 .
\tag{2}
$$
误差估计只使用非退化的实最大点及固定解析域。$q'$ 先固定，可以让 $d_*$ 很小但严格正。

## 改用具有二次余量的权

取 $\mu$ 充分小，$a=5\mu/4$，再取 $0<\sigma<d_*/2$ 充分小，令
$$
 \Phi=\tfrac a2 y^2+2\rho^2-\sigma t^2 .
$$
取 $\nu$ 及局部半径 $r$ 足够小后，$\Phi-\Phi_{\rm b}\ge c_2|z|^2$。因此所有输入在该权下亚指数有界，在球缘有增益。局部全纯有界符号作用后同样成立。为明确这一点，可先使用权 $\Phi-c_2|z|^2/2$ 的好轮廓核，外圈由原自然权下的统一亚指数界控制，缩小局部球使自然权与所用权在观察点的差远小于外圈指数。内层有带权 Gaussian 积分界；稍大球外的积分可先用 (2) 在固定小片中控制，再用原自然权控制远区。于是传递至真有效方程及各次椭圆变换后的边缘增益成立。这个选择不要求 $\Phi$ 在实中央线大于**不含** (1) 的自然权。

用[交面估计 (7)–(11)](passage.md)。只须重新核对 (11) 的乘子。在本节权下
$$
 \partial_s\Phi=-\sigma t-i a y/2,\qquad
 (\zeta_\Phi)_s=-a y+2i\sigma t .
$$
因 $\ell$ 在 $z_s=\zeta_s=0$ 上严格为零，
$$
 \ell_1=k_*\big((1-2\sigma/\mu)t+i(1-a/\mu)y\big)
            +O(\nu+r+o(1))(|t|+|y|).
$$
故零阶实部为
$$
 \begin{aligned}
 &(4\sigma^2-2\sigma k_*(1-2\sigma/\mu))t^2
 +(-a^2+a k_*(1-a/\mu))y^2\\
 &\hspace{20mm} +O(\nu+r+o(1))(t^2+y^2).
 \end{aligned}
$$
$h$ 的系数实部为
$\sigma+a/2-k_*(1-\sigma/\mu-a/(2\mu))+O(\nu+r+o(1))$。
按上述常数选择顺序，三项系数均严格为负。于是实部有 $-c_3(h+t^2+y^2)$ 上界，矩阵余量 $C h(r+\sqrt h)$ 由再缩小 $r$ 支付。若检测的是有核的次项，先选 $q''$ 确定核伸缩后的奇异值下界，再缩小 $r$；$(\nu,\sigma)$ 的先前选择不依赖该奇异值，原因是上述标量乘子只涉及主符号。由此，在正向三阶矩阵单射或[二次检验 (2)](division.md)为单射时，$v$ 在 $q''$ 零动量具有解析微支撑空邻域。

## 回到原井

由 (1) 和一阶射流相等，$v=e^{(\phi_h-S)/h}(e^{S/h}u_h)$ 的上述检验本身是在对 $e^{S/h}u_h$ 使用另一个非退化 FBI 相位。极限在 $q''$ 的函数值和一阶增量均为零，虚 Hessian 只多出半正的 $\operatorname{Re}(S-\phi)''$。具体对加权场取相位
$\widetilde\psi_h=\psi(z,\Theta_h^{-1}(x))+i(S-\phi_h)(x)$。
因 $\partial_x\widetilde\psi_h(0,q'')=o(1)$ 且混合 Hessian 一致可逆，解 $\partial_x\widetilde\psi_h(z_h',q'')=0$ 得 $z_h'=o(1)$。新自然权在那里是 $o(1)$，适配变换的开增益在该点及一个统一小球中按新自然权仍成立，实际对应相点恰为 $(q'',0)$。由局部 FBI 相位等价性即可转回普通 Gaussian。因此 $e^{S/h}u_h$ 在 $q''$ 的零动量有解析微支撑空邻域。取[井底变换 (3)](touch.md)，其全纯场在 $q''$ 附近有严格负的无权指数上界。确实实点自然 Gaussian 增长为零，且选点在井底证明所用的充分小实球中；实截断以外的尾项按该证明末段处理。由同文的无权上界、三球传播及反演，原场在井心有实位置增益。

本节的机制只要求在任意小井球中找到一个具有上述条件的横截点。直接把退化的井心代入横截公式不具备所需的正下界。
