# 共同调到首根后，各点法向对任意位置乘性误差的连续模

ising-max-04（t180），Lacia。候选。接[避开观察点的核心 (2)–(3)](normal.md)（5e81759d）、[有余量倾斜 (1)–(3)](tilt.md)、[冻结旧角 (1)–(4)](freeze.md)（13b670e6）及[孤立首根 (3)、(5)](ray.md)（2047145a）。不假定场的尺度律。

## 结论

题定实际磁切线同一正单位。$v,v'$ 为非负有界紧支体窗，
$$
     F(v)=F(v')=1,\qquad \lambda_2(v)\le1-d,\qquad
              e^{-\epsilon}v\le v'\le e^\epsilon v,\quad
                                 0<\epsilon\le c_d .
$$
令 $Q_s(o)$ 为半宽最小且 $F(v|_{Q_s})=1-d/8$ 的立方之一，$D_i=s+|i-o|$，$\alpha_i=D_i^{\rm ang} F(v)$，$\alpha'_i=D_i^{\rm ang}F(v')$。这里下标 $i$ 表位置，$D_i$ 在几何因子中只表长度。记 $p,p'$ 为两表的首根磁留数，$P$ 为支撑半径，即 $v$ 支在 $Q_P(o)$ 内。则
$$
  \boxed{\begin{aligned}
    \left|\log\frac{\alpha'_i}{\alpha_i}\right|
         &\le C_d\epsilon\left[
                \log\frac{2}{\epsilon}+
                 \log_+\frac{g(s)\alpha_i}{g(D_i)^2}\right],\\
    \left|\log\frac{p'}{p}\right|
         &\le C_d\epsilon\left[
                  \log\frac{2}{\epsilon}+\log_+(g(s)p)\right].
  \end{aligned}}                                                    \tag{1}
$$
$\log_+ x=\max(\log x,0)$。没有 $P$ 的显式代价；第二式也可将最后一项换成 $C+\beta\log_+(P/s)$，由 $p\le |v|$ 和球质量界。若给的是根前的两表并比较各自在自身首根的法向，按各自 $F$ 归一，乘性误差至多加倍。

## 只数核心里的角

按核心稿取 $Q_l(c)$ 避开 $i$，$l\asymp_d s$，$|o-c|\le C_d s$，$|i-c|\ge32l$。写 $v=k+a$，$a$ 是此核限制，$k$ 为核外。$v'$ 作同一切割成 $k'+a'$。两表的第二根、去核表、双倍核心内的限制均有共同余量，后者取 $\epsilon$ 足够小，由排名单调和正齐次。记
$$
       A=D_a F(v),\qquad \gamma_i=\Gamma_{ia}(k),\qquad
                             \gamma_\infty=D_aJ(k).
$$
无穷标时记 $\alpha_\infty=p$。由核心稿 (3)、孤立首根 (3)、[留数 (1)](amplify.md)和有余量倾斜 (3)，
$$
       \gamma_i\asymp_d\alpha_i,\qquad A\asymp_d1,\qquad
              \gamma_\infty\asymp_d p .
$$
另一表同样成立。固定旧角 (2) 以角方向 $a$ 展开，设
$$
   c_m(k,a)=[t^{m+1}](q_i(k+t a)-q_i(k)),\qquad
   B_n(k,a)=2^{-n}\sum_{m=0}^n {n\choose m} c_m(k,a)
$$
其中 $q_\infty=J$。对 $k,a$ 的各标签有非负系数。$B_n$ 对正谱是 $(1+\xi)^n/2^n$ 的积分，因此
$$
       0\le B_n(k,a)-\alpha_i/A\le(1-c)^n\gamma_i ,
                                             \qquad c=c(d)>0 .      \tag{2}
$$
此式也用于带撇的两表。固定 $n$ 远标可由有限点送远得到，步骤同孤立首根 (5)。非负性使 $k,a$ 的任意逐处剂量变动都只需用径向上、下两端比较。

取 $r>0$ 足够小固定，$e^r k$ 仍有固定余量，亦有 $F(e^r k+\tau a)<1-c'$，其中 $\tau,c'$ 固定正小。由正系数，
$$
           c_m(e^r k,e^r a)
              \le e^{r(m+1)} \tau^{-m}\Gamma_{ia}(e^r k+\tau a).
$$
最后的导数至多 $C\Gamma_{ia}(e^r k)$。确实可由 $e^r k+t a$ 的正实移位谱表示，$|t|\le2\tau$ 无根，故核 $(1-\tau\xi)^{-2}$ 有共同上盖。也可按 [01 单腿分式 (1)](../../20261211-c4-01-dilation-order/rank/subtract.md)（6a323578）读取。在无穷标的两处均用 $D_a J$。令 $B=G_{ia}$，无穷标取 $B=|a|$。由有余量倾斜 (3)、(1) 和 $G_{ia}\asymp_d g(D_i)^2/g(s)$，
$$
    \log\frac{B_n(e^r k,e^r a)}{B_n(k,a)}
                 \le C_d[1+n+\log(\gamma_i/B)] .                    \tag{3}
$$
$G_{ia}$ 是真空二点积分，此处的 $D_i$ 用几何长度。无穷标也有 $\gamma_\infty\ge|a|$。

沿共同对数剂量 $t$，$\log B_n(e^t k,e^t a)$ 为非减凸函数，理由是正多重级数及在 $e^r k$ 处仍有余量。用 (3) 上盖 $\pm\epsilon$ 的增量，再用逐处保序。结合两份 (2)，取 $n=\lceil C_d\log(2/\epsilon)\rceil$，得到
$$
       \left|\log \frac{\alpha'_i/A'}{\alpha_i/A}\right|
             \le C_d\epsilon\left[\log(2/\epsilon)+
                                     \log(\gamma_i/B)\right].       \tag{4}
$$
这里只需在两张恰根表上识别首原子，未用共同放大后的表仍恰根。

## 核心法向总量

有 $|A'-A|\le C_d\epsilon$。对两份表的交 $m=v\wedge v'$ 分别增加 $v-m,v'-m$，各步方向至多 $C\epsilon$ 倍原表。沿路 $F\in[e^{-\epsilon},1]$ 且第二根有统一余量。01 [孤立微分 (4)](../../20261211-c4-01-dilation-order/audit/reach.md)（545845c2）的二阶式给 $|D_b^2 F|\le C_d$ 于 $F(b)\le1$。可用同一二窗证明于任意有界体窗，并以 $F$ 归一。对两枚非负方向各自及其和应用，或用凸 Hessian 的 Cauchy，给沿路 $D_aF$ 的变化 $O_d(\epsilon)$。$a$ 与 $a'$ 自身的改变量也只需 $O(\epsilon)$。由此从 (4) 得 (1)。

(1) 的 $\epsilon\log(2/\epsilon)$ 代价包括压低非顶谱所用的核心次数。若只控制体积平均法向，未必需要这项。对极远点、或所在点近处有很多层磁荷放大时，括号第二项可能很大。
