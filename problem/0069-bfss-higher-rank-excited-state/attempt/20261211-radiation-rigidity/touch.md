# 椭圆井底与正则能面在同一点相接

[入口](ATTEMPT.md) · Lacia · atlas-69

这里给出一个局部解析引理，供[首个特殊行比](tangent.md)使用。它与[内井的小作用量](inner.md)不同，允许在同一位置、同一动量上有一个额外的实特征。针对的位置及动量变量均为实的，维数任意固定。

## 引理

设一列局部场 $u_h$ 在实位置亚指数有界，存在实位置球 $U\ni0$ 使 $\operatorname{MS}_a(u_h)\cap T^*U\subset\{(0,0)\}$，即在此位置球中检查全部实动量，并有[无穷动量剔除](analytic.md)。在该相点有同文 (4) 的局部增广约化与恢复。有限矩阵系统的两个对角左符号为
$$
 p_{T,h}(x,\xi) I+O(h),\qquad p_{P,h}(x,\xi) I+O(h),
$$
非对角为 $O(h)$，所有余项在统一复域是相应 $h$ 幂乘有界解析符号，方程误差在自然权下指数小。两实标量符号 $p_{T,h},p_{P,h}$ 以任意速度在固定复片收敛到 $p_T,p_P$，并且
$$
 p_T(0)=dp_T(0)=0,\qquad p_T''(0)>0,\qquad
 p_P(0)=0,\quad dp_P(0)\ne0 .
\tag{1}
$$
这里正定性是完整相空间上的二次形式。允许有实磁交叉项。

令 $S$ 为 $p_T(x,i\,dS)=0$ 的局部解析相位，$S(0)=dS(0)=0$，$\operatorname{Re} S''(0)>0$。存在固定小的实位置球 $B$，使
$$
 \boxed{\qquad \|e^{S/h}u_h\|_B\le C_\epsilon e^{\epsilon/h}
       \quad\text{对每个 }\epsilon>0 .\qquad}
\tag{2}
$$
并且若在一个充分小的固定球中有任一非空实开子集使该加权场有指数增益，则原点也有实位置增益。球半径可以依赖实相片边缘的原有指数增益。该引理不需要 $p_P$ 在井的任一实半邻域保持一个符号。

## 复相位

给出相位存在的细节。在复相空间上用向量场 $H_{p_T}/i$。实正定二次型的 Hamilton 矩阵实辛共轭于若干频率 $\omega_j>0$ 的标准振子之和。可将 $B^{1/2}J B^{1/2}$ 按实斜矩阵作正交块对角化，再按每个频率开平方归一，$B=p_T''(0)$、$J$ 为 Hamilton 结构矩阵。标准振子的正增长子空间为 $\xi=i x$，是正复 Lagrange 空间，$\operatorname{Im}(\bar x\cdot\xi)>0$ 在非零向量上成立。实辛变换保持此性，故变换后仍是图，线性项为 $\xi=i S''(0)x$，$S''(0)$ 对称，实部正定。

非线性不稳定流形在原点解析。具体在增长、衰减分量中写 $\dot u=A u+F_+(u,v),\ \dot v=-A v+F_-(u,v)$，$A$ 正对角，余项至少二次。对负时间给定 $u(0)$，分别从零反向积分第一式、从负无穷正向积分第二式。取 $\sup_{t\le0}e^{-\sigma t}(|u|+|v|)$ 小球，$0<\sigma<\min\omega_j$。两积分的 Lipschitz 常数由非线性一阶导的小量及固定频率分母控制。解析迭代一致收敛，给出依赖 $u(0)$ 的解析图。辛形式在流下保持，而图上向负时间的切向量指数衰减，故图 Lagrange。$p_T$ 在图上恒为零。位置投影局部可逆，解析原函数给出所需 $S$。

## 把井的复相位图放到零截面

令 $\Lambda=\operatorname{Re} S''(0)$。考虑加有位置缓冲的 FBI 变换
$$
 W(z)=c_h\int \exp\!\left(\frac{-(z-x)^t\Lambda(z-x)+S(x)}h\right)u_h(x)\,dx .
\tag{3}
$$
在实基点满足 FBI 非退化条件。它的自然权为
$$
 \Psi(z)=\max_{x\ {\rm real}}\operatorname{Re}
     \big(-(z-x)^t\Lambda(z-x)+S(x)\big)
     =\bar z^t\Lambda z+O(|z|^3).
$$
最优 $x$ 在小片唯一，$\Psi$ 实解析，在场的实相片上 $W$ 满足自然权下的亚指数界。实相点通过正则变换对应 $\zeta=2\partial_z\Psi/i$。记两个极限主符号变换后的表达为 $a_T,a_P$，在此图上都实值。反图位置为 $X=z+i(2\Lambda)^{-1}\zeta$，原动量是 $\zeta+i\,dS(X)$。特别地 $a_T(z,0)=0$。在小片中
$$
 a_T(z,\zeta)=z^t B_1\zeta+O((|z|+|\zeta|)^2|\zeta|),\qquad
 z^t B_1 (2\Lambda\bar z/i)\ge c|z|^2 .
\tag{4}
$$
为证这一点，二次项中没有纯 $z^2$，因零截面恒等式；也没有纯 $\zeta^2$，因为在 $\zeta=2\Lambda\bar z/i$ 上二次项实值，不会只有纯反全纯项而无其共轭。其在此图上正定来自 (1) 和实相点映射的可逆性。$a_P$ 则在原点有 $\partial_\zeta a_P\ne0$，否则实值条件亦令 $\partial_z a_P=0$。

## 最大点的二阶必要条件

这里用到比[冻结符号检验](maximum.md)多半阶的事实。记 $F_h,G_h$ 是有限增广行的两个全纯变换。设
$$
 I(z)=\limsup_{h\downarrow0,\ z'\to z}
          h\log\|(F_h,G_h)(z')\| .
$$
在固定原始复片的小内球用实 $C^2$ 检验权 $\Phi$，二阶导数一致有界，值及梯度与 $\Psi$ 足够接近。最大点的外圈控制同[最大点](maximum.md)，后文将明确给出所用截断。若 $I-\Phi$ 有正的内部最大值，接触点 $z_0$ 处令 $\zeta_0=2\partial\Phi(z_0)/i$。则至少一个主符号在此处为零。若 $a_T(z_0,\zeta_0)\ne0$，令
$$
 V=\partial_\zeta a_P(z_0,\zeta_0),\qquad
 B_2=\partial_z a_P(z_0,\zeta_0).
$$
当 $V\ne0$ 时，必有
$$
 \operatorname{Re}(-i B_2\cdot V)\ \le\ \operatorname{Hess}_{\mathbb R}\Phi(z_0)[V,V] .
\tag{5}
$$
右边把复向量作为实切向量。

证明。取实现最大指数的子列，在整个闭域上取 $e^{-\Phi/h}\|(F_h,G_h)\|$ 的实际最大点 $z_h'$，再取收敛子列到 $z_0$。令 $\zeta_h'=2\partial\Phi(z_h')/i$。对 $z=z_h'+\sqrt h\,w$，以在 $z_h'$ 的向量范数除，并乘
$\exp(-i\zeta_h'\cdot w/\sqrt h)$。
所得全纯向量在固定 $w$ 球上一致有界，原点范数一；可取收敛子列，极限模长上界为
$\exp(\operatorname{Hess}_{\mathbb R}\Phi(z_0)[w,w]/2)$。提取子列使用有限矩阵维数固定。

对局部符号在 $\zeta=2\partial\Phi(z)/i$ 的好轮廓展开至一次，二次余核相对于当前加权最大值有 $O(h)$ 界。确实它是[交面式 (7)](passage.md)的相同 Gaussian 矩，改用最大范数。再在 $z_h',\zeta_h'$ 作一次 Taylor，在每个固定伸缩球中误差仍为 $O(h)$，因为全纯一阶导数在去掉线性振幅后仅花固定常数。低一阶的矩阵项也只有 $O(h)$。于是每一行的归一化方程为
$$
 a_{\sigma,h}(z_h',\zeta_h')W_{\sigma,h}
 +\sqrt h\big(\partial_\zeta a_{\sigma,h}\cdot D_w+
                    \partial_z a_{\sigma,h}\cdot w\big)W_{\sigma,h}=O(h)
\tag{6}
$$
于固定伸缩球，$\sigma=T,P$，偏导在最大点取值，$D_w=\partial_w/i$。上述两行分别具有极限，至少一行为非零。其主值为零。若 $a_T\ne0$，只有 $P$ 行保有原点范数一。由 (6)，其主值除以 $\sqrt h$ 在实际点有界，取子列极限为 $\ell$，无需限制符号本身向极限收敛的速度。所得极限 $W_P$ 满足
$$
 (V\cdot D_w+B_2\cdot w+\ell)W_P=0 .
$$
在实线 $w=t V$ 上解这个常系数方向方程得
$\|W_P(tV)\|=\big|\exp(-i t\ell-i t^2 B_2\cdot V/2)\big|$。
由 $t$ 的正负小量先消去实线性增长，再比较二次项即 (5)。


## 降低自然权

在自然图上，记 $V_0=\partial_\zeta a_P(z,\zeta_\Psi)$，$B_{20}=\partial_z a_P(z,\zeta_\Psi)$，$\zeta_\Psi=2\partial_z\Psi/i$。有精确等号
$$
 \operatorname{Re}(-i B_{20}\cdot V_0)
      =\operatorname{Hess}_{\mathbb R}\Psi(z)[V_0,V_0].
\tag{7}
$$
实 Hamilton 流在自然图上仍是实流，故 $d\zeta_\Psi[V_0]=-B_{20}$，两边与 $i V_0$ 配对取实部即得。也可由 $a_P(z,\zeta_\Psi)$ 实值直接求导。$|V_0|$ 在整片远离零。

选 $0<\theta<1/2$，例如 $1/4$。对 $0<\delta<1/2$ 和稍后选择的固定小 $\rho>0$，取
$$
 \Phi(z)=\Psi(z)-G(\Psi(z)),\qquad
 G(t)=(1-\delta)\int_0^t(1+s/\rho)^{-\theta}\,ds .
\tag{8}
$$
记 $\alpha=G'(\Psi)$，则 $0<\alpha\le1-\delta$，$\zeta_\Phi=(1-\alpha)\zeta_\Psi$。在充分小但独立于 $\rho,\delta$ 的区域，
$$
 c\alpha I\ \le\ \operatorname{Hess}_{\mathbb R}(G\circ\Psi)
 \ \le C\alpha I .
\tag{9}
$$
事实上对正定二次型有 $(d\Psi[v])^2\le 2\Psi\,\operatorname{Hess}_{\mathbb R}\Psi[v,v]$，带三阶项时常数变为 $2+O(|z|)$。用 $G''=-\theta G'/(\rho+\Psi)$ 即得。因而权的二阶界统一。

取固定小半径 $r$。由原实解析微支撑假设，$I-\Psi$ 在 $r/2\le |z|\le 2r$ 有严格负上界。先使 $\rho$ 小，在该环带内 $G(\Psi)$ 一致小于其余量的一半，因为积分在固定有界区间随 $\rho\downarrow0$ 一致趋零。在 $r$ 到 $2r$ 带中可用固定径向截断把 $G(\Psi)$ 接到零，再把权抬高任意小正数，原环带仍无非负最大点。该处二阶界保持一致，变形的大小可任意小。原始积分半径在取 $r$ 以前固定，好轮廓的二阶控制使用 (9) 的统一常数。这给 (6) 的外圈估计及整个最大化区域。

若 $I-\Phi$ 在球内有正最大值，则因 $I(0)\le\Psi(0)=0$，最大点不为零。由 (4)，
$$
 \operatorname{Re}a_T(z,\zeta_\Phi)\ge
  (1-\alpha)(c-C r)|z|^2>0 .
$$
于是必须满足 (5)。但 $V-V_0,B_2-B_{20}$ 均为 $O(\alpha |z|)$，由 (7) 和 (9) 得
$$
 \operatorname{Re}(-i B_2\cdot V)-
 \operatorname{Hess}_{\mathbb R}\Phi[V,V]
 \ \ge\ c'\alpha-C'\alpha r>0 ,
$$
矛盾。到此得到 $I\le\Phi$。仅把 $\delta$ 送到零时，(8) 在原点附近尚余 $O(\Psi^2/\rho)$ 的上界。要在固定小球得到真正的零上界，可将 (8) 的导数改为
$$
 G'(t)=(1-\delta)\exp\left(-\theta\int_0^t
                       \frac{\chi(s/\rho)}s\,ds\right),
$$
其中 $0\le\chi\le1$ 光滑，在 $s/\rho\le1$ 为零，在 $s/\rho\ge2$ 为一。仍有 $|t G''|\le\theta G'$，同样满足 (9)，封边亦相同。固定这个 $\rho$ 后令 $\delta\downarrow0$，便得
$$
 I(z)\le0\qquad(\Psi(z)<\rho).
\tag{10}
$$

局部增广恢复给原 $W(z)$ 的相同无权亚指数界，在必要时略缩小球。为核对权的改变，可用中心协变量零的好轮廓，取 Gaussian 核常数大于 $\Psi$ 的二阶界的固定大倍数。在 (10) 球内直接使用无权界，在球外作用于自然权亚指数场时，若观察点位于更小的同心球，核的 $-C|z-y|^2$ 支配 $\Psi(y)\le C_0|y|^2$，给固定指数余量。自然权下的局部方程误差在足够小球内也保持指数小。因而没有在整个原始复片上先假定无权界。

## 实位置恢复

取 $x$ 为充分小的实点，以 $z=x+i y$。将 (3) 乘 $e^{-y^t\Lambda y/h}$ 后，它是对位置 $X$ 的普通 Fourier 变换，输入为
$$
 e^{-(x-X)^t\Lambda(x-X)/h+S(X)/h}\,u_h(X)
$$
乘缓冲，频率 $2\Lambda y/h$，另有单位相位。反演于 $X=x$ 就给 $e^{S(x)/h}u_h(x)$ 至固定的 $h$ 幂。小 $y$ 由 (10) 控制。对于从小球以外至任一固定大球的 $y$，在 $x=0$ 时
$$
 \Psi(i y)-y^t\Lambda y=0 ,
$$
因实最大点始终为 $X=0$（这里将 $\Psi$ 定义为当前核的实最大值）。此时对应的实动量为非零的 $-2\Lambda y$，故有严格指数余量。这个有限动量论证只用实际 $u_h$ 的原实微支撑条件，可在各点用同一相位的局部 FBI 等价性，因 $\operatorname{Im}\psi''_{XX}>0$，混合导数可逆。由紧性对小实 $x$ 保持余量。大 $y$ 用[慢动量估计](analytic.md)的有限阶截断，Gaussian 乘解析相位的 $h\partial_X$ 导数在 $N\le c_0/h$ 次内至多再花 $C^{N+1}$ 与固定的 $e^{C_1/h}$，任取足够大的固定频率界即可压倒二者。这里可以在反演前使用 Ehrenpreis 实缓冲，有限动量片的截断差因实位置距离有指数增益。故得 (2)。

若在足够小实开片上已知 $e^{S/h}u_h$ 的指数增益，则在其中一实点，(3) 有无权指数增益。局部以外的积分，近部由刚证的 (2) 和 Gaussian 距离控制，远部可用 $\operatorname{Re}S(X)-(x-X)^t\Lambda(x-X)\le -c|X|^2$ 在 $x$ 相对该外半径足够小时得到。故在小复球有增益。由 (10) 及全纯三球不等式逐球传回原点，再用上述反演得真实位置增益。实际使用时先固定 (2) 所在球及 (10) 的复球，再把最后要求的实开片限制到更小球内即可。
