# 帽态的墙位移与混合响应

沿用 [体几何](geometry.md) 的记号。这一节在同一有限圆墙上工作，先按题设去除局域短程截断。结论是两个切口的**线性几何响应**之差可以直接化成完整位移响应，既无需令有限墙上的径向应力恒定，也无需把动力学弯曲矩的下一阶系数认成维数一的初级场。最后说明几何响应与实际开角核、UV 模算符之间仍需什么条件。

## 两种插入

令 $C=\cosh x$，$S=\sinh x$，墙在 $x_c$。公式中若只有墙值，则简记 $C=C_c$、$S=S_c$。$t>0$，$u=\cosh t$，$a=\tanh t$，$x>t$。将源写成 $\delta g=2gM$，约定体响应为 $-\int\mathrm{tr}(TM)dV$。只为计算旋转解析延拓后的 dS 不变单点响应，逐层保留

$$
(m,b)=\frac1{2\pi^2}\int_{\mathrm{dS}_3} (M^x{}_x,\operatorname{tr}_{\parallel}M)\,dV_{\mathrm{dS}_3}.
$$

这里单位 dS 几何上的积分只作用于有支撑的插入，分母来自单位三球面积。固定 $t>0,C_c<\infty$ 时下述插入在每一层只占有界的时间区间，须在积分后取 $t\downarrow0$。在各向同性单点函数上，数对 $(m,b)$ 等效于径向投影 $D$ 及切向投影 $1-D$ 的组合 $mD+b(1-D)/3$。表面混合矩也如此，只要取的是局部协变线性变分，切向散度按分布积分后为零，径向微分与切向积分交换。单列未被这种延拓包含的视界、交圈与缝合项。

颈部瞬时角切口及 null 通量的源分别为

$$
M_E=(0,e),\qquad M_N=(-n,n),\qquad
e=u(1-a C/S)^2,\qquad n=\frac{(C-u)^2}{u S^4}.
\tag{1}
$$

在 $x<t$ 两者都取零。第一项来自颈部 lapse $2\pi L u(S\cos\theta-aC)$ 的正部，积分测度为 $2\pi L^3S^2\sin\theta\,dx\,d\theta$。第二项是无迹的 null 跳面源。用 [体几何](geometry.md) 中的 $k=dX/d\lambda$，有 $k^x=a/S$、$C=uv+a\lambda$。以应力通量的符号取径向分量，得到

$$
2\pi^2L^4 S^3 m_N
=-4\pi^2L^4\int_1^{C/u}\frac{C-uv}{a}\frac{a^2}{S^2}\frac{S}{a}\,dv
=-2\pi^2L^4\frac{(C-u)^2}{uS}.
$$

这个计算固定的是源选择。若改用别的有限墙生成元，不能只因它在远离墙的区域相同就取同一个表面响应。

对 $v=v(x)$ 记 $G(v)=\tfrac12g^{-1}\mathcal L_{v\partial_x}g=(v',3v\coth x)$，撇号表 $\partial_x$。令

$$
f_t=\tfrac13 e\tanh x,\qquad h_t=-\tfrac13 n\tanh x,\qquad \lambda_t=-f_t'.
$$

直接求导给 $(f_t+h_t)'=n$，所以

$$
M_E=G(f_t)+\lambda_tD,\qquad
M_N=-G(h_t)+\lambda_t D.
\tag{2}
$$

$e,n$ 在 $x=t$ 二次为零，故一阶微分不会产生未计入的内端点。两体响应之差在所有半径上都是纯位移。这里须两种荷用同一个守恒体应力剖面，可以是随有限墙位置变化的剖面。记 $\Pi q=q(0^+)+q''(0^+)$，此处对 $t$ 求导。在每个固定的 $x>0$ 处有

$$
\begin{aligned}
\Pi e&=2(1+C^2/S^2),& \Pi n&=-2(C-1)/S^4,\\
f=\Pi f_t&=\frac43\coth(2x),&
h=\Pi h_t&=\frac{2(1-1/C)}{3S^3},&
\lambda=\Pi\lambda_t&=\frac{2}{3S^2C^2}.
\end{aligned}
\tag{3}
$$

体积分的下端可以一直保留 $t>0$，用 (2) 化为外墙项后再取投影，避免奇异的 $x=t=0$ 交换极限。

## 含压力与表面张量的有限墙恒等式

写 $P$ 为流减 UV 的体径向压力，$p$ 为流表面张量在流态的系数减 UV 表面张量在 UV 态的系数，$p_0$ 为同一个 UV 表面张量在两态的系数差。两墙项分别为

$$
E_\partial=-2\pi^2 L^3 S u(S-a C)^2 p,\qquad
N_\partial=-\frac{2\pi^2 L^3}{S u}(C-u)^2 p_0.
$$

第二式也可用切向通量核对。null 锥与墙相交在 $1\le v\le C/u$，诱导面积 $2\pi L^2dv$，未来单位法向与模向量切向投影的收缩是 $-2\pi L(C-uv)/S$。相乘积分即得上式。

暂略混合矩，记 $D_\gamma=P+3Cp/(LS)$，$D_0=P+3Cp_0/(LS)$。将 (3) 加到体恒等式上给

$$
\begin{aligned}
\Pi(N-E)
&=V_4\left[(2C^3-3C+1)P+
 \frac{3S(2C^2-1)}L p+\frac{3(C-1)}{LS}p_0\right]\\
&=V_4\left[\frac{S^2(2C^2-1)}C D_\gamma+
 (1-1/C)D_0\right].
\end{aligned}
\tag{4}
$$

其中 $V_4=4\pi^2L^4/3$。这是有限墙上的恒等式，保留了最后一项，未用 $p_0=p$。若在 $2C^3-3C+1$ 中先丢去常数一，便无法得到这两个正确的位移系数。

## 混合矩

以下记 $A=2\pi^2L^3S^3$，$J_j=(\nabla_{\mathrm n})^j K^a{}_b$ 为混合外曲率及其法向导数，$\mathrm n$ 为墙外法向。表面变分约定为

$$
\int\sqrt{|h_{\partial}|}\left(-\tfrac12\tau^{ab}\delta h_{\partial,ab}
+\sum_j\mathcal D_j:\delta J_j\right).
$$

对流及参考分别定义几何位移响应 $X_i$，其中 $i=\gamma,0$，$p_\gamma=p$，$\mathcal D_{j,i}$ 按照 $p_i$ 的同样规则取差，

$$
X_i=-LA\left(P+\frac{3C}{LS}p_i-
             \sum_j\mathcal D_{j,i}:\nabla_{\mathrm n} J_j\right).
$$

这就是 $G(v)$ 在守恒体内分部积分及在墙面取几何响应后，乘在 $v(x_c)$ 上的系数。$X_0$ 是 UV 位移算符的两态差，不等于 UV 真空的配分函数导数。纯径向 $\lambda D$ 的墙变分不动诱导度规。由 $\delta\nabla_{\mathrm n}=-\lambda\nabla_{\mathrm n}$ 在径向标量上的作用和 $\delta K^a{}_b=-\lambda K^a{}_b$ 可得

$$
\delta_\lambda J_j=-\sum_{k=0}^j
 (\nabla_{\mathrm n})^k(\lambda J_{j-k}).
$$

此处圆墙各 $J_j$ 为单位张量乘径向标量。由 (2) 直接得到投影后的完整几何等式

$$
\boxed{\Pi(N-E)=-fX_\gamma-hX_0+
 A\sum_j(\mathcal D_{j,0}-\mathcal D_{j,\gamma}):\delta_\lambda J_j .}
\tag{5}
$$

$\lambda$ 及其任意固定阶法向导数都是 $O(C^{-4})$。故有限个混合矩的差只须为 $o(C)$，末项即消失。未假设混合矩的一阶渐近或其算符内容。另一项满足 $-h X_0=V_4(1-1/C)(-X_0/(LA))$，若 UV 位移密度差趋零则也消失。$f-4/3=O(C^{-4})$。因而 $X_\gamma=o(C^4)$ 时可用 $4/3$ 替换 $f$，或在减去局部项时保留精确系数。

在同一源 Ward 约定下，若流和 UV 源随几何自然移动，$X_\gamma$ 是 $\partial_{x_c} W$，$W=-\log|Z_\gamma/Z_{\rm UV}|$。若显式截断耦合 $g_j$ 参与运动而角插入保持 $g_j$ 固定，链式法则给 $X_\gamma=\partial_{x_c} W-[\sum_j(\partial_{x_c}g_j)\partial_{g_j}W_{\rm single}]$，方括号取流减 UV。把这一几何位移进一步认成 $\partial_{\log\ell} W_{\rm ren}$，须给出实现球半径变化的同一源族及其局部减除。仅规定端点零源的实 Weyl 不变性不会给出流上此项。

## 测地截断和球半径导数

有一个能严格完成上述链式识别的源约定。把随球半径 $\ell$ 的定义函数写成长度 $z=2\ell e^{-x}$。在 $z=\epsilon$ 固定时 $\partial_{\log\ell}x_c=1$。所有显式调节耦合只依赖 $\epsilon$、固定物理源与体参数时，它们在这次运动中都固定，允许任意耦合混合和对数。

代表上的局部几何量也能准确写成墙数据。在有正则外法向测地领的精确双曲填充中，设 $s$ 为离墙的向外固有距离，$K$ 为墙的混合形算子。用平行标架把墙处切向量延伸，测地偏差方程和初值为

$$
J''=L^{-2}J,\quad J(0)=1,\quad J'(0)=K,\qquad
J(s)=\cosh(s/L)1+L\sinh(s/L)K.
$$

沿此外法线 $z=\epsilon e^{-s/L}$，且 $h_s(v,w)=h_c(J(s)v,J(s)w)$。取 $z^2h_s/L^2$ 的极限得到

$$
\widehat h(v,w)=\frac{\epsilon^2}{L^2}
 h_c\left(\frac{1+LK}{2}v,\frac{1+LK}{2}w\right).
$$

圆墙上 $LK=\coth x_c$，右边正是 $\ell^2 d\Omega_3^2$。因此若所有代表上的源及局部减除均按这个几何关系计入同一个表面变分，包括其 $K$ 响应，则

$$
X_\gamma=\left.\partial_{\log\ell}W(\epsilon,\ell)\right|_\epsilon
$$

在有限墙上成立。若减除后的 $W$ 在 $\log\ell$ 上局部分布收敛，导数也分布收敛，且在紧区间上 $f-4/3$ 连同所有固定阶 $\log\ell$ 导数都趋零。这样传递 $fX_\gamma$ 无须对余项另作逐点可微假设。

另一常用约定是墙源只显式依赖 $r=\log(\ell/(L\sinh x_c))$。此时对几何部分取导给 $X_\gamma=(\partial_{x_c}|_\ell+\coth x_c\,\partial_{\log\ell}|_{x_c})W$，因为该方向作用在 $r$ 上为零。若固定 $x_c$ 的局部分布族收敛，沿 $x_c\to\infty$ 再用平移光滑窗作弱有限部，第一项由分部积分趋零，第二项给同一球半径导数。

这些约定针对流上如何比较不同球半径。题设单位圆球上的定义函数等于此处 $z/\ell$。含对数时必须随代表一致地移动减除。上面的 Jacobi 公式在光滑双曲几何族上证明所用关系，未规定任意跳面所需的变分延拓，也没有从题面推出流上全族的分布收敛。

## 改变有限墙投影

存在一种只改 $O(C_c^{-1})$ 系数的投影，可在墙上精确消掉 $X_0$。令

$$
\Pi_c=1+\alpha_c\partial_t+\beta_c\partial_t^2\big|_{0^+},\qquad
\beta_c=\frac{C_c-1}{C_c+1},\qquad
2\alpha_c=(1+\beta_c)\tanh x_c+2\beta_c\coth x_c-4 ,
$$

其中常数项同样取 $0^+$。径向求导时 $\alpha_c,\beta_c$ 是固定数。由于 $S^4 n=C^2/u-2C+u$，墙上 $\Pi_c n=0$，$\Pi_c h_t=0$，$\Pi_c f_t=4/3$。共同的径向余量为

$$
\Pi_c\lambda_t=\frac13\left(\frac{2\beta_c}{S^2}
                     -\frac{1+\beta_c}{C^2}\right).
$$

它及所有固定阶径向导数在墙处是 $O(C_c^{-3})$。因此 (5) 在改投影后只需混合矩差 $o(1)$，无须对 $X_0$ 作任何估计。若使用这一办法，必须证明取极限的整个待投影表达式的一、二阶导数为 $o(C_c)$，或另外控制投影差。一个系数恰为 $O(C_c)$ 的周长项即可使二者差一个常数。后文的交圈估计对原 $\Pi$ 成立，改用 $\Pi_c$ 时须相应加强，不能逐项把调节投影视作恒等。

另一个简单的检验是 $\partial_t n|_{0^+}=0$，$\partial_t e|_{0^+}=-2\coth x$，故 $\partial_t(N-E)|_{0^+}=2X_\gamma/3$ 对上述几何响应精确成立。奇部检验本身不给熵不等式。

## 交圈与局域切口修正

若两边体视界荷是同一状态中同一算符在同一分叉面上的期望，便逐点相消。墙上视界交圈长度为 $2\pi L\sqrt{C^2-u^2}/u$。定义倾斜角 $\sin\theta=\sinh t/S$。若剩余交圈项为长度乘光滑角密度 $q_C(\theta)$，则

$$
\Pi\left(2\pi L S\frac{\cos\theta}{u}q_C(\theta)\right)
=\frac{2\pi L}{S}\left(q_C''(0)-q_C(0)\right).
$$

因而 $q_C(0),q_C''(0)=o(C)$ 就够。这里导数是对倾斜角求的。若接触项单独选用退化的 null 单位法向而在 $\theta=0$ 有极点，需要先证明其组合光滑。

对 null 切口直接定义的局域荷，还可检验法向处理的稳定性。把 $\xi$ 改为 $\xi-\chi(x_c-x)\xi^x\partial_x$，$\chi$ 在墙上为一并支在固定宽度的墙领内，有限阶导数有界。若插入只取该向量与切口跳变梯度的对称乘积，(1) 中 $m_N$ 变为 $(1-\chi)m_N$，切向迹不动。投影后 $S^3\Pi m_N=2(C-1)/S$ 有界。于是若流减 UV 的体压力在该墙领中按 $dx$ 的 $L^1$ 范数趋零，表面混合矩的 UV 两态差为 $o(1)$，此种修正无有限影响。

这个检验没有把开角演化从空间切口搬到光锥。后一种搬运可扫过整片墙，此时有法向功，不能用仅支在切口的估计替代。特别是当相同几何位移响应 $X_0$ 作用在两种源上时，整片差的系数为 $-(f+h)$，量级为一，而孤立 null 项的系数 $-h$ 量级为 $C^{-3}$。即使 $X_0/(LA)\to0$ 也不能由此忽略整片功。

## 未闭合的识别

式 (5) 确立的是给定跳面源、共同体应力和完整线性表面响应的代数约化。要应用到实际比较，还须识别瞬时开角核的绝对生成元、同一 UV 切口的 null 模插入以及各自的法向功和缝合因子。周期角微分同胚不能检验绝对常数，非静态核的对数也不能直接代替瞬时生成元，见 [开角核的限制](wall.md#开角核的限制)。题设对光滑共形代表的约束本身没有逐项给出这些识别。上述条件推论不声称已经普遍证明 $\Pi(N-E)=-(4/3)\partial_{\log\ell}W$。

## 面基底的具体检验

瞬时生成元若只用裸坐标导数定义，连有限投影也可能依赖面基底。下面的变化对所有端点一并施行，完全不改整周核。它检验的是证明中的识别，不能用来改变题目的 $\Delta F$。

在欧氏双曲面模型中记球心时间方向为 $e_C$，两个正交空间方向为 $e_0,e_3$。角平面由 $e_0$ 和 $b=\sinh t\,e_C+\cosh t\,e_3$ 张成。开角面单位法向为 $m_\tau=\cos\tau\,e_0-\sin\tau\,b$，面上 $X\cdot m_\tau=0$，取 $X\cdot(\sin\tau\,e_0+\cos\tau\,b)\ge0$ 的半面。墙单位法向为 $\mathrm n=(CX-e_C)/S$。于是

$$
-\mathrm n\cdot m_\tau=\frac{\sinh t\sin\tau}{S},\qquad
\operatorname{area}(\text{面}_{0}\cap\text{墙})
=2\pi L^2S^2\left(1-\frac{C\tanh t}{S}\right).
$$

取独立边界三维共形标量 $\chi$，加质量 $m>0$，体理论不动。令墙变量 $\chi_{\rm wall}=(\ell/(LS))^{1/2}\chi_{\ell}$，即在半径 $LS$ 的墙上取质量 $m\ell/(LS)$。在有限调节下对每个角核作面变量基底的相同变化

$$
B_\tau=\frac{\eta}{L}\int_{\text{面}_\tau\cap\text{墙}}
\sqrt s\,(-\mathrm n\cdot m_\tau)\,\chi_{\rm wall}^2,
\qquad
K'_{21}=e^{B_{\tau_2}}K_{21}e^{-B_{\tau_1}} .
$$

$\eta$ 为任意实常数。可先用有限维近似，以下只需 $\eta=0$ 的一阶插入，不主张指数复合算符的独立连续极限。中间面乘子逐对相消，$B_0=B_{2\pi}=0$，故整周核、其对数、切口态及闭球振幅均原样保留。$B_\tau$ 在反射下为奇，实对角乘子仍满足反射缝合。若 $H_0$ 从 $-\partial_{\tau_2}K_{21}|_{\tau_2=\tau_1=0}$ 裸求导，则变为 $H_0-\dot B_0$。以 $E=2\pi\langle H_0\rangle$ 为约定，有

$$
\langle\dot B_0\rangle
=2\pi\eta\ell\left(\sinh t-\frac{C}{S}\frac{\sinh^2t}{u}\right)
\langle\chi_{\ell}^2\rangle,
\qquad
\Pi\delta E=8\pi^2\eta\ell\frac{C}{S}\langle\chi_{\ell}^2\rangle .
$$

以同一短程减除取流减 UV，在圆球上差为

$$
\langle\chi_{\ell}^2\rangle_m-\langle\chi_{\ell}^2\rangle_0
=-\frac{m^2}{2\pi^2\ell^3}\sum_{j=1}^\infty
\frac{j^2}{\lambda_j(\lambda_j+m^2)}<0,
\qquad \lambda_j=\frac{j^2-1/4}{\ell^2}.
$$

这是两逆算子之差的对角元。三球上 $j-1$ 次球谐维数 $j^2$，Laplace 本征值 $(j^2-1)/\ell^2$，加共形质量 $3/(4\ell^2)$ 即得。差级数绝对收敛。故改基底可给裸导数带来有限非零的相对投影，即使体内根本没有流。这个面项的载体是整个外墙帽，不能并入仅支在交圈上的光滑密度。

若用协变开角导数，变换末面时同时扣去 $(\partial_\tau e^{B_\tau})e^{-B_\tau}$ 对核的作用，以上变化严格为零。等效地可在物理缝合约定中一直保留相应面变分。这个例子说明闭合振幅及由整周核定义的模能量无法单独检验裸瞬时导数，且明确给出了补偿项。它没有给协变导数本身制造新的物理参数。
