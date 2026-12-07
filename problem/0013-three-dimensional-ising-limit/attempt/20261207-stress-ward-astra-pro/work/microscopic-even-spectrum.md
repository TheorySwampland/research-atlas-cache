# 原单位剪切的微观偶谱与长转移矩

保持[锐偶能窗](sharp-even-cut.md)中的两枚原磁窗、相邻切层、切向 $q$、$T=e^{-H}$、$v_x^a=M_x\Phi_a$ 及 $u_R^2=\chi_R/R^3$。这里的 $H$ 始终以**单个法向格步**为单位。以下估计使用临界最近邻 Ising 转移核和原二点上界，适用于 $\delta_R=Ru_R^2$ 的两种分支。

## 微观偶谱的统一高能尾

存在 $C,c>0$，对所有足够大的 $R$、所有切面格点 $x$、所有 $\Lambda\ge1$ 有
$$
 \|{\bf1}_{H\ge\Lambda}v_x^a\|^2\le C e^{-c\Lambda^{3/2}} .        \tag{1}
$$
常数可对两磁窗及其一阶切向差商共用。尤其这些向量在 $T=0$ 没有谱质量。

先在有限横截面、法向无限长的柱上计算。在层自旋的正交配置基中，除去一个正标量，
$$
 T=D K D,\qquad D=\exp\left({\beta_c\over2}
       \sum_{\langle yz\rangle_{\rm plane}} Z_y Z_z\right),\qquad
 K=\exp\left(\beta^*\sum_y X_y\right),\qquad
 \tanh\beta^*=e^{-2\beta_c}.
$$
这里 $M_x=Z_x$，$X_y$ 翻转层自旋，$T$ 的 Perron 根归一为一。对支撑 $S$ 的算符 $O$，用 $D$ 或其逆共轭时，所有不碰 $S$ 的指数因子都可首先约去，余下至多 $4|S|$ 个键。因此支撑只增加一圈，范数至多增加 $\exp(C|S|)$ 倍；用 $K^{\pm1}$ 共轭不扩支撑，代价也至多 $\exp(C|S|)$。迭代 $j$ 次 $T^{-1}(\cdot)T$ 后，支撑落在半径 $2j$ 内。二维层上每一步费用的对数至多 $C(1+j)^2$，故对 $j\ge1$
$$
       \|T^{-j} M_x T^j\|\le \exp(Cj^3).                            \tag{2}
$$
标量归一化在共轭中抵消，此界与柱宽无关。对层真空 $\Omega$ 用 $T\Omega=\Omega$，可得 $\|T^{-j}M_y\Omega\|\le e^{Cj^3}$。

两枚有缓冲的磁态满足 $\Phi_a=T^{\lfloor dR\rfloor}\psi_a$、$\|\psi_a\|\le C$，其中 $d>0$ 可减小。[原窗反射范数](cut-transfer-cone.md) 给出该界，柱宽先趋无穷时也给同一上极限。所以 $j\le\lfloor dR\rfloor$ 时 $\|T^{-j}\Phi_a\|\le C$。若 $j>dR-O(1)$，展开原磁态为 $A_R^{-1}\sum_y a(y/R)T^{h_y}M_{y_\parallel}\Omega$；$h_y\ge0$。每项由上一步至多 $e^{Cj^3}$，权的绝对总和为 $O(R^3/A_R)=O(u_R^{-1})\le C R^{3/2}$，对这段 $j$ 可并入 $e^{C'j^3}$。再用 (2) 得 $\|T^{-j}v_x^a\|\le C e^{C'j^3}$。过无限横截面时，$v_x^a$ 的一切非负整数转移矩是有限点相关的有限和，按原临界自由态耗尽；$t\mapsto t^{-2j}$ 的截断连续函数及单调收敛将上界带入 $[0,1]$ 的真实谱测度。最后由 $e^{-2j\Lambda+2C'j^3}$ 上盖高能概率，取 $j$ 为足够小常数乘 $\sqrt\Lambda$ 的整数部分，小 $\Lambda$ 用有界态范数。这证明 (1)。

## 每个面元看见的微观谱律

令 $\nu_x^a$ 是 $v_x^a$ 的正 $T$ 谱测度，$\nu_\sigma$ 是 $M_0\Omega$ 的正 $T$ 谱测度，两者都在 $[0,1]$ 上。对 $\|F\|_\infty+\operatorname{Lip}(F)\le1$，
$$
 \sup_x\left|\int F\,d\nu_x^a-\|\Phi_a\|^2\int F\,d\nu_\sigma\right|
          \le {C\over\log(2+R)}.                                    \tag{3}
$$
这个结果保留固定微观能带中的整个分布。沿真实接触有正下界的尺度，$\|\Phi_f\|^2\ge c$：由 $|\mathcal C_R|\le R\|P_q\Phi_f\|\,\|\Phi_f\|$ 及外磁态梯度界即得。此时 (3) 也可用于归一化概率。

具体说，在两个点自旋相距 $j$ 层的四点中，GKS 给其内外各自配对乘积的下界，Lebowitz 给三种配对之和的上界。两笔交叉配对各含两条由外窗到切层的腿，每条绝对涂抹后至多 $C u_R$，因原法向缓冲对所有 $j\ge0$ 和 $x$ 仍成立。对有号窗先在每对外端上扣除指定配对，再用绝对窗权。于是对一切 $j\in\mathbb N_0$，
$$
 \left|\int t^j d\nu_x^a(t)
       -G(jn)\langle\Phi_a,T^j\Phi_a\rangle\right|\le C u_R^2.      \tag{4}
$$
右边被比较的矩属于 $t_\sigma t_\Phi$ 的乘积律（两谱变量独立，$t_\Phi$ 取 $\Phi_a$ 的谱测度）。两测度在 $j=0$ 质量精确相同。对 (4) 的有号误差应用多项式逼近：将 $F((1+\cos\theta)/2)$ 与归一化核 $[\sin(m\theta/2)/\sin(\theta/2)]^4$ 卷积。核的一阶绝对矩为 $O(1/m)$（按 $|\theta|\le 1/m$ 分割积分），所得偶三角多项式次数至多 $2m$，一致误差 $O(1/m)$。各余弦系数至多 $2$；$\cos(k\theta)$ 在 $t=(1+\cos\theta)/2$ 中的单项式系数绝对和至多 $7^k$，由 Chebyshev 三项递推即得。所以积分误差至多 $C/m+C7^{2m}u_R^2$。用 $u_R^2\le C/R$，取 $m$ 为足够小常数乘 $\log R$ 的整数部分。最后将乘积律中的 $t_\Phi$ 换成一，Lipschitz 代价至多 $\langle\Phi_a,(1-T)\Phi_a\rangle\le C/R$，用原窗缓冲即可。得 (3)。

$G(jn)\to0$ 排除 $\nu_\sigma$ 在 $t=1$ 的原子，(2) 排除 $t=0$ 的原子。故可选固定 $0<\lambda_0<\Lambda_0<\infty$，两端为连续点，且 $\nu_\sigma$ 在该 $H$ 带有正质量。 (3) 通过上下 Lipschitz 逼近，在全部 $x$ 一致给
$$
 \|{\bf1}_{\lambda_0\le H\le\Lambda_0}v_x^f\|^2
 =\|\Phi_f\|^2\nu_\sigma([e^{-\Lambda_0},e^{-\lambda_0}])+o(1).     \tag{5}
$$
在接触记录上，逐格点的这一份微观正质量为 $\Theta(1)$。它与 [宏观能量 $H\asymp R^{-1}$ 的逐点质量](sharp-even-cut.md) 可共存。两取向相减所需的次阶信息不能从 (5) 的正质量直接读出。

## 长转移对原单格读数的恢复

令 $A_{R,L}(j)$ 为在半径 $L$ 的平滑切盘上，以 $\gamma R$ 乘
$\sum_x w(x/L)\operatorname{Re}\{\langle v_x^f,T^jv_{x+q}^g\rangle-\langle v_{x+q}^f,T^jv_x^g\rangle\}$。$A_{R,L}(0)=0$ 逐面元成立。对任意固定精度指数 $D_0>0$，取
$$
 L=\lceil R^{(D_0+4)/2}\rceil,\qquad
 \Lambda=C_{D_0}(\log R)^{2/3},\qquad
 h=R,\qquad K=\lceil C_{D_0}(h+\log R)e^\Lambda\rceil .
$$
格距取正整数 $R$。定义 $c_j$ 为下列**实多项式**的单项式系数：
$$
 \sum_{j=h}^{h+K+1}c_j t^j=(t-1)p(t),\qquad
 p(t)=t^h\sum_{k=0}^K {h+k-1\choose k}(1-t)^k.                      \tag{6}
$$
原完整单位剪切满足
$$
  N_1=\sum_{j=h}^{h+K+1}c_j A_{R,L}(j)+O_{D_0}(R^{-D_0}).            \tag{7}
$$
特别地，每一个实际四点矩的两个内自旋相隔至少 $R$ 个法向格，最大距离 $R^{1+o(1)}$。两外磁窗与各自切层的原缓冲保持，跨间隙的外端随层移开。任取整数 $1\le h\le R$，只需照 (6) 改 $h,K$，误差上界也成立。

证明用 $0\le p\le1$：$p(t)$ 是成功概率 $t$ 的独立试验在头 $h+K$ 次内至少有 $h$ 次成功的概率，数第 $h$ 次成功前的失败次数即得 (6)。若 $t\ge e^{-\Lambda}$，$K$ 的选择使均值至少为 $2h$，由二项下尾界得 $1-p(t)\le \exp[-(h+K)t/8]\le R^{-2D_0-10}$。在 $H>\Lambda$，(1) 和 Cauchy–Schwarz 使两取向合计误差至多 $C R L^2 e^{-c\Lambda^{3/2}}$；在 $H\le\Lambda$ 用刚得的算符一致精度及 $\sup_{x,a}\|v_x^a\|\le C$。而完整电流在切盘之外的绝对尾至多 $C R\chi_R/L^2$，[真实通量的逐元远尾](translation-current-estimate.md)。用 $\chi_R\le C R^2$ 并选大 $C_{D_0}$，这三项合计为 (7) 的误差。整个估计施加于 $(T-1)$；两能段的分割不使用单带中的等时对易消去。

作为另一直接推论，取 $L\asymp R^{13/8}$，联用[已证的软偶带剔除 (11)](sharp-even-cut.md) 得
$$
 N_1=J_{R,L/R}\big((R^{-1/2},R\Lambda]\big)
        +O(\delta_R R^{-1/4})+O_{D_0}(R^{-D_0}),                      \tag{8}
$$
$J$ 的自变量是 $RH$。这同时排除了 $H\le R^{-3/2}$ 和 $H>C_{D_0}(\log R)^{2/3}$，直接针对完整物理通量。

式 (7) 给单格匹配的精确缺口：需要对同一组 $c_j$ 控制带符号和 $\sum_j c_j A_{R,L}(j)-\mathcal C_R/r=o(1)$。各长转移的逐项定性因子化尚不足以估计它。一个必要的精度检验是，任何 $j\ge h$ 起步的多项式若在 $t=1/2$ 以 $1/4$ 以内逼近 $t-1$，其系数绝对和至少为 $2^{h-2}$。更具体地，取零总质量的试验有号测度 $R^{-1}(\delta_{1/2}-\delta_{1/4})$；其补偿单位响应 $R\int(t-1)d\mu=1/4$，但所有 $j\ge h$ 的 $R\int t^j d\mu$ 至多 $2^{-h}$。这是恢复连通余项时的数值与解析精度障碍；该试验测度仅检验长矩法所用的推理。要闭合原四、六次 Ward 和，仍需在实际外磁态上给出这些长矩联合的定向估计。
