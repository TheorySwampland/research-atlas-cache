# 两路命中与任意点对的响应

采用[两份独立样本的连接式 (5)](passage.md#两件连接同时发生)、[无根薄簇 (2)](../../box/thin.md)及[两域的局部比较](../../box/sector.md)等候选输入。本页与[对角控制](diagonal.md)为[局部三标 (6)](local.md#实际切线)去掉外场的环带要求。所有估计先在原格进行。

## 记号

过格站镜 $P$ 上施加任意有限支撑非负场 $f$，根 $o\in P$，镜反射记为 $\theta$。取开正侧一枚半宽 $R$ 的闭立方 $W$，要求到 $P$ 的距离与 $R$ 可比。$W^*=W\cup\theta W$。令
$$
 \begin{aligned}
     C_{uv}&=\operatorname{Cov}_f(\sigma_o,\sigma_u\sigma_v),\\
     s_u&=\operatorname{Cov}_f(\sigma_o,\sigma_u),\qquad
     m_u=E_f\sigma_u .
 \end{aligned}
$$
以 $z$ 为 $W$ 中心，$s_*=s_z,m_*=m_z$。在 $W^*$ 上有 $s_u\asymp s_*$、$m_u\asymp m_*$，用镜对称及[清洁 Harnack (2)](../../../20261211-ising-c4-05/relay.md)，对 $m_u$ 用接一枚自由鬼点 $p$ 后的二点。GHS、GKS 给 $0\le C_{uv}\le C s_*m_*$。

对 $u\in W^*$，写 $d_u$ 为到所在立方之外的格距离，$h_u=d_u/(R+1)$。取固定 $0<\eta<10^{-3}$，令
$$
        t_u=\lfloor\eta d_u\rfloor,\qquad
             J_u=B_{t_u}(u),\qquad g[u]=g_{1\vee t_u}.
$$
格距及球取最大范数。$t_u=0$ 时为单站。$J_u$ 的十倍扩大仍在相应立方内，且其上所有深度 $d$ 与 $d_u$ 可比。固定 $p_0\ge1$，令 $w_{uv}=\min(h_u,h_v)^{p_0}$。

再取两份在 $f$ 下**独立**同律的样本，鬼点 $p$ 在两份中均为正，分出反号域 $D$ 和同号域 $E$ 及各自的 FK 实簇。记 $K_o$ 为 $o$ 的 $D$ 根簇，$K_p$ 为 $p$ 的 $E$ 根簇，$o\notin D$ 时 $K_o$ 为空。不能把这里的两个独立样本与单个样本的上半空间和下半空间等同。定义
$$
 \begin{aligned}
       M(u,v)&=\Pr(K_o\cap J_u\ne\varnothing,\
                              K_p\cap J_v\ne\varnothing),\\
       M_*&=\max_{u,v\in W^*} w_{uv}g[u]g[v] M(u,v),\\
       C_*&=\max_{u,v\in W^*}w_{uv} C_{uv}.
 \end{aligned}
$$

## 结论

有与 $f,R,o$ 无关的模型和几何常数，允许依赖 $p_0,\eta$，使
$$
              \boxed{\qquad M_*\le C C_* .\qquad}                  \tag{1}
$$
另外有对只读 $J_u\cup J_v$ 的任意翻号偶函数 $F$ 的上盖
$$
  \boxed{\quad
   |\operatorname{Cov}_f(\sigma_o,F)|
        \le C\|F\|_\infty
                   \sum_{a,b\in\{u,v\}}M(a,b).
        \quad}                                                      \tag{2}
$$
第二式如[局部三标稿 (5)](local.md#外部磁响应的偶部)，用两个样本和鬼点的共同公平翻号。两种指定根簇必须都碰读数支撑才能留下贡献，各自可能碰任一盒。

## 大盒所需的命中

对 $t_u\ge1$，若 $K_o$ 碰 $J_u$，从外面到达的那枚簇在 $3J_u$ 中至少有一条从 $J_u$ 到 $2J_u$ 外壁的局部穿越。若它在 $3J_u$ 内的体积不足 $\epsilon v_{t_u}$，$v_l=l^3g_l$，则 $3J_u$ 内有一枚局部薄簇。给出 $10J_u$ 外的分域及外外实键后，该局部事件的条件概率至多 $a(\epsilon)$，$a(\epsilon)\to0$，由[薄簇 (2)](../../box/thin.md)。因为新盒内完整无场，外部鬼点只作为外接线。$t_u=0$ 时命中即有质量一，不需要薄簇项。对 $K_p$ 同理。若 $t_u$ 属于未达薄簇估计固定门槛的有界范围，也可把 $\epsilon$ 预先缩小使薄簇事件为空。

两个命中都发生而 $u$ 一侧过薄时，给出 $10J_u$ 外记录后仍有如下必要条件。$K_o$ 要从外面触及该大盒的外邻层，$K_p$ 也要先触到这个外邻层或在外部就碰 $J_v$。后一项用 $J_v$ 的外部部分即可，通往它的路径在第一次进入 $10J_u$ 时应算前一项。两根都不在大盒。若定义边界记录时把大盒的内边界也读出，可以直接用该边界作必要条件，将 $10$ 略减为 $9$ 不改变估计。

以 $\widetilde M(u,v)$ 表半径扩大至 $12t_u,12t_v$ 后两根的全图命中率。先固定上述必要条件再平均，双命中且 $u$ 一侧过薄的概率至多为
$$
             a(\epsilon)\,[\widetilde M(u,v)+\widetilde M(u,u)].
$$
$x\in B_{12t_u}(u)$ 时 $d_x\asymp d_u$，$1\vee t_x\asymp1\vee t_u$，故这个大盒能用固定枚 $J_x$ 覆盖，$\widetilde M(u,v)\le C M_* /(w_{uv}g[u]g[v])$。替换为 $\widetilde M(u,u)$ 仍够，因为
$$
             \frac{w_{uv} g[v]}{w_{uu}g[u]}\le C .
$$
若 $d_v\ge d_u$ 用 $g[v]\le Cg[u]$，反之用 $p_0\ge1>b$ 及滑动幂上端 $b$。在 $v$ 一侧过薄时交换角色，故全部薄簇的加权代价至多为 $C a(\epsilon)M_*$。即使两根命中盒的尺度完全不同，也没有把两命中当独立事件。

## 两簇都厚

其余事件上，两份体积乘积至少为 $\epsilon^2 v_{1\vee t_u}v_{1\vee t_v}$。对 $x\in3J_u,y\in3J_v$，由[两域连接 (5)](passage.md#两件连接同时发生)，
$$
               \Pr(x\in K_o,\ y\in K_p)\le C_{xy}/2
                                        \le C C_* /w_{uv}.
$$
重合站时左侧为零。故对两个体积作期望，双命中的加权代价至多 $C \epsilon^{-2} C_*$。合计得到
$$
                M_*\le C\epsilon^{-2} C_*+C a(\epsilon) M_* .
$$
选 $\epsilon$ 充分小即得 (1)。全程在足够大镜对称有限宿主中证明，或将两簇事件先用有限宿主估计再作自由耗尽。下文只在不等式中消去 $M_*$ 后用原格无限态；无需指定无穷簇的着色。
