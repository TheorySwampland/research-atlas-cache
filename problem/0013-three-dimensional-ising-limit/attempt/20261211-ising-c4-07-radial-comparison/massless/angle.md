# 整光线荷作用在任意能带输入上的角频尾

本端 ising-c4-07，Lacia。采用[实时间应力能量界和类空对易][energy]、[全光线与应力][flux]、[全输入的两侧图逼近][all]及[整面检验的降能归纳](../metric/detector.md)。所需全光线公式在下文明确列出。只要求对各固定光滑角窗成立，常数要求在同一列目标切线中一致。本页不要求局域正规性或真空放大。

## 结论

取 $n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$，$\bar n_\theta$ 的空间方向相反，$e_\theta=(0,-\sin\theta,\cos\theta)$。在一个开角坐标片上取 $\eta\in C_c^\infty$。取时间磨光和横向窗 $h,g$ 为 Schwartz，$\widehat h,\widehat g$ 光滑紧支，$\widehat g$ 的支撑离零。令 $a_\theta=P\cdot\bar n_\theta$，
$$
       A_\theta=\eta(\theta)\int h(u)
            e^{iu a_\theta}H_{n_\theta,g}e^{-iu a_\theta}\,du .
$$
在角片外延零。设 $E_L$ 是实验室时间能量至多 $L$ 的谱投影，$\chi\in C_c^\infty(\mathbb R\setminus\{0\})$，$R\ge1$。记角频乘子 $B_{\theta,R}=\chi(-i\partial_\theta/R) A_\theta$。则对任意 $\epsilon>0$ 有
$$
   \boxed{\quad
     \int_{\mathbb R}\|B_{\theta,R}E_L\xi\|^2d\theta
          \ \le\ C_{\epsilon,L}R^{-1/2+\epsilon}\|E_L\xi\|^2 .
                   \quad}                                         \tag{1}
$$
从而 $\theta\mapsto A_\theta E_L\xi$ 的任意 $s<1/4$ 阶 Sobolev 范数有共同上盖。向量 $\xi$ 可随 $R$ 及切线变化。没有对随角任意变化的 $\xi_\theta$ 作同样断言。

## 使用的光线公式

对任意 $\alpha\in C_c^\infty$，要求 $\int \alpha(\theta)A_\theta\,d\theta$ 等于一枚 Schwartz 应力 $T(F)$，其时空窗由下式给出，允许固定的整体常数与 Fourier 号，
$$
    F(x)=\int \alpha(\phi)\eta(\phi)\,
               n_\phi^{\otimes2}\,h_\sharp(\lambda)g_\sharp(q)
              \exp(i(\lambda n_\phi+q e_\phi)\cdot x)\,
                                d\lambda\,dq\,d\phi .               \tag{2}
$$
这里 $h_\sharp,g_\sharp$ 是 $h,g$ 的 Fourier 窗，据信号约定可反号。它们的支撑仍如前述。由于 $(\phi,\lambda,q)\mapsto \lambda n_\phi+q e_\phi$ 的 Jacobian 模为 $|q|/\sqrt2$，可将角片和两频带再分有限小片，使每片为单值换元。每片的转移是固定紧类空片，可取未来单位时间轴 $u_*$ 使算子转移在 $P\cdot u_*$ 至少下降 $\gamma>0$。复窗和单侧频带由线性得到。若全光线公式先取 $u$ 紧支，可取 Schwartz 极限，左侧由 $b$ 带界，右侧由 $q$ 离零时的 Fourier 换元和 Schwartz 连续性。候选应用见 [08 全光线][flux]、[两侧任意输入][all]；逐切线调用还要求接入 [02 有限轨道窗][finite] 的同一通量与两侧逼近。以下只在 (2) 可用的网或直积分上论证。

按上述细分并再分开 $\chi$ 的两种符号，只须考虑 $q$ 和 $\chi$ 各符号固定且频率远离零的一片。写 $\kappa$ 为角乘子的 Schwartz 卷积核，
$$
       B_{\theta,R}=\int \kappa(t) A_{\theta+t/R}\,dt,
       \qquad \int\kappa(t)e^{izt}dt=\chi(z).
$$
在任一固定的 $P\cdot u_*$ 能带上，$B_{\theta,R}$ 和伴随有一致算子界，由 $\|\kappa\|_1$ 与原荷的 $b$ 界直接给出。两者均只移动固定有界量的能量。角变量离 $\eta$ 的支撑超过固定小余量时，算子界可乘 $C_N(1+R\,\mathrm{dist}(\theta,\operatorname{supp}\eta))^{-N}$，故以下只在略加宽的短角片上工作。

## 高频窗的时空定位

在 (2) 把角积分换成 $\phi=\theta+t/R$ 及权 $\kappa(t)dt$，记所得窗为 $F_{\theta,R}$。写 $x=v n_\theta+u\bar n_\theta+y e_\theta$，取任意充分小 $\rho>0$。除去在每个 Schwartz 半范数下均为 $O_N(R^{-N})$ 的误差，窗可光滑截在
$$
       |u|+|y|\le 2R^\rho,\qquad cR\le \varsigma v\le C R ,         \tag{3}
$$
其中 $\varsigma\in\{1,-1\}$ 对本片固定。窗和截断窗的每个固定 Schwartz 半范数均至多是 $R$ 的某次幂。

确实，动量测试在固定紧支上，角卷积权为 $R\kappa(R(\phi-\theta))$，故任意 $j$ 阶动量导数的一次范数至多 $C_j R^j$，也允许乘任意固定动量多项式。于是 $|x|>R^{1+\rho/4}$ 的部分任意快降。在其余区域，$|t|>R^{\rho/4}$ 的部分由 $\kappa$ 快降删除。对剩余 $t$，在 $\phi$ 坐标的 $u,y$ 与在 $\theta$ 坐标的相应值相差至多 $C R^{\rho/2}$。若 $|u|+|y|>R^\rho$，直接在 $\lambda,q$ 分部积分即得快降。

最后考虑 $|u|+|y|\le 2R^\rho$。把相位拆为常数、一次项及余项，一次项的系数为
$$
        z=\frac{(\lambda n'_\theta+q e'_\theta)\cdot x}{R}
          =\frac{q(v-u)-\lambda y}{\sqrt2 R} .
$$
余项至多 $C |x|t^2/R^2$。对其指数作任意阶有限 Taylor 展开，并将余相位、张量和 $\eta$ 作相应的 $t/R$ 展开，可在给定精度 $O_N(R^{-N})$ 内留下有限个 $t$ 的多项式乘 $e^{izt}$。确切地，余相位为 $O(R^{-1+3\rho/4})$，先取足够多的指数项，再把每项的三角函数按 $t/R$ 展开至足以吸收固定的 $|x|$ 幂。每个固定的 $x$ 导数只在原来积分中加入光滑有界的动量因子。将 $t$ 重新积至整轴的误差仍由 $\kappa$ 的快降支付。得到 $\chi$ 及其导数在 $z$ 的值，故须有 $z$ 落在固定单侧离零紧段。由 $q$ 的固定单侧离零支撑，得 (3)，相应常数可取稍大余量。这也证明了带权半范数的删除误差。

## 角间类空与降能

若 $|\theta-\theta'|>R^{-1/2+\epsilon}$，取 $0<\rho<\epsilon<1/4$，则上述两份截断支撑全体类空分隔。事实上两份 $v$ 同号，中心零射线间的差平方为 $-2v v' n_\theta\cdot n_{\theta'}$，至多 $-c R^2|\theta-\theta'|^2$，误差为 $O(R^{1+\rho})$。因此对任一固定能带投影 $E$，
$$
        \|E[B_{\theta,R},B_{\theta',R}^*]E\|
                                   \le C_{E,N} R^{-N}              \tag{4}
$$
于上述角距。两次[应力图界 (1)][energy]控制删除的窗，一份任意快降足以吸收另一份的固定多项式。较小角距用 $B,B^*$ 的一致能带算子界，故 (4) 左边对 $\theta'$ 的积分一致为 $O_E(R^{-1/2+\epsilon})$。这里截断窗只用于交换子估计，未对它要求保留能量下降。

在 $P\cdot u_*$ 的能带上依次归纳。省略 $R$，取单位输入 $w$ 在高度 $K$ 内，置 $Z=\int B_\theta^* B_\theta d\theta$。则
$$
 \langle w,Zw\rangle^2
 \le\|Zw\|^2
 \le C_K R^{-1/2+\epsilon}\langle w,Zw\rangle
                      +\iint\|B_\theta B_{\theta'}w\|^2d\theta d\theta' .
$$
第一项由交换中间两因子和 (4) 的积分界给出，第二项对换两角用 Cauchy。$B_{\theta'}w$ 落入高度 $K-\gamma$ 内，故第二项可按前一带的 (1) 上盖乘 $\langle w,Zw\rangle$。初始 $K<\gamma$ 时为零。有限次归纳、所有转移片求和及能带换轴得 (1)。

## 在序列空间中的推论

令 $\mathcal L$ 为不含角变量的[能量紧序列空间](leak.md#能量有界序列中的实现)，$\mathcal L_I$ 为先按角弧 $I$ 作平方积分、再取能量紧序列所得空间。有自然等距嵌入
$$
        V:L^2(I;\mathcal L)\longrightarrow\mathcal L_I .
$$
第一份只取有限张量和的完备化。在 $\mathcal L_I$ 中原网逐角的荷 $H'_g$ **约化** $VV^*$，在任意共同上有界的 $b$ 带成立。

先证 $A_\theta$ 的作用。对固定能带的普通序列 $w_j$，(1) 给 $A_\theta w_j$ 一致的严格正阶角 Sobolev 界。由于在共同角紧段内，可用有限个固定角函数乘序列向量一致逼近。例如先把角段分成等长小格取格平均，误差由平移差的二次范数界给出。系数向量的能量带由固定转移界共同控制。因此对角常值输入的像属于 $V$ 的值域。乘有界角权、按稠密性及伴随给约化。

为去 $h$，在两个共同有界总能带之间，取 $\widehat h$ 在法向能量差的整个范围恒一即可。总能带投影与 $VV^*$ 对易，故去掉 $h$ 后全部有界带矩阵元仍给约化。再去横频截断，代价由剖面 Fourier 一次范数控制，最后按能量紧性与 $b$ 带界延拓。此处只用无磨光荷保持能量紧性，见[泄漏稿末段](leak.md#能量有界序列中的实现)。

[energy]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[flux]: ../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线
[all]: ../global/angle.md#逐侧式
[finite]: ../../20261211-ising-c4-02-entropy/balance/ward.md
