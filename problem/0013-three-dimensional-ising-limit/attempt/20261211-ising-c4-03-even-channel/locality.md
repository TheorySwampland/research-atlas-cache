# 热浴协方差公式的局部化

这是[整面能量](energy.md)所需的有限维引理。只用下列三项定量假设，不用临界性。取有限站集 $D\subset\mathbb Z^2$ 的正概率表 $\nu$。写
$$
 \begin{gathered}
 p_i=\nu(\eta_i=+\mid\eta_{\ne i}),\qquad
 E_i f=E_\nu[f\mid\eta_{\ne i}],\quad
 D_i f=f(\eta^{i,+})-f(\eta^{i,-}),\\
 L_B=\sum_{i\in B}(I-E_i),\qquad P_t^B=e^{-t L_B},
               \qquad L=L_D,\quad P_t=P_t^D .
 \end{gathered}
$$
$B\subseteq D$。投影 $E_i$ 在所有这些算子中相同。所有范数取实际 $L^2(\nu)$。记 $W_i(l)=D\cap Q_l(i)$。

* 有 $\delta>0$，使 $\delta\le p_i\le1-\delta$。
* 有非负可求和函数 $k$ 在 $\mathbb Z^2$ 上，$|D_i p_j|\le k(j-i)$ 对 $i\ne j$ 成立。可取偶函数。
* 存在 $C_0$ 使 $\nu$ 及任意钉扎后的条件表都满足 $\operatorname{Var}(f)\le C_0\sum_i E|D_i f|^2$，和只取未钉站。

## 结论

对任意 $\varepsilon>0$，可选固定 $T,\ell,m$，使任意上述表及实函数 $u,v$ 有
$$
 \begin{split}
 \left|\operatorname{Cov}_\nu(u,v)
   -\sum_i\int_0^T E_\nu\left[p_i(1-p_i)D_i u\,
                         D_i P_t^{W_i(m)}v\right]dt\right|
   &\le \varepsilon N(u)N(v)+C_T N(u)N_\ell^{(2)}(v),\\
 N(u)^2&=\sum_i E|D_i u|^2,\qquad
 N_\ell^{(2)}(v)^2=\sum_i\sum_{|i-j|>\ell}E|D_iD_j v|^2 .
 \end{split}                                                        \tag{1}
$$
选择顺序为先 $T$，后 $\ell$，再 $m$ 可任意大。$C_T$ 与 $\ell,m,D$ 无关，$\ell$ 可在 $T$ 后任取，$m$ 的门槛随它改变。$P_t^{W_i(m)}$ 只更新固定大小块内的自旋，并不声称它不读外部图样。

## 时间截断

对两个函数，$\langle u,Lv\rangle=\sum_i E[p_i(1-p_i)D_i u D_i v]$。由方差假设和有限能，$L$ 在常数正交补有统一谱隙。故
$$
 \operatorname{Cov}_\nu(u,v)=
 \int_0^T \sum_i E[p_i(1-p_i)D_i u\,D_i P_t v]dt
                                      +O(e^{-cT}N(u)N(v)).
$$
取 $T$ 使尾项系数小于 $\varepsilon/2$。

## 梯度系统

令 $\theta_i$ 翻第 $i$ 站。对 $j\ne i$ 逐表计算，
$$
        D_i E_j f=E_j D_i f+(D_i p_j)(D_j f)\circ\theta_i .
$$
例如 $\eta_i=+$ 时第一项使用 $p_j(\eta^{i,+})$，故误差乘在 $i$ 置负时的 $D_j f$ 上。对 $i=j$ 有 $D_i E_i=0$。令 $\mathcal V=\ell^2(D;L^2(\nu))$，对固定 $B$ 定义
$$
 \begin{split}
  (\mathcal B_B g)_i
    &= -{\bf1}_{i\in B}g_i+
        \sum_{j\in B\setminus\{i\}} (D_i p_j)\,g_j\circ\theta_i ,\\
  S_B(t)&=\exp(t(-L_B+\mathcal B_B)),
 \end{split}
$$
其中 $L_B$ 逐坐标作用。因为 $D_i f$ 不读第 $i$ 站，$E_i D_i f=D_i f$。由有限维微分方程解的唯一性，
$$
      (D_i P_t^B v)_i=S_B(t)(D_j v)_j .                             \tag{2}
$$
各 $L^2$ 间的单项算子范数由矩阵 $K(i,j)={\bf1}_{i=j}+C_\delta k(j-i)$ 上盖，因 $\theta_i$ 改变概率比至多固定倍。按 $P_t^B$ 与 $\mathcal B_B$ 交替的迭代积分式，$S_B(t)_{ij}$ 的范数至多 $(e^{tK})_{ij}$。即便第 $i$ 行各自用不同的 $B_i$，也有
$$
       \left\|\big((S_{B_i}(t)g)_i\big)_i\right\|_{\mathcal V}
                         \le C_T\|g\|_{\mathcal V}\quad(0\le t\le T)
 \tag{3}
$$
由两侧行和列和。级数中阶数超过 $n$ 的余项同理受 $\sum_{j>n}(C T)^j/j!$ 控制。

## 局部初值

置 $g_j=D_j v$，$\widetilde g_j=E_\nu[g_j\mid\eta_{W_j(\ell)}]$。条件方差给
$$
              \|g-\widetilde g\|_{\mathcal V}
                       \le C_0^{1/2} N_\ell^{(2)}(v).              \tag{4}
$$
以下只需对任意 $\widetilde g_j$ 支撑于 $W_j(\ell)$ 证明
$$
 \sup_{0\le t\le T}
    \left\| S_D(t)\widetilde g-
        \big((S_{W_i(m)}(t)\widetilde g)_i\big)_i\right\|_{\mathcal V}
                            =o(1)\|\widetilde g\|_{\mathcal V},     \tag{5}
$$
含义为左侧取极限前的范数与初值范数之比一致趋零，零初值略。这里所有变化中的表只需共同的三项假设。

先给局部函数 $f$ 的近似。$P_t^B$ 是站点速率一的热浴过程。以同一初态、时钟、均匀数，比较它与仅在 $B\cap W_i(l)$ 更新的过程。第 $j$ 站的更新失败概率至多各异位的 $k$ 之和。若 $B$ 包含 $W_i(l)$，对块内的异位概率 $d_j(t)$，从零初值有
$$
 d_j(t)\le\int_0^t\sum_{z\in W_i(l)} k(z-j)d_z(s)\,ds
                 +t\sum_{z\notin W_i(l)}k(z-j).
$$
在最后一项的和中可限于 $D$。迭代，上盖为从 $j$ 出发按卷积权 $k$ 在某一步离开半宽 $l$ 盒的各路径权和，再按步数 $h$ 乘 $T^h/h!$。对每个固定 $h$，$j$ 在固定小盒内时此尾随 $l$ 趋于零，全部步数的上盖可求和。故读固定小盒、上确界至多一的 $f$，在 $0\le t\le T$ 的输出可按上确界任意逼近为 $P_t^{W_i(l)} f$，一致于 $B\supset W_i(l)$。这还不是严格局部。再把所有 $p_j$ 中半宽更大的 $W_i(l')$ 之外坐标填为固定值。每站更新概率改变至多 $\sum_{|z|>l'-l} k(z)$，固定 $l,T$ 时用首次不同更新的概率即可控制误差。对 $p_j$、$D_a p_j$ 自身也有相同的局部逼近。

证明 (5) 时先按 (3) 截到固定阶 $n$，各个从坐标 $i$ 至初值坐标 $j$ 的路径中再截去有一步长过 $L$ 的项。矩阵上盖中用一次 $k$ 的远尾，余项在 $\mathcal V$ 的算子范数随 $L$ 趋零，统一于 $B_i$。现在每行只剩固定多个坐标串，它们都在 $W_i(nL)$ 内，$m>nL$ 时两式中 $\mathcal B$ 的选项相同。每条串从右往左依次作用时间半群、翻号及有界系数乘法。初值的上确界由 $C_{\ell,\delta}\|\widetilde g_j\|_2$ 上盖，因为其有限块的每种图样概率至少 $\delta^{|Q_\ell|}$。按上一段，每个操作后都可把结果按上确界任意逼近为固定大小盒内的函数，且对 $B=D$ 或 $B=W_i(m)$ 使用**同一个**近似，先选所需的有限层盒再选 $m$。沿固定长度的串误差至多任意小常数乘 $\|\widetilde g_j\|_2$。积分、求和后每行及每列涉及的串数统一有界，这证明 (5)。全论证没有使用离散时间全局热浴在每步的收缩率。

由 (2)–(5) 对梯度差作 Cauchy，再与 $N(u)$ 相乘并对 $t$ 积分即为 (1)。
