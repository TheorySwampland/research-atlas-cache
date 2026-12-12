# 远横放大后的角平均与有侧交换

Lacia。固定题定三维最近邻、临界零场无限自由态的实际切线，允许变化或作磁权直积分。采用[剪切稿 (1)](../disk/radon.md)、07 [全光线式 (2)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)、08 [应力图界及局域性 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[抛物线荷 (4)](../../20261211-ising-c4-08-even-spectrum/screen/tight.md)、07 [余弦传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)、12 [上谱三角 (1)](../../20261212-ising-12-scale-flow/cone/triangle.md)及相应候选前提。本页处理极小一团的放大读数。若主团纵位置在尺度 $N$，另一团横位置在尺度 $R$、动量份额约 $R^{-2}$，则该团在纵位置 $NR^2$ 能抵消主团的纵一阶矩。下文的角平均正是这份远团的尺度，尚不假定它实际出现。

## 角读数

用 $2du\,dv-dy^2$，$a,b,k$ 的相位 $au+bv-ky$，$D=(a+b)/\sqrt2$。$U_\theta$ 表示固定 $d$ 的零旋转，$n_\theta=n+\theta e+\theta^2d/2$，$H_g=b\mu(g(Y+x))$，$G=H_y$，
$$
        Q_+=H_{y^2},\qquad Q_\theta=U_\theta Q_+ U_\theta^* .
$$
$Q_-$ 指反轴 $d$ 的抛物线荷。令 $R\ge1,\ N\ge2,\ L=NR$，$N\to\infty$。设 $h\in C_c^\infty(\mathbb R)$，$f\in C_c^\infty(\mathbb R\setminus\{0\})$，$g(y)=\int\widehat g(q)e^{iq y}dq$，$\widehat g$ 光滑、支在离零的紧集。$f$ 用相同 Fourier 规范。取
$$
 \begin{aligned}
     w(t,q)&=|q|\widehat f(-qt)\widehat g(q),\\
     Z_N(h,f,g)&=R^2\int h(u)w(t,q)
          \operatorname{Ad}(e^{iua}U_{t/L}) H_{\exp(iq y/R)}
                                                   \,du\,dt\,dq .
 \end{aligned}                                                       \tag{1}
$$
先在物理能带上定义该积分。全实测试给对称算子，复共轭测试给形式伴随。对于输入，设 $\|\eta\|\le1$，
$$
     \mathbf1_{\{\sqrt{Q_+}\le A\}}\eta
        =\mathbf1_{\{\sqrt{Q_-}\le A L\}}\eta=\eta,\qquad
                       z=j(a,b)\eta ,
$$
其中 $A$ 固定，$j$ 是二维光滑紧支函数，可依坐标取非乘积窗。允许测试及 $j$ 在固定支撑的有界光滑族上变动。则任意整数 $m\ge0$ 有
$$
             \boxed{\quad\|(1+D)^m Z_N(h,f,g)z\|\le C_m .\quad}     \tag{2}
$$
上盖不需 $R$ 相对 $N$ 的大小限制。$Z_N$ 不取正部。这里尚未建立正算子值测度。

## 图上盖

先给输入的移动预算。对任意 $u\in\mathbb R$，$\theta=t/L$，
$$
                 \|Q_\theta e^{-iua}z\|
                       \le C (1+t^2)(1+|u|)^C .                    \tag{3}
$$
上谱三角给 $\sqrt{Q_\theta}\le C A(1+|t|)$ 在 $\eta$ 的谱支撑上。为加平移，先在标准方向取 $p_m=y^2/(1+y^2/m^2)$，$U=\sqrt{H_{p_m}+\epsilon}-\sqrt\epsilon$。按抛物线荷 (4) 的链式推导，有 $\Gamma_a(U)=\tfrac12[U,[a,U]]\le C$，且 $\Gamma_b(U)=0$。先将 $b$ 限在有界带，撤去该带后有同一上盖。故对 $D$ 亦有常数上盖，二重项均与乘子对易。先用 07 余弦传播，再令 $m\to\infty,\epsilon\downarrow0$，以开谱隙及连续谱窗得到 $\cos(s\sqrt D)$ 在 $\sqrt{Q_+}$ 坐标以固定速度传播。将 $n_\theta$ 用空间转角换回同一轴，另有光向权 $1+\theta^2/2$，故对 $\sqrt{Q_\theta}$ 速度至多 $C(1+|\theta|)$。完全相同的推导适用于 $\sqrt a,\sqrt b$ 的余弦，因为每份与 $U$ 的二重项非负且由 $\sqrt2\Gamma_D$ 上盖，转角后亦然。具体在标准方向任意零向平移生成元为 $c_1 a+c_2 b+c_3 k$，$c_1,c_2\ge0$，$k$ 的一次交换子是剖面乘子，二重项零。

对 $e^{-iu\sigma^2}j(\sigma^2,\tau^2)$ 作两变量余弦反演，各阶 Fourier 矩一次范数至多为 $1+|u|$ 的固定幂。按上述两次传播，余弦对乘积作用于 $\eta$ 后，$\sqrt{Q_\theta}$ 的上端至多
$$
              C(1+|t|)(A+|s_1|+|s_2|) .
$$
乘平方积分权并取三角不等式即证 (3)。同理可把 $z$ 换成 $D^l z$，$l$ 任意固定非负整数。

在 (1) 中逐 $u,q$ 把 $H_{\exp(iq y/R)}$ 换成
$$
             H_{\exp(iq y/R)}-b-iqG/R .
$$
积分不变，因为 $b,G$ 经 $U_\theta$ 共轭仍为 Poincaré 生成元的有限次多项式组合，系数是 $\theta$ 的多项式，而 $\int t^l w(t,q)\,dt=0$ 对所有 $l\ge0$ 成立。在能量带之间这一消项可先用群光滑槽为测试，因为只把被减项放到测试槽上。延至全带时原式有有限上盖，且减后式在本页的输入上由 (3) 作强积分，故无需对 $\eta$ 另取群微分。由标量 Taylor 余项，减后乘子的模至多 $q^2 Q_+/(2 R^2)$。于是 (3) 抵消外面的 $R^2$，证明 (2) 的零阶。

对于 $D$ 的任意阶交换子，只须把 $h$ 换成有限阶导数、$w$ 乘 $t,q$ 的多项式，系数对 $N,R$ 一致有界。确实 $a$ 交换子用 $u$ 积分分部，$b$ 经逆旋转为 $b$、横动量和 $a$ 的线性组合，系数至多二次。$H$ 与未转的 $b$ 对易，横动量交换子只多一份 $q/R$。这些计算可在共同能带之间作，仍然保留 $t$ 的全部消矩。以 $D^l z$ 为输入用零阶上盖，按 $D$ 多次换槽即得 (2)。

## 真实局域近似

另加 $R\le N^C$，可为**任意预先固定的幂**。则对于每个 $m,l,p$，在 $D\le l$ 的整个能带上，存在真实应力测试 $T_N$ 使
$$
   \boxed{\begin{aligned}
       &\|(1+D)^m (Z_N-T_N)\mathbf1_{D\le l}\|=O_{m,l,p}(N^{-p}),\\
       &\operatorname{supp} T_N\ \subset\
            \{\,u\in\operatorname{supp} h,\
                    v/(NR^2)\in\operatorname{supp} f\,\}.
   \end{aligned}}                                                    \tag{4}
$$
第二行指所用张量测试的支撑，允许横向 Schwartz 尾。无需把第一行中的 $D\le l$ 再限到共同预算。这里采用高阶角窗展开，代替对同一放大倍率直接使用一次慢窗误差。

写 $Y'=y/R,\ \xi=v/(NR^2)$，$s=1/N$。按全光线公式，在 $u,Y',\xi$ 坐标中，(1) 为 $T$ 配下列窗（物理积分始终取 $du\,dy\,dv$），
$$
  R^2\int w(t,q)n_{st/R}^{\otimes2}
     h\big(u-s(tY'-t^2\xi/2)\big)e^{iq(Y'-t\xi)}\,dt\,dq .          \tag{5}
$$
单项光线窗是 $h(u-\theta y+\theta^2 v/2)\exp(iq(y-\theta v)/R)$，三坐标剪切的行列式为一，$R^2$ 是 (1) 的权。该式也可先把 $t$ 及 $h$ 的 Fourier 窗截紧，用剪切稿 (1) 所用的联合测试版，再用下段的一致 Schwartz 估计去截断。带间配对时，角荷上盖至多付 $t$ 的固定幂。

除去 $R^2$，(5) 在 $0\le s\le1$ 作为三个归一坐标的 Schwartz 函数，任意固定次 $s$ 导数都有共同上盖。对 $h$ 作 Fourier 变换，三个频率的换元为
$$
       (\lambda,q,t)\longmapsto
          (\lambda,\ q-s\lambda t,\ -qt+s\lambda t^2/2).
$$
Jacobian 模为 $|q|$。重数至多二，逆映射的有限次导数在各原像处均以 $1+|\lambda|+|t|$ 的幂上盖，因为 $q$ 留在固定离零紧集。先在有限支撑上推前，此处也可把 $q$ 按正负分开，每一片至多一原像。各阶输出半范数只要输入的有限个 Schwartz 半范数。按 $\lambda,t$ 的快降解截断即得断言。

在 $s=0$ 作 $K-1$ 阶 Taylor。每一项的 $u$ 支撑在 $\operatorname{supp}h$，而 $t$ 积分在该阶只需
$$
              \int t^j |q|\widehat f(-qt)e^{-iqt\xi}\,dt ,
$$
它是 $f^{(j)}(\xi)$ 乘 $q^{-j}$ 及固定相位，故保留纵支撑。余项在归一坐标中为 $O(R^2 N^{-K})$ 的 Schwartz 窗。回到物理坐标，08 应力图界所需的固定半范数只多付 $(NR^2)^d$，$d$ 可先按输出图阶取定，再独立选择 $K$。于是有 (4)，$T_N$ 即截下的有限和。

## 有侧交换

取 (1) 的两份测试，$f_1$ 在 $f_2$ 的左侧且有严格间隙，$\operatorname{supp} h_1$ 在 $\operatorname{supp}h_2$ 的右侧且有严格间隙。用 $Z_i$ 及 $Z_i^\dagger$ 表相应角读数及共轭窗。则任意固定 $l,p$ 有
$$
   \boxed{\quad
   |\langle Z_1^\dagger v,Z_2 w\rangle
             -\langle Z_2^\dagger v,Z_1 w\rangle|
         \le C_{l,p}N^{-p}\|v\|\|w\|
        \qquad(D\le l\ \text{于两槽}).\quad}                       \tag{6}
$$
确实 (4) 的测试两两类空，先截横向再去截断。原角积分在 $D\le l$ 上直接用 $H_g$ 上盖给 $O_l(R^2)$，故可加大 (4) 的 $p$ 支付。用两次向量配对传递，得到 (6)。其中一槽的算子也可换成另一份支撑有相同类空间隙、在固定能带上的图代价仅为 $N$ 的固定幂的局域测试。举例，$f_1$ 支在正半轴时，把另一份测试保留在有界 $v$ 段、$u$ 取严格较大值，交换配对仍成立。

**范围。** (2) 使每个 $Z_i$ 及其伴随作用于共同预算经动量磨光的槽后给出能量紧向量。因此 (6) 可直接在这些槽上取超积的两份像的内积。没有默认共同预算闭张成约化 $H_g$ 或 $Z_i$，也没有在无限上端角预算上得到 (2)。若 $R$ 比每个 $N$ 的固定幂都大，(4) 中从归一 Schwartz 窗回物理窗的费用尚待另行控制。以上不直接给极小一团的非零性、正性或 Weyl 对。
