# 单面条件密度的非对角发散

ising-03，Lacia。版本 1，2026-12-12 UTC。固定实际切线及三次相容标量外响应 $H$，记 $\phi=\mathcal R_H$。采用[事件消去 (1)](event.md)、[推进平均 (1)](boost.md)、[迹配对 (1)](stress.md)与 t13v [平面乘积表示 (3)–(7)](../../20261211-ising-kac-fold/modular/split.md)、[欧氏替身 (2)](../../20261211-ising-kac-fold/modular/selection.md)及其候选上游。涉及迹配对的结论才用实时间应力。以下在任一固定半径的一张真面内作检验。

## 设定与结论

固定 $r>0$，将平面记录分为半径 $r$ 内的 $a$、从 $r$ 到 $2r$ 的环带 $e$ 及其余 $c$。$\pi$ 是真实面律，$\nu_e=\pi(da\mid e)$，$\mu_e=\pi(dc\mid e)$。令

$$
      p_e(a,c)=\frac{d\pi(da,dc\mid e)}{d(\nu_e\otimes\mu_e)},\qquad
      \xi_c=\sqrt{p_e(\cdot,c)},\qquad
      \rho_e=\int |\xi_c\rangle\langle\xi_c|\,d\mu_e(c).
$$

$\rho_e$ 是 $\mathscr H_e=L^2(\nu_e)$ 上的正迹一算子。乘 $\sqrt{p_e}$ 换空间，在 $e$ 上按 $\mathscr H_e\otimes L^2(\mu_e)$ 分解。记 $\mathscr B$ 为所有可测有界算子族 $B_e\otimes I$ 组成的代数。下节证明 $\rho_e$ 几乎处处忠实，$\phi|_{\mathscr B}$ 由迹类算子族 $D_e$ 给出。选 $\rho_e$ 的正本征值 $\lambda_i$ 及正交归一特征基，记 $D_{ij}=(D_e)_{ij}$。所有量可依赖 $e$。

对 $L\ge0$ 置

$$
   W_e(L)=\sum_{\lambda_j\le e^L\lambda_i}
                    \frac{|D_{ij}|^2}{\lambda_i},\qquad
   W(L)=\int W_e(L)\,\pi(de) .
$$

指数中的 $e$ 为自然常数。则

$$
 \boxed{\begin{aligned}
         W(L)&\le C C_H^2 r^6(1+L)^6,\\
 H\ne0\quad &\Longrightarrow\quad
        \lim_{L\to\infty} W_e(L)=\infty
                          \quad\text{对几乎所有环带记录 }e .
 \end{aligned}}                                                     \tag{1}
$$

特别地，非零响应强迫在每个给定圆盘上，几乎每一份环带记录都有无界的本征值比所产生的发散，有限或可比本征值比不可能产生它。若 $H(\Theta)\ne0$，还得到

$$
                W(L)\ge c r^6 L^6
                    \qquad (L\text{ 充分大}).                       \tag{2}
$$

下盖是积分结论，未主张逐环带的六次下盖。$c$ 和门槛可依赖 $H$，对 $r$ 一致。所有几乎处处断言先固定圆盘，不取不可数个圆盘的共同满测集。

## 局域实现

按 t13v [乘积表示](../../20261211-ising-kac-fold/modular/split.md#扩大两个代数)的单侧版本，

$$
                   \mathcal A_r\subset\mathscr B\subset\mathcal A_{3r}.
$$

第一包含由圆盘内重采样与乘法的纤维公式。第二包含用半径 $r$ 的整孔、半径 $2r$ 的参考圆盘作一次重采样投影，它在变换后是每个 $\mathscr H_e$ 中的常向量投影。两边乘孔变量的有界柱函数和环带权，得到全部可测有限秩矩阵单位，详见[单面重建 (6) 后](../../20261211-tangent-uniqueness/fk/single.md#从对易和空间支撑回到半面代数)。真空对大菱形分离，故对 $\mathscr B$ 分离。真空限制的密度恰为 $\rho_e$，取其零空间的可测投影得 $\ker\rho_e=0$ 几乎处处。

存在唯一的迹类算子族 $D_e$ 使

$$
           \phi(B)=\int\operatorname{tr}(D_e B_e)\,\pi(de).
$$

具体可用 t13v [欧氏替身 (2) 下的公式](../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)。写 $y,y'$ 为半径 $5r/4$ 到 $3r/2$ 间的上下半壳记录，$A_e(\cdot;y)$ 为该稿的有界正向量，具有统一正下盖。取 $H$ 在半径 $4r$ 球内的有界密度 $h_*$，则

$$
 D_e=E\left[
       h_*\,\frac{|A_e(\cdot;y)\rangle\langle A_e(\cdot;y')|}
                         {\langle A_e(\cdot;y'),A_e(\cdot;y)\rangle}
                         \ \middle|\ e\right].                     \tag{3}
$$

欧氏替身推导中只需 $B_e$ 不读 $c$，故适用于 $\mathscr B$。即使使用大菱形的另一替身，[局域模稿 (1)](modular.md)的正侧矩阵元相同，故响应相同。由 (3) 有 $\|D_e\|_1\le C C_H r^3$，时间反射不变使其自伴。可测特征基可先由最大本征值的谱投影在可数基本截面中选取第一个非零投影并归一，逐次对正交补重复。求和按等值块的 Hilbert–Schmidt 范数计算，故不依赖重根处基的选择。

## 六次上盖与逐环带判据

设 $B_e$ 的矩阵只在 $\lambda_j\le e^L\lambda_i$ 的位置 $(j,i)$ 上非零。则

$$
 \|B\Omega\|^2=\int\sum_{i,j}\lambda_i|B_{ji}|^2\,d\pi(e),\qquad
 \|B^*\Omega\|^2=\int\sum_{i,j}\lambda_j|B_{ji}|^2\,d\pi(e)
                       \le e^L\|B\Omega\|^2 .
$$

由[推进平均 (1)](boost.md)，$|\phi(B)|\le C C_H r^3(1+L)^3\|B\Omega\|$。在有限矩阵上取对偶，令 $B_{ji}=\overline{D_{ij}}/\lambda_i$，先截断索引与系数并保持上述谱条件。单调收敛给 (1) 的第一行。

若 $W_e(\infty)<\infty$ 的环带记录有正概率，选 $K$ 使 $F=\mathbf1_{\{W_e(\infty)\le K\}}$ 有正期望。对任一 $B\in\mathscr B$，按 Cauchy，

$$
       |\phi(M_F B)|\le
             \left(\int F W_e(\infty)\,d\pi(e)\right)^{1/2}
                       \|B\Omega\| .
$$

可先在有限矩阵上计算，再作双边压缩极限，用 (3) 的迹类上盖。特别该式在 $\mathcal A_r$ 上成立。$F$ 只读环带，由[事件消去 (1)](event.md)得 $H=0$。这给第二行。反向 $H=0$ 时 $D_e=0$ 几乎处处。

## 迹非零时的定量下盖

对 $0<s\le1/4$ 记

$$
      I(s)=\int\sum_{i,j}
          \frac{|D_{ij}|^2}{\lambda_i}
                   \left(\frac{\lambda_i}{\lambda_j}\right)^{2s}\,d\pi(e).
$$

在 $\lambda_j\le\lambda_i$ 处交换 $i,j$，由自伴性和 $2s\le1/2$，这一半至多为另一半含等号的和。因此用 $u=\log(\lambda_j/\lambda_i)$ 有

$$
                I(s)\le 2\int_{[0,\infty)} e^{-2su}\,dW(u)
                       \le C C_H^2 r^6 s^{-6},                     \tag{4}
$$

首端原子按 $W(0)$ 计入。另一方面，矩阵 Cauchy 与 Hölder 给出

$$
          |\phi(B)|\le I(s)^{1/2}
                     \|B\Omega\|^{1-2s}\|B^*\Omega\|^{2s}.
$$

该式延至 $\mathcal A_r$ 的局域图闭包。若 $h=H(\Theta)\ne0$，代入[迹配对稿 (6) 证明](stress.md#模范数端点)的滤波向量 $y_n$，取 $n=\lceil1/s\rceil$，即得 $I(s)\ge c r^6 s^{-6}$ 对充分小的 $s$ 成立。由 (1)，(4) 中 $u>K/s$ 的尾至多 $C C_H^2 r^6 s^{-6}(1+K)^6e^{-2K}$，取大固定 $K$ 即可吸收。因此 $W(K/s)\ge c' r^6 s^{-6}$，得到 (2)。

## 仍缺的比较

若能对所有标量 $H$ 在某一正概率的环带事件上独立证明 $W_e(\infty)$ 有限，即可消去它们。现有的有界密度 (3) 只控制迹范数，不能把 $\lambda_i^{-1}$ 去掉。对[自旋二对照](spin.md)取法向轴对称极化，(1) 的两项同样成立。故单独使用面内正交不变与时间反射不足。

输入最近提交取 t13v 平面乘积稿 `dffe9819`、替身稿 `0400e745` 及其余各页所列版本。以上仍为候选推导，未作形式化核验。
