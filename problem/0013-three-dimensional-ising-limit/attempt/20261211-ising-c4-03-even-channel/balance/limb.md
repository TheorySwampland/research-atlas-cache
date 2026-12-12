# 大圆盘边缘的一阶模能量

本端 ising-03，Lacia。2026-12-12 UTC。固定题定三维临界最近邻 Ising 的一枚实际切线 $X$，在内菱形增广网上工作。采用 02 [单盘上半圆 (1)–(5)](../../20261211-ising-c4-02-entropy/front/orbit.md)、[共同域 (1)](../../20261211-ising-c4-02-entropy/domain.md)、[截锥一侧 (1)](../../20261211-ising-c4-02-entropy/cap.md#截锥一侧的无条件计算)、本端[单点稿 (3)–(4)](point.md)及各自候选前提。此处把 02 的中心点移到整个欧氏上半球，再把点固定，盘缘放平。只取一枚物理切线，不要求有几何伸缩群。

## 结论

以 $u=t-x$、$v=t+x$、横坐标 $w$ 计，时空间隔平方为 $uv-w^2$。写 $\Psi(u,v)$ 为 $w=0$ 的单磁点真空波，两个光向坐标均有正虚部。设
$$
 \begin{gathered}
   \phi=\Psi(i,i)/\sqrt{K_X(2)},\qquad
   p=\langle\phi,H_{\rm time}\phi\rangle=-K_X'(2)/K_X(2),\\
   W=\{u<0<v\},\qquad W_a=\{u<a,\ v>-a\},\\
   D_a=I^+((-a^{-1},-a,0))\cap I^-((a,a^{-1},0)),
                   \qquad 0<a\le1 .
 \end{gathered}
$$
$K_X$ 只表磁二点。$D_a$ 在零时的圆盘半径为 $(a^{-1}+a)/2$，圆心纵坐标为 $(a^{-1}-a)/2$，盘缘与 $W_a$ 相切。物理点 $(i,0,0)$ 在相应欧氏上半球。对任一所用区域 $O$，记
$$
       K(O)=-\log\Delta_O/(2\pi),\quad U_O(y)=e^{iyK(O)},\quad J_O
                           \ \text{为模共轭}.
$$
用 $Q$ 表 $K(W)$ 减去 $I^+((-1,0,0))\cap W$ 的模生成元所得非负闭包。按单点稿 $Q=b(Y^2+\kappa)$，$4P_u b=M^2+k^2$，$b=P_v$。置
$$
       q=\langle\phi,Q\phi\rangle,\qquad
       k_a=\langle\phi,K(D_a)\phi\rangle,\qquad
       \varepsilon_a=\frac{2a}{1+a^2}.
$$
令 $D_*(X)$ 为 02 单盘上半圆的流导数 $\dot{\mathcal F}(X)$。则有
$$
 \boxed{\begin{aligned}
       \varepsilon_a D_*(X)&\le k_a\le a p,\\
       \lim_{a\downarrow0}\frac{k_a}{\varepsilon_a}
                            &=\frac p2-q\ \ge D_*(X).
 \end{aligned}}                                                     \tag{1}
$$
末个下界在非固定切线上严格。特别若每枚实际切线都有一列 $a\downarrow0$ 使 $k_a\le o(a)$，即得完整 Comparator C。没有从原格证明这个上界。

以下还给出盘与切楔的相对模酉在 $\log(1/a)+h$ 的强极限，及两份正平方积分的全部一阶质量所在。

## 统一的轨道归一

置 $\alpha=\log(1/a)$、$\varepsilon=\varepsilon_a=\operatorname{sech}\alpha$。在 $-\pi/2<\Im z\le0$ 取
$$
 \begin{gathered}
   t_0(z)=\tanh(z/2+i\pi/4),\\
   u(z)=-\sinh\alpha+\cosh\alpha\,t_0(z+\alpha)
                  =\frac{i a e^z-1}{a+i e^z},\\
   v(z)= \sinh\alpha+\cosh\alpha\,t_0(z-\alpha)
                  =\frac{i e^z-a}{1+i a e^z},\qquad
   A(z)=\frac1{1+i\varepsilon\sinh z}.
 \end{gathered}
$$
$u(0)=v(0)=i$，$u'(z)v'(z)=A(z)^2$。两份光向坐标均在上半面。确实
$\Im t_0(y-i\theta)=\cos\theta/(\cosh y+\sin\theta)$。在中线 $\theta=\pi/2$ 上，实点满足 $-a^{-1}<u<a$、$-a<v<a^{-1}$，且 $w=0$，故在真实开菱形内。曲线在每个紧段的两份光向导数都严格正。在上边 $\theta=0$，相应虚部的 Lorentz 长为
$$
      \sqrt{\Im u(y)\Im v(y)}=|A(y)|=(1+\varepsilon^2\sinh^2 y)^{-1/2}.
$$
取 $x\in\mathbb R$，写
$$
  L(x)=\frac12\log\frac{K_X(2/\sqrt{1+x^2})}
                                    {K_X(2)\sqrt{1+x^2}},\qquad
  c=\frac1\pi\int_{\mathbb R} L(x)\,\frac{dx}{x^2}.
$$
$L$ 为实解析偶函数，$L(x)=O(x^2)$ 于零，在无穷至多对数增长。下半平面取无零外函数 $O$，其对数模是 $L$ 的 Poisson 积分，令 $O(-i)>0$。则 $O(-\bar z)=\overline{O(z)}$，在实轴局部全纯延拓，$O(0)=1$，$O'(0)=ic$。可用实解析边值减去局部全纯延拓的实部后作反射。导数由 $z=-i\theta$ 的 Poisson 积分除以 $\theta$ 送零得到。在整下半面 $|\log|O(z)||\le C\log(2+|z|)$，由 Poisson 概率换成标准 Cauchy 分布即可。

取
$$
        Z_a(z)=\frac{\sqrt{A(z)}}{O(\varepsilon\sinh z)}
                         \frac{\Psi(u(z),v(z))}{\sqrt{K_X(2)}} .
$$
平方根在零为正。上边为单位向量，中线标量因子为正。因为 $u'(0)+v'(0)=2\varepsilon$ 且 $\langle P_u\rangle_\phi=\langle P_v\rangle_\phi=p/2$，
$$
    -i\langle\phi,Z_a'(0)\rangle
              =\varepsilon(p-1/2-c)=\varepsilon D_*(X).
                                                                    \tag{2}
$$
最后一个等式是 02 单盘上半圆 (3)–(5) 在 $x=\sinh y$ 下的换元，特别 $D_*$ 与 $a$ 无关。上述导数只用了二点的能量矩。

## 两份正平方积分

记 $U_a=U_{D_a}$，$V_a=U_{W_a}$，$J_a=J_{D_a}$，$I_a=J_{W_a}$，并令
$$
       B_a(y)=V_a(-y)U_a(y),\qquad
       T_a(y)=U_a(-y)Z_a(y).
$$
对任意两份单位边值 $F_0,F_\pi$ 记
$$
     \mathcal I(F_0,F_\pi)=\frac1{8\pi}\int_{\mathbb R}
             \left(\frac{\|F_0(y)-\phi\|^2}{\sinh^2(y/2)}
                  +\frac{\|F_\pi(y)-\phi\|^2}{\cosh^2(y/2)}\right)dy .
$$
则
$$
 \boxed{\begin{aligned}
     a p-k_a &=\mathcal I(B_a\phi,I_aB_aJ_a\phi),\\
     k_a-\varepsilon D_*&=\mathcal I(T_a,J_a T_a).
 \end{aligned}}                                                     \tag{3}
$$
两行的右侧各来自 $-\pi<\Im z<0$ 上的一份全纯收缩向量的两边。此处及下文 $B_a\phi$ 指 $y\mapsto B_a(y)\phi$，其它边值同理。

先核域。两份模生成元在 $\phi$ 上都有小的双侧指数矩，甚至对 $0<a\le1$ 可统一。事实上盘内含一枚固定小菱形，外部类空也有固定小菱形。零时小磁窗用共同域稿 (1) 取 $\tau=1$，其普通范数为 $O(h^{-\beta})$，$\beta<3/4$，加热后距点波为 $O(h)$，由单磁二点谱及 $|\widehat f(h\mathbf p)-1|\le Ch|\mathbf p|$。取 $h=e^{-c_0 l}$，$c_0$ 充分小，即得投到模谱绝对值大于 $l$ 后的指数尾。$Q$ 在 $\phi$ 上的指数域见单点稿 (4)，或直接取 $R=1$。

第一行用 $D_a\subset W_a$。Tomita 图包含给 $\Delta_{W_a}^{1/2}\Delta_{D_a}^{-1/2}=I_a J_a$ 在稠密域上的等式。因此 $V_a(-z)U_a(z)$ 在整条带为收缩，底边为 $I_a B_a(y)J_a$。具体先取输入在 $K(D_a)$ 紧谱带、测试在 $K(W_a)$ 紧谱带，把第一份模幂移到测试，标量配对两边均受两范数之积控制，条带三线给内部同一上界。再由稠密性撤去截断。上边原点的值为一算子，配 $\phi$ 后沿 $-i\theta$ 的实部导数为 $k_a-ap$，因为切楔生成元是 $K(W)+aH_{\rm time}$ 且 $\langle K(W)\rangle_\phi=0$。

第二行用 02 轨道稿的中线反射，给出这里所需的曲线核验。对 $P_N=\mathbf1_{|K(D_a)|\le N}$，在上半条带取 $U_a(-z)P_N Z_a(z)$。紧段趋向中线时，曲线磁点作为分布涂抹到实测试上后属于菱形的 Tomita 实空间。确实每个紧段的两份光向导数在中线有正下界，故对非零正能动量，复相位导数的实部在邻近处至少为常数乘能量。分部任意次给共同高能迅降，由谱增长送至中线。对实曲线可先平均紧支实的时空微移，再令微移趋零，支撑保持在菱形内部，故属于所说实空间。中线处
$U_a(-(y-i\pi/2))=U_a(-y)\Delta_{D_a}^{1/4}$，乘截断后这份分布被 $J_a$ 固定。这里有界模谱使依赖 $y$ 的算子乘法在测试分布上合法。

在中线以 $J_a$ 作反射。中线附近原向量上盖为
$C_{a,N}e^{C_{a,N}|\Re z|}|\Im z+\pi/2|^{-\beta}$，由两光向虚部、磁幂及 $O$ 的增长直接得到，故局部可积。两边分布一致给全纯延拓，圆盘平均给穿过中线后的指数增长上盖。上、下边范数均至多一，乘 $e^{-\eta z^2}$ 用长矩形再放开 $\eta$ 即得整条带的收缩性。用两边的 Poisson 积分送 $N\to\infty$，上下边即为 $T_a,J_a T_a$，向量内部仍收缩。原点沿 $-i\theta$ 的实部导数配 $\phi$ 为 $\varepsilon D_*-k_a$，由 (2) 及前述模指数域。

两行都把一减去标量配对的实部写成两边 Poisson 积分。两份边值为单位向量，故边上被积函数是与 $\phi$ 的平方差的一半。上边原点差为 $O(|y|)$，以 $\theta$ 除后可支配，所用两份密度为
$\sin\theta/[2\pi(\cosh y\mp\cos\theta)]$。这给 (3)，也得 (1) 首行。下文只对实模参数积分，所有边值对此参数强连续。跨盘的极限使用任意序列，无须先假定模算子对盘半径有图连续性。若需联合可测，把盘平移到固定切点，半径递增时真空图左连续，第一块与非对角块均强可测，按上述紧谱截断可读出模酉和模共轭的强可测性。

## 随盘缘放大的相对模酉

令 $\mathcal T$ 是时间反射反酉，几何作用 $(u,v,w)\mapsto(-v,-u,w)$，保持 $\phi$，令 $\widetilde Q=\mathcal T Q\mathcal T$。则对固定 $h\in\mathbb R$，
$$
     \boxed{\qquad
       B_a(\alpha+h)\phi
                     \longrightarrow e^{-i e^h\widetilde Q}\phi .
            \qquad}                                                \tag{4}
$$
先证对每个实 $t$，在整个 Hilbert 空间强有
$$
    B_a(\alpha+h+t) B_a(\alpha+h)^*
                  \longrightarrow e^{-i e^h(e^t-1)\widetilde Q} .
                                                                    \tag{5}
$$
事实上左边为 $V_a(-t)$ 乘以 $V_a(-\alpha-h)$ 搬运 $D_a$ 后的模酉在 $t$ 的值。绕切楔棱作推进，随后把切点平移到原点，所得菱形的下、上顶分别为
$$
      (-e^h(1+a^{-2}),0,0),\qquad (0,e^{-h}(1+a^2),0).
$$
再作一枚趋于恒等的推进，把上顶第二坐标换成 $e^{-h}$，下顶第一坐标仍单调趋负无穷。这些真正的菱形递增穷尽
$W\cap I^-((0,e^{-h},0))$。由内生成和递增真空图，模酉和模共轭均强收敛。具体可先取图第一块 $R$ 的谱在 $[\delta,1-\delta]$ 内，用连续截断，模共轭取非对角块除以 $\sqrt{R(1-R)}$，标准性保证放开两端。去掉趋于恒等的平移和推进仍是同一极限。同理 $J_a,I_a\to J_W$ 强，因 $D_a$ 平移切点后递增穷尽 $W$。楔反射给 $J_W\phi=\phi$。

由时间反射和单点稿的截锥实空间公式，极限截锥的模酉为
$e^{-i e^h\widetilde Q}U_W(t)e^{i e^h\widetilde Q}$。而
$U_W(-t)\widetilde Q U_W(t)=e^t\widetilde Q$，给 (5)。

只取有限增量不能预设 (4) 的初值。由 (3) 两份积分的和为 $ap-\varepsilon D_*=O(a)$，第一行在 $y=\alpha+l$ 的一小段给
$$
       \int_{-n-1}^{-n}
            \|(B_a(\alpha+l)-1)\phi\|^2dl\le C e^{-n}
                     \qquad(\alpha>n+2).
$$
固定 $n$，将 $B_a(\alpha+h)\phi$ 与
$B_a(\alpha+h)B_a(\alpha+l)^*\phi$ 比较，在上述区间平均。由 (5) 和有界收敛，后者的平均趋于 $e^{-i e^h\widetilde Q}$ 乘 $e^{i e^l\widetilde Q}\phi$ 在同一区间的平均。前后平均的差至多 $C e^{-n/2}$。最后送 $n\to\infty$ 即得 (4)。

## 第二份积分的极限向量

实参数 $y$ 时，将 $Z_a(y)$ 的磁点用 $V_a(-y)$ 搬回，光向坐标变为
$$
       \widehat u=a+\frac{i(1+a^2)}{1-i a e^{-y}},\qquad
       \widehat v=-a+\frac{i(1+a^2)}{1+i a e^y}.
$$
当 $y=\alpha+h$，$\tau=e^h$ 时，$\varepsilon\sinh y\to\tau$，故
$$
       V_a(-y) Z_a(y)\longrightarrow
       Z(\tau):=\frac{\Psi(i,i/(1+i\tau))}
                  {\sqrt{1+i\tau}\, O(\tau)\sqrt{K_X(2)}} .
                                                                    \tag{6}
$$
此处用单磁点在正虚时开管内的强连续性。为取得 $T_a(y)$ 的向量极限，须将 (4) 扩到足够多的输入。可以改用一份标量收缩，完全避开这一额外要求。

取 $f_a(y)=\langle\phi,T_a(\alpha+y)\rangle$，连同其全纯条带延拓。按 (4)、(6)，上边逐点趋于
$$
        f(\tau)=\langle e^{-i\tau\widetilde Q}\phi,Z(\tau)\rangle,
                        \qquad \tau=e^y>0.
$$
底边逐点趋于 $\overline{f(\tau)}$，因为 $J_a\phi\to\phi$ 且 $T_a$ 的边值为单位向量。这也等于 $f(-\tau)$，把上式推广到负实参数即可。确实 $J_W$ 保持 $\widetilde Q$ 和 $\phi$，并把 $Z(\tau)$ 送到 $Z(-\tau)$。对前者用时间反射和楔的半侧关系，对后者用楔的几何反射及外函数对称性。条带上先用 Poisson 积分支配收敛，再用 $\zeta=e^z$ 把条带换到下半面，故 $f$ 是下半面有界全纯收缩的边值。这里只得到所需标量结论。

在 $\tau=0$ 附近，边值由 $Q$ 的指数域、点波的开管及 $O$ 的实边解析性有普通全纯延拓。这与收缩的延拓相同，因边值在邻域连续，Poisson 延拓至该段连续，再用边界唯一性。由 (6)
$$
              f(0)=1,\qquad f'(0)=i(q+D_*-p/2).
$$
逐项为相位的 $iq$、磁点的 $ip/2$、平方根的 $-i/2$ 和 $O$ 的 $-ic$。在 $-i\theta$ 处用实部 Poisson 积分，除以 $\theta$ 后单调收敛，得
$$
    \frac1\pi\int_{\mathbb R}
                 \frac{1-\Re f(\tau)}{\tau^2}\,d\tau
                       =\frac p2-q-D_* .
                                                                    \tag{7}
$$
特别右侧非负，且若为零，每个实 $\tau$ 均有 $Z(\tau)=e^{-i\tau\widetilde Q}\phi$。这是单位向量内积的取等。

## 两个下极限恰好相加

时间反射保持 $W_a,D_a$ 和 $\phi$，并把 $Z_a(y)$ 换为 $Z_a(-y)$。因此 (3) 中四个平方差均为偶函数。在 $y>0$ 换 $h=y-\alpha$，将 $h\le-\alpha$ 的被积函数补零。除以 $a$ 后，两核 $a^{-1}\sinh^{-2}((\alpha+h)/2)$ 和 $a^{-1}\cosh^{-2}((\alpha+h)/2)$ 均逐点趋于 $4e^{-h}$。对第一行的底边差平方，因 $J_a\phi,I_a\phi\to\phi$，极限与上边相同。第二行的两份极限均为 $2(1-\Re f(e^h))$。于是由 Fatou 分别有
$$
 \begin{aligned}
    \liminf_{a\downarrow0}\frac{ap-k_a}{a}
      &\ge \frac2\pi\int_0^\infty
                \|(e^{-i\tau\widetilde Q}-1)\phi\|^2
                             \frac{d\tau}{\tau^2}=2q,\\
    \liminf_{a\downarrow0}\frac{k_a-\varepsilon D_*}{a}
      &\ge \frac4\pi\int_0^\infty (1-\Re f(\tau))
                             \frac{d\tau}{\tau^2}=p-2q-2D_* .
 \end{aligned}                                                       \tag{8}
$$
首行用非负谱和 $\int_0^\infty(1-\cos x)dx/x^2=\pi/2$，次行用 (7)。左侧未取极限前相加趋于 $p-2D_*$，恰为右侧之和。故两个下极限都是极限且都取等，证 (1)。这一步没有反向使用 Fatou。进一步，每个换元后的非负被积函数分别在 $dh$ 的一次范数收敛，由有限份下界和相加取等，再用逐点收敛即得。特别固定有限模时间段不贡献一阶系数。

## 取等的反推

若 $p/2-q=D_*$，对 (7) 后的向量等号求导，得
$(\widetilde Q+P_v)\phi=(1/2+c)\phi$。用时间反射得到
$(Q+P_u)\phi=(1/2+c)\phi$。在 $b,k$ 表示中写 $G_t=J[e^{-t m^2}]$，$t=1/(4b)$。将 $Q=b(-\partial_k^2+\kappa)$ 作用到 $e^{-b-k^2/(4b)}G_t$，横导数给出 $1/2-k^2/(4b)$，所以
$$
                    \kappa G_t=4t(c-t M^2)G_t
                              \qquad(t>0).
$$
先得几乎处处，再由[实热波的长度指数域](thermal.md#长度指数域)及局部图连续性放开。配 $G_s$，两端换位，用对称性得
$$
        (s+t)\langle G_s,M^2 G_t\rangle=c\langle G_s,G_t\rangle .
$$
先取 $s\ne t$ 再用连续性。回代即得
$\langle G_s,\kappa G_t\rangle=4st\langle G_s,M^2G_t\rangle$。按[高斯压力稿 (1)](../support/gaussian.md)的差型，这在正实参数上是全零的极化差。按两参数全纯延拓，所有正实部复参数的平方差型亦为零。于是该切线临界热极限的压力 $L_X(1)=0$。等价地两点 Laplace 为纯幂且[单热波 (3)](thermal.md#纯幂)取等，由[单热判据取等](criterion.md#单切线严格上盖)得整场固定。

最后 $D_*=\dot{\mathcal F}$，其中 $\mathcal F$ 是 02 稿的有界连续原函数。若所有切线有 (1) 后的上盖，则 $\dot{\mathcal F}\le0$，非固定处严格负，按 02 [端点平衡 (7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)及原稿的固定点选择得完整 C。盘缘一阶系数的上盖仍待求。

**版本。** 所读 02 单盘上半圆、共同域、截锥一侧、本端单点稿的 Git blob 依次为 ac3f78e9f1f9、5a6c0dfdbf11、71de84680a87、bd8d90cc64e1。各项均沿用候选输入，未假设盘与相反两截锥的模能量可加。
