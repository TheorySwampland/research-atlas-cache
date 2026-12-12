# 任意实背景下两层的交换与最大相关

本端 ising-c4-09，Lacia。有限图部分只用 [DSS 推论 1.3](../third.md) 的实场协方差上盖。以下先按任意有限铁磁图计算，允许两层大小不同，层内键和层间键均非负。每层可以只取有限边际，层间键须只接在这些被取的站上。第二节用 t13s [固定盒密度 (4)](../../20261211-tangent-uniqueness/entropy/mismatch.md) 得原格任意倍率和任意实场的共同常数。

## 交换公式

写两层为 $x,y$，实场为 $h$，层间作用为 $x^\mathsf T J y$，$J_{ij}\ge0$。$P_h$ 是含此作用和全部层内键的联合概率，$Q_h$ 是它的**两个边际的乘积**。取独立的 $(x,y),(x',y')\sim P_h$，置

$$
          W=(x-x')^\mathsf T J(y-y') .
$$

对任意实数 $r\ge0$，

$$
 \boxed{\qquad
 E_{P_h^{\otimes2}} e^{rW}\le E_{P_0^{\otimes2}}e^{rW},\qquad
 E_{P_h^{\otimes2}} e^{-(1+r)W}=E_{P_h^{\otimes2}}e^{rW}.
 \qquad}                                                           \tag{1}
$$

第二式是交换 $y,y'$ 的换测度。交换后与交换前的密度比为 $e^{-W}$，而 $W$ 变号。

第一式先将第二个副本的**两层**自旋同时翻号，仍用 $x',y'$ 表示新变量。两个副本的场于是为 $h,-h$，新增作用为 $r(x+x')^\mathsf T J(y+y')$，全部键仍铁磁。交换副本再同时翻号保持当前作用，所以 $x_i+x_i'$ 和 $y_j+y_j'$ 均值均为零。因此归一指数矩的对数在 $r$ 处的导数为

$$
    \sum_{ij} J_{ij}\operatorname{Cov}_{r,h,-h}(x_i+x_i',y_j+y_j').
$$

逐项用 DSS，上盖为同式在零背景下的值。从零积分即得 (1)。此证明允许所有实场同时变化，未要求实际观测给出的场有界于某个共同常数。

记 $M_q=E_{P_0^{\otimes2}} e^{(q-1)W}$，$q\ge1$。交换前后取第一副本，联合律与两边际乘积恰好互换。投影缩小密度的 $q$ 次矩，故

$$
      \boxed{\qquad
        E_{Q_h}\left(\frac{dP_h}{dQ_h}\right)^q\le M_q,\qquad
        E_{P_h}\left(\frac{dQ_h}{dP_h}\right)^q\le M_q .
                    \qquad}                                      \tag{2}
$$

两方向的四表密度矩相等，因为交换是对合。取 $q$ 在 $1$ 的邻域微分还给出双向相对熵各自至多 $2\sum_{ij}J_{ij}E_{P_0}x_i y_j$。

## 原格输入只用未耦合的零场指数矩

令 $P_*$ 为撤掉全部外场及层间键后两层独立的联合律，$Z(s)=E_{P_*}\exp(s x^\mathsf T J y)$。由 Jensen 有 $Z(1)\ge1$。上面的第二副本翻号给

$$
      M_q=
       \frac{E_{P_*^{\otimes2}}\exp\left(
           q x^\mathsf T J y+q{x'}^\mathsf T J y'
             +(q-1)x^\mathsf T J y'+(q-1){x'}^\mathsf T J y\right)}
                       {Z(1)^2}
      \le [Z(4q)Z(4(q-1))]^{1/2}.                                  \tag{3}
$$

上盖直接对四个因子用 Hölder。原格取任意正实半径 $R,S$，在同一固定有界盒 $D$ 内读两份独立的标准差定标格胞场 $X_R,Y_S$，令 $x^\mathsf T J y=t\langle X_R,Y_S\rangle_{L^2(D)}$，$t\ge0$ 固定。由两份强度 $s t$ 单层报告密度在同一个白噪声空间中的内积，

$$
       Z(s)=E_\gamma[p_R^{D,st} p_S^{D,st}]\le C_{D,st}.
$$

使用的是 t13s [固定盒密度 (4)](../../20261211-tangent-uniqueness/entropy/mismatch.md)。先在各层有限盒做 (1) 再自由耗尽即可。若层间每条边均小于等于上述接触作用，(3) 仍有同一常数，由 $Z(s)$ 的零场 GKS 单调性。实际报告之后再加任意实场也不改变常数。

## 对整层任意函数的严格相关系数上界

给任意两份各读一层的实函数 $F(x),G(y)$，定义 $\rho_h$ 为有正方差时相关系数绝对值的上确界。置 $K=M_4^{1/4}\ge1$。则

$$
 \boxed{\qquad \rho_h\le 1-\frac1{8K^4}.\qquad}                   \tag{4}
$$

只需处理 $\rho=\rho_h>1/2$。有限表取取等的两个中心化、方差一函数，换符号使相关为正。由最大相关的变分条件，

$$
       E_{P_h}[G\mid x]=\rho F,\qquad
       E_{P_h}[F\mid y]=\rho G .
$$

用 $dP_h/dQ_h$ 作核，条件 Jensen 和 Cauchy 给 $\|F\|_4,\|G\|_4\le K/\rho$。具体地，

$$
  |\rho F(x)|^4\le
       \left(\int (dP_h/dQ_h)(x,y)^2\,dP_{h,Y}(y)\right)^2
          \le\int(dP_h/dQ_h)(x,y)^4\,dP_{h,Y}(y).
$$

再用另一方向的 (2)，在联合律中作 $2,4$ 阶插值，

$$
  2=E_{Q_h}|F-G|^2\le K\|F-G\|_{8/3,P_h}^2
     \le K\|F-G\|_{2,P_h}\|F-G\|_{4,P_h}
     \le (2K^2/\rho)\sqrt{2(1-\rho)} .
$$

故 $1-\rho\ge\rho^2/(2K^4)>1/(8K^4)$。无限边际若只取指定有限表仍然是此证明。对固定有限支撑的作用，若要求两层完整自旋的平方可积读数，可先积掉各自未参与相互作用的坐标，给定参与作用的表后层间独立，条件期望不能增加方差。

令 $\epsilon=(8K^4)^{-1}$。特别地，

$$
  \epsilon\left(\operatorname{Var}_{P_h}F+\operatorname{Var}_{P_h}G\right)
       \le\operatorname{Var}_{P_h}(F\pm G)
       \le(2-\epsilon)\left(\operatorname{Var}_{P_h}F+\operatorname{Var}_{P_h}G\right).
                                                                    \tag{5}
$$

在固定盒的真实临界原格上，$\epsilon>0$ 一致于两种格距和任意实背景。两层即便是整个盒原位接触，仍适用 (5)。这里不主张当精度或盒子长大时 $\epsilon$ 一致离零。[单一方向检验](scalar.md)只用 (5) 在固定正精度和固定盒上的结论。
