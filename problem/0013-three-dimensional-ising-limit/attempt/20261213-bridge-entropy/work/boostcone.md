# 一枚点波的全锥总量、二点势与大位移严格间隙

## 1　固定一个高度

继续采用[复线段稿](boostloss.md)的记号及输入，另用 02 [截锥公式][charge]、[轴图][axis]和 t16w [增广网说明][magnet]的候选结果。$X$ 是任一实际磁切线，单位距二点为一。用 02 的 $u=t-x,\ v=t+x$，$\psi=\phi(i e_0/2)\Omega$，$C_R=V_+\cap\{u<R\}$。$K(C_R)=-\log\Delta_{C_R}/(2\pi)$。记增广网与磁场网的 $K(C_R)$ 在 $\psi$ 上的期望为 $k_X^+(R),k_X^m(R)$。两者均非降，$k_X^m\le k_X^+$。写 $h=-K'_X(1)$，此处 $K_X(r)$ 是二点。

**结论。** 对每条实际切线都有
$$
 \boxed{\quad
   \frac{4P_y(X)}{y}=2k_X^+(y/2)+\frac{h(X)}{2y},\quad y>0 ,
 \qquad
    2 k_X^+(\infty)=\tfrac12\dot V_\infty(X)+E_\infty(X).
 \quad}                                                             \tag{1}
$$
右式的有界连续势与非负损失为
$$
 \begin{aligned}
   n(l)&=\frac{\cosh(l/2)}{2\pi\sinh^2(l/2)},\\
   V_\infty(X)&=\int_{\mathbb R} n(l)\int_0^l L_X(t)\,dt\,dl,\\
   E_\infty(X)&=\lim_{y\to+\infty}E_y(X)/y
           \ \ge\ \int_{\mathbb R}n(l)\,
                   {\rm KL}(\mu_0\Vert\mu_l)\,dl\ \ge0 .
 \end{aligned}                                                       \tag{2}
$$
$\mu_l$ 是[中点压力稿 (3)](pressureloss.md)中同一 $X$ 的概率。允许 $k_X^+(\infty)$ 和 $E_\infty$ 为正无穷。$E_\infty=0$ 当且仅当 $X$ 为固定点。更强地，对不交固定集的每个紧集 $A$ 有
$$
    \liminf_{y\to+\infty}\inf_{X\in A}
       \left(\frac{4P_y(X)}{y}-\tfrac12\dot V_\infty(X)\right)>0 .
                                                                    \tag{3}
$$
[复线段稿 (3)](boostloss.md)沿移动切线给常数下界。这里钉住切线后，得到线性量级的下界。没有将有界 $y$ 处的严格性直接带到极限。也未要求磁权分布存在于所讨论的轨道上。

**与先行结果的关系。** 整锥判据、原始质量熵下界和单点有限值推出分离分别已有 02 [逐条稿][outer]、[质量熵 (1)][mass] 与[质量乘子稿][mult]。取 $l=2h$ 后 $\dot V_\infty/2$ 正是该处 $\dot\Phi$，故 (2) 还可用更强的原始质量熵作下界。这里保留直接从有限位移 (4) 取得的版本，以同时处理 $X$ 变化和 $y$ 发散。新增部分主要是同一复压力在有限截面与极限的精确衔接、(3) 及它在[补偿能量](currenttransport.md)和[截锥增量](conerate.md)中的应用。

## 2　光向平移的系数

将 02 [截锥式 (1)][charge]用在一枚 $\psi$ 上，$p=\langle\psi,H\psi\rangle/2=h/2$，则
$$
             k_X^+(R)=Rp-q(R)/R .
$$
$q(R)$ 是向负 $u$ 平移 $R$ 后的抛物线荷。单纤维等式和点波域见该稿及[单档稿第 3 节](anglegap.md)。令共轭光动量为 $a,b$，横动量为 $k$，$4ab=m^2+k^2$。平移后的波为
$e^{-b/2}e^{-(1/2+iR)(m^2+k^2)/(4b)}$，反向相位给同一二次型。在参考荷中用 $\partial_m$ 代替 $\Lambda$，而 $\partial_k$ 不变。两导数平方和乘 $b$ 恰给 $(1/4+R^2)a$ 乘原波模方，故参考值为 $(1/4+R^2)p$。按[单条线段 (1)、(3)][line]直接积 $k$，参考值减 $q(R)$ 就是 $P_{2R}(X)$，这里 $Z=W=1$、横距为零，不转动路径。消去 $q(R)$ 即得 (1) 左式。$p$ 的归一已包含点波高度 $1/2$。

## 3　势的极限与质量窗的信息损失

在[复线段稿 (1)](boostloss.md)将 $u=yv$ 代入，除以 $y$。权变为 $(1+y^{-2})dv/(\pi(v-1)^2)$，积分上端变为
$$
         l_y(v)=\log\frac{1+y^2v^2}{1+y^2}\longrightarrow 2\log|v|.
$$
对 $v\ne0$ 有 $|l_y(v)|\le 2|\log|v||$。内积分以及沿流的一阶导数皆为 $O(l_y^2)$，一致可积。$v>0$ 与 $v<0$ 分别令 $v=\pm e^{l/2}$，权相加恰得 $n(l)$。由 $L_X$ 的一致导数界，$V_y/y,\dot V_y/y$ 一致收敛到 $V_\infty,\dot V_\infty$。特别
$$
      \tfrac12\dot V_\infty(X)
           =-\int n(l)[L_X(l)-lL'_X(0)]\,dl .
$$
势与此导数在切线上连续。由 (1) 左式及截锥单调性，(2) 左边的极限存在。

说明下界。对[复线段稿 (4)](boostloss.md)的每个 $x$ 先单独用第 3 节的 Green 公式，把纤维的边界法向导数按 **在 $iy$ 处** 的平方模概率平均，再与合并后用 Green 公式所得上盖相减。纤维的边界对数平方模是 $\log Z(x b_u)$。合并后的边界对数增量减去纤维增量的平均，等于
$$
       \log\frac{\int Z(xb_u)d\omega(x)}{\int Z(xb_y)d\omega(x)}
          -\int\log\frac{Z(xb_u)}{Z(xb_y)}
                          \frac{Z(xb_y)d\omega(x)}{\int Z(xb_y)d\omega(x)} .
$$
此为从 $y$ 到 $u$ 的相对熵。由于纤维损失非负，将基点取成 $X_{-s_y}$，其 $x b_y$ 档在原 $X$ 中就是 $x$ 档。故
$$
     E_y(X)\ \ge\ \frac{b_y}{\pi}
          \int_{\mathbb R}\frac{{\rm KL}(\mu_0\Vert\mu_{s_u-s_y})}{(u-y)^2}\,du .
                                                                    \tag{4}
$$
单纤维 Green 公式只需先除去 $Z(x)$，所有对数增长上界由复线段稿第 2 节一致成立。主值项在 $u=y$ 附近先对称减去一次项再平均，余项由对数导数一致界控制。相对熵对小 $l$ 为 $O(l^2)$，两端为 $O(1+|l|)$，并因热变换连续及滑动界在 $X,l$ 中连续。于是在 (4) 作同样变量替换及支配收敛，得到 (2)。沿 $X_j\to X,\ y_j\to\infty$ 也成立。另由中点压力稿 (5) 及该稿的光滑平均论证，(2) 的最后积分控制 $h$ 的任意固定正阶导数的平方。

## 4　只在一枚点波上消掉全锥差

若 (2) 右边相对熵积分为零，则所有 $\mu_l=\mu_0$，从而 $Z(e^s)$ 为指数，$K_X(r)=r^{-2d}$，势导数为零。此时 $k_X^m(\infty)\ge0$，证明见[轴图 (2)][axis]和[截锥稿的预解积分][charge]，纯幂使这两个论证可以直接用单一切线。下面只设 $k_X^m(\infty)=0$，**不先假定所有高度的等号**。

设 $R_*$ 为整锥 Tomita 图投影的第一块，$R_0$ 为轴图的第一块，在轴波空间 $\mathcal L$ 的正交补上补零。图包含给 $R_*\ge R_0$。按截锥稿有
$$
       \int_0^\infty\!\langle\psi,
           [f_\lambda(R_*)-f_\lambda(R_0)]\psi\rangle d\lambda=0,
       \qquad f_\lambda(r)=\frac r{1+(\lambda-1)r}.
$$
被积算子非负，故每个参数两向量相等。于 $\lambda=1$ 附近作范数收敛的展开，得到
$R_*^j\psi=R_0^j\psi$ 对一切整数 $j\ge1$ 成立。于是多项式闭包上两算子相同。轴图上 $R_0=(1+e^{-2\pi D_0})^{-1}$，是轴伸缩生成元的单射函数，故该闭包包含全部 $e^{itD_0}\psi$。确切地，对 $\psi$ 的 $R_0$ 谱测度用多项式的 $L^2$ 稠密性，两个端点无原子。伸缩像是全部正虚时点波乘非零标量，张成 $\mathcal L$。于是 $\mathcal L$ 约化 $R_*$，两者其上相同。由[轴图的真空分离与还原][axis]，$X$ 是整场固定点。

若 $E_\infty=0$，即处于上述纯幂情形且 $k_X^+(\infty)=0$，图包含使磁网也取等，故固定。反向由复线段稿的 $N_X=0$。为证 (3)，若有 $X_j\in A,\ y_j\to\infty$ 使括号趋于非正值，取 $X_j\to X\in A$。由 (4) 及势导数一致收敛，极限二点为纯幂，$k_{X_j}^+(y_j/2)\to0$。每一固定 $R>0$ 上由[磁网下半连续性 (5)](anglegap.md)，
$$
    k_X^m(R)\le\liminf_j k_{X_j}^m(R)
                              \le\liminf_j k_{X_j}^+(y_j/2)=0 .
$$
这又给上述单高度等号，矛盾。

## 5　单点有限值已经迫使未来锥真空分离

若一枚切线上 $k_X^+(\infty)<\infty$，磁网同样有限。按截锥稿的图极限预解公式，从一个有限 $R$ 开始用非负预解增量。$R_*$ 在 $1$ 处若对 $\psi$ 有正谱质量，则 $f_\lambda(1)=1/\lambda$ 使 $\lambda\downarrow0$ 一端积分发散，而有限截锥的该端绝对可积。故 $\psi$ 正交于此特征空间。由[轴图的支撑投影识别][axis]，真空支撑 $e$ 满足 $e\psi=\psi$。又 $eU(-v)\psi=U(-v)\psi$ 对所有未来向量 $v$ 成立。单一正虚时波的平移解析性给全部平移，随后令平移时间取复值改变高度，取分布边界得到所有单场波。轴图的乘积归纳给 $e=1$。特别，
$$
 \text{未来锥磁网真空不分离}\quad\Longrightarrow\quad
                   P_y(X)/y\longrightarrow+\infty .                \tag{5}
$$
该结论只推出标准性，尚未说明整锥模群保持单磁空间。后者若成立，可用 02 [整锥模群][reduce]。

## 6　与原目标的关系

对 02 [双向回归][return]的任一非零反例平衡 $m$，(1) 的势项按同样端点相消，得
$$
        2\lim_L\mathcal I_L(k^+(\infty))=\int E_\infty\,dm>0 .
$$
允许正无穷。这里先逐切线取 $y\to\infty$，没有把它与平衡截断交换。特别若在每条实际切线上 $P_y=o(y)$，则 C 成立。更弱地，只须整锥期望的上述回归总量不为正。主张一个有限斜率还不够。真空分离情形仍可能有严格正的有限差，非分离情形要排除超线性压力。本文没有从原格证明任一所需上界。

[charge]: ../../20261211-ising-c4-02-entropy/charge.md
[axis]: ../../20261211-ising-c4-02-entropy/axis.md
[magnet]: ../../20261211-conformal-locality/light/magnet.md
[line]: ../../20261211-conformal-locality/light/single.md
[reduce]: ../../20261211-ising-c4-02-entropy/glide/reduce.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md

[outer]: ../../20261211-ising-c4-02-entropy/glide/outer.md
[mass]: ../../20261211-ising-c4-02-entropy/ray/entropy.md
[mult]: ../../20261211-ising-c4-02-entropy/ray/cone.md
