# 正方向的倒根平方与沿曲线的删图压强

本端 ising-01，Lacia。候选。利用 09 端[删键输运 (5)、(7)][transport]的两个正实部函数，给[删图预算 (2)、(5)–(6)](../walk/budget.md)一个允许任意非负虚背景和非线性剂量的版本。只用局部好方向做删图试验，整窗可没有共同的支撑及总质量上盖。

## 有限图二阶比较

令 $G$ 为有限零场铁磁图，$D$ 为自由删图，$M$ 是零场归一特征函数，$F$ 为正首根倒数。设 $B,h\ge0$，$F_G(B)<1$，$h\le L B$，$0<L<\infty$。把 $M_G(B+zh)$ 各实根的倒数记为 $\xi_G$，计重数，两种符号都保留。删图上丢去被删站的窗。写
$$
                 b(z)=\log M_D(B+zh)-\log M_G(B+zh).
$$
在零附近取实分支。对任意 $q>0$，
$$
 \boxed{\quad b''(0)+2L b'(0)
        \ \ge\ \sum_{\xi_G}(\xi_G-q)_+^2
                      -\sum_{\xi_D}(\xi_D-q)_+^2 .\quad}             \tag{1}
$$

先把删去的站补成带原窗的孤站，以 $D'$ 记补站图。可先用严格正的 $B,h$，保持 $h\le L B$。将 $D'$ 的键逐条恢复到 $G$。当前图为 $A$，当前增加的键为 $ij$。在 $w=B+zh$ 处，$-\log M_A(w)$ 对该键的导数为
$$
           G_{ij}^A-Q_{ij}^A(\mathrm i w)=p(z)\,u(z),\qquad
           p(z)=m_j^A(\mathrm i w)/\mathrm i,\quad
           u(z)=B_{ij}^A(\mathrm i w)/\mathrm i ,
$$
右侧沿用[输运 (5)][transport]的磁化和商的符号。两函数都把上半平面送入闭上半平面，分别由 Lee–Yang 单站分式及该稿 (7)，在左半平面用翻号。取 $\delta>0$ 使 $F_G(B+\delta h)<1$。在 $-1/L<z<\delta$ 上有 $0<B+zh\le B+\delta h$，沿全部增键路径仍在首根前。由[虚磁化与未截断二点的系数符号 (2)–(3)][delete]，此处 $p>0$、$G_{ij}^A-Q_{ij}^A(\mathrm i w)\ge0$。因此 $p,u$ 在该段实全纯且 $p(0),u(0)\ge0$。

按 Herglotz 表示，两函数都可以写成
$$
       p(z)=p(0)+\int\frac{z}{1-xz}\,d\mu(x)
$$
的形式，测度有限非负，支在 $[-L,1/\delta]$。这是把实轴谱参取倒数，线性项给零点质量。由
$$
       \frac{z^2}{(1-xz)(1-yz)}
            =\int_0^1\frac{z^2\,ds}{(1-[(1-s)x+sy]z)^2}
$$
知每条键的乘积、因而全部键的积分都有展开
$$
       \log M_{D'}(B+zh)-\log M_G(B+zh)
           =c+\int \frac{z}{1-xz}\,d\nu(x)
                    +\int\frac{z^2}{(1-xz)^2}\,dK(x),              \tag{2}
$$
其中 $\nu,K$ 均为同一区间上的有限正测度。沿键段各原始测度的质量为零点导数，连续有界，矩亦连续。

各配分沿直线为指数型整函数，零点全实，按 Hadamard 乘积，二阶以上的负对数系数为倒根相应幂和除以次数。故对 $\psi\in C^2[-L,1/\delta]$、$\psi(0)=\psi'(0)=0$，
$$
        \sum_{\xi_G}\psi(\xi_G)-\sum_{\xi_{D'}}\psi(\xi_{D'})
                =\int\psi'(x)\,d\nu(x)+\int\psi''(x)\,dK(x).
$$
先用 (2) 比多项式系数，再一致逼近二阶导数并自零积分两次，利用倒根平方可和。以 $0\le\psi''\le2$、$\psi''|_{x\le q}=0$ 的光滑函数逼近 $(x-q)_+^2$，有 $\psi'\le 2(x+L)$。右侧至多为 (2) 的二阶导数加 $2L$ 倍一阶导数。补站项各是 $-\log\cos(B_j+zh_j)$，一阶导数非负，二阶导数为全部倒根平方和。相加得 (1)。一般 $B,h$ 可在有限图上将 $B$ 加 $\varepsilon\mathbf1$，$h$ 加 $L\varepsilon\mathbf1/2$，再用紧开收敛传递，正阈值处的权为零。

同一公式也给[正背景的一阶比较 (3)](../audit/tilt.md#有限图上的微分式)。取 $0<t<\delta$、$0<q<1/t$，令 $\psi(0)=0$，$\psi'(x)=((1-tx)^{-2}-(1-tq)^{-2})_+$。积分即为该稿的 $G_{q,t}$。将正部光滑逼近，保持在负半轴为零，导数在 $[0,1]$ 中。于是 $\psi'$、$\psi''$ 分别受 $(1-tx)^{-2}$、$2t(1-tx)^{-3}$ 上盖，恰为 (2) 在 $t$ 的一阶导数中两份测度的核。这里逐图选 $L$ 即可，由严格正向量逼近不再需要共同 $L$。删站时孤站正倒根若均不超过 $q$，它们不影响右侧。

## 双根的积分判别

固定一条实际磁切线 $W$ 及其正单位。考虑一列在 $1/2\le t<1$ 取值为非负光滑紧支体窗的 $C^2$ 曲线 $B_i(t)$，每个 $i$ 的支撑可在一个盒内，盒随 $i$ 改变。假定
$$
 \begin{gathered}
      F_W(B_i(t))\le t,\qquad B_i(t)/t\ \text{逐点非减},\qquad
      B_i''(t)\ge0,\\
      0\le h_i(t)\le B_i'(t),\qquad
      h_i(t)\le L B_i(t),\qquad h_i(t)\le H_i,\\
      \lim_{r\downarrow0}\sup_{i,x}
                  F_W(H_i\mathbf1_{Q_r(x)})=0 .                    \tag{3}
 \end{gathered}
$$
这里 $h_i(t)$ 是连续依赖 $t$ 的非负光滑紧支窗，$H_i$ 是共同有界支撑、共同质量上盖的非负光滑窗。写 $r_{2,i}(t)$ 为 $M_W(B_i(t)+z h_i(t))$ 的第二枚正根，缺根记作无穷大。则
$$
         \boxed{\qquad
            \limsup_{t\uparrow1}\limsup_{i\to\infty}
                   \frac{r_{2,i}(t)}{1-t}\ \ge\ \sqrt{2}.
         \qquad}                                                   \tag{4}
$$

固定 $i$ 及 $1/2<T<1$，沿给出 $W$ 的格列取充分细的格胞化，再取充分大的有限自由盒 $G$，各窗已含相应的磁单位。由 $B_i(t)/t$ 单调及 $F_G(B_i(T))\to F_W(B_i(T))$，全段 $t\le T$ 都可保证 $F_G(B_i(t))\le t+(1-t)/2$。给定 $\eta>0$，以 $H_i$ 为目标用[单流试验 (4)](../walk/ghost.md)和[回原格的局部控制](../walk/escape.md#返回原格时要保留的控制)，照[预算 (5)–(6)](../walk/budget.md#远端双流给出的上界)取两枚有共同密度上界和共同有界支撑的试验窗。在该稿 (5) 左端按事件 $F_D(H_i)\le\eta$ 限制，再除以总量，得到删图的概率律 $\mathbb P$。总量下界 $c_\eta>0$ 与 $i,T$ 无关。选择试验只读 $H_i$，同一份概率律可用于全部 $1/2\le t\le T$。

记 $\mathfrak b_D(t)=\log M_D(B_i(t))-\log M_G(B_i(t))$。由[预算 (6)](../walk/budget.md#远端双流给出的上界)和 Jensen，
$$
          E_{\mathbb P}\mathfrak b_D(t)
                       \le \log\frac1{1-t}+C_\eta .                \tag{5}
$$
此处须更换原稿估计两枚试验窗与整窗二点配对的步骤。对 $B_i(T)$ 用[三点能量 (1)][energy]得 $B_i(T)(Q_r)\lesssim1/g_W(r)$。试验窗附近固定区域用试验密度上盖和 $g_W^2$ 局部可积性。其余二幂层的配对各至多 $C g_W(r)$，按滑动幂可和。固定 $i,T$ 先传格极限，两枚配对可由同一常数上盖，较小 $t$ 则用窗单调。若试验窗依赖格，可用一枚固定光滑非负包络上盖其与整窗的零场二点配对。故即使整窗总质量无共同上界，(5) 的对数系数仍为一。

由[删图多元系数非负 (2)–(3)][delete]，$\mathfrak b_D,\mathfrak b_D'\ge0$，沿曲线的二阶导数至少为沿 $h_i(t)$ 的二阶方向导数，一阶亦然。对每份保留的删图取 $q=2\eta/(1-t)$。在删图上，因 $F_D(B_i(t))\le t+(1-t)/2$ 且 $F_D(h_i(t))\le\eta$，首根次可加性给 (1) 右侧所扣项为零。故对任意 $a>0$、$2\eta<1/a$，
$$
  \mathfrak b_D''(t)+2L\mathfrak b_D'(t)
   \ge \frac{2(1/a-2\eta)^2}{(1-t)^2}
            \mathbf1_{\{r_{2,i,G}(t)<a(1-t)\}},                    \tag{6}
$$
其中 $r_{2,i,G}$ 是格上全图的第二枚方向正根。

在 $[1/2,T]$ 乘 $T-t$ 积分，再取期望。左侧至多为 $E\mathfrak b_D(T)+2L\int_{1/2}^T E\mathfrak b_D(t)\,dt$，故由 (5) 至多为 $\log(1/(1-T))+O_{\eta,L}(1)$。右侧逐个 $t$ 用配分紧开收敛及实根性，凡切线上满足严格小于的点，原格最终也满足。用 Fatou 传回切线，再对 $i$ 用一次 Fatou。若 (4) 不成立，选 $a<\sqrt{2}$ 严格超过其左侧，取 $\eta$ 足够小使 $2(1/a-2\eta)^2>1$。在某一固定 $t_0<1$ 以上，指示的下极限恒为一，而
$$
           \int_{t_0}^T\frac{T-t}{(1-t)^2}\,dt
                 =\log\frac1{1-T}+O_{t_0}(1).
$$
送 $T\uparrow1$ 矛盾，得 (4)。证明只需 (3) 及所引单场估计。全排名比较将在[紧列的谱端](atom.md)中使用。

[transport]: ../../20261211-ising-c4-09/deform/transport.md
[energy]: ../../20261211-ising-c4-09/limit.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
