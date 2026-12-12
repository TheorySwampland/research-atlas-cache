# 相反偏振在等虚度处的相对导数

用[混合迹内波](pole.md)同一模型、内部表示和全部上游，特别是 07 [实际共同振幅 (1)–(3)][output]、[全角动量接触 (4)–(5)][contact]及[双应力硬点](hard.md)。第一角频另用 t16w [偶单镜 (1)][mirror]。本页在**伸缩不变概率**的直积分上作内波断言，保留各自候选状态。

## 结论

<!-- dag
id: mirror-opposite-jet
claim: 采用 07 实际双应力共同振幅和角阶输入，在伸缩不变概率内表示中，令 W(d)=ν(q)Z_{−q√d}，q 正且趋于无穷。固定低质量带内 W(1) 的已知主项为 −c/4。本页给相对虚度一阶导数 W′(1) 的主项 c/8 和严格幂余项，二阶导数仍为有界实系数乘真实应力标签 c 加严格幂余项。任一固定更高阶为任意正小幂上盖。作用于完整重数。
use: [mirror-double-shear, mirror-mixed-trace, ../../20261211-ising-c4-07-radial-comparison/metric/output.md#实际共同振幅, ../../20261211-ising-c4-07-radial-comparison/chart/hard.md#全角动量的低质量极限, ../../20261211-conformal-locality/fold/vector.md]
-->

用输入质量 $m$，输出质量 $M$，固定 $P=\mathbf1_{0<M\le B}$，$q\to+\infty$。$t,w,\ell$ 为静止标签，$c=t+\ell/2$，常波 $c1$ 以下记为 $c$。置
$$
 \begin{aligned}
    h&=\frac{q^2}{m^2+q^2},\qquad s=\frac{qm}{m^2+q^2},\\
    W(d)&=\nu(q)Z_{-q\sqrt d}
           =\nu(q)\left(Z-t\frac{dq^2}{m^2+dq^2}
                            -w\frac{\sqrt d\,qm}{m^2+dq^2}\right).
 \end{aligned}
$$
导数只对 $d$，**不微分**位置测度。$Z$ 的意义同 02 [长度核][zero]。存在 $\eta>0$ 和依切线的有界实系数 $\beta_X(q)$，使
$$
 \boxed{\begin{aligned}
      P W(1)&=-\tfrac14 P c+O_B(q^{-\eta}),\\
      P W'(1)&=\tfrac18 P c+O_B(q^{-\eta}),\\
      P W''(1)&=\beta_X(q) P c+O_B(q^{-\eta}),\\
      \|P W^{(j)}(1)\|&\le C_{B,j,\epsilon}q^\epsilon
                                    \quad(j\ge3,\ \epsilon>0).
 \end{aligned}}                                                      \tag{1}
$$
第一行是[已有低质量接触][contact]，列出用于核对归一。其余是相对虚度的导数，区别于该稿沿等虚度的共同变化。$\beta_X$ 按切线作乘法，非磁上幂。由 $A(q)=1-\nu(q)$，有
$$
 \boxed{\quad
       P A(q)\left(t\,h(1-h)+w\,s(\tfrac12-h)\right)
                             =\tfrac18 P c+O_B(q^{-\eta}).
       \quad}                                                       \tag{2}
$$
因为括号中的波本身在 $M\le B$ 有 $O_B(q^{-1})$ 上盖。没有据此得到整个虚度比区间上的导数控制。

## 固定标架的五个角频率

第一动量 $k=\lambda n+q e$，固定 $p=a n+b\bar n+v e$，$2ab=M^2+v^2$。用 $\mathcal U$ 表[实际振幅][output]，第一个极化固定 $nn$。记 $U_h$ 为第二极化依次取
$$
        \bar n\bar n,\quad \bar n\odot e,\quad
            ee+n\odot\bar n,\quad n\odot e,\quad nn,\qquad h=0,\ldots,4 .
$$
本节 $h$ 作下标，和上节的质量函数区分。求 $\partial_\lambda^l$ 并在零读取。按[硬点稿 (2)–(3)](hard.md#欧氏内环)的 Wick 约定，绕硬横轴 $e$ 的欧氏角频率为 $m_*=h+l$。在任意固定普通能带，取 $\eta$ 充分小，有
$$
 \begin{array}{c|l}
    m_* & \partial_\lambda^l U_h(0)\\ \hline
    1 & O_B(q^{1-l-\eta})\\
    2 & q^{-l} a_{h,l,X}(q)\,T_{nn}(0)\Omega
                                    + O_B(q^{-l-\eta})\\
    \ge3 & O_{B,\epsilon}(q^{2-h-2l+\epsilon}) .
 \end{array}                                                        \tag{3}
$$
常数可依赖固定 $h,l$，第二行系数一致有界且实。

说明相对于[硬点稿](hard.md)的变化。半径 $r$ 的分离内环仍付 $C_N r^{l-3}(1+qr)^{-N}$。频率一可按实虚两个第一角模分开，分别关于一张坐标镜为奇，[偶单镜][mirror]多付 $r^{1+2\alpha}$。取 $0<\eta<2\alpha-1$。$l=1$ 时环上盖 $C r^{2\alpha-1}$ 已可和。$l=0$ 时需用[仿射接触 (5)](hard.md#处理零项与一次接触)把半径 $1/q$ 内不振荡的常数项换成同频率的单环和一枚单应力，费用至多 $C q^{2-2\alpha}+C$，内环余下的 $e^{iqy}-1$ 多一份 $qr$，可和。频率二仍只有 $T^E_{\mathfrak n\mathfrak n}$ 首项，径向零阶的处理同硬点稿，$l>0$ 时系数上盖每环多一份 $r^l$，和为 $O(q^{-l})$。其相位可按两个轴反射和转动固定。具体 $\bar{\mathfrak n}=-\overline{\mathfrak n}$，先去掉求导的 $i^l$，另一坐标镜把频率二变成共轭，故真实极张量系数在实径向权下为实。$e$ 轴反射使 $h=1$ 仅保正弦、$h=0,2$ 仅保余弦，恰与 $i^l$ 合为实数。频率更高则直接用[扭率 (3)](twist.md#磁偶扇区)多付 $r^{h+l+1-\epsilon}$。$l=0$ 时仿射公式的单点项对 $h=3,4$ 为零，因第二极化与 $\mathfrak n$ 的收缩为零。所有 $l=1$ 的零次矩消失均可用硬点稿的二次速度，$l\ge2$ 没有物理一阶接触。外部去磨光不变。$a_{h,l,X}$ 如硬点稿可取在硬长度单位下的有界可测系数。

## 移动第二轴

在 $1\le b\le2,\ |v|\le1,\ 0<M\le B$，
$$
  r=-\sqrt{q^2+2b\lambda-M^2-2vq},\qquad
       \theta=(v-q-r)/b,\qquad
         n'=\bar n+\theta e+\theta^2 n/2,\quad e'=e+\theta n .
$$
这样 $k=(\lambda-q\theta)n+q e'$，$p-k=b n'+r e'$。适配 $n$ 的内部标架没有改变。记
$$
        F(\lambda)=\mathcal U_{nn,n'n'}
             = U_0+2\theta U_1+\theta^2 U_2+\theta^3 U_3
                                         +\theta^4 U_4/4 .
$$
在 $\lambda=0$ 有 $\theta=O_B(q^{-1})$，$\theta'=q^{-1}+O_B(q^{-2})$，$\theta^{(j)}=O_{B,j}(q^{1-2j})$，$j\ge1$。用 (3) 得
$$
 \begin{aligned}
       F'(0)&=O_B(q^{-\eta}),\\
       q^2 F''(0)&=a_X^*(q) b^2 c+O_B(q^{-\eta}),\\
       F^{(j)}(0)&=O_{B,j,\epsilon}(q^{2-2j+\epsilon})\qquad(j\ge3),
 \end{aligned}                                                       \tag{4}
$$
其中 $a_X^*=a_{0,2,X}+4 a_{1,1,X}+2 a_{2,0,X}$。确实第二行只留 $U_0''$、$4\theta' U_1'$ 与 $2(\theta')^2 U_2$，$\theta'' U_1$ 多一个第一角模的余幂。一般在 $\partial_\lambda^{j-l}\theta^h$ 只须付 $O(q^{h-2(j-l)})$，插入 (3) 即得末行。

## 有理接触的系数

由 [07 的实际共同振幅][output] 和[多项式 (4)][poly]，
$$
            q^{-2} F(\lambda)= d W(d)+p(d)c+O_B(q^{-1}),
       \quad d=r^2/q^2,\qquad
            p(d)=\tfrac38(1+d)-\tfrac12\sqrt d .                    \tag{5}
$$
余项只涉及显式真应力标签的系数，对 $d$ 在一附近的任意固定阶导数仍有同一界。具体正自旋行除以其范数平方常数再除以 $q^2$，$J(r)$ 贡献 $d$，$P_0$ 贡献 $1-7\sqrt d/4$，最后一项贡献 $-5(1-\sqrt d)^2/8$，合为 $p(d)$。负行同主项，标量行按自身常数归一后是 $[3(1+d)-4\sqrt d]/16=p(d)/2$。非真应力行无额外项。先在各固定行使用式子即可，因为 $W$ 本身是全向量，剩余只有三份标签。

由于 $\partial_\lambda=(2b/q^2)\partial_d$，将 (4) 代入 (5) 后，可将所有右侧 $d$ 的读数从 $1-(M^2+2vq)/q^2$ 换至一，误差 $O_B(q^{-1/2})$。每阶 $W$ 在一附近均有 $C_j\sqrt q$ 的普通内波光滑界，按[内波稿的参数展开](pole.md#物理槽到内部质量)即可在乘子作用之后代入输出参数。$b$ 在所选盒内有正下界，外变量体积有限且为正。故第一导数给
$$
       P(W(1)+W'(1)+p'(1)c)=O_B(q^{-\eta}) .
$$
$p'(1)=1/8$，代入已有接触便得 $P W'(1)$。第二导数给 $P(2W'(1)+W''(1)+p''(1)c)=a_X^* P c/4+O_B(q^{-\eta})$，$p''(1)=1/8$，故 $\beta_X=a_X^*/4-3/8$。其余按固定阶递推。各个估计可先在质量正紧段做，收敛上盖不依赖下端，最后取单调极限。

[output]: ../../20261211-ising-c4-07-radial-comparison/metric/output.md#实际共同振幅
[contact]: ../../20261211-ising-c4-07-radial-comparison/chart/hard.md#全角动量的低质量极限
[mirror]: ../../20261211-conformal-locality/fold/vector.md
[zero]: ../../20261211-ising-c4-02-entropy/contact.md#零质量边界值
[poly]: ../../20261211-ising-c4-07-radial-comparison/metric/contact.md#定出同一归一与第二个极点
