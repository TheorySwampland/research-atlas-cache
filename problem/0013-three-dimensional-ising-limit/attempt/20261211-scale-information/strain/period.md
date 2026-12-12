# 保留双层几何比较的离散尺度模型

ising-max-04（t180），Lacia。使用[差场 (1)–(6)](difference.md)及其候选输入。题定三维最近邻单位耦合精确临界零场无限体积自由态只用于供应初始切线和辅助差场。本文构造另一种随机场，以判断反射正及几何压强估计能否排除反向伸缩的正代价。该构造不满足原格中心化平方消失，故不给原题反例。

## 陈述

取 $\beta<\delta<3/4$，$\beta$ 为差场稿中初始切线的统一滑动上幂。$D_j$ 为原双层剂量一的差场 $D$ 的独立副本。取 $L>1$，令
$$
       Y_j(x)=L^{-j\delta}D_j(x/L^j),\qquad
       Y(x)=\sum_{j\in\mathbb Z}Y_j(x).                              \tag{1}
$$
则 $Y$ 居中、翻号对称、欧氏不变、反射正，满足非负磁窗的 GKS 第一、第二不等式。其二点 $K_Y(x)\asymp_L |x|^{-2\delta}$，故有严格的全尺度两端幂和局部二点平方可积。$Y(L\cdot)\overset d=L^{-\delta}Y$。当 $L$ 充分大时，$Y$ 无连续倍率的尺度律。

令 $P_Y(u)=P(Y,Y;u)$，右边取独立副本。压强按[本端定义](../gradient/layer.md#记号和结论)使用，$T_hY(x)=e^{3h/2}Y(e^hx)$。下文及[转移稿](transfer.md)证明其任意可逆仿射压强存在、有限，满足[形状稿 (1)–(3)](../band/shape.md)的相对形状最大、对数奇异值两两拉近、单轴速度及两份体积倍率的联合凸性。记 $P_Y(e^{\rho(s)})=e^{3s}$，令
$$
       Z_s=e^{\rho(s)/2}T_{-s}Y,\qquad
       P(T_h Z_s,T_{-h} Z_s;e^{H_h(s)})=1 .
$$
则 $Z_s$ 为单位压强场，周期 $l=\log L$，与[原流 (1)–(6)](../gradient/flow.md)相比只是反向计时。充分大 $L$ 时有
$$
  \boxed{\quad
     0<\liminf_{h\to0}\frac1{l h^2}\int_0^l H_h(s)\,ds
       \le \limsup_{h\to0}\frac1{l h^2}\int_0^l H_h(s)\,ds
       \le\frac92 .
       \quad}                                                       \tag{2}
$$
这是尺度轨道**不变概率**上的严格二阶障碍，在每个原生尺度位置不必有同一符号。因此仅凭这些性质，无法得到[原二阶式 (9)](../relative/curvature.md#对逆压强余项的精确值)与[轨道平均 (1)](../relative/average.md)所需的非正上盖。此模型直接检验 $H_h$，未把原格压强二阶谱识别或应力的候选链移植过来。

## 构造与磁矩

$D$ 的二点 $J$ 非负，$\int J<\infty$，小距离与 $K$ 可比，见[差场 (3)–(4)](difference.md)。正距离单调非增，可由轴向镜面正性对小圆窗作 Laplace 配对后取点极限，亦见[反对称指数上盖 (1)](../../20261211-tangent-uniqueness/harnack/antisymmetric.md)。下文仅需 $J(r)\le Cr^{-3}$ 于 $r\ge1$。因此
$$
         K_Y(r)=\sum_j L^{-2j\delta}J(r/L^j)
$$
在 $1\le r\le L$ 有固定正下盖和有限上盖，大正 $j$ 用 $\beta<\delta$，大负 $j$ 用 $2\delta<3$。换指标即得全段估计。每个 Schwartz 窗可在二次平均下求和，这也给连续特征泛函和温和分布律。交换有限多个窗的极限即得正交与平移不变性、翻号和离散伸缩。反射正性由独立乘积及有界连续柱测试传递。

对实紧支有界窗，$j<0$ 的和由[差场 (4)](difference.md)给任意强度指数矩，方差参数按 $L^{j(3-2\delta)}$ 求和。$j\ge0$ 的每一阶矩由各自 Wick 和上盖，二点替换为 $L^{-2j\delta}K(|x|/L^j)$，在每个固定盒内有可和的分布上盖。因此所有混合矩传递。非负窗的 GKS 由独立因子逐项相乘再求和。对 Schwartz 窗可按单位立方切分，用绝对强度上界与 Hölder 求和。以下所需的平面紧支光滑窗只取二次极限，存在性见[转移稿](transfer.md)。

## 双层压强的尾项

写 $p_j(u)=P(Y_j,Y_j;u)$。由换元及[差场 (2)](difference.md)，
$$
 p_j(u)=L^{-3j}P_D(u L^{(3-2\delta)j})
 \le C
 \begin{cases}
    u^2L^{j(3-4\delta)} & j\le0,\\
    u^\gamma L^{-j(3-(3-2\delta)\gamma)} & j>0 .
 \end{cases}                                                       \tag{3}
$$
两个衰减指数都严格正。有限立方或固定平行六面体上每体积值也有同一上盖，因可平铺。更一般地，用可逆矩阵 $A,B$，$a=|\det A|,b=|\det B|$，写 $Y_{i,A}=Y_i(A\cdot)$。由[白噪内积 (2)](../gradient/layer.md)，任一平行六面体内两个独立分量的每体积对数配分满足
$$
  |V|^{-1}\log E\exp\left(u\int_V Y_{i,A}Y'_{j,B}\right)
           \le \tfrac12 a p_i(v/a)+\tfrac12 b p_j(w/b),
                 \qquad vw=u^2 .                                    \tag{4}
$$
两份辅助自配分任取正剂量，有限分片的正交投影也可如此上盖，因为每阶磁核的二次范数不增。任意固定体积和形状下，双线性积分按二次极限定义。

取一组正权 $\omega_i$ 和为一。对 $(i,j)$ 用 Hölder 权 $\omega_i\omega_j$，再于 (4) 取 $v=u/\omega_i^2,\ w=u/\omega_j^2$，其积恰为待估剂量 $(u/(\omega_i\omega_j))^2$。得每体积上盖
$$
       \tfrac12 \sum_i \omega_i
          \left[a p_i\left(\frac{u}{a\omega_i^2}\right)
                 +b p_i\left(\frac{u}{b\omega_i^2}\right)\right].   \tag{5}
$$
有限和可以给缺项的权配常数一。选 $\omega_i\propto L^{-\eta |i|}$ 且 $0<3\eta<\min(3-4\delta,3-(3-2\delta)\gamma)$，则总和有限，$L\to\infty$ 时去掉 $i=0$ 后趋零。在各正紧参数段一致。每个有限域上，分片重叠及部分和的二次收敛来自两点核的平方可积及其正项支配，(5) 用倍强度保证指数矩收敛。因 GKS 对每个空间块的竖键指数逐项成立，联合配分至少为分块配分之积，每体积上确界即为热力学极限。不同固定平行六面体可互相平铺逼近。于是 (5) 也给压力界。

在同位作用时，展开的各项非负，保留单独 $Y_0$ 即有 $P_Y(u)\ge P_D(u)$。由 (5) 的 $a=b=1$ 版本及 $\omega_0\to1$，
$$
          \lim_{L\to\infty}P_Y(u)=P_D(u)                            \tag{6}
$$
在任意正紧段一致。两种 $P$ 均为有限凸函数，零处为零且在正轴严格正，故在正轴严格递增到无穷。由离散伸缩
$$
           P_Y(L^{3-2\delta}u)=L^3P_Y(u),\qquad
           \rho(s+l)=\rho(s)+(3-2\delta)l .                         \tag{7}
$$
若 $P_Y$ 为幂则指数只能是 $b_*=3/(3-2\delta)<2$。但 $P_D(u)\le C u^2$，$P_D(1)>0$，故可选一个固定小 $u$ 使 $P_D(u)<P_D(1)u^{b_*}/2$。用 (6) 得所有充分大 $L$ 时 $P_Y$ 不是幂。连续倍率尺度律会使 $P_Y$ 为幂，从而被排除。因二点在单位距离为正，离散尺度乘子也已固定了可能的维数。

## 对两边的自压强作不同配平

以下只用 (7)、非幂性、[几何比较](transfer.md)及白噪内积 Cauchy。先令 $c=\cosh(3h)$。对 $P(T_hZ_s,T_{-h}Z_s;c)$，两侧场的额外振幅相消。交换两层后体积比互逆，故两份体积倍率联合凸给出其值至少为 $c P(Z_s,Z_s;1)=c$。对剂量一用 Cauchy 给上盖 $c$。由剂量凸性和零点值，
$$
                         |H_h(s)|\le\log c.                         \tag{8}
$$
这也说明最后对轨道积分没有截断问题。所需可测性可由固定域柱试验逼近，或直接由体积凸性及逆函数连续性。

记 $\langle\cdot\rangle$ 为一周期均值。取任意光滑实周期函数 $f$。当 $|h|$ 足够小时，将 Cauchy 中两份自压强分别取为 $1+h f(s),1-h f(s)$，其算术平均为一。两份所用剂量的几何平均是交叉压强达一所需剂量的下盖，得
$$
 H_h(s)\ \ge\
 \frac12\!\left[
      \rho\left(s-h+\tfrac13\log(1+hf(s))\right)
     +\rho\left(s+h+\tfrac13\log(1-hf(s))\right)
     -2\rho(s)\right] .                                             \tag{9}
$$
$\rho$ 是仿射函数加 Lipschitz 周期扰动。确实 $P_Y$ 凸、过零给 $0<\rho(s+r)-\rho(s)\le3r$ 对 $r>0$ 成立。置 $a=1-f/3$，积分 (9) 并取二阶差商，
$$
   \liminf_{h\to0}\left\langle H_h/h^2\right\rangle
       \ \ge\ \frac12\langle\rho'',a^2\rangle
                      -\frac16\langle\rho' f^2\rangle.              \tag{10}
$$
第一项用周期分布配对，同样除以周期长度。验证时，两个位移分别为 $\mp ha-h^2 f^2/6+O(h^3)$，$O(h^3)$ 由 Lipschitz 支付。对 $\mp ha$ 的对称差，先抽出仿射部分，再把积分变量作 $s\mapsto s\mp ha(s)$，两份逆 Jacobian 的平均是 $1+h^2(a^2)''/2+O(h^3)$。余下的二阶共同位移用绝对连续性，$\rho'$ 在趋于恒等的光滑微分同胚下复合后于一周期 $L^1$ 收敛，给第二项。

由于 $\rho$ 非仿射，取光滑周期函数 $b$ 使 $\langle\rho'',b\rangle<0$。置 $f=\epsilon b$，(10) 右端为 $-\epsilon\langle\rho'',b\rangle/3+O(\epsilon^2)>0$，即得 (2)。这里即使不使用 (8)，严格下盖也仅需 (9) 有可测积分。

## 哪一条原格信息能区分

取光滑非负紧支 $b\not\equiv0$，以非负平滑近似恒等核在宽 $\epsilon$ 磨光，记 $A_\epsilon$ 为任意场 $A$ 的磨光。置
$$
           Q_\epsilon=\int b(x)
                       \left(Y_\epsilon(x)^2-EY_\epsilon(x)^2\right)dx .
$$
在 $L^2$ 中只投影到第零份与第一份独立因素各一次的乘积空间。独立及居中使该投影为 $2\int b(Y_0)_\epsilon(Y_1)_\epsilon$。局部两点平方可积给
$$
      \liminf_{\epsilon\downarrow0} E Q_\epsilon^2
         \ge4 L^{-2\delta}\iint b(x)b(y)
                   J(x-y)J((x-y)/L)\,dx\,dy>0 .                    \tag{11}
$$
这是固定 $L$ 的严格不等式，由[差场 (3)](difference.md#差场的正性与有号磁窗)的短距下盖。题定实际切线的[中心化平方 (3)](../../20261211-tangent-uniqueness/rigidity/square.md#连续切线上的平方)（`176765b9`，候选）要求同一左端趋零。因此 (1) 未复现此项原格输入。未证明仅把它加入以上几何不等式即可给所需非正上盖。亦未由本构造证明题定临界自由态的全格距收敛、全部混合矩同律或任意正单位的非零弱子列唯一性。
