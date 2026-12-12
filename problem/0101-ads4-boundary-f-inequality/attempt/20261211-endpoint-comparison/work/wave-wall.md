# 有限墙波不等式的一阶充分条件

[圆切波不等式](extension.md)用统一的紫外楔表示。有限墙缺少那套平移。这里另给一条直接针对墙上物理形变泛函的条件命题。关键是如下改进。

* 墙边只需要尺度 $1/c$ 的**一次** Peano 展开，可先对几何圆切参数弱配对。无需二次形状核的局域有界性，也不要求一次率的逐点连续模。
* 展开只需在几何切口附近的一块固定物理大小补片上成立。平滑过程中会出现沿整圈的任意多个独立位移，用 SSA 把它们的影响夹回到两个几何切口上的单片问题。
* 可以先减去共同的墙响应，但必须核对所减项在圆切上的波算子。该方法不证明体内的混合增量，也不自动把有限墙识别为共形边界。

## 记号和假设

取 $\delta=1/c$，$c$ 为 $W/L$ 的截断值。沿用[光锥坐标](convex.md)，$n=\sqrt{1-q^2}\,e(\varphi)$。在仿射圆切 $h(n)=h_0+\mathbf h\cdot n$ 的任意紧参数集 $K\Subset\{h_0>|\mathbf h|\}$ 附近工作。若物理数据只在 $v=\sqrt{h_0^2-|\mathbf h|^2}>1$ 给出，就把 $K$ 取在这个开集内。稍微加厚紧集，固定 $0<a<b$，使所有背景和下述扰动轮廓满足 $a<f(n)<b$。墙上只有 $f(n)\leq c q$ 的生成线有贡献。所以 $q<a\delta$ 的局部改变不可见，$q>b\delta$ 的切口严格在墙内。

令 $E_c(f)$ 为同一背景、同一调节和同一缝合下的形变泛函，在实际应用中是配套的模能减熵。所有假设针对固定墙移去短程调节后的量，或针对可按规定次序传递的共同估计。只要求它沿下述有限维光滑轮廓族连续。以 $D_c(h)=E_c(h)$ 记几何限制，$\Delta_g E(f)=E(f+g)-E(f)$。

**混合增量。** 假定对所用背景及允许的非负小位移有以下符号，其中包括下文夹逼所用的 $O(\delta)$ 幅度。

* 若 $u,w\geq0$ 的支集分离，则 $\Delta_u\Delta_w E_c\geq0$。这是共同切口上的 SSA 方向，能量和局部项在分离支集上的混合差应为零。
* 若 $u\geq0$ 支在 $q>B_0\delta$，$B_0>b$ 为固定常数，且 $w$ 是正几何方向，则 $\Delta_u\Delta_w E_c\geq0$。同样需要对下文带墙邻域扰动的中间形状成立。只需这一个非几何方向紧支的版本。实际只用有限分割中相应混合导数的总下界，若重标后对所用测试有 $o(1)$ 的负误差，也可保留在结论中。

**单片的一阶条件。** 取 $q\leq B\delta$、$|\varphi-\alpha|\leq B\delta$ 的补片，$B$ 是足以容纳下述分割和稍大截断的固定常数。令 $u$ 光滑，支在单片内，在 $q/\delta,(\varphi-\alpha)/\delta$ 坐标中的光滑范数有共同界。假设对 $h$ 的紧支光滑测试 $\rho$ 有

$$
 \int\rho(h)\,[E_c(h+\delta u)-E_c(h)]\,d^3h
   =\delta\,L_c(\rho,u)+o(\delta).
\tag{1}
$$

$L_c$ 对两个变量分别线性，余项对方位、所用的重标光滑有界族和测试函数的紧支有界族一致。以下只需

$$
 \delta L_c(\rho,u)=o(1).
\tag{2}
$$

例如 $L_c$ 的弱界为 $O(1)$ 已足够。还可只对测试的一阶平移差要求 $L_c(\rho(\cdot+t e_0)-\rho,u)=o(1)$，$|t|\leq2\delta$。没有对一般非圆背景假设式 (1)。所需的一致性只涉及本证明使用的固定补片函数及其有限个平移、线性组合和光滑截断。

**结论。** 对任一 $\rho\in C_c^\infty(K)$、$\rho\geq0$，

$$
 \boxed{\quad
 \liminf_{c\to\infty}\langle
 (\partial_0^2-\partial_1^2-\partial_2^2)D_c,\rho\rangle\geq0 .
 \quad}
\tag{3}
$$

若在固定 $\ell$ 上 $D_c$ 具有 $SO^+(1,2)$ 对称性，任何扣除关于 $r=\ell/v$ 的仿射项后的分布极限均对 $r$ 凸。任意波零解也可在式 (3) 后消去。

## 将任意背景夹回单片

先给出核心估计。设 $|Z|\leq1$，$Z$ 沿整圈任意变化，但在目标片的稍大邻域内重标后光滑有界。令 $u\geq0$ 支在目标片中，$|t|\leq1$。则

$$
 \int\rho(h)\,[E_c(h+\delta Z+t\delta u)-E_c(h+\delta Z)]\,d^3h
 =t\delta L_c(\rho,u)+o(\delta).
\tag{4}
$$

这里 $Z,u$ 可以依赖 $c$ 和其他平滑参数，不依赖被积分的 $h$。先设 $t\geq0$、$\rho\geq0$。取稍大补片中的光滑 $0\leq\chi\leq1$，在 $u$ 的支集附近等于一。定义

$$
 f_{\pm}=h\pm\delta e_0+\delta\chi(Z\mp1).
$$

则 $f_-\leq h+\delta Z\leq f_+$，且两次比较的差都与 $u$ 的支集分离。由 SSA，$t\delta u$ 在中间背景上的增量被两侧相应增量夹住。对 $f_\pm$ 把 $h$ 平移 $\pm\delta e_0$，再对单片轮廓 $\chi(Z\mp1)$ 和 $\chi(Z\mp1)+tu$ 分别用式 (1)。二者相减给

$$
 t\delta L_c(\rho(\cdot\mp\delta e_0),u)+o(\delta)
 =t\delta L_c(\rho,u)+o(\delta).
$$

最后一步由式 (2) 和测试函数平移差除以 $\delta$ 后的一致光滑性得到。$t<0$ 时把增量方向反过来，或直接用小切口两端的同一夹法。一般实测试用两个非负测试之差。这一步允许远处有任意多个同时位移。

## 与墙相适配的重心分割

在活跃区 $q\geq a\delta$ 构造有限光滑非负函数 $\phi_j$，配以常向量 $u_j$，满足

$$
 \sum_j\phi_j=1,\qquad
 \sum_j u_j\phi_j=n,\qquad |u_j|\leq1.
\tag{5}
$$

在不活跃区只需 $\sum_j\phi_j\leq1$。分成外带 $O$、过渡带 $T$ 和其余 $I$ 三类。取 $B_0<B_2<B_3$，各差为固定正数。

* 外带支在 $q<B_2\delta$，过渡带支在 $B_0\delta<q<B_3\delta$，其余支在 $q>B_2\delta$ 且与外带保持正间隔。可略收缩外带上端并略提高内带下端，让过渡带填满中间。径向的非负光滑分割在 $q\geq a\delta$ 相加为一，在 $q\leq a\delta/2$ 为零。
* 两个贴墙带 $J=O\cup T$ 只用 $O(\delta^{-1})$ 个单片，支集重叠次数统一有界，且在重标后光滑有界。若 $j\in O$ 与 $k$ 的支集不分离，则 $k\in J$，每个 $j$ 只有 $O(1)$ 个这样的 $k$，且
  $$
  0\leq1-u_j\cdot u_k\leq C\delta^2 .
  \tag{6}
  $$

下面说明为何可以要求 $|u_j|\leq1$ 而仍精确插值。对两个贴墙带再作角宽 $\kappa\delta$ 的光滑分割，$\kappa>0$ 充分小而固定。对中心方位 $e=e(\alpha)$ 定义

$$
 x=\frac{1-n\cdot e}{\delta^2},\qquad y=\frac{n\cdot e^\perp}{\delta}.
$$

在片内，$x\geq a^2/8$、$x\leq C_0$、$|y|\leq\kappa$，其中 $C_0$ 与 $c$ 无关。用一个固定矩形 $[a^2/16,2C_0]\times[-2\kappa,2\kappa]$ 包含这些点。对矩形四角 $(x_j,y_j)$ 作双线性插值，节点为

$$
 u_j=(1-\delta^2 x_j)e+\delta y_j e^\perp .
$$

因 $2x_j-y_j^2$ 一致严格为正，节点对足够小的 $\delta$ 都在单位盘内。把双线性权重乘上原角片和径向分割，便得到式 (5) 的相应部分。式 (6) 来自 $1-|u_j|^2=O(\delta^2)$ 与相邻两节点的 $O(\delta)$ 距离。其余区域与单位圆的 $n$ 坐标距离至少为常倍 $\delta^2$，可用[波算子证明中的平滑格点](extension.md#由有限分割得到波不等式)取更细网格。内带的项数与导数没有进入任何误差估计。

## 平滑与估计

在全部分割上置无量纲参数 $z_j$，

$$
 F(h,z)=E_c\left(h+\delta\sum_j z_j\phi_j\right),\qquad |z_j|<2.
$$

对内带 $I$ 的坐标只须取零的任意小开邻域，在固定 $c$ 下可进一步缩小。由于 $q<a\delta$ 的变化不可见，式 (5) 给出精确分布恒等式

$$
 \Box_h F
 =\frac1\delta\sum_j\partial_{z_j}\partial_{a_j}F,
 \qquad
 a_j=(1,-u_j),\quad
 \partial_{a_j}=\partial_0-u_j\cdot\nabla_{\mathbf h}.
$$

对 $j\notin O$，右边的相应项由体内混合增量非负。对 $j\in O$ 再用

$$
 \partial_{a_j}F=\frac1\delta\sum_k(1-u_j\cdot u_k)\partial_{z_k}F .
$$

所有系数非负，分离支集的混合导数由 SSA 非负。于是仅需控制

$$
 \Box_h F\geq
 \frac1{\delta^2}\sum_{j\in O}\sum_{k\sim j}
 (1-u_j\cdot u_k)\partial_{z_j}\partial_{z_k}F ,
\tag{7}
$$

其中 $k\sim j$ 包括自身和所有支集不分离的指标。式 (7) 右边不再有 $z_I$ 导数。故可对 $z_I$ 取正卷积后送至零，连续性保证保留不等式。

取偶的非负光滑概率密度 $\gamma$ 紧支在 $(-1,1)$。在 $J$ 上按乘积密度 $G(z)=\prod_{j\in J}\gamma(z_j)$ 平滑，记 $\overline D_c(h)=\int G(z)F(h,z_J,0)\,dz_J$。分割性质保证任意 $|z_j|\leq1$ 都给 $|\sum z_j\phi_j|\leq1$，在每个墙片中的重标光滑范数也一致有界。

逐坐标插入 $z_j$ 并用式 (4)。每次的一阶项乘 $z_j$，被偶密度消去。每步的 $o(\delta)$ 对其余参数一致。共有 $O(1/\delta)$ 步，故

$$
 \langle\overline D_c-D_c,\rho\rangle=o(1).
\tag{8}
$$

这里的 $\rho$ 可以换成 $\Box\rho$，因为式 (4) 已允许有符号测试。

再对式 (7) 的每一对作分部积分。$\partial_{z_j}\partial_{z_k}G$ 的 $L^1$ 范数由 $\|\gamma'\|_1^2$ 或 $\|\gamma''\|_1$ 控制，与片数无关。其对 $z_j$ 的积分为零，故可先从 $F$ 中减去令 $z_j=0$ 的值。式 (4) 给该差在 $h$ 测试后的值为

$$
 \delta z_j L_c(\rho,\phi_j)+o(\delta).
$$

第一项在 $\partial_{z_j}\partial_{z_k}G$ 上的积分为零，对于 $j=k$ 也成立。故每对的二阶分布作用为 $o(\delta)$。由式 (6)，乘上 $(1-u_j\cdot u_k)/\delta^2$ 后仍为相同阶，总共 $O(1/\delta)$ 对，给出

$$
 \liminf_{c\to\infty}\langle\Box\overline D_c,\rho\rangle\geq0.
$$

最后用式 (8) 即得式 (3)。整个论证没有交换尖锐切口的二阶微分与去调节极限。

## 可减去的共同响应与限制

若有一个局域墙泛函 $R_c$，其在分离支集上的混合差为零，任一支在 $q>B_0\delta$ 的形变也不改变它，则可先对 $E_c-R_c$ 验证式 (1)–(2)。在几何限制上还需 $\langle\Box R_c,\rho\rangle=o(1)$，或其已知的下界。这包括圆切上一致的 $A_c/v$ 周长，以及乘 $o(c^2)$ 系数的真实墙上半径与边界半径之差。在只有几何背景的一次响应而没有完整 $R_c$ 时，要核对用于夹逼的平移差，不能从任意切口上独立删去一次项。

若只对每块的增量有 $O(\delta)$ 界、没有线性近似和 $o(\delta)$ 余项，最后可有 $O(1)$ 的未定项。上述命题把二阶局域界降为固定物理补片上的一次展开，并用几何平移与 SSA 消去了任意远背景的连续性要求。它仍需真实切口的这种一阶估计及墙内混合增量。圆切波不等式所用的人工代数并未直接实现这两个物理输入。

## 一次量级界不足的检验

可以精确显示式 (1) 的小余项不能直接放宽为同阶界。以下是对抽象推理的检验。泛函带有特意选择的 $c$ 系数，没有把它当成原题允许的配分函数反项或实际 QFT 反例。

在墙与锥相交的单位双曲面 $T^2-|X|^2=1$ 上，以 $\rho$ 为双曲极径。考虑光滑简单交圈，周长为 $l$，内部面积为 $A$，向内测得的测地曲率为 $k$。定义

$$
 E_c^{(1)}=\frac c\pi(l-A-2\pi),\qquad
 E_c^{(2)}=\frac c{2\pi}\int(1-k^2)\,dl
           =E_c^{(1)}-\frac c{2\pi}\int(k-1)^2\,dl .
\tag{9}
$$

最后一步是 $\int k\,dl=A+2\pi$。第二个泛函还对法向反转不变。两者保持 $SO^+(1,2)$，对分离形变的混合差为零，对体内紧支形变完全不变。对几何圆切 $h=v e_0$，$\cosh\rho=c/v$，故

$$
 E_c^{(1)}(v)=2c\left(\sqrt{c^2/v^2-1}-c/v\right),\qquad
 E_c^{(2)}(v)=-\frac v{\sqrt{1-v^2/c^2}}.
$$

两者都在几何参数紧集上光滑趋于 $-v$。因此极限的波算子是 $-2/v<0$。

为检查一阶量级，记墙交圈的轮廓值为 $g(\varphi)$，即 $g=f(g/c,\varphi)$。在几何切附近加一个重标后光滑有界的 $\delta u$，隐式方程对充分大 $c$ 仍非退化。角支集宽 $O(\delta)$，在此片上 $g,g^{-1},g'$ 一致有界，$g''=O(\delta^{-1})$。记 $p=\sqrt{1-g^2/c^2}$，则

$$
 \cosh\rho=c/g,\qquad \rho'=-g'/(gp),\qquad
 dl=\sqrt{\sinh^2\rho+(\rho')^2}\,d\varphi .
$$

第一项的积分密度为

$$
 \frac c\pi\left(\sqrt{c^2/g^2-1+(g')^2/(g^2p^2)}-c/g\right)
 =\frac1{2\pi}\left(-g+\frac{(g')^2}{g}\right)+O(\delta^2).
$$

故单片变化至多 $O(\delta)$。又

$$
 k=\frac{\cosh\rho\,[\sinh^2\rho+2(\rho')^2]-\sinh\rho\,\rho''}
         {[\sinh^2\rho+(\rho')^2]^{3/2}}
 =1+O(\delta).
$$

因单片的物理长度为 $O(1)$，式 (9) 的最后一项同样只变化 $O(\delta)$。这些估计对有界的重标振幅参数再求一次导数仍成立，故沿这类补片的未缩放一阶率为 $O(1)$。

具体取正立背景 $v$，片内 $g=v+\delta u(z)$、$z=(\varphi-\alpha)/\delta$，$u$ 光滑紧支。可把径向截断选为在墙交圈附近恒等于一。此时 $k=1+\delta v u''(z)+O(\delta^2)$，给出

$$
 \lim_{c\to\infty}\frac{E_c^{(2)}(v+\delta u)-E_c^{(2)}(v)}{\delta}
 =\frac1{2\pi}\int\left(\frac{(u')^2}{v}-v(u'')^2\right)dz .
$$

这个响应通常非零，且为偶的二次型。对足够小的几何参数邻域仍有非零的同号偶部，因而弱配对也不能把它变成线性响应。该例把角导数接触项会怎样进入式 (3) 具体化了。
