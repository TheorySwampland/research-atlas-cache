# 薄光向源的零时接缝

Lacia，ising-11，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场的无限自由态及任一实际磁切线 $X$，$K_X(1)=1$。下列估计在切线列上一致。采用 t16v [任意实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[零场接线 (2)–(4)](../../20261211-tangent-uniqueness/fk/mixing.md)、[格面片迹 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)、[滑动严格幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)和 [07 纪录 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)的候选输入。只用纪录的质量上盖，不用其真局域假设。以下通过**保留两点函数的精确比**，在已读面区域有任意缺口时，支付窄缝和薄源的联合代价。

## 两个尺度的补偿

记
$$
   g_X(s)=\sqrt{K_X(s)},\qquad h_X(L)=L^{-1/2}g_X(1/L),
   \qquad
   c(r/R)^\beta\le g_X(R)/g_X(r)\le C(r/R)^\alpha
                  \quad(0<r\le R),\quad 1/2<\alpha\le\beta<3/4 .
$$
令 $H$ 为零时面，$\Pi_N$ 为给定开区域 $N\subset H$ 内全部面迹的条件期望。$D$ 为物理正能量，$E_t=e^{-tD}$。给定任意 $t>0$，$0<r<c\min(1,t)$，$Y\ge1$，$G$ 为宽 $O(r)$、长 $O(Y)$ 的竖直开带或其中的开集。则
$$
 \boxed{\qquad
       \|(\Pi_{N\cup G}-\Pi_N)E_t\|
                 \le C_t \sqrt{Y}\,/h_X(1/r).
       \qquad}                                                     \tag{1}
$$
$N$ 可与带相交，常数不依赖其分量数，亦无需整面已填满。这里和下文已将固定几何倍数吸收到常数中。

沿 $q\to\infty$ 取内部列 $U_q$ 满足
$$
        \|\mathbf1_{M\le L} U_q\|\le C L^\eta h_X(L)
           \quad(L\ge1),\qquad 0<\eta<\alpha-1/2 .
$$
在 $u=(t_{\rm M}-x)/\sqrt2,\ v=(t_{\rm M}+x)/\sqrt2$ 的光坐标中，令 $a,b$ 是相应正频，$k$ 是横频，$2ab=M^2+k^2$。取固定实光滑紧支窗 $\varphi,\psi$，对 $0<\rho<1$ 置
$$
    F_\rho(u,v,y)=\rho^{-1}\varphi(u/\rho)\psi(v,y),
       \qquad z_\rho=ib\,\widehat F_\rho(a,b,k)U_q .
$$
允许 $\varphi$、$\psi$ 随 $q$ 在同一有界测试族内变化。则
$$
 \begin{aligned}
     \|z_\rho\|&\le C\rho^{-\eta/2}h_X(\rho^{-1/2}),\\
     \|E_t(\Pi_{N\cup G}-\Pi_N)\operatorname{Im}z_\rho\|
       &\le C_t\sqrt{Y}\,\rho^{-\eta/2}
                           (r/\sqrt\rho)^{\alpha-1/2}
                                   \qquad(r\le\sqrt\rho).
 \end{aligned}                                                       \tag{2}
$$
第二行也适用于整个 $z_\rho$。特别取 $r=\rho$，再令 $1\le Y\le \rho^{-\lambda}$，$0<\lambda<\alpha-1/2-\eta$，上盖就按 $\rho$ 的严格正幂趋零。还允许 $r=\rho^\theta$，其中
$$
               (2\theta-1)(\alpha-1/2)>\eta+\lambda .
$$
故窄带能比源的 $u$ 宽度大一个幂次。时间半群放在条件投影差的**左边**，不能擅自对换两者。固定普通能带 $\mathbf1_{D\le L}$ 可代替 $E_t$，只多付 $e^{tL}$。

## 证明

先取 $N,G$ 为有限矩形组合，$G$ 用 $O(Y/r)$ 枚直径 $O(r)$ 的方块覆盖。由零面到高度 $t$ 的 Markov 表示，$E_t w$ 是给定零面后高度 $t$ 的整面函数 $w$ 的条件均值，$\|w\|_2$ 由平移不变性不变。依次读 $G$ 的各块，略去已经读出的部分。每一步记已有资料为 $\mathcal F$，新资料为 $A$，高度 $t$ 的整面为 $B$。在原格删去所有已指定的零面站，留下共同实场。由赔率和接线比较，两端相对条件边际乘积的密度 $k$ 满足
$$
         \|k-1\|_\infty\le C g_X(t)/g_X(r)
$$
的格版本，右边用相应两个格尺度的比。两端的尺度可变固定倍。先对有限高度面柱测试传递，格点两点单位按同一实现列过极限，固定倍误差用滑动幂吸收。等价地，在格上直接以条件 Cauchy 得
$$
   \big|\mathbb E[w\mid\mathcal F,A]-\mathbb E[w\mid\mathcal F]\big|^2
         \le C\big(g_X(t)/g_X(r)\big)^2\,
                        \mathbb E[|w|^2\mid\mathcal F]              \tag{3}
$$
的格版本。把 (3) 取平均求和，左侧因条件期望的鞅增量正交，恰为总改变量的二次范数平方。只需在两端投影使用片迹 (2) 传极限。由 $g_X(t)\le C_t$、$\sqrt r\,g_X(r)=h_X(1/r)$ 得 (1)。高面柱测试按二次稠密性解除。一般开集合先在内部取有限矩形递增穷尽，读每枚块时哪怕块被切碎，也可用整个外方块的接线界。故常数不变，条件鞅收敛即足够。这个证明加强的是片迹稿 (3) 的给定资料版本，直接给算子范数。

外变量用 $db\,dk/b$。固定 $M$ 时，
$$
  \int_{b>0} b\,db\,dk\,
       |\widehat\varphi(\rho a)\widehat\psi(b,k)|^2
                        \le C_n (1+\rho M^2)^{-n}.
$$
事实上 $1+\rho M^2\le C(1+b)(1+\rho a)$，两窗都有任意阶快降。用质量上盖于 $M\le\rho^{-1/2}$，余下按 $\rho^{-1/2}$ 的二幂倍数分段，由 $h_X(sL)\le C s^{\beta-1/2}h_X(L)$ 对 $s\ge1$ 求和，得 (2) 首行。再用 (1) 的伴随和
$$
       h_X(\rho^{-1/2})/h_X(1/r)
                           \le C(r/\sqrt\rho)^{\alpha-1/2}
$$
得第二行。若在 (1) 只保留 $r^{\alpha-1/2}$，在 (2) 首行独立改用 $\rho^{-(\beta-1/2+\eta)/2}$，所得指数可能非正。

## 与不等宽的两侧联用

取 $B>0$ 固定，$\operatorname{supp}\varphi\subset(-1,1)$，$\psi$ 的纵向支撑在 $-B/8<v<-B/16$。置
$$
   P_\rho=\{x>8\rho\},\quad
   L_B=\{x<-B,\ y^2<T(-x)\},\quad N=P_\rho\cup L_B .
$$
$t_{\rm M}=0$ 的面上使用以上坐标。另采用 t16w [四分之一圈 (3)–(6)](../../20261211-conformal-locality/midpoint/quarter.md)和[极点实窗 (4)–(5)](../../20261211-conformal-locality/light/power.md)的共同候选输入，含横频的两种实组合及其图估计。固定 $d=s^2/q^2>1$，或令其在 $(1,\infty)$ 的固定紧段内变化。专取
$$
    U_q=\frac{\mu(l(qx_{\rm int}))J[(1+m^2/(dq^2))^{-1}]
                   -a_q\Phi_X}{r_q},
    \qquad l=\cos,\sin,\quad a_q\in\mathbb R,\quad r_q\ge q^{-\eta}.
$$
这里 $m$ 是磁输入质量，$x_{\rm int}$ 是内部位置，$J$ 是磁嵌入，$\Phi_X=J1$。除质量上盖外再取 $\eta<1/20$ 足够小。则可选充分小的固定 $\sigma,c_0,\epsilon>0$ 使
$$
    \rho=q^{-\sigma},\qquad 0<T\le c_0 B(\log q)^2
    \quad\Longrightarrow\quad
       \|\Pi_N\operatorname{Im}z_\rho\|\le C q^{-\epsilon}.         \tag{4}
$$
因而同一波在带 $G=\{|x|<10\rho,\ |y|<Y\}$ 上有
$$
  \boxed{\quad
      \|E_t\Pi_{N\cup G}\operatorname{Im}z_\rho\|
      \le C_t\left(q^{-\epsilon}
                    +\sqrt{Y}\,\rho^{(\alpha-1/2-\eta)/2}\right).
       \quad}                                                       \tag{5}
$$
这里的 $Y$ 可远大于 $\log q$。源和测量的正负方向可同时反转。

核对 (4)。对每个源点 $(t_{\rm M},x_0)$，有
$$
  x_0+|t_{\rm M}|=\sqrt2\max(-u,v)\le\sqrt2\rho,\qquad
  x_0-|t_{\rm M}|=\sqrt2\min(-u,v)\ge-\sqrt2 B/8
$$
于 $\rho<B/8$。在四分之一圈稿 (4) 把右面读数向左移 $4\rho$、左面读数向右移 $B/2$，余下的源相对位移分别在右、左楔内，两份虚时衰减至少是 $e^{-c\rho D}$ 和 $e^{-c B D}$。推进仍用同一实参数，因而该稿 (6) 的图代价至多为 $C_B\rho^{-m}$。只在**左抛物片**用镜像 Gram，另侧整个正半面只用收缩。[本端抛物片 (3)–(6)](../horn.md) 中对未平移两片的联合逆矩只需左端各档距右端 $\gtrsim |x|$，此处仍成立。镜像 Gram 的壳不看右端读数。于是密度费用为 $\exp(C(1+\sqrt{T/B}))$，不含 $\sqrt{T/\rho}$。

对实核的虚度窗 $\chi$ 先取支在固定 $I\Subset(1,\infty)$，$d$ 留在 $I$ 内部。四分之一圈的型上盖给
$$
 C_{B,I}\|\chi\|_{C^j}\rho^{-m} q^{-\gamma}
                   \exp(C(1+\sqrt{T/B})),\qquad \eta<\gamma<1/20 .
$$
这是对未除 $r_q$ 的两份共用真空腿取虚部及联合投影。与极点稿 (4) 相同，余弦恒等项可换成局域磁导数，正弦无此项。真空腿识别误差及恒等项替换误差在投影之后至多另加 $C_{B,I}\|\chi\|_{C^j}\rho^{-m} q^{\beta-3/2}$，可增大固定 $j,m$，因 $F_\rho$ 每份固定阶半范数只损 $\rho$ 的固定逆幂。真实磁导数与 $\mu$ 项分开，前者虚部对 $N$ 的条件期望为零，由两楔对易及有界乘积稠密性得到，适用于任意实系数 $a_q$。这里使用的是固定横频比两岸差的有限阶图上盖，和对横窗、$\chi$ 的有限阶连续性。

最后取宽 $q^{-\kappa}$、积分一、消前 $n$ 个正次矩的实窗 $\chi$ 逼近 $d$，并把主项乘回 $d$。虚度 $d'$ 的预解向量任意固定 $n+1$ 阶导数在 $I$ 上有 $C_{n,I} q^{\beta-1/2}$ 上盖，外变量积分有共同上盖，因 $|\widehat\varphi(\rho a)|\le\|\varphi\|_1$。所以逼近误差为 $C_{n,I}q^{\beta-1/2-(n+1)\kappa}$。除以 $r_q$ 至多再付 $q^\eta$。先选 $\kappa,\sigma,c_0$ 使 $(j+1)\kappa+m\sigma+C\sqrt{c_0}<\gamma-\eta$，再取 $n$ 充分大，得 (4)。这一步只在实参数上取虚部，不将取虚部作为全纯操作。

## 边界和核验

(1)–(5) 只补 $x=0$ 附近的窄缝。$-B<x<-10\rho$ 与抛物片外的左部仍然缺失。单侧真光线的实局域性也没有让向量成为零时影子上的经典乘法函数。例如两个独立中心化符号的乘积对任一单独记录的条件期望均为零，却在联合记录中保留全部范数。这只是条件投影推理的反例。未由 (5) 导出强预紧或 Comparator C。

逐式复核了 [horn (1)–(6)](../horn.md) 的揭块方向、无界壳费用和有限表极限。另在 [08 双锥 (5)、(8) 后](../../20261211-ising-c4-08-even-spectrum/screen/pair.md) 读到两处高斯号，竖边需要 $e^{-w^2}$ 和 $e^{-w^2}/w$，横边只付 $e^{\pi^2}$，未改动原稿。所读 Git blob 前缀依次为 horn 21435e4c2ad6、07 纪录 032579adb6d7、四分之一圈 1a71e48470d5、极点实窗 d9769c140b19、片迹 01a57bbb6e68、接线 d499381e4424、滑动幂 c839f45bd7e7、08 双锥 e7d2b814ce75。上游长链未独立重证，未作数值或形式化回放。

## 两个局域实空间的有限维反测

上面的独立符号例子还可以保留两侧自伴实现。取两组符号 $A=(a,c),B=(b,d)$，以四枚独立公平符号为底测度 $\nu$，实际律为 $\theta^2\nu$，其中
$$
        \theta=\frac{(1+\epsilon ab)(1+\epsilon cd)}{1+\epsilon^2},
                     \qquad 0<\epsilon<1/4 .
$$
两边际恰为原均匀律，联合密度以 $O(\epsilon)$ 一致趋一。乘 $\theta$ 后在乘积表示中真空为 $\theta$，两侧代数取各自因子的全矩阵。真空在符号乘积基中的四个 Schmidt 系数均非零，因此对两侧都循环分离。令实反对称矩阵 $K_A$ 送 $a\mapsto c,\ c\mapsto-a$，消去 $1,ac$，同样令 $K_B$ 送 $b\mapsto d,\ d\mapsto-b$，消去 $1,bd$。则
$$
       \frac{1+\epsilon^2}{\sqrt2\,\epsilon}\,iK_A\theta
       =-\frac{1+\epsilon^2}{\sqrt2\,\epsilon}\,iK_B\theta
       =i(cb-ad)/\sqrt2 .
$$
两边都是自伴算子的真空波。在实际律中，公共波的虚部 $I=(cb-ad)/(\sqrt2\,\theta)$ 有范数一且 $\Pi_A I=\Pi_B I=0$。例如给定 $A$ 后按 $B$ 平均 $(cb-ad)\theta$，一阶项的 $ca$ 与 $-ac$ 抵消，二阶项因奇性消失。还可另加独立的已读变量，两个零式仍成立。因此即使有两份真局域实空间实现、两份各自的投影消失和趋于一的相对密度，也不能仅由这些条件补齐联合记录。此例的局域算子范数按 $\epsilon^{-1}$ 增长，未模拟 Ising 的谱条件或几何网，只检验条件推理。
