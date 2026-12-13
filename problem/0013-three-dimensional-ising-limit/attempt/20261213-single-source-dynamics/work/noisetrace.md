# 迹的白噪声极限与完整体盒似然

## 结论

沿用[密度与迹稿](dissipation.md)的记号与候选依赖。下文先设实际切线 $X$ 有 $J=J(X)<\infty$，取唯一有限代价的磁维数 $\Delta$，写 $q_t=q_{X,t}(\Delta)$。这包括假设存在的非固定 Gibbs 支。对每个 $f\in L^2(\mathbb R^3)$ 定义
$$
     T_L(f)=L^{-3/2}\Theta(f(\cdot/L)).
$$
这里 $\Theta$ 是中心化体迹。则对任意 $L\to\infty$，沿磁场 $X^{[L]}$ 收敛到 $Z$ 的子列，
$$
     \boxed{\quad (X^{[L]},T_L)\Rightarrow(Z,\sqrt J\,W'),
                   \qquad W'\text{ 是与 } Z\text{ 独立的单位白噪声}.\quad}    \tag{1}
$$
这是分布场的联合弱收敛。还可在任意固定倍的宏观盒上用早期报告作变动测试，见 (4)。结论不要求大距磁固定点唯一。

另有完整体盒的局部渐近正态性。令 $V=|D_L|$，$\ell_{L,t}(h)$ 为读 $D_L$ 内精度 $t$ 的报告时，参数 $s=h/\sqrt V$ 相对零的对数似然，信号为 $e^{\Delta s} X(e^s\cdot)$。$t=\infty$ 表示直接读完整磁场。对任意 $t_L\to\infty$，允许取无穷，对每个固定 $A<\infty$，在基准磁场与报告噪声的共同概率空间上有
$$
 \boxed{\quad
   \sup_{|h|\le A}
     \left|\ell_{L,t_L}(h)-h\,\Theta(\mathbf1_{D_L})/\sqrt V
                          +\tfrac12 h^2 J\right|\longrightarrow 0
       \quad\text{依概率}.\quad}                                    \tag{2}
$$
由 (1) 中的立方测试，中心项为极限方差 $J$ 的高斯。固定非零 $h$ 的总变差极限为 $2\Phi(|h|\sqrt J/2)-1$，其中 $\Phi$ 是标准正态分布函数。若改用任意常数 $c$ 满足 $\sup_t q_{X,t}(c)=\infty$，同一局部参数的总变差趋一。这最后一句无须 $J<\infty$。

## 1. 共同创新下的分块

给定有限个两两内部不交的轴平行开立方 $B_i$，及一个严格包含它们闭包的大立方 $D$。观测域为 $\Lambda=LD$，各小域为 $U_i=LB_i$。全程使用 $Y_u=uX+B_u$ 的共同报告，$B$ 是与磁场独立的柱布朗运动。$\mathcal F_u^\Lambda$ 为 $\Lambda$ 上到 $u$ 的报告资料，$I^\Lambda$ 是创新布朗运动。下文所有得分都在基点零，并按原参数 $s$ 求导。写 $S_{\Lambda,t}$ 为大域得分，$S_{i,t}$ 为小域得分，$G_{\Lambda,u}$ 为大域得分鞅的创新系数。固定 $0<\delta<t<\infty$，引入
$$
       M_i=\int_\delta^t\int_{U_i} G_{\Lambda,u}(x)\,dI^\Lambda_u(x).
$$
这些是同一滤过中鞅的终值。要注意 $S_{i,t}$ 用自己的滤过，不能径直将其识别为大域创新在小域上的积分。下证
$$
      \lim_{\delta\downarrow0}\limsup_{L\to\infty}
                 L^{-3}E|S_{i,t}-M_i|^2=0.                          \tag{3}
$$

首先，平移不改变伸缩后的律，故任一立方上可按自身中心取伸缩，得分相同。由 04 [密度稿](../../20261211-scale-information/fisher/density.md)和[创新稿 (7)](../../20261211-scale-information/fisher/innovation.md)，
$$
 \begin{aligned}
   L^{-3} E S_{i,t}^2&\longrightarrow |B_i|q_t,\\
   L^{-3} E S_{\Lambda,\delta}^2&\longrightarrow |D|q_\delta,\\
   L^{-3} E M_i^2&\longrightarrow |B_i|(q_t-q_\delta).
 \end{aligned}
$$
最后一式在 $U_i$ 的位置换成任一固定的、严格内含的 Jordan 可测域的 $L$ 倍仍成立。事实上，避开边界固定比例后，带内大域创新系数在各单位胞上都可按创新稿 (7) 的证明替换成全空间平稳系数，误差在二次范数下为任意幂小量。平移产生的常速度在全空间系数中为零。由大域总二次矩减去内区二次矩，还得到边界宽 $\eta L$ 层的该时间带创新能量在除以 $L^3$ 后上极限为 $O_{D,t}(\eta)$。

由条件投影，
$$
                   E[S_{\Lambda,t} S_{i,t}]=E S_{i,t}^2 .
$$
右侧配对中要把大域得分换成 $M_i$。时间初段按 Cauchy，在除以 $L^3$ 后损失的上极限至多 $\sqrt{|D|q_\delta|B_i|q_t}$。其余时间在 $U_i$ 外且距 $U_i$ 或 $\Lambda^c$ 不超过 $\eta L$ 的部分，按上述能量及 Cauchy 损失 $O_{D,t,B_i}(\sqrt\eta)$。剩下部分用[密度与迹稿 (5)](dissipation.md)对 $F=S_{i,t}/\|S_{i,t}\|_2$ 的创新系数取二次尾，得任意幂小量。若分母为零则配对直接为零。这里 (5) 只需壳在 $\Lambda$ 内且隔开 $U_i$，固定的正时间段可作有限次换元。先送 $L$ 再送 $\eta$ 即知 (3)，因为 $q_\delta\to0$。

## 2. 带内中心极限与独立性

对固定的 $\delta,t$，任意实系数 $a_i$，置 $M=L^{-3/2}\sum_i a_i M_i$。相异小域在整个时间带上的交叉括号为零，且
$$
       \langle M\rangle_t \longrightarrow
           v_{\delta,t}:=\sum_i a_i^2 |B_i|(q_t-q_\delta)
                                   \qquad\text{在 } L^1 .
$$
事实上先按上一节的内区比较把括号中的系数换为平稳的全空间系数，Cauchy 控制平方差产生的误差。全空间系数的每胞积分能量是磁场和独立布朗噪声的可积平移函数。将它在 $L^1$ 下逼近为有界、只读固定邻域的函数，再用两端相对混合及噪声的空间独立性，平均的方差趋于零。对原能量的平均在 $L^1$ 中得证。边缘不完整胞按其期望即可忽略。

将该连续鞅在括号达 $v_{\delta,t}+1$ 时停住，停止概率趋零。停止后 $\exp(iM+\langle M\rangle/2)$ 是有界复鞅，在时间 $\delta$ 取值一。因此
$$
        E\big|E[e^{iM}\mid\mathcal F^\Lambda_\delta]
                           -e^{-v_{\delta,t}/2}\big|\longrightarrow0 .
$$
这里先在停止版本中把有界的括号因子换成常数，再除去停止。

无噪声得分 $H_i$ 按[密度与迹稿 (6)](dissipation.md) 满足
$$
 \begin{aligned}
   \|\Theta(\mathbf1_{U_i})-H_i\|_2&=o(L^{3/2}),\\
    L^{-3} E|H_i-S_{i,t}|^2&\longrightarrow |B_i|(J-q_t).
 \end{aligned}
$$
第二行用得分条件投影。任取 $\delta_L\to0$ 正值及任意复测试 $F_L$，满足 $|F_L|\le1$ 且 $\mathcal F^\Lambda_{\delta_L}$ 可测。先固定 $\delta,t$ 送 $L$，再送 $\delta\downarrow0$，最后送 $t\to\infty$，由 (3) 和上式得到
$$
   E\!\left[F_L \exp\!\left(i\sum_i a_i T_L(\mathbf1_{B_i})\right)\right]
      - E[F_L]\,\exp\!\left(-\tfrac J2\sum_i a_i^2|B_i|\right)
                              \longrightarrow0 .                   \tag{4}
$$
因此早期宏观磁场资料可以随 $L$ 改变，甚至不需要自身有极限。一般 $f\in L^2$ 的测试由阶梯逼近和 $E|T_L(f)|^2\le J\|f\|_2^2$ 推出，后者由非负二点积分核的卷积上界即得。对给定 $D$，在 (4) 中作此推广时取 $f$ 支于 $D$，可先用严格内含的有限小立方阶梯函数。

为恢复磁场，取 $\mu(L)=L^3 E[X(L\cdot)(\psi)^2]$，$\delta_L=\mu(L)^{-1/2}\to0$。对紧支于 $D$ 的光滑 $g$，有
$$
 \frac{Y_{\delta_L}(g(\cdot/L))}
      {\delta_L L^3\|X(L\cdot)(\psi)\|_2}
          =X^{[L]}(g)+R_L,\qquad
 E|R_L|^2=\frac{\|g\|_2^2}{\delta_L\mu(L)}\longrightarrow0 .
$$
把左端的特征函数放入 (4)，即得 (1) 的联合有限维收敛。磁场子列已紧，迹测试的统一二次上界给出 Schwartz 空间上特征泛函在零点的一致连续性，故由核空间的 Lévy 连续性定理得分布场结论。使用紧支测试识别极限已足够。

## 3. 消去终端噪声

采用 t16w [正密度路径 (1)](../../20261211-conformal-locality/escape/trace/path.md)，无噪声对数似然有在紧参数段绝对连续的路径，其导数几乎处处是相应参数下的无噪声得分。若 $X$ 固定则 (2) 直接成立。下设 $0<J<\infty$。在共同空间上，记 $\mathbb P_v$ 为 $s=v/\sqrt V$ 下完整信号和独立报告噪声的联合律。其相对零的密度为 $\exp\ell_{L,\infty}(v)$。记
$$
       R_{L,t}(v)=\partial_v(\ell_{L,\infty}(v)-\ell_{L,t}(v)).
$$
有限精度亦有上述路径正则性，见[正态稿 (3)](normal.md)。对每个固定 $t$ 和 $A$，
$$
  \limsup_{L\to\infty}\operatorname*{ess\,sup}_{|v|\le A}
                 E_v|R_{L,t}(v)|^2\le J-q_t .                      \tag{5}
$$
理由是按条件投影，左内的期望正好为同参数两种 Fisher 量之差除以 $V$。用**固定基点**换元把观测域化至半宽 $L'=Le^{v/\sqrt V}$，精度变为 $t'=t e^{(2\Delta-3)v/\sqrt V}$。无噪声量由[密度与迹稿 (6)](dissipation.md) 在所有趋无穷的半宽下收敛，有限精度量由固定精度夹逼和 $q_t$ 连续性处理。$|D_{L'}|/V\to1$ 一致。相同理由和精度单调性给出当 $t=t_L\to\infty$ 时 (5) 右侧可换成零。

分别沿 $v$ 正、负方向在 $\ell_{L,\infty}$ 首次降到 $-K$ 时停止，若未降到就走到端点。停前差值上确界的基准期望至多
$$
   \int_{-A}^A E_0\!\left[
       \mathbf1_{\{\ell_{L,\infty}(v)\ge-K\}} |R_{L,t}(v)|\right]dv
   \le e^K\int_{-A}^A(E_v |R_{L,t}(v)|^2)^{1/2}\,dv .              \tag{6}
$$
取固定 $K$，先送 $L$ 再送 $t$，此代价趋零。另一方面对固定 $t$，[正态稿 (1)](normal.md) 经换元给出
$$
   \ell_{L,t}(h)=h S_{L,t}(\Delta)/\sqrt V-h^2 q_t/2+o_{P_0}(1)
$$
在该紧段一致，中心项极限方差为 $q_t\le J$。因此在先送 $L$ 再送 $t$ 的上极限中，触及 $-K$ 的概率至多为
$\mathbb P\{A\sqrt J\,|N|+A^2 J/2\ge K-1\}$，$N$ 为标准正态。确实触及时，或者停前误差超过一，或者有限精度路径已经低于等于 $1-K$。送 $K\to\infty$ 可消去停止。中心项的报告精度误差按第二节的投影公式控制，得到 (2) 的 $t_L=\infty$ 情形。

最后对任何 $t_L\to\infty$ 重用 (6)。此时固定 $K$ 就有停前误差趋零，而停止概率由已证的无噪声结论控制。此举无需对随 $L$ 变化的高精度报告假定正态稿的余项一致性。总变差极限通过对对数似然应用有界连续函数 $(1-e^x)_+$ 得到。对于 $\sup_t q_{X,t}(c)=\infty$，每个固定精度 $t$ 已有正态稿 (2) 给出的总变差极限作为下界，再送 $t\to\infty$ 即为一。

## 4. 还留下的自由度

在有限正 $J$ 支上，完整体盒能以 $V^{-1/2}$ 的对数倍率差区分两个实验。作这种区分的首阶随机量和宏观磁场在极限中独立。特别是把同一磁场沿大距子列推向固定点，再只测极限磁场的有限个窗，会失去该体涨落。这里给出的是对假设存在的非固定支的可检验推论，未从独立性推出该支不存在。若要用单源压力排除它，仍需连接单位体积的参数信息与低精度、长波长的响应，单用局部迹的可测性不能完成这一步。
