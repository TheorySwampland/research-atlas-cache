# 真光荷门槛两侧的光滑向量

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线，取增广网。采用[邻向指数图](rotation.md)及 08 [截锥对偶 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md) 的 02 [逐切线版](../../20261211-ising-c4-02-entropy/review/orbit.md)。重要的是内菱形局域元既能在 $C_d$ 取 Tomita 图核，也能在其交换子取图核。下文不要求两个相异方向的荷交换。设 $Q=Q_n$，$B=B_n$ 为固定方向的二次光荷与楔推进。

## 结论

给定 $l>0$，令
$$
     \mathcal H_< =\mathbf1_{[0,l)}(Q)\mathcal H,\qquad
     \mathcal H_> =\mathbf1_{(l,\infty)}(Q)\mathcal H .
$$
正谱无原子，由 $e^{itB}Qe^{-itB}=e^t Q$ 和酉强连续性立即得到。两侧各有稠密向量族，来自实局域算子的真空腿及一次辅助实轴 Fourier 积分。取连通 Lorentz 群 $G$ 的任一实 Lie 代数元 $Z$，记 $dU(Z)=iJ_Z$，$J_Z$ 自伴。则

$$
     \boxed{\qquad
       J_Z\big(\operatorname{Dom}J_Z\cap\mathcal H_\lessgtr\big)
                         \subset\mathcal H_\lessgtr .
               \qquad}                                             \tag{1}
$$

每个给定 $0<\gamma<1$，上述两侧的稠密族均可取为全群光滑向量，且对其每个向量 $v$，小实 $t$ 时有
$$
     \boxed{\qquad
          \operatorname{dist}\big(U(\exp(tZ))v,\mathcal H_\lessgtr\big)
                        \le C_v\exp(-c_v |t|^{-\gamma}).
               \qquad}                                             \tag{2}
$$

常数可对 $Z$ 的固定有界集一致。特别取空间旋转时，(2) 控制同一向量在相邻光方向的错误一侧，门槛仍是同一个 $l$。式 (1) 只对本来就在一侧的向量用生成元，未证明该侧谱投影保持其全图域。一般不能将 (1) 直接积分为酉群不变性。

## 上半面和下半面的局域表示

取辅助实变量 $w$， Fourier 核 $e^{-isw}/\sqrt{2\pi}$。用 $\mathcal P_\pm$ 表标准上、下半面 Hardy 空间的实边正交投影，它们在 Fourier 侧为 $s>0,s<0$ 的截断。均用 $\mathcal H$ 值。给定 $d>0$，令 $\Xi(w)=e^{idwQ}$，在整条实轴上为酉乘法。上、下两份像

$$
              \mathscr L=\Xi\mathcal P_+ L^2,\qquad
              \mathscr V=\Xi\mathcal P_- L^2
$$

在 Fourier 侧是 $s>dQ$ 和 $s<dQ$ 两个互补谱窗，按 $(s,Q)$ 的联合谱读。用以下两族分别稠密生成。

* 低侧取 $A$ 定位在正截锥 $C_d$ 的有限个内紧小菱形的并，$x=A\Omega$，$x_0=e^{-idQ}x$。取上半面 $H(w)=w+i$，$0<\arg H<\pi$，则
  $$
       f(w)=\psi_+(w)e^{i\log H(w)B}x
              =\Xi(w)e^{-dQ}\psi_+(w)e^{i\log H(w)B}x_0 .          \tag{3}
  $$
  此处 $\psi_+$ 取下节的标量 Hardy 函数。因 $x,x_0\in\operatorname{Dom}e^{-\pi B}$，实推进换元和解析唯一性给等式。故 $f\in\mathscr L$。

* 高侧取 $A$ 定位于 $\mathcal M(C_d)'$ 的几何内核，仍置 $x=A\Omega,\ x_0=e^{-idQ}x$。令
  $$
      h(w)=\Xi(w)\psi_-(w)e^{i\log(w-i0) B}x_0
       =\psi_-(w)
          \begin{cases}
             e^{i\log w B}A\Omega, & w>0,\\
             e^{i\log|w| B}J_W A^*\Omega,& w<0 .
          \end{cases}                                              \tag{4}
  $$
  $J_W$ 为楔模共轭。确实 $x_0\in\operatorname{Dom} e^{\pi B}$，
  $e^{\pi B}x_0=J_W e^{-idQ}A^*\Omega=e^{idQ}J_W A^*\Omega$，
  后式由 $J_W QJ_W=Q$ 和反线性。下边的辐角在负轴取 $-\pi$，代回即得。式 (4) 中 $\Xi$ 后面的乘积是下半面 Hardy 边值，故 $h\in\mathscr V$。无须 $\Xi$ 在下半面有界，亦无须 $A\Omega\in\operatorname{Dom} e^{\pi B}$。

两份 $x_0$ 分别在 $\operatorname{Dom}e^{-\pi B}$、$\operatorname{Dom}e^{\pi B}$ 图稠密，由截锥及其对偶的内菱形生成和单侧酉搬运。在 (3) 先按图稠密性扩展到任意 $x_0$。对 $B$ 紧谱的 $y$，将 $e^{-i\log H B}y\psi_+$ 在同一紧谱空间中作有限 Hardy 张量逼近。逐项代入 (3)，两次相邻推进相消，取极限得到 $\Xi e^{-dQ}y\psi_+$，见[公共倍数 (7)](multiple.md#极限后的次序与稠密性)。由 $e^{-dQ}$ 有稠密像，得 (3) 张成稠密。在 (4) 完全同一计算，将 $H$ 换成下半面的 $w$、紧谱推进改用 $-\pi<\arg w<0$，根本没有中间衰减因子，故 (4) 也稠密。

## 真空腿的群导数

取 $0<a<1$。可令 $\psi_+$ 为
$$
        \frac1{w+i}p\!\left(\frac{w-i}{w+i}\right)
          \exp\big[-\epsilon\big((-iw)^a+(i/w)^a\big)\big],
           \qquad \epsilon>0 ,
$$
$p$ 为任意复多项式，幂在右半面取正轴实支。$\psi_-$ 取共轭反射。这些标量族都稠密，因为去掉指数得到 Cayley 变换的多项式族，$\epsilon\downarrow0$ 给二次收敛。实边的额外衰减为 $\exp[-c_\epsilon(|w|^a+|w|^{-a})]$。以上 $\psi_\pm$ 可乘任意固定次的相应 $H,H^{-1}$ 或 $w,w^{-1}$，所得仍在该 Hardy 空间。

可对 $A$ 作紧支 Gevrey 阶 $b>1$ 的实 Lorentz 群卷积，保留定位余量和原有的图稠密性。于是对 $Z_j$ 在固定有界集内，群导数有上盖

$$
   \|dU(Z_1)\cdots dU(Z_k)A\Omega\|
    +\|dU(Z_1)\cdots dU(Z_k)A^*\Omega\|\le C_A^{k+1} k!^b.
$$

具体在群解析坐标中取一维窗 $\exp(-t^{-1/(b-1)})\mathbf1_{t>0}$ 拼成紧支近似单位，固定次缩放后仍有此阶。在 $t>0$ 的小相对复圆内用 Cauchy 并优化 $t$ 得普通导数上盖。左不变或右不变向量场的解析系数在固定紧带有 $C^{j+1}j!$ 界。由 Leibniz 归纳，$k$ 个场再接 $j$ 次普通导数的结果可按 $C_1^{k+1}C_2^j (k+j)!^b$ 控制，先将 $C_2$ 取大于系数常数，再取 $C_1$ 足够大。把所有导数移到核上即得所述界。每个群导数仍对应稍大固定内紧区内的局域元。

在 (3) 中把 $dU(Z)$ 移到推进右侧，Lie 代数元改为
$\operatorname{Ad}(\exp(-(\log H)L))Z$，是 $H^{-1},1,H$ 的线性组合，$L$ 是实推进的 Lie 代数元。复参数时按[复推进微分](rotation.md#复推进的一小片)的实边唯一性先作群光滑测试的弱配对，再由右侧有限范数得到强导数的域。迭代时对每个固定 $w$ 用同一公式。故任何群导数仍在 $\mathscr L$。对 (4) 则按两条实半轴分别微分，导数至多额外付 $C^k(1+|w|+|w|^{-1})^k$，反酉一侧可用楔反射后群导数。两族均有

$$
        \|dU(Z_1)\cdots dU(Z_k) f\|_2,\quad
        \|dU(Z_1)\cdots dU(Z_k) h\|_2
                      \le C^{k+1} k!^{b+1/a}.                     \tag{5}
$$

确实上述多项式用掉一半标量指数衰减，代价至多 $C^{k+1} k!^{1/a}$。这样也可把边界逐点导数理解为二次空间的群导数。

## 锐门槛

对 (3) 的 Fourier 变换取任一标量二次紧窗配对，窗支在 $0<s<dl$。所得物理向量在 $\mathcal H_<$，并且各阶群导数也在 $\mathcal H_<$。这些向量张成稠密。若 $v\in\mathcal H_<$ 与它们正交，则对每个上述窗 $\chi$，$\chi(s)v$ 在 $s>dQ$ 上的投影为零。取可数个窗穷尽即得 $v=0$。对 (4) 取 $s>dl$ 的标量二次紧窗配对，得到 $\mathcal H_>$ 内的群光滑稠密族。稠密性同理由 $s<dQ$ 的投影得到。正谱无原子已在上文说明。

两稠密族的任意一对用 $J_Z$ 配对，将导数从高侧移往低侧即得零。因此对任一高侧向量，只要它在 $J_Z$ 域，像仍在高侧，由低侧稠密性即可。再反用高侧稠密性得到低侧的全域结论，证 (1)。对两份光滑族迭代 (1)，所有 Taylor 系数均在原侧。用 (5) 作 $k$ 阶余项上盖，得
$C^{k+1}|t|^k k!^{b+1/a-1}$。先取 $b$ 足够接近一、$a$ 足够接近一，使 $(b+1/a-1)^{-1}>\gamma$，再优化 $k$ 得 (2)。

## 关于对易子

由 (1)，若 $v\in\mathcal H_<$、$u\in\mathcal H_>$ 且二者都在 $J_Z$ 的域，则 $J_Z$ 在两者间的矩阵元为零。比如还在 $Q$ 的域时，
$$
       \langle J_Z u,Qv\rangle-\langle Qu,J_Z v\rangle=0 .
$$
这只给分离谱段上的形式消去。若 $Qv,Qu$ 也在 $J_Z$ 的域，则在这些段上同样可再取一次 $Q$ 的对易子。对角线上可能存在导数分布，本页没有将它们删除。一般一阶微分算子在各半轴支撑上也有 (1)，流仍可穿过任一有限门槛。
