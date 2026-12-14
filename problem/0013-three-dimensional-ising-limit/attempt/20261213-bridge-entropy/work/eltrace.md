# 真实膜压力沿伸缩的导数等于体迹差

## 1　两个体迹读法

采用[转动与膜边值 (1)、(5)](elrotation.md)、[二阶矩 (1)](elmoment.md)、[移动一侧 (1)](emove.md)、[整层公式 (1)](elayer.md)及各自候选前提。仍是题定模型任一实际切线 $X$，记号沿用二阶矩稿。应力取真空均值零的同一壳代表，$\Theta=\sum_{j=1}^3T_{jj}$。应力只在开膜或开半空间取值，端点只对下述共同减项取极限。以下为纸面候选，不要求局部作用存在。

由水平平移，设
$$
       \vartheta_s(t)=E_s\Theta(x,t),\qquad
       \vartheta_\infty(t)=E_+\Theta(x,t)
$$
为高度分布。记
$$
 \begin{split}
 A(s)&=\int_0^s\vartheta_s(t)\,dt-2\int_0^\infty\vartheta_\infty(t)\,dt,\\
 W(s)&=2\int_{0<t<s} t\,\kappa_s(D_0(0),\Theta(x,t))\,d^2x\,dt\\
     &\hspace{10mm}-2\int_{t>0} t\,\kappa_+(D_0(0),\Theta(x,t))\,d^2x\,dt .
 \end{split}                                                       \tag{1}
$$
$A$ 在每端减去对应单壁，$W$ 只在下壁根处需要共同减项。准确含义见下。则
$$
 \boxed{\begin{split}
        A(s)&=2I(s)-s F(s),\\
        W(s)&=2I(s)+2s F(s)-s^2 B(s).
 \end{split}}                                                       \tag{2}
$$
特别 $\mathsf p(X[s])=s^2 I(s)$，$\partial=d/d\log s$ 时，
$$
    \partial\mathsf p(X[s])=s^2 A(s),\qquad
    (3-\partial)\partial\mathsf p(X[s])=s^2W(s).                    \tag{3}
$$
第一式读真空应力在两种背景中的一点评价，第二式读同一个下壁位移对体迹的响应。没有把尺度导数直接当成对一个无限体积场律的似然导数。

## 2　两个减项有足够的余幂

取 $\lambda_\delta(t)=\lambda(t/\delta)$，$\lambda$ 光滑，$t\le1$ 时零，$t\ge2$ 时一。$A_\delta$ 指膜项插入 $\lambda_\delta(t)\lambda_\delta(s-t)$，单壁插入 $\lambda_\delta(t)$。单壁无穷远按二幂档求和。在 $h\le cs$ 的近底档，$t\asymp h$，对一枚光滑测试 $\eta_h$，各阶至二阶导数上盖为 $C_k h^{-k}$，有
$$
   |\langle\vartheta_\infty,\eta_h\rangle|\le C h^{-2},\qquad
   |\langle\vartheta_s-\vartheta_\infty,\eta_h\rangle|\le C h/s^3 .   \tag{4}
$$
确实水平平均可选尺度 $c h$ 的光滑概率窗，因平移不变其选择无关。真空有界壳代表的费用为 $O(h^{-2})$，见[壳代表 (3)](irlineforce.md)。由[正壁 (1)](dlwall.md)改变上壁只付 $C(h/s)^3$；如[转动稿第 2 节](elrotation.md)，固定壳真空一次逼近后可传递这条原格界。第一界对单壁任意 $h$ 成立。上壁镜像相同。故 $A=\lim A_\delta$ 连续，$A(s)=O(s^{-2})$，小端余项 $O(\delta/s^3)$，可取相同比例的其它光滑截止。

对 $W$，先取相同高度截止，再在两配对中共同去掉以 $p=(0,0)$ 为球心、半径 $r$ 的小半球。以下估计说明所有相关极限可交换。若某应变支在到 $p$ 距离 $\asymp r\ll s$ 的环带，大小 $O(r)$，第 $k$ 阶导数至多 $C_k r^{1-k}$，则
$$
  |\kappa_s(D_0(0),T(H))-\kappa_+(D_0(0),T(H))|
                          \le C r/s^3 .                            \tag{5}
$$
确实在高度 $h\lesssim r$ 的一档将应力分为 $O((r/h)^2)$ 枚清洁代表。每份在单壁律居中、投到避开根的半径 $cr$ 的半盒壁后付 $C r(h/r)^3$，$h\asymp r$ 时直接用清洁盒。下根各次用自己的互离预测，模 $C r^{-3}$。这两种预测在单壁、双壁使用同一核。两份代表同处半径 $O(r)$，其联合律因对壁改变至多 $C(r/s)^3$ 的相对误差，应用于乘积及各自均值。故该档至多 $C(h/r)r/s^3$。求和得 (5)。仅在 $h$ 档乘高度截止时，空间分片只需控制到第 $k$ 阶 $C_k r h^{-k}$，上证不变。

远处单壁以同样估计去掉 $(r/s)^3$，每一环带代价 $O(r^{-2})$。膜内在上端高度距壁 $h\ll s$ 时，单盒先投到固定比例 $s$，付 $C(h/s)^3$，故在固定水平区每档可按 $h/s$ 求和。水平距 $r\gg s$ 时用[膜内指数混合](emove.md)第 3 节，任意固定多项式体积仍可吸收。这样 (1) 的 $W$ 定义良好、连续且 $O(s^{-2})$，局部一致于膜宽。小圈的共同减项要先相减再求和，未规定一个单独的位移与应力碰撞乘积。

## 3　用二次速度读出 $W$

在体内取
$$
                 V(x,t)=(2t x,t^2-|x|^2),\qquad e(V)=2t\,\mathbf1 .
$$
这只是对称梯度的代数恒等式，不用共形对称。对速度 $(\chi_L-\chi_r)V$ 施用[转动稿 (5)](elrotation.md)的单根版本。$\chi_l$ 是原点半径 $l$ 内为一、二倍外为零的光滑径向截止。该版本只留 $D_0(0)$，证明相同。单壁也用同一速度，同一根。先相减，$r\downarrow0$ 时小圈应变是 (5) 的大小，故不产生有限接触项。$L\uparrow\infty$ 时大圈按第 2 节可去。左边得 $W$；右边在底壁的速度是 $-|x|^2$，在顶壁的向内速度为 $|x|^2-s^2$，故
$$
      W(s)=\int |x|^2[K_\infty(x)-K_s(x)+J(s,x)]\,d^2x-s^2 B(s).
$$
由[二阶矩 (1)](elmoment.md)在两个水平坐标上求和即得 (2) 第二式。此处不能直接把未减项的底壁积分单取主值，因其发散部分是偶的。

## 4　只移动下端，消去上端截断

以 $C_s(t)$ 表示 (1) 中 $\kappa_s(D_0(0),\Theta(x,t))$ 的水平积分，单壁同记 $C_\infty$。开区间上有分布公式
$$
       C_s=-(\partial_s+\partial_t)\vartheta_s,\qquad
       C_\infty=-\partial_t\vartheta_\infty .                       \tag{6}
$$
确实将下壁向上移动 $\epsilon$，上壁与测试均不动。由[整层公式 (1)](elayer.md)镜像，导数为下壁插入积分，水平平移将积分移到体端。另一方面相对下壁的高度变为 $t-\epsilon$，宽度变为 $s-\epsilon$，故得第一式。对单壁可令 $s\to\infty$，在固定离壁高度带上有 (4) 的收敛和水平尾的共同可和上盖。后者将下根预测到半径 $c\min(s,|x|)$，应力在固定高度作同等远传，当 $|x|\gg s$ 再用指数尾。对宽度导数项可先在 $s$ 的远端单位区间光滑平均。这样无需另取单壁应力移动公理。

记
$$
  U_\delta(s)=\int \lambda_\delta(t)\lambda_\delta(s-t)\vartheta_s(t)\,dt,
  \qquad V_\delta=\int\lambda_\delta(t)\vartheta_\infty(t)\,dt .
$$
$A_\delta=U_\delta-2V_\delta$。膜中面反射给
$\int t\lambda_\delta(t)\lambda_\delta(s-t)\vartheta_s(t)\,dt=sU_\delta/2$。在 (6) 中乘以 $t$ 及相应截止并分部积分。上端因
$(\partial_s+\partial_t)\lambda_\delta(s-t)=0$，精确没有上端边项。记 $W_\delta$ 取第 2 节的高度截止，$4\delta<s$ 时
$$
 \begin{split}
 W_\delta
 &=-(s U_\delta)' +2U_\delta-2 V_\delta
         +2\int t\lambda_\delta'(t)[\vartheta_s(t)-\vartheta_\infty(t)]\,dt\\
 &=(1-s\partial_s)A_\delta+O(\delta/s^3).
 \end{split}
$$
误差由 (4)。在开正轴上取分布极限，$W=(1-s\partial_s)A$。又
$$
     (1-s\partial_s)(2I-sF)=2I+2sF-s^2B .
$$
故 $A-(2I-sF)$ 只能是常数乘 $s$，两项在无穷均为 $O(s^{-2})$，常数为零。连续性给逐点结论。由此得 (2)、(3)。

## 5　尺度符号

写 $Z(X[s])=s^2 W(s)$。由有界性和 (3)，
$$
       \partial\mathsf p(X)=\int_0^\infty e^{-3l} Z(X[e^l])\,dl ,
 \qquad
       \int_a^b Z(X[s])\,\frac{ds}{s}
          = [\,3\mathsf p(X[s])-\partial\mathsf p(X[s])\,]_{s=a}^{s=b}.
$$
故任意伸缩不变概率下 $Z$ 的均值为零。若在该概率支撑上 $Z$ 有单侧符号，则同一支撑上 $Z$ 必处处为零，$\mathsf p$ 沿每条轨道不变。若还知道其零集只有体固定点，就排除了这部分的非固定回归。当前尚无这两条推论所需的符号及零集识别。

二次速度给出的三项中，$K_\infty-K_s$ 和 $J$ 各自严格正，$J$ 另乘的 $|x|^2-s^2$ 在一倍宽度处换号。体迹版本中也有两种不同背景的同位移响应之差。真实 GHS 并未对 $\Theta$ 给出递增性；即使单侧符号成立，还须处理不变概率支撑之外的慢漂移。故这些和式仍不推出 C。

