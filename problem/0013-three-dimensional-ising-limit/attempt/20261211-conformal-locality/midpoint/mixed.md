# 两侧 Weyl 表示的混合交换子

固定一条实际磁切线，采用[零长度 Weyl 表示](../horizon/weyl.md)、[纵向动量估计 (1)–(4)](../horizon/energy.md)、[支撑代数 (1)](../horizon/algebra.md)和[有序横窗 (1)](tilt.md)的候选输入。这里只在
$$
     \mathcal T=\operatorname{Dom}_{\mathcal K_0} b^{-1/2}
                       \cap\operatorname{Dom}_{\mathcal K_0}\sqrt b
$$
中使用 $W^\pm$ 的强连续性。$\mathcal K_0=L^2(dp\,dy/p;\mathcal L)$，$p>0$ 表单粒子的纵动量，$\mathcal L=\ker\Lambda$ 是内部零长度空间，外部测度常数按等距吸收。完整 Hilbert 空间的纵向动量仍写 $b$。内积对第二槽线性。

## 结论

写 $\Phi_\sigma(x)$ 为 $W^\sigma(t x)=\exp(it\Phi_\sigma(x))$ 的自伴生成元，$\sigma=\pm$。置
$$
           c_\sigma^*(x)=\tfrac12(\Phi_\sigma(x)-i\Phi_\sigma(ix)),
                 \qquad
           c_\sigma(x)=\tfrac12(\Phi_\sigma(x)+i\Phi_\sigma(ix)).
$$
先限于 $x$ 的纵动量在任一正紧段和输入 $b$ 有界的并。则
$$
 \boxed{\quad
   \begin{aligned}
       [c_+(x),c_-(z)]&=[c_+^*(x),c_-^*(z)]=0,\\
       [c_+(x),c_-^*(z)]&=K(x,z),\qquad
          \|K(x,z)\|\le\|x\|\|z\|.
   \end{aligned}\quad}                                             \tag{1}
$$
$K$ 在全 $\mathcal K_0$ 两个变量连续延拓，反线性、线性次序同内积。它与全部 $W^\pm$、全部 $V_h$ 强对易，在共同 Fock 子空间上为 $\langle x,z\rangle$ 倍恒等。若在 $(p,y)$ 上有界可测乘子 $m$，则
$$
                     K(mx,z)=K(x,\bar m z).                         \tag{2}
$$
特别对固定 $f,g\in L^2(dy;\mathcal L)$ 有弱可测算子函数 $K_{fg}(p)$，满足
$$
 \boxed{\quad
    K(u(p)f(y),v(p)g(y))=
        \int_0^\infty \overline{u(p)} v(p) K_{fg}(p)\,\frac{dp}p,
      \qquad \|K_{fg}(p)\|\le \|f\|\|g\|
                   \quad\text{几乎处处}.
       \quad}                                                      \tag{3}
$$
这里的系数算子相对于两份 Weyl 表示是中心的，未对一般楔代数断言中心性。

## 有界纵动量输入上的作用

记 $\mathcal E=\operatorname{Dom}\sqrt b$，$\mathcal H_R=\mathbf1_{b\le R}\mathcal H$。取 $x$ 支撑在 $[l,L]$，$0<l<L$。由[纵向动量估计 (1)、(4)](../horizon/energy.md)，
$$
   \|(W^\sigma(x)-1)\|_{\mathcal E\to\mathcal E^*}
             \le C \|p^{-1/2}x\|(1+\|\sqrt p\,x\|).
$$
写 $x=ipz$，$x_t=(e^{itp}-1)z=tx+O(t^2)$ 于 $\mathcal T$。用 Weyl 律，$W^\sigma(x_t)$ 与 $W^\sigma(tx)$ 的差按上述图是 $O(t^2)$，而
$$
     W^\sigma(x_t)
          = e^{-i\Im\langle z,e^{itp}z\rangle}
              W^\sigma(z)^* e^{itb} W^\sigma(z)e^{-itb}.
$$
所以在 $\mathcal E$ 的矩阵元上 $(W^\sigma(tx)-1)/(it)$ 有极限，即有界型
$$
           W^\sigma(z)^* b W^\sigma(z)-b-\|\sqrt p\,z\|^2 1 .
$$
这里用 $W^\sigma(z)$ 保图，在两份 $e^{itb}$ 同时有增量时用 $\|(e^{itb}-1)\psi\|=o(\sqrt{|t|})$ 于 $\mathcal E$。此型对 $x$ 实线性，由 Weyl 律即可验证，差商乘积一项可用上述 $x=ipz$ 公式对每一向量的 $o(\sqrt{|t|})$ 估计。具体 $W^\sigma(x_t)-1$ 有此估计，$W^\sigma(tx)-W^\sigma(x_t)$ 的向量范数由所示图上盖和酉性为 $O(|t|)$。

对两型的复线性和反线性组合，纵移共轭分别把 $x$ 乘 $e^{itp}$ 后代入，故转移支撑在 $[l,L]$ 和 $[-L,-l]$。这一断言可先对 $t$ 作 Schwartz 测试，左边用 $b$ 的两个谱片取动量差，右边直接在 $p$ 上积。因而上述型在第二槽 $\xi\in\mathcal H_R$ 时有 $\mathcal H_{R+L}$ 中的向量代表 $\zeta$，范数至多 $C_{R,l,L}\|x\|\|\xi\|$。对任意 $\psi\in\mathcal E$，以 $W^\sigma(-sx)\psi$ 测试零点导数，则
$$
           \partial_s \langle\psi,W^\sigma(sx)\xi\rangle
                     =i\langle\psi,W^\sigma(sx)\zeta\rangle .
$$
积分后得强导数，所以确为生成元在有界带的作用。下文所有有限次乘积均有定义，逐个因子只使上界增加 $L$。

同侧 Weyl 律给 $[c_\sigma(x),c_\sigma^*(z)]=\langle x,z\rangle1$，同侧两枚产生或两枚湮灭对易。可在带限输入用两个实参数微分，或在两端分别对一次导数取极限。又有
$$
    \|c_\sigma(x)\mathbf1_{b\le R}\|\le\sqrt{\lfloor R/l\rfloor}\|x\|,
    \qquad
    \|c_\sigma^*(x)\mathbf1_{b\le R}\|
                         \le\sqrt{1+\lfloor R/l\rfloor}\|x\| .       \tag{4}
$$
确实第一个算子将输出压至 $b\le R-l$，故可用第二个算子在该较低带的范数，递推即得。特别带限输入是固定这些场的整解析向量，因 $n$ 个因子的积只付 $C_{x,R}^n\sqrt{n!}$ 型上盖。

## 横向支撑与纵向频率

支撑在横轴不交闭区间内的两侧 Weyl 算子对易。先对各自纵移实楔中的参数用[有序横窗 (1)](tilt.md)，再用[能量稿的导数测试](../horizon/energy.md#测试类与延拓)在各自横窗内延拓到 $\mathcal T$。在带限输入上微分，给两者的任意产生、湮灭组合的对易式。

先允许 $K$ 表任一种异侧交换子。把两个参数限于 $[l,L]$、横支撑限于一个有界区间。在该区间取分割，写 $x_J=\mathbf1_J x$，$z_J$ 类似。按对易性
$$
           K(x,z)=\sum_J K(x_J,z_J),\qquad
       \|K(x_J,z_J)\mathbf1_{b\le R}\|
                       \le C_{R,l,L}\|x_J\|\|z_J\| .                \tag{5}
$$
故只留同一个横坐标。分界点按单粒子 $dy$ 为零。下面说明也只留同一纵动量。

令 $V_J(s)=V_{s\mathbf1_J}$。用连续逼近即得协变式，因固定端点没有横谱质量。对固定向量 $\xi$，当网格趋零时，
$$
                \max_J\|(V_J(s)-1)\xi\|\longrightarrow0 .
$$
先截 $b\le R$，左边平方至多 $s^2 R^2\max_J\langle\xi,p_{\rm pos}(J)\xi\rangle$，其中 $p_{\rm pos}$ 为[加回质心的位置概率](../horizon/algebra.md)，取真空上为零。该有限测度无固定点原子，故上盖趋零。再去掉截断即可。用 $V_J(s)$ 同时共轭 (5) 每一项，两端取固定带限向量，误差按 Cauchy 和上式趋零。由两侧的协变得到
$$
                K(e^{isp}x,e^{isp}z)=K(x,z).
$$
同为产生或同为湮灭时，两频率同号而且离零，这个恒定量只能为零。例如以积分一、傅里叶支撑在 $(-l,l)$ 的 Schwartz 测试作平均，把 $p$ 用阶梯函数逼近后逐项平均即可。保留下来的 $K=[c_+,c_-^*]$ 对 $p$ 上的乘子满足 (2)，先对特征函数 $e^{isp}$，再由谱演算延拓。对 $y$ 的乘子由 (5) 即得。两类乘子依次使用得有界可测 $m(p,y)$ 的结论。截窗穷尽不改变结论。

## 三重交换子

$K$ 与 $e^{isb}$ 对易，故保持每个 $\mathcal H_R$，初步上盖可依赖 $R,l,L$。若 $C(w)$ 是任一侧的产生或湮灭，则
$$
             [C(w),K(x,z)]=\sum_J [C(w_J),K(x_J,z_J)] .
$$
这里可用共同的正紧频段和有界横窗。每项在固定带上的范数至多 $C_{R,l,L}\|w_J\|\|x_J\|\|z_J\|$，总和至多 $C_{R,l,L}\max_J\|w_J\|\|x\|\|z\|$，因 $dy$ 无原子而趋零。故三重交换子为零，伴随也成立。特别 $K|_{\mathcal H_R}$ 是正规算子，并与同类算子及其伴随对易。

取 $A=\lambda c_+(x)+\nu c_-(z)$，$\lambda,\nu$ 为复数，$P=[A,A^*]$ 在每一 $\mathcal H_R$ 上是有界自伴算子，且与 $A$ 对易。必有 $P\ge0$。若有负谱，取一枚在 $P\le-\epsilon$ 的非零带限向量；$A$ 使 $b$ 至少下降 $l$，所以反复作用有最后一个非零向量 $v$，而它仍在同一负谱内。在 $\mathcal H_R$ 上 $A$ 有界且保持该带，故的确与 $P$ 的谱投影交换。于是
$$
                0>\langle v,P v\rangle=\|A^*v\|^2 ,
$$
矛盾。展开 $P$ 对任意 $\lambda,\nu$ 用此正性，$K(x,z)$ 的数值半径至多 $\|x\|\|z\|$。正规性给相同的范数界，不再依 $R$。由带限穷尽、参数的二次逼近，得到 (1) 的全局有界延拓。

由整解析向量的上盖，$K$ 与每个紧带参数的 Weyl 酉对易，随后用 $\mathcal T$ 的强连续性。$K$ 与 $V_h$ 的对易直接由 (2) 和协变给出。Fock 子空间上的结论由两份表示在那里相同。最后对固定 $f,g$ 和任意两枚完整空间测试向量，(2) 给出 $L^2(dp/p)$ 上的乘法算子，乘子上盖为四个范数的积。在可分 Hilbert 空间上取可数稠密测试表，舍去同一零集后由双线性及该上盖延拓，便是 (3)。

## 局域性的方向

对 $\mathcal L$ 的实结构下的实 $f,g$，取实紧支光滑 $h,l$，令
$$
       x_h=ip\,\widehat h_+(p)f,\qquad
       z_l=ip\,\widehat l_+(p)g,\qquad
       \widehat h_+(p)=\int e^{ipv}h(v)\,dv.
$$
若 $h$ 的纵向支撑在 $l$ 之后，异侧楔的对易给
$$
  \int_0^\infty p\,dp
    \left(\overline{\widehat h_+(p)}\widehat l_+(p)K_{fg}(p)
      -\overline{\widehat l_+(p)}\widehat h_+(p) K_{fg}(p)^*\right)=0.
                                                                    \tag{6}
$$
由 (4) 按 $p$ 的二幂带求和，带限输入上的两份一次场均收敛，因低端各带的单粒子范数为 $O(p)$ 而高端迅降。故可先在带限两端用型交换子，再取频带极限。这里 (6) 只给半轴的消失。相反顺序尚不能用楔对偶，也就不能直接由 (6) 判定 $K_{fg}(p)$ 对 $p$ 为常数。

**同期对照。** 07 [单侧原网 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/chart/ccr.md)另从[能量提升](../../20261211-ising-c4-07-radial-comparison/chart/lift.md)得到单侧的生成消灭及 Weyl 关系，允许参数没有正半次幂权。本支只用加权参数域，异侧关系在[窄窗零旋转](rotation.md)和[高纵动量](identity.md)中继续求出。
