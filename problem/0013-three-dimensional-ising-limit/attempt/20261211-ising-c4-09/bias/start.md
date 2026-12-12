# 任意倍率下统一的正初值

本端 ising-c4-09，Lacia。使用[跨层稿 (3)](cross.md)的同权叶表及其原格输入。$R,k$ 为正整数，$S=kR$，$n=S^3$，$U=2\max(u_R,u_S)$，$w=U/n$。每层有 $n$ 枚叶。记 $x_i,y_i$ 为第 $i$ 对，$H_X,H_Y$ 为两层各自的加权和，$H=H_X+H_Y$。按 10 端[同权叶 (1)](../../20261211-ising-c4-10-replica-coupling/clock/scale.md)，初始有

$$
     c/U\le d_i(0)\le C/U,\qquad c\le v_0\le C .
$$

首式对两层全部叶成立。$d_i=C_t(H,\sigma_i)$，$v_t=C_t(H,H)$。

## 先只作配平观测

在一段长度 $s_*$ 的时间内，只启用[配对稿](pair.md)的额外方向，所有位置的速率取 $\lambda=U^2/n$。此段不用倒数速度。不看报告时，两层信号的联合律始终等于原先两份真实零场先验的乘积。令

$$
                  a_0=E C_{s_*}(H_X,H_Y)/v_0 .
$$

存在与 $R,k$ 无关的固定 $s_*,c_*>0$，使

$$
                         \boxed{\quad a_0\ge c_* .\quad}            \tag{1}
$$

给出证明。当前单对报告方向为 $r_i=p_i e_{x_i}-q_i e_{y_i}$，其中 $p_i=d_{y_i}/\sqrt{d_{x_i}^2+d_{y_i}^2}$，$q_i=d_{x_i}/\sqrt{d_{x_i}^2+d_{y_i}^2}$。在正交方向 $q_i e_{x_i}+p_i e_{y_i}$ 另给同速率和独立布朗噪声。将每对报告转回原坐标，给定信号后是两层全部坐标的独立精度 $\lambda s$ 报告。并且给出两份完整记录后，后验为两层各自的逐站实场乘积。这是 10 端[正交补全 (2)、(7)](../../20261211-ising-c4-10-replica-coupling/clock/completion.md)，在此只需未加权先验，配平系数只读第一份观测。

把完整报告下的协方差记为 $C_s^{\rm all}$。由全协方差分解，

$$
       C_s(H_X,x_i)\ge E[C_s^{\rm all}(H_X,x_i)\mid\mathcal F_s],
                                                                    \tag{2}
$$

$\mathcal F_s$ 只给配平观测。事实上给定配平记录及信号，完整报告的末值在每一对中是固定平移加正交方向的非负秩一矩阵乘信号，再加沿同一方向积分的独立噪声。具体地，该矩阵为 $\lambda\int_0^s(q_i,p_i)^\mathsf T(q_i,p_i)\,dt$，噪声协方差亦为此矩阵。给定配平记录后的信号正关联，故完整报告给定这份记录也正关联。两项完整后验均值都是完整报告的递增函数，证明 (2)。

在完整报告下按逐站观测公式取期望，初始本侧响应的损失有上盖

$$
 \begin{aligned}
 0&\le d_{x_i}(0)-E C_s^{\rm all}(H_X,x_i)\\
   &\le \lambda s\sum_j C_0(x_i,x_j)d_{x_j}(0)
     \le C\frac{\lambda s}{U}\frac{n}{U^2}
                    = C s/U .
 \end{aligned}
$$

用了实场协方差上盖和初始行和 $\sum_j C_0(x_i,x_j)=d_{x_i}(0)/w$。因为完整报告每份损失均非负，(2) 也给 $E(d_{x_i}(0)-C_s(H_X,x_i))_+\le Cs/U$。另一方面 $d_{x_i}(s)$ 是配平记录下的鞅，且 $C_s(H_Y,x_i)\ge0$。从而

$$
   E|d_{x_i}(s)-d_{x_i}(0)|+ E C_s(H_Y,x_i)\le C' s/U ,
$$

两层对换也同样成立。对固定的一对，取 $s_*$ 充分小，$0\le s\le s_*$ 时概率至少 $1/2$ 同时有

$$
 c'/U\le d_{x_i},d_{y_i}\le C'/U,\qquad
          u_{x_i}\ge3/4,\qquad u_{y_i}\le1/4 ,
$$

其中 $u_i=C_s(H_X,\sigma_i)/d_i$。不必对全部位置取并。故[跨层稿 (1)](cross.md)的 $E B_{x_i y_i}\ge c''/U^2$，此预段只有配平项，于是

$$
       \frac{d}{ds}E C_s(H_X,H_Y)=\lambda\sum_i E B_{x_i y_i}\ge c'' .
$$

由初始独立性得到 (1)。

## 后续目标

从此后验开始[倒数速率与配平的联合演化](pair.md)。时钟重新从零开始，$v_0$ 仍指原先验方差，预段保持期望方差不变。预段末后验几乎必然满支撑，块外的初始有限表密度界仍可从预段以前算起，所以[终端支撑](pair.md)与[跨层稿 (1)–(3)](cross.md)不变。对其中 (6) 型对数上盖，若从预段以后直接写，只需用 $\widehat E\log(W^2/v_{s_*})<\infty$，由乘权 $v_{s_*}/v_0$ 和 $v_{s_*}\le W^2$ 即得。

于是若在第 $k$ 个倍率和第 $R$ 个半径上取任一配平控制，有

$$
    \frac{E[\sum \lambda_{ij} B_{ij}]}{E A}
       \quad\text{与}\quad \frac{E L}{E A}
$$

两项比较，后项介于零和一之间。在此前提下，C 所缺的是前项能否把后项的总超额压到固定倍率的有界量和无界倍率的 $o(\log R)$，见[跨层稿 (2)、(3)](cross.md)。具体地对每个固定 $\delta>0$ 和每种控制，已有

$$
   \lim_{T\to\infty}\int_0^T
       \frac{E[L-\sum\lambda_{ij}B_{ij}]}{EA}\,dt
        \ \ge\ c_\delta\int_1^R
          \mathbf1_{\{d(\mu_r,\mu_{kr})\ge\delta\}}\,\frac{dr}{r}
                            -C_\delta .
$$

左侧可以是正无穷。统一正初值本身不控制后续积分。
