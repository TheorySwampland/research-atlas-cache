# 两种偏振合在一起的尺度谱预算

采用[特征线积分](characteristic.md)和[真长度截断](delay.md)的候选条件。取任何伸缩不变正测度 $m$，只要求 $0<\beta=\int b\,dm<\infty$。允许总质量无穷。以下 $\beta$ 记迹积分，与格点逆温不同。不用端点平衡。两符号的 $F_\pm$ 均指[截断稿第 2 节](delay.md)逐条扣除后的量。

## 从正弦的下界到两个方向的共同上界

记
$$
 \begin{gathered}
 B=\int B_1\,dm,\qquad J=\int\|M U_1\|^2dm,\qquad
 J_e=\int\|M U^e_1\|^2dm,\qquad A_e=\int\|U^e_1\|^2dm,\quad
 U^e_1=(U_1+U_{-1})/2,\\
 l=\int L_X^o(1)\,dm,\qquad
 d=\pi^2\beta/48,\qquad
 a=\int\!\!\int (1+u^2)^{-1}dD_X(u)\,dm(X),\qquad
 \gamma=\frac{ad}{a+d}\quad(\gamma=d\text{ 若 }a=\infty).
 \end{gathered}
$$
有 $A_e+J_e+l=2B$，由特征线 (5) 和截断稿 (8) 后的不变测度等式。$U^e$ 与 $U^o$ 按横反射分开。置
$$
 \begin{aligned}
 P_\pm(s)&=\int F_\pm(e^{s/2},e^{-s/2})dm,\\
 P_e&=(P_++P_-)/2,\qquad P_o=(P_--P_+)/2 .
 \end{aligned}
$$
则有两枚正半定的平移核
$$
 \boxed{\qquad P_o(s),\qquad
         \gamma\operatorname{sech}(s/2)-P_e(s).\qquad}              \tag{1}
$$
在 02 的平衡测度上，$P_\pm$ 是[既有去相位 (3)][speed] 的两核。那里的奇差正性来自正弦支撑。此处新增的是偶和的谱上界，常数由**迹**谱限制，即使真剪切谱的总平均发散仍为有限。

特别有
$$
 \boxed{\quad
 2\pi\gamma\ \ge\ \int_{\mathbb R}P_e(s)\,ds\
   >\ \pi^2 B-(16-4\pi)J_e-\frac{4\pi}3 A_e .
 \quad}                                                           \tag{2}
$$
这给出物理偏振间的定量必要条件。在原格反例平衡测度上再用 [02 速度稿][speed] 的 $J\ge B$，
$$
         2\pi\gamma>
        (\pi^2-16+8\pi/3)B+(16-4\pi)l .                             \tag{3}
$$
特别是缺少充分的换轴后横反射偶分量时，奇延迟不能单独实现给定的压力读数。这里的 $B$ 是正长度平均，未将其等同于热荷或真空尺度谱。

## 1　补偿的优化

由单位换算和不变性，$\int\rho_{\ell,X}(du)dm$ 是常数乘 $du$，局部有限性由 [02 混合 (1) 后][mixed] 的质量带界。用
$4\pi b(X)=\int u^4e^{-u}d\rho_{\ell,X}(u)$
确定常数为 $\pi\beta/6$。故
$$
    \int\langleT_p,T_q\rangle\,dm
                          =\frac{2d}{p+q}.
$$
可直接用未归一余弦变换的 Plancherel 常数 $\pi/2$ 和短窗 $R^{-1}\mathbf1_{(0,R)}$ 的平方范数 $1/R$。

若 $a<\infty$，同理平均 $D_X$ 是 $(2a/\pi)du$。把截断稿中的 $d_R$ 改成
$$
       d_R^\alpha=((1-\alpha)J_\ell/2-\alpha J_t)
                          [\sin(MR)/(MR)] .
$$
外投影仍为 $-\Pi_R Z$。对每个 $R$，未投影的长段余弦与短段补偿虽不必逐中心正交，经平均后却严格正交，因为时间窗支撑不交。故偶波的 Gram 公式在平均后将 $d$ 换成 $(1-\alpha)^2d+\alpha^2 a$，取 $\alpha=d/(a+d)$。若 $a=\infty$，直接用纯迹，整篇不对两个可能发散的剪切积分取差。

为说明积分成立，在未优化时由截断稿 (1)、(4)，两个 $F_\pm$ 的绝对值在中心积分后均至多 $2d/\sqrt{pq}$，由三个实际 Gram 及 Cauchy。这给出所用归一和：换单位把 $\int F_\pm(p,q)dm$ 写成 $(pq)^{-1/2}P_\pm(\log(p/q))$。于 (4)、(7) 给每槽乘动量的平方根，即得 (1)，且 $P_e(0)=P_o(0)=l$。若要和 02 用平滑窗的定义相认，对 $F_\pm$ 可直接去中心窗。$S_\pm$ 两个有理项按[质量参照 (2)][kernel]减去平坦剪切项，极限零。负号参照为零，由平坦密度的正弦余弦 Plancherel 同值。

## 2　零频上的严格消耗

为了不在无限测度上要求额外导数上盖，直接将截断稿 (6) 的正源矩形公式积分。写 $p=e^{t/2},q=e^{-t/2}$，
$$
 C_1(t)=\int\langle M U^e_p,M U^e_q\rangle dm,\qquad
 C_0(t)=\int\langle U^e_p,U^e_q\rangle dm .
$$
$|C_1|\le J_e, |C_0|\le A_e$ 由换单位和 Cauchy。积分后两槽能量连续，因为单条连续，平方范数积分按尺度精确变换，弱连续可先限有限中心测度和有界测试再用二次上盖。因此正源的中心积分连续，局部积分用 Tonelli。

将 $K_\pm-S_\pm$ 平均后再取两符号的和除二。用 $p\partial_p+q\partial_q$ 作用于次数 $-1$ 的齐次式，正源方程给
$$
 C_1(t)+\cosh t\, C_0(t)
    =B(\cosh(3t/2)+\cosh(t/2))
       -(\tfrac12\partial_t^2-\tfrac18)(\sinh^2 t\,P_e(t)).
$$
具体在一般 $p,q>0$ 写 $v=\sqrt{pq}$，则 $w(F_++F_-)/2$ 的中心积分为 $4v\sinh^2t\,P_e(t)$。代入 $\partial_x\partial_y=(\partial_p^2-\partial_q^2)/4$，用 $\partial_p=p^{-1}(\partial_t+v\partial_v/2)$、$\partial_q=q^{-1}(-\partial_t+v\partial_v/2)$ 可得上式。可先作分布计算，右端的连续数据使一维解为经典解，$t=0$ 用有界性消去两个初值。这与 [07 压力稿][pressure] 的解法一致。

令 $u=t/2$，对 $t>0$ 得
$$
 \begin{aligned}
 \sinh^2t\,P_e(t)
  &= B(\cosh(3u)-\cosh u+2t\sinh u)\\
  &\quad -4\int_0^t \sinh((t-r)/2)
                     (C_1(r)+\cosh r\,C_0(r))dr .
 \end{aligned}                                                     \tag{4}
$$
将最后的积分按绝对值估计，含系数四至多
$$
       8J_e(\cosh u-1)+\tfrac83 A_e(\cosh t-\cosh u).
$$
上盖严格。确实 $U^e_1$ 非零，由 $B>0$ 和 $Z$ 可用零自旋的 $-J_\ell[\sin(M\epsilon)/(M\epsilon)]/2$ 在 $N_1$ 配对下逼近，换轴固定该近似，见 [02 混合 (4)][mixed] 的单纤维截断及 [03 相对比较 (2)][rel]。当 $r>0$，若 $C_0(r)=A_e$，则两份归一化波平行，其质量概率在一个非平凡倍率下不变，不可能支在正半轴。这里质量概率是直积分向量的谱，有限性来自 $A_e<\infty$，无需中心总质量有限。

由 (4) 得 $P_e$ 在无穷处为 $O(e^{-|t|/2})$；两符号分别也一样。由 (1) 的偶核在长区间常窗上的非负性除以区间长度送极限，得 (2) 首个不等式。其余积分用
$$
 I(z)=\int_{\mathbb R}\frac{\cosh(zt)-1}{\sinh^2t}\,dt
        =2-\pi z\cot(\pi z/2),\qquad |z|<2.
$$
展开 $1/\sinh^2t=4\sum_{n\ge1} n e^{-2n|t|}$，逐项积分即为 $4z^2\sum_{n\ge1}(4n^2-z^2)^{-1}$，用正弦乘积的对数导数。于是首项的积分常数为 $I(3/2)-I(1/2)+2I'(1/2)=\pi^2$，两个减项分别为 $8I(1/2)$ 和 $8(I(1)-I(1/2))/3$。这证明 (2)。最后 $J_e\ge J-l\ge B-l$，代 $A_e=2B-l-J_e$ 得 (3)。

## 3　这一预算够不够

完整 (1) 要求所有频率都有
$$
 0\le\widehat P_o(\xi),\qquad
 \widehat P_+(\xi)+\widehat P_o(\xi)\le
                             2\pi\gamma/\cosh(\pi\xi),
$$
Fourier 取 $e^{-i\xi s}$。由 (4) 和 $P_+(0)=0$，不能把 $\widehat P_+$ 也当非负谱。事实上若它非负，正定函数在零点为零即全零，与[特征线 (1)](characteristic.md)矛盾。另一物理输入若能给出这个符号就足以封闭。

下面做更强的检验。只保留两槽能量、特征线方程、两套波的 Gram 正性和上述全频预算，容许正的迹谱。**这一层本身容许周期变化**。构造只给标量表和换轴输出向量。没有给出同一个位置代数、旋转及三个质量嵌入，故不是物理反例。与 [02 不对易例][example] 的调权数值有重合。这里直接指定两动量数据，并允许迹谱真正振荡。

令 $\theta\in\mathbb R/(2\pi\mathbb Z)$，$\sigma_t\theta=\theta-t$，沿轨道取
$$
    dD_\theta(u)=\frac8\pi du,\qquad
    d\rho_{\ell,\theta}(u)=\frac{16}{\pi}
                \left(1+\tfrac14\cos(\theta+\log u)\right)du .
$$
两谱均按原单位换算。$4\pi b(\theta)=\int u^4 e^{-u}d\rho_{\ell,\theta}$ 是严格正且非常数的周期函数，第一谐波正比于 $\Gamma(5+i)\ne0$。相位取均匀概率，$a=4,\ d=2,\ \gamma=4/3$。以下取 $B_p=p$。给 $p,q>0$ 写 $c=\cosh(\log(p/q)/2)$，指定
$$
 \sqrt{pq}\,F_+(p,q)=c^{-1}-c^{-3},\qquad
 \sqrt{pq}\,F_-(p,q)=c^{-1}.
$$
此时 $S_+=2c^{-3}/\sqrt{pq}$，$S_-=0$，由平坦谱的短段计算。$K_\pm=S_\pm+F_\pm$ 分成偶、奇两个 Gram，乘 $\sqrt{pq}$ 后为 $c^{-1}+c^{-3}/2,\ c^{-3}/2$。两者正定，因为 $c^{-1}/\sqrt{pq}=2/(p+q)$ 是 Laplace Gram，乘积保持正定。由 (1) 得到的两个尺度正核分别为 $c^{-3}/2$ 和 $c^{-1}/3+c^{-3}/2$。逐相位的截断稿 (7) 也成立，因为原迹谱至少给 $3c^{-1}/2$ 的补偿 Gram，其余是非负权的 Laplace Gram。奇延迟为 $1/(2p)$，$Q(p,q)=q^2/(p+q)$。

还要保证正源不是随手指定的非负函数。用 $L^2(du)$ 的三份正交副本，$M$ 为乘 $u$，前两份横偶，第三份横奇。置
$$
 \begin{gathered}
 g(x)=\sqrt{2/\pi}/(1+x^2),\qquad
 k(x)=\sqrt{128/(3\pi)}\,x^2/(1+x^2)^3,\\
 U_p(u)=(g(u/p),k(u/p),k(u/p)),\qquad
 U_{-p}(u)=(g(u/p),k(u/p),-k(u/p)).
 \end{gathered}
$$
$pq=1$ 时在配对权 $u^2+(p^2+q^2)/2$ 下，$g,g$ 的积分为 $c$，$k,k$ 为 $1/(2c^3)$。第一项把权拆成两份分母的一半。第二项可用
$$
 \int_0^\infty\frac{u^4\,du}{(u^2+p^2)^2(u^2+q^2)^2}
               =\frac{\pi}{4(p+q)^3}.
$$
该式由 $u^4/((u^2+p^2)(u^2+q^2))$ 减一后部分分式积分，再对 $p^2,q^2$ 各微分一次得到。再按 $-(\partial_{p^2}+\partial_{q^2})/4$ 微分，乘 $(pq)^4\,128/(3\pi)$ 即给所需配对。两符号总能量分别为 $c+c^{-3}, c$。代入 (4) 以前的二阶式，对 $P_+,P_-$ 分别求导恰好给出这两个函数。恢复 $pq$ 的齐次因子，等价于截断稿 (6) 的两条方程。特别是特征线稿 (5) 的能量归一成立，$j_X(p)=p/2$，$Q_p=p/2$，两条单向律都严格。$J=9/8$ 可用 Beta 积分直接算得。

在这个检验中，谱的振荡确实改变了 $C_X(p)$ 和偶波输出的 Gram。两种严格单调量都未读出该振荡。例子没有满足真实切线要求的逐质量相认，尤其没有实现 $U_p=\mathscr R(p)\nu(p)Z$。因此下一步需要将**同一质量、同一位置谱**的约束带入新的恒等式，或找到别的能对无权流动给总量上盖的输入。只加强 (3) 到任意多频率的 (1) 仍然不够。

[example]: ../../20261211-ising-c4-02-entropy/pencil/obstruction.md
[speed]: ../../20261211-ising-c4-02-entropy/infinite/speed.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[kernel]: ../../20261211-ising-c4-02-entropy/infinite/kernel.md
[rel]: ../../20261211-ising-c4-03-even-channel/ray/relative.md
[pressure]: ../../20261211-ising-c4-07-radial-comparison/wave/pressure.md
