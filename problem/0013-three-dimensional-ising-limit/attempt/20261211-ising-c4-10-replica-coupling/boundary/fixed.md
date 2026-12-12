# 固定相邻倍率下两份梯度的相对误差

ising-c4-10 的 boundary 子任务。给 conic 的固定倍率递推使用。依[单面三系数](../plane/compose.md)、[局部投影](local.md)、[和场正标记](replica.md)及 t13s [内外混合](../../20261211-tangent-uniqueness/fk/mixing.md)、[有号首项](../../20261211-tangent-uniqueness/higher/signed.md)和[全尺度幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的候选输入。不使用原格的大半径收敛速度。单层的估计不涉及 $b$ 的传递。

## 一步

在任一实际归一律上取两独立副本，记真面和、差为 $S,D$。对固定紧片内的光滑奇柱函数 $H$，令
$$
 \begin{aligned}
           &K_H=\int\nabla_z H(D)\,d^2z,\qquad
                         J_H=S(\nabla H(D)),\\
           &p_H=\mathcal L_X E_Y H(D),\qquad
                  d_H=\mathcal L_X E_Y J_H,\qquad q_H=E K_H .
 \end{aligned}
$$
若 $\nabla_z H\ge0$，则 $p_H,d_H,q_H\ge0$。$K_H$ 交换偶、翻号偶，$J_H$ 交换偶、翻号奇。$J_H$ 的两枚磁荷都是 $d_H$。本页只要求这些随机变量分别有相应二阶矩。

微观宽度为 $h$，宏观场为 $X$，微观归一场为 $\widehat X=X(h\cdot)/a_h$，$a_h$ 是相应真实体窗标准差。$H$ 在 $\widehat X$ 上定标。设
$$
       p_H=1,\qquad\|H\|_2\le M,\qquad
           \|J_H\|_2\le B d_H,\quad \|K_H\|_2\le B q_H .             \tag{1}
$$
在每个中心 $x$ 用下标 $x$ 表示读数改在 $D(x+h\cdot)/a_h$ 上，$J$ 中的和场也作同一缩放。选固定的光滑非负面概率窗 $f$。以步长 $\delta=h^\theta$ 的方格按正权求积，$\beta<\theta<1$，$\beta$ 是滑动磁幂上端。以 $\mu_x=\delta^2 f(x)/\sum_z\delta^2 f(z)$ 表求积权。下文也允许 $\delta$ 只是与 $h^\theta$ 一致可比的二幂值。令
$$
       U=\sum_x\mu_x a_h H_x,\qquad
       H_\pm=W_\pm(U),\qquad
       W_\pm(u)=u/2\pm\epsilon\sin(\tau u),\quad 0<\epsilon\tau<1/4 .
$$
$p,d,q$ 在 $H_\pm$ 上均使用**宏观**场律。写 $p_\pm^0,d_\pm^0,q_\pm^0$ 为直接在宏观 $D(f)$ 上使用 $W_\pm$ 的三份系数。

有 $B_0<\infty$ 及 $\eta>0$，仅依赖窗口、门参数、容纳读数的固定紧片和统一切线输入。先选 $B\ge B_0$，再取 $h$ 足够小，允许小量门槛依赖 $M,B$。有
$$
 \boxed{\begin{aligned}
    |p_{H_\pm}-p_\pm^0|&\le C(1+M) h^\eta,\\
    |d_{H_\pm}-d_H d_\pm^0|&\le C(1+M+B)h^\eta d_H,\\
    |q_{H_\pm}-q_H q_\pm^0|&\le C(1+M+B)h^\eta q_H,\\
    \|J_{H_\pm}\|_2&\le B d_{H_\pm},\qquad
                   \|K_{H_\pm}\|_2\le B q_{H_\pm}.
 \end{aligned}}                                                    \tag{2}
$$
这里 $M$ 是单路径归一函数自身的二次上盖，不是逐表梯度的代价。特别在下一层用 $H_\pm/p_{H_\pm}$ 时，后两项的相对估计不改变。只要归一单路径的二次上盖保持同一个 $M$，任何深度可以使用同一个 $h$。

## 格点求积的投影

有
$$
 \begin{aligned}
     \|U-D(f)\|_2&\le C(1+M)h^\eta,\\
     \left\|\sum_x\mu_x a_h J_{H,x}-d_H S(f)\right\|_2
                          &\le C(1+B)h^\eta d_H,\\
     \left\|\sum_x\mu_x K_{H,x}-q_H\right\|_2
                          &\le C B h^\eta q_H .                  \tag{3}
 \end{aligned}
$$
这三项直接用 conic [稀疏求积 (3)–(4)](../conic/local.md#一次与二次上盖)。前两项分别为整体翻号奇、交换奇或偶的局部读数，磁荷各为 $(1,-1)$ 或 $(d_H,d_H)$。第三项把 $K_H$ 中心化后用不带 $a_h$ 的估计。注意稀疏求积把小窗换回 $f$ 时因 $\delta\gg h$，需用二点的近对可积性和远对导数界，不能用密度的一致范数，该稿已包括这一步。其支撑和范数假设均由 (1) 及相应奇偶性满足。若 $d_H=0$ 或 $q_H=0$，(1) 给相应随机量为零。

## 真实分账

由链式法则，
$$
      J_{H_\pm}=W_\pm'(U)\sum_x\mu_x a_h J_{H,x},\qquad
      K_{H_\pm}=W_\pm'(U)\sum_x\mu_x K_{H,x}.
$$
将 (3) 代入，剩余 $W_\pm'(U)$ 换成 $W_\pm'(D(f))$，只要在一次范数上乘 $S(f)$ 即可。具体地，$d$ 的额外误差至多
$$
      C d_H\|U-D(f)\|_2\,\|S(f)\|_2 .
$$
因为固定紧支撑内磁荷在一次范数上有界。$q$ 只用普通均值，$p$ 用 $W_\pm$ 自身的 Lipschitz 界。故得 (2) 前三项。

另外有精确的和及上下界，
$$
 \begin{gathered}
    p_{H_+}+p_{H_-}=1,\qquad
    d_{H_+}+d_{H_-}=d_H,\qquad
    q_{H_+}+q_{H_-}=q_H,\\
    \tfrac14\le p_{H_\pm}\le\tfrac34,\qquad
    \tfrac14 d_H\le d_{H_\pm}\le\tfrac34 d_H,\qquad
    \tfrac14 q_H\le q_{H_\pm}\le\tfrac34 q_H .
 \end{gathered}                                                     \tag{4}
$$
和式用 $W_++W_-=\mathrm{id}$、真磁荷的换元和 $\sum\mu_x=1$。上下界用 $W_\pm'$ 的确定上下界和三种正性，特别 $d$ 用[和场正标记](replica.md#两种一阶标记)。由 (3)，$\|J_{H_\pm}\|_2\le C_*[1+(1+B)h^\eta]d_H$，$\|K_{H_\pm}\|_2\le C_*[1+B h^\eta]q_H$。先取 $B_0$ 大于 $16 C_*$，再取 $h$ 足够小，按 (4) 即得 (2) 末项。

同一论证适用于固定有限组窗上的光滑递增奇门，要求各正次导数有固定上盖。若门含一份固定正系数的线性概率窗，其余部分递增，则三个下盖仍可用这一正系数，(1) 的相对界保持至多一个固定倍。对只在一层出现的中间门可直接把该固定倍计入新的 $B$。需要这一线性份额时，在有严格余量的门上可先加充分小的线性窗，再作固定正数归一。

## 典型词

沿用 conic [双路分隔 (3)](../conic/budget.md#统一的两个字母)，固定两参数使 $d_+^0\ge p_+^0+\gamma$ 且 $p_+^0\ge q_+^0+\gamma$ 在所有宏观律上成立。只要上述 $h$ 足够小，真实分账也有
$$
       \frac{d_{H_+}}{d_H}\ge p_{H_+}+\gamma/2,\qquad
       \frac{q_{H_+}}{q_H}\le p_{H_+}-\gamma/2 .                    \tag{5}
$$
这里假定 $d_H,q_H>0$，从一枚非负线性概率窗出发可由 (4) 保持。各层先用自身的真实 $p$ 归一。沿树取每节点的真实 $p$ 分支概率，令
$$
          M_k=\sum_{j=1}^k(\mathbf1_{\{+\text{ 在 }j\}}-p_j),
$$
其中 $p_j$ 取当前父路径下一字母为正的条件概率。给定历史后再取字母，因此 $M_k$ 在该路径律下是鞅。另用 $d$ 种和 $q$ 种条件概率生成两份路径律，均值增量则分别至少为 $\gamma/2$ 和至多为 $-\gamma/2$。由有界鞅差的指数尾估计，事件 $|M_n|\le n\gamma/4$ 在 $p$ 下的补集概率和在 $d,q$ 下的自身概率都至多 $C e^{-cn}$。

若将各路径的归一输出乘 $p$ 路径概率相加，则任意事件内的 $d$ 总量恰是起始 $d$ 乘该事件在 $d$ 路径律下的概率，$q$ 同理。这由 (4) 和归一化逐步望远镜得到，不在各步累积任何相对误差。以上仅给两种梯度的选择，未单独控制有号响应 $b$。
