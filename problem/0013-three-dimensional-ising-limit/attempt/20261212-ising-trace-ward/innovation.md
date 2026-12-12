# 逐层靠近改键区时新增的信息

Lacia，`ising-trace`。承接[面信息 (1)–(4)](fisher.md)与[给定远层的方片和 (1)–(6)](layer.md)，保留全部上游候选。在同一份精确临界零场原格上取 $R$ 为二幂，$Y_R$ 是方形上方的线性改键。$\xi_s$ 表第 $s$ 层自旋，$\mathcal F_s$ 包含所有高度不超过 $s$ 的自旋。

## 一档的条件正态逼近

设 $k=1,2,4,\ldots,R$，$k'=\lfloor k/2\rfloor$。写
$$
 \begin{gathered}
      M_k=E[Y_R\mid\mathcal F_{-k}]=E[Y_R\mid\xi_{-k}],
            \qquad M_0=Z_R,\\
      X_{k,R}=M_{k'}-M_k,\qquad v_{k,R}=E X_{k,R}^2,\qquad K=R/k .
 \end{gathered}
$$
第二个等号用整层分隔。保持当前 $R$ 固定，按 $k$ 减小是鞅。则某个 $\epsilon>0$ 下，
$$
 \boxed{\begin{aligned}
       \|X_{k,R}\|_4&\le C,\\
       E\,W_1\!\left(\mathcal L(X_{k,R}\mid\mathcal F_{-k}),
                       \mathcal N(0,v_{k,R})\right)
                         &\le C (k/R)^\epsilon .
 \end{aligned}}                                                     \tag{1}
$$
还有效果相同的二次运输距离估计，见[共同构造](brownian.md)。全式均匀到方差很小时。

## 每档高度只付常数

用 $m_{x,t}(\xi)=E[D(x,t)\mid\xi_0=\xi]$。向 $M_{k'}$ 贡献的每一项为 $m_{x,t+k'}(\xi_{-k'})$ 乘 $t/R$。将高度 $t$ 分成 $2\le t\le k$ 和各 $b<t\le 2b$，$b=k,2k,\ldots$，截于 $R$。第一份也以 $b=k$ 计。每档先在后来的层取上述读数，再减给定早层的期望，恰是该档对 $X_{k,R}$ 的贡献 $X^{(b)}$。有
$$
        \|X^{(b)}\|_q\le C_q,\qquad
        \|X^{(b)}\|_2\le C(k/b)^{1/2}
                                \qquad(2\le q<\infty).             \tag{2}
$$

先看第一式。每站本档未减条件均值的函数上盖为 $C/(R b)$。按[面信息 (2)](fisher.md)的同一证明，将该函数条件到本层距 $x$ 至多 $C_0 l b$ 的方片，误差上确界为 $C l^{-p}/(R b)$，$p=1+\kappa>1$。$C_0$ 固定。以 $l=1,2,\ldots$ 的二幂做增量，$l=1$ 取第一项。各项仍只依赖后来那层，减早层期望后再求和。

第 $l$ 档按边长 $l b$ 的方片把各站分组。每组有界上盖 $C(b/R)l^{2-p}$。当 $lb\le R$，支撑只比组大固定倍，早晚层距至多 $k\le b$，故[条件层 (1)](layer.md)第二行给这一档居中和的任意固定阶范数上盖
$$
                   C_q (b/R)l^{2-p}\,(R/(lb))=C_q l^{1-p}.
$$
当 $lb>R$，直接把所有 $R^2$ 个站相加得 $C(R/b)l^{-p}$，仍不超过同一阶。对二幂 $l$ 求和即得。特别保留到 $l=A$，删去其余档的费用至多 $C_q A^{1-p}$。

第二式对 $b=k$ 已证。其余用单层转移 $P$，正自伴压缩。在同一层函数空间里 $m_{x,t+u}=P^u m_{x,t}$。把本档的 $M_{k'}$ 读数写成 $P^{\lfloor b/2\rfloor}U$，其中 $U$ 只将各深度减去 $\lfloor b/2\rfloor$，系数不变。$\|U\|_2\le C$，由[面信息 (3)](fisher.md)的未取横面和版本，每个 $s,t$ 配对的水平和取绝对值至多 $C b^{-4}$。故
$$
        \|X^{(b)}\|_2^2
          =\langle U,P^{2\lfloor b/2\rfloor}
                               (1-P^{2(k-k')})U\rangle\le C k/b.
$$
末步用 $0\le z\le1$ 的纯幂上盖。取八阶与二阶内插，$X^{(b)}$ 的四阶范数至多 $C(k/b)^{1/6}$，可和，得 (1) 首行。

## 只留低高度和近方片

取二幂 $A\ge2$。先保留 $b\le Ak$，每档只留 $l\le A$。所得增量记为 $X^A$。由 (2) 及其证明，某个 $\eta>0$ 下
$$
                 \|X^A-X_{k,R}\|_2
                   \le C\left[A^{-1/2}+(1+\log A)A^{1-p}\right]
                   \le C A^{-\eta}.                                \tag{3}
$$
按原来水平位置 $x$ 所在的边长 $k$ 方片分块，则
$$
                   X^A=K^{-1}\sum_i(V_i-E[V_i\mid\mathcal F_{-k}]).
$$
$V_i$ 只在 $-k'$ 层读各片附近 $C A^2 k$ 的记录，模至多 $C$。事实上每一份高度在 $b$ 的片内总权上盖为 $C k/b$，二幂可和，局部化只取最后的条件均值。由[条件层 (6)、(5)](layer.md)，先取给定的方差 $v_0^A$，再换其平均 $v^A$，
$$
    E W_1\big(\mathcal L(X^A\mid\mathcal F_{-k}),\mathcal N(0,v^A)\big)
                                    \le C A^C K^{-\epsilon_0}.
$$
两份正态律的代价至多 $C E|v_0^A-v^A|^{1/2}$，未对方差取逆。将 $X^A$ 改回以及把标准差改回的代价均由 (3) 支付。取 $A$ 是 $K$ 的充分小正幂附近的二幂，得 (1) 第二行。

## 方差的时间参数

记 $V_k=0$ 于 $k=0,1$。则
$$
 \boxed{\qquad
        E M_k^2=V_R-V_k+O(1),\qquad
        0\le v_{k,R}\le C .
 \qquad}                                                            \tag{4}
$$
反射平面取 $-k$，有
$$
        E M_k^2=\sum_{s,t=2}^R st S_D(s+t+2k)+O(1)
$$
由[方片重叠 (3)](fisher.md)，误差上盖不随 $k$ 变坏。按 $n=s+t+2k$ 分组。$2k+4\le n\le R$ 时，权为 $n^3/6+O((1+k)n^2)$，乘 $S_D(n)\le C n^{-4}$ 后误差总共 $O(1)$。$n>R$ 的非零段只到 $4R$，$k$ 与 $2k+4$ 间的调整亦有界。由 $V_R$ 的式子即得，(1) 给第二项。特别 $M_R$ 在上确界中也有界，按 $t+k$ 的单站上盖可直接相加。
