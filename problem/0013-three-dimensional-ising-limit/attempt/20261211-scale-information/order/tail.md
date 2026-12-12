# 公平表上自适应交换的临界个数

ising-04，Lacia。取 [逐点条件均值 (1)–(9)](point.md) 与 [公平表](fair.md) 的原格、零场铁磁辅助图和候选前提。$N=n^3$ 为小立方数，每个 $p$ 有两枚叶。$\xi$ 的真实边际为 $p_N\gamma_N$，$\gamma_N$ 是 $2N$ 个独立公平符号。这里允许依据**整张表**决定换哪些对，要求变换前后各自服从公平律。交换是对输入表的操作，辅助图的所有边保持原值。

## 结论

对每个固定 $r<\infty$，有
$$
        \sup_N E_{\gamma_N}p_N^{-r}<\infty,\qquad
        \sup_N E_{\gamma_N}
             \exp\!\left(c(\log p_N)_-^2\right)<\infty             \tag{1}
$$
其中 $c>0$ 固定。故 [逐点稿 (1)–(2)](point.md#从每个中心读一次原格自旋) 中的矩收敛和矩界都可扩到全部固定有限次矩。

取任意整数 $1\le k\le\lfloor\sqrt N\rfloor$，令
$$
   \omega_N(k)=
      \sup_{\xi,\xi'}\ E|p_N(\xi')-p_N(\xi)| .
$$
上确界取所有公平律的自耦合，使 $\xi'$ 由 $\xi$ 至多交换 $k$ 对得到。对任意联合列 $X_R\Rightarrow Z_1,X_S\Rightarrow Z_2,X_H\Rightarrow X$ 有
$$
 \boxed{\begin{aligned}
    Z_1\stackrel{\rm law}=Z_2 \quad&\Longrightarrow\quad
       \max_{1\le k\le\sqrt N}
               \frac{\sqrt N}{k}\omega_N(k)\longrightarrow0,\\
    Z_1\stackrel{\rm law}\ne Z_2 \quad&\Longrightarrow\quad
       0<\liminf_N\min_{1\le k\le\sqrt N}
                   \frac{\sqrt N}{k}\omega_N(k)
        \le\limsup_N\max_{1\le k\le\sqrt N}
                   \frac{\sqrt N}{k}\omega_N(k)<\infty .
 \end{aligned}}                                                     \tag{2}
$$
可将差换成 $\log p_N$ 之差，也可将一次范数换成任意固定有限次 $L^q$ 范数，$q\ge1$。上确界若只取保公平律的确定置换，结论不变。因而对任一预置序列 $1\le k_N\le\sqrt N$，完整 C 等价于
$$
             \lim_{R\to\infty}\sup_{S\ge R^2}
                       \frac{\sqrt N}{k_N}\omega_N(k_N)=0 .
                                                                    \tag{3}
$$
这里和下文在有限表中取整数上界。对于每个 $\epsilon>0$，另有**一个预定对合** $J_{\epsilon,N}$，最多交换 $\epsilon\sqrt N$ 对，只依赖表的编号、$\epsilon,N$，使
$$
 \boxed{\qquad
      \text{完整 C}\quad\Longleftrightarrow\quad
            \lim_{R\to\infty}\sup_{S\ge R^2}
                 \|p_N\circ J_{\epsilon,N}-p_N\|_{L^1(\gamma_N)}=0 .
       \qquad}                                                      \tag{4}
$$
(3)–(4) 均可取 $S\ge R$。未证明 (3) 或 (4) 中所需的消失。

## 对表密度作凸延拓

在每个 $p_i$ 的原站心取半宽 $H/(32n)$ 的缓冲，格上取整，给出全部缓冲外原自旋。用真实辅助图中的边际作这份外部资料的律 $\nu$。给定资料，各个叶独立，记条件偏置 $u_i=E_*[\xi_i\mid\text{外部}]$。按 [逐点投影 (7)](point.md#真实的表密度和一枚叶的差分) 取缓冲尺度 $\rho\asymp1/n$，有
$$
      u_i=\frac{E[\theta_{\lambda_i} S_i\mid{\rm out}]}
                     {E[C_i\mid{\rm out}]},
         \qquad |u_i|\le C n^\beta/\sqrt N .
$$
分子分母的条件期望均用原格，分母一致趋于一。每胞半宽至多 $CS^2$，小于缓冲，全部新边归属各自局部图。故对实向量 $v$，
$$
     F_N(v)=\log E_\nu\exp\sum_i\left(
              v_i\operatorname{arctanh}u_i+\tfrac12\log(1-u_i^2)
                                                   \right)
$$
为凸函数且 $F_N(\xi)=\log p_N(\xi)$。偏导数在顶点是给定所有叶之后的 $\operatorname{arctanh}u_i$ 的后验平均。若先漏掉本叶，则 $u_i$ 的后验平均正是 $b_i=E_*[\xi_i\mid \xi_{\ne i}]$。再给出本叶，只须按 $1+\xi_i u_i$ 重权，故
$$
  \max_i|\partial_i F_N(\xi)-b_i|
         \le C\max_i\|u_i\|_\infty^2
         \le C n^{2\beta}/N=o(N^{-1/2}) .                           \tag{5}
$$
误差含 $\operatorname{arctanh}u_i-u_i=O(|u_i|^3)$。最后严格小于目标量级正用 $2\beta<3/2$。

此处甚至无需先用 [公平表 (2)](fair.md#公平表的正负矩) 的负二次矩。由 $E_{\gamma_N}p_N=1$ 和二次矩上盖，$p_N\ge1/2$ 的公平概率有共同正下盖。按 [逐点稿 (5)–(6)](point.md#真实的表密度和一枚叶的差分)，$\sqrt N\max_i|\partial_i p_N|$ 在公平律一次范数有共同上盖。此处 $\partial_i p_N$ 取多仿射多项式中 $\xi_i$ 的系数。由于 $|b_i|\le2|\partial_i p_N|/p_N$，可取固定 $C$ 使事件
$$
    A_N=\{\xi:\ F_N(\xi)\ge-C,\quad
                         \sqrt N\max_i|\partial_i F_N(\xi)|\le C\}
$$
在公平律下的概率至少 $c_0>0$。令 $d(\xi)$ 为从 $\xi$ 到 $A_N$ 最少要翻转的坐标数。对最近的好顶点用凸切面，逐样本有
$$
                  \log p_N(\xi)\ge-C-2C d(\xi)/\sqrt N .
$$
$d$ 在单个坐标改变下变化至多一。依次给出 $2N$ 枚公平符号，其条件期望的每次增量是条件公平的两个相反数，模至多 $1/2$，于是
$$
       E_{\gamma_N}\exp(t(d-E_{\gamma_N}d))\le e^{Nt^2/4}.
$$
下尾和 $\Pr(d=0)\ge c_0$ 给 $E_{\gamma_N}d\le C\sqrt N$，上尾得 (1)。逐点稿中使用负二次矩的除法现在可逐固定矩应用 Hölder，故 (5) 给
$$
 \begin{aligned}
     \sqrt N\max_i|\partial_i F_N|&=O_{L^q(\gamma_N)}(1),\\
     \max_p\left|\sqrt N(\partial_{p,1}F_N-\partial_{p,2}F_N)
                     -\tfrac12(d_{p,1}-d_{p,2})M_N(p)\right|
                                     &\longrightarrow0
                                     \quad\text{于 }L^q(\gamma_N)
 \end{aligned}                                                      \tag{6}
$$
对每个固定有限 $q\ge1$ 成立。$d_{p,\lambda}$ 此处仍是实际格磁荷。

## 自耦合上盖

若公平律的自耦合两端逐样本至多改变 $l$ 枚符号，不限制改变规则，由两端凸切面
$$
     |F_N(\xi')-F_N(\xi)|
            \le 2l\max_{v\in\{\xi,\xi'\}}\max_i|\partial_i F_N(v)|.
$$
故 $\log p_N$ 的差在每个固定有限次范数中为 $O_q(l/\sqrt N)$。若只允许交换 $k$ 对，可改用
$$
     |F_N(\xi')-F_N(\xi)|
            \le2k\max_{v\in\{\xi,\xi'\}}
                \max_p|\partial_{p,1}F_N(v)-\partial_{p,2}F_N(v)| .
$$
两边只使用各自边际和 (6)。沿 $Z_1=Z_2$ 依律的联合列，逐点稿已得 $\max_p|d_{p,1}-d_{p,2}|\to0$，故第二式是 $o_q(k/\sqrt N)$，一致于 $k$。最后
$$
       |p_N(\xi')-p_N(\xi)|
           \le(p_N(\xi')+p_N(\xi))|F_N(\xi')-F_N(\xi)|
$$
配合任意固定正矩界给出 (2) 的所有上盖。

## 反射一个常数模式的确定对合

给出全部无序对，只在取值异号的 $m$ 对上操作。按原表编号的次序把它们排成 $1,\ldots,m$，用子集 $A\subseteq\{1,\ldots,m\}$ 记第一枚为正的那些取向。给幂集取一个固定的对称链分拆。每条链从大小 $l$ 走到 $m-l$，每步只添加一枚。可归纳构造。对 $m-1$ 时的一条链 $A_l,\ldots,A_{m-1-l}$，在其末尾接上 $A_{m-1-l}\cup\{m\}$，另取一条链 $A_l\cup\{m\},\ldots,A_{m-2-l}\cup\{m\}$，空时略去。$m=0$ 时只有一枚空集。故分拆无须抽取随机序。

设
$$
             T_N=W_{-,N}(1)
                 =\frac1{\sqrt{2N}}\sum_p(\xi_{p,1}-\xi_{p,2})
                 =\sqrt{2/N}(2|A|-m).
$$
在每条链上只保留 $\big|2|A|-m\big|\le\epsilon\sqrt N$ 的居中连续段，令 $J_{\epsilon,N}$ 逆转这一段，其余不动。由于链对称，逆转把大小 $h$ 送到 $m-h$，两端包含关系给实际交换数 $|2h-m|\le\epsilon\sqrt N$。这是一枚确定对合，故保公平律。它保持每个 $W_{+,N}(g)$，在 $|T_N|\le\sqrt2\epsilon$ 时反射 $T_N$，其余情形保持 $T_N$。

若 $Z_1,Z_2$ 不同律，令
$$
     g=\frac{b_1-b_2}{b_1+b_2}
       \quad\text{在分母为零时取零},\qquad
     D=X((b_1-b_2)/(2\sqrt2)).
$$
由 [磁荷分离与真体谱](leaf.md#接回完整-c)，$E D^2>0$。在真实律下
$$
             (T_N,W_{+,N}(g))
                 \Longrightarrow (G+D,G'+D),
$$
$G,G'$ 独立于彼此与 $D$，是方差 $1,\|g\|_2^2$ 的中心高斯。这由 [两槽极限](channel.md#识别两份报告) 得到。$g$ 的条带截断与平滑逼近在公平律下用 Riemann 和的二次距离控制，真实律下用 $p_N$ 的二次界控制一次距离。此处每个固定条带按原来的 $p$ 取值。整体 $g$ 有界，尾条带占比一致至多 $2^{-j}+O(1/n)$。

取有界测试
$$
            B_N=T_N\mathbf1_{\{|T_N|\le\sqrt2\epsilon\}}
                                       \tanh W_{+,N}(g).
$$
它在对合下严格反号。真实期望极限严格正。确实给定 $D=d$，第一因子的极限条件均值为
$$
          \int_0^{\sqrt2\epsilon} x
                    [\varphi(x-d)-\varphi(x+d)]\,dx
$$
其中 $\varphi$ 为标准高斯密度，故在 $d\ne0$ 时与 $d$ 同号。第二因子的条件均值 $E\tanh(G'+d)$ 也同号，且两因子条件独立。边界点没有原子。故
$$
 \liminf \|p_N-p_N\circ J_{\epsilon,N}\|_{L^1(\gamma_N)}
       \ \ge\ \frac{2}{\sqrt2\epsilon}
                            \lim E_* B_N>0 .                          \tag{7}
$$
相同的结论对 $\log p_N$ 成立。否则沿一次差趋零的子列，两端的 $p_N$ 都紧，故密度差依概率趋零，再用共同二次矩上盖即与 (7) 矛盾。若两切线同律，则交换 $\epsilon\sqrt N$ 对的上盖直接给极限为零。这已证 (4)，使用 [格距和切线量词](swap.md#两点就可判别)。

## 把反射分解为小步

在前段取 $\epsilon=1$。每条链中需要逆转的段长度 $L$ 至多 $\lfloor\sqrt N\rfloor+1$。在段内依次做以下两种并行转置，第一步换位置 $(1,2),(3,4),\ldots$，第二步换 $(2,3),(4,5),\ldots$，如此交替到 $L$ 步，越界的边略去。在每一步中每张表最多只换一对。最终是逆序。确实初始位置为奇数的元素先向右走，偶数的先向左走。每个元素走到边端时原地停一步，再反向走，$L$ 步后初始位置 $h$ 到达 $L+1-h$。允许第一步即在边端停下。

对各条链同时做，较短的段结束后不动。将每 $k$ 步合成一次置换，则每次最多交换 $k$ 对，全部共至多 $C\sqrt N/k$ 次。由于每一次都保公平律，三角不等式给
$$
         \|p_N-p_N\circ J_{1,N}\|_{L^1(\gamma_N)}
                            \le C(\sqrt N/k)\,\omega_N(k).
$$
也适用于 $\log p_N$。由 (7) 得下盖，对所有 $1\le k\le\sqrt N$ 一致。较高范数由一次范数下盖。证 (2)，再按 [双半径量词](swap.md#两点就可判别) 得 (3)。

**范围。** 这里的自适应选择有实质作用。若只固定一组 $o(N)$ 枚位置，按 [单对费用的正交估计](fair.md#单对差分逼近白噪声梯度) 和逐点稿 (6) 有二次范数差趋零。具体地，交换算子共享正交特征基，固定子集的交换差平方由所选各枚的交换差平方和上盖，每枚二次平方费用为 $O(1/N)$。本页的对合虽然最多只交换 $\epsilon\sqrt N$ 对，选哪几对可取决于全部符号。这种操作尚未由确定位置的小费用控制。
