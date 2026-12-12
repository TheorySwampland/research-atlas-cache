# 依角和纵向动量分别选择相位后的消去

沿用 07 [窄角读数](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)、[粒子模型 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)、[普通角消去 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/vanish.md)及其候选前件。仅需该端消去的第一种证明。这里加强到任意随尺度变化的有界角窗，还可在每个角按纵向动量分别选择相位，或施以一枚斜率趋零而纵向位移任意大的剖面平移。特别地，反向零旋转的谱不允许在任意移动的有界宽度区间内保留正质量。

## 记号和结论

取 $d,n_0,e$ 和 $W_\delta$ 如[对数上界](logarithm.md)。用零旋转坐标
$$
      n(t)=n_0+t e+t^2d/2,\qquad e(t)=e+t d,\qquad
      b_t=P\cdot n(t),\quad a=P\cdot d,\quad k_t=-P\cdot e(t).
$$
正向的 $U_t=e^{itN}$ 把 $n_0,e$ 送至 $n(t),e(t)$，保持 $d$，即 $U_t b_0 U_t^*=b_t$。$H_{t,g}=H_{n(t),g}$，$I$ 是任意有界非空开段。固定一枚[窄角源](../../20261211-ising-c4-07-radial-comparison/massless/ray.md) $\psi$ 及 Schwartz 剖面 $g$，令
$$
      z_\delta(t)=\delta^{-1/2} H_{t,g} W_\delta\psi,
      \qquad w_\delta=z_\delta(0).
$$
以下各算子均在目标网中，除非标明源。取任意可测复窗 $m_\delta(t,s)$，模至多一。另可取实光滑有界剖面 $f_{\delta,t}$，随 $t$ 可测，每个剖面各阶导数有界，要求
$$
   \sup_{t\in I}\|\partial_y f_{\delta,t}\|_\infty\longrightarrow0 .
$$
无需统一控制剖面大小。置 $C_\delta(t)=m_\delta(t,b_t)e^{iH_{t,f_{\delta,t}}}$。则
$$
 \boxed{\quad
     \sup_{\|h\|_{L^2(I)}\le1}
        \left\|\int_I h(t) C_\delta(t)z_\delta(t)\,dt\right\|
                           \longrightarrow0 .
                    \quad}                                         \tag{1}
$$
特别，固定 $R<\infty$ 时
$$
 \boxed{\quad
     \sup_{v,\nu\in\mathbb R}
        \|\mathbf1_{[\nu-R,\nu+R]}(N-vk_0)w_\delta\|
                          \longrightarrow0 .
       \quad}                                                       \tag{2}
$$
$N-v k_0$ 取 $e^{-ivb_0}N e^{ivb_0}$ 的自伴实现。允许 $v,\nu$ 无限制发散。(2) 是在整个 Hilbert 空间作用的谱投影，未用同时令 $N,k_0$ 为乘子的表示，两者一般不对易。

## 普通角空间的压缩

说明使用 07 消去的具体位置。沿任意子列再选目标极限与超滤，用[普通角空间](../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md)的
$$
       V:\mathcal K=L^2(I;\mathcal L)\hookrightarrow\mathcal L_I .
$$
$\mathcal L_I$ 是每份网中先按角积分、再取物理能量紧的序列空间。$\mathcal L$ 省去角变量。记 $\mathcal J_I$ 是该端粒子模型在 $\mathcal L_I$ 中的实现。若 $C$ 为 $\mathcal L_I$ 上有界算子，与全部物理平移、角乘法及第零轴的全部剖面荷 $H'_{0,g}$ 强交换，则
$$
                   V^* C\mathcal J_I=0 .                            \tag{3}
$$
此处 $H'_{0,g}$ 在角 $t$ 的射线为 $n(t)$。对不同角轴 $n(t+r)$ 无需 $C$ 与该轴的荷交换。尤其不需要 $C$ 保持 $V$ 的值域。

核验 (3)。取收缩 $V^* C|_{\mathcal J_I}$，如有需要将 $C$ 先除以其范数。由第零轴荷对普通角空间的[约化](../../20261211-ising-c4-07-radial-comparison/massless/angle.md#在序列空间中的推论)，此收缩仍交织上述三族酉。极分解保留交织，故其闭像 $\mathcal R$ 仍满足[拼接稿 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/stitch.md#约化子空间)所用的模型式
$$
         Q_0=l,\qquad D_0=\beta,\qquad H_{0,g}=l g(y),
      \qquad b_r=\beta+l\left(1-\frac{rq}{2l}\right)^2 ,
      \qquad q=-i\partial_y .
$$
这里 $Q_r$ 为第 $r$ 轴的有限横窗总读数，$D_r=b_r-Q_r$，记号 $b_r$ 在这一式中按该稿指 $P\cdot n(t+r)$。其余推理全在 $\mathcal K$ 中。

* $D_r$ 与 $H_{0,g}$ 强交换，故用 $e^{icl y}$ 平移 $q$ 可得 $D_r\le D_0$ 在 $\mathcal R$ 的谱支撑上。由 $\sqrt{Q_r}$ 的联合谱凸性及同一平移，得到 $\mathcal R\subset\bigcap_{r\in\mathbb Q}\ker(D_r-D_0)$，见[拼接稿 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/massless/stitch.md#其它方向的上盖)。于是扣除 $\beta d$ 后是质量零谱，且[真空中心支撑](../../20261211-ising-c4-07-radial-comparison/massless/singular.md)在这里为零。
* [点型消去](../../20261211-ising-c4-07-radial-comparison/massless/point.md)及[磁乘积消去](../../20261211-ising-c4-07-radial-comparison/massless/word.md)在这份 $\mathcal R$ 上同样成立。前者只用 $\mathcal R$ 的单点模型和它在拼接空间的非真空部分，后者只用物理平移、$Q_0$ 与角乘子的约化。应力夹取遂与 $l$ 交换。
* 按[普通角消去的整面检验](../../20261211-ising-c4-07-radial-comparison/massless/vanish.md#整面检验)，固定 $t,l$ 后局域空间动量只在一条曲线上，整面二次可积迫使所有类空转移应力夹取为零。由固定角格平均恢复第零轴荷，矛盾于 $H_{0,g}=l g(y)$ 可取无核。故 $\mathcal R=0$。

这证明 (3)。同一论证允许自行选取其它满足所列强交换条件的 $C$。只知 $V^*\mathcal J_I=0$ 而不复查该端对压缩的论证，并不能推出 (3)。

## 斜率小的剖面

$C_\delta(t)$ 中的纵向动量乘子与物理平移及该轴剖面荷准确交换，按角的有界函数演算无需在纵向动量上一致光滑。设 $U=e^{iH_{t,f_{\delta,t}}}$，$\epsilon_\delta=\sup_t\|\partial_y f_{\delta,t}\|_\infty$。它保持 $b_t$ 且与剖面荷强交换。在 $b_t\le B$ 带上
$$
    \|[k_t,U]\|\le B\epsilon_\delta,\qquad
    \big|\|\sqrt a\,U\xi\|-\|\sqrt a\,\xi\|\big|
            \le \sqrt{B/2}\,\epsilon_\delta\|\xi\| .                 \tag{4}
$$
第一式来自横移换元，第二式由[饱和式的判别式](../../20261211-ising-c4-07-radial-comparison/massless/tail.md#平移)，用 $a$ 为 $d$ 轴的正动量。若先对紧支剖面成立，可对每个 $f_{\delta,t}$ 乘逐渐扩大的横截断，斜率上界多出趋零量，用强收敛与下半连续传递上界，再以逆酉取得反向。两条界同样适用于逆酉。

因此 $U$ 及其伴随保持序列中的能量紧性，因 $a+b_t$ 与实验室能量在有界角片上一致可比。把 (4) 的平方差极化，得到
$$
    \|(1+a)^{-1/2}(U^*aU-a)(1+a)^{-1/2}\|
         \le C_B(\epsilon_\delta+\epsilon_\delta^2)
$$
在同一带的型意义成立。故 $(1+U^*aU)^{-1}-(1+a)^{-1}$ 在该带算子范数趋零，由预解恒等式与 (4) 即得。依次用连续演算及能量紧性可知 $U$ 在序列空间中与 $a$ 的酉强交换。在角片上各式一致，横动量和平移经同一换轴也强交换。总之 $C_\delta(t)$ 按角作用于 $\mathcal L_I$ 确实给出 (3) 所需的 $C$。

于是对每个固定 $h$，(1) 的向量范数趋零。确实其有界能量尾由[窄角读数 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#一次密度与法向能量)和 (4) 统一控制。若沿某列范数有正下界，就可在该列的极限中用这些角积分向量本身作普通角常值测试，违反 (3)。当 $h$ 随 $\delta$ 变化且一致有界时，先归一后将其吸收到 $m_\delta$ 即可。任意二次单位球中，$|h|>M$ 的部分一次范数至多 $1/M$，由 $\sup_{\delta,t}\|z_\delta(t)\|<\infty$ 一致去掉，证 (1)。

## 移动谱窗

由协变性和[粒子模型的换轴](../../20261211-ising-c4-07-radial-comparison/massless/particle.md#其它轴)，
$$
                 z_\delta(t)=e^{itN}w_\delta+o(1)
                          \quad\text{在 } L^2(I;\mathcal H).
$$
具体 $W_\delta^*U_t W_\delta$ 为源端参数 $\delta t$ 的零旋转，逆旋转后入射源的变化在共同紧带上范数趋零，[窄角读数 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)已吸收 $\delta^{-1/2}$。对任意实数 $v,\nu$，在 (1) 取 $f=0$ 和
$$
                 m_\delta(t,s)=e^{ivs-i\nu t}.
$$
则积分相差 $o(1)$ 可以换成
$$
      \int h(t)e^{it(N-\nu)}e^{ivb_0}w_\delta\,dt.
$$
固定非负、非零且支撑充分短的一枚 $h\in C_c^\infty(I)$，可令 $|\int h(t)e^{it\tau}dt|$ 在 $|\tau|\le R$ 上有正下界。谱定理及 $e^{-ivb_0}N e^{ivb_0}=N-v k_0$ 即给 (2)，允许每一列独立选 $v,\nu$。

更一般地，固定任意依赖 $\delta$ 的 $|m_\delta(s)|\le1$ 及斜率趋零的 $f_\delta$，先将 $w_\delta$ 换为 $m_\delta(b_0)e^{iH_{0,f_\delta}}w_\delta$，(2) 仍成立。把这两项随 $U_t$ 搬运到积分内即可。故即使作任意逐纵向频率的相位校正，也不能留下有界宽度的反向零旋转谱段。此结论只给定宽投影的小量，未给随 $\delta$ 增长的谱窗上的统一速率。
