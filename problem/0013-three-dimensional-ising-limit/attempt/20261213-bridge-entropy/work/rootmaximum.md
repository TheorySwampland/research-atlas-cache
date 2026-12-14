# 任意起始尺度上的尾累计极值等于实际遍历分量的最大迹强度比

## 1　控制哪些运动

采用[总量稿](rootbalance.md)和[停时稿](rootclock.md)的候选输入。原格每个起点 $a\ge1$ 定义
$$
   Z^{(a)}=\sum_{j\ge a}Q_j,\qquad
   T_a(u)=e^{2u} E_\pi[w_a^2 1_{\{|Z^{(a)}|>e^u w_a\}}].
$$
这里不将 $w_a^2\pi$ 除以其总质量。右边只读题定原格。设 $\mathscr E$ 是全部实际切线集上连续伸缩的遍历概率集合。沿用上稿 $A_\theta,\Delta_\theta=2-D_\theta(2)$。有
$$
 \boxed{\quad
 \lim_{U\to\infty}\sup_{a\ge1}\frac1U\int_0^U T_a(u)\,du
        =\max_{\theta\in\mathscr E}\frac{A_\theta}{\Delta_\theta}.
 \quad}                                                            \tag{1}
$$
因此左边为零恰好排除**每个移动遍历分量**，包括从原点作长时间平均时从未出现的分量。左边不要求固定起点达到上确界，也没有假设唯一遍历。排除所有移动遍历分量仍可能余下只在稀疏时间运动的切线集。

## 2　从停时中撤去起点之前的所有时间

记 $K=e^u$，
$$
  \tau=\inf\{j\ge a:w_j>K w_a\},\quad
  D_a(n)=E_\pi\left(\sum_{a\le j<n}Q_j\right)^2,\quad
  u_{a,n}=\mu_n-\mu_a .
$$
有统一的 $\sup_{a,u\ge0,\,a\ge1} T_a(u)<\infty$，且
$$
 \begin{split}
 E_\pi\min((Z^{(a)})^2,e^{2u}w_a^2)&=E_\nu D_a(\tau)+O(1),\\
 E_\pi\min((Z^{(a)})^2,e^{2u_{a,n}}w_a^2)
           &=D(n)-D(a)+O(1+\sqrt{n-a}).                            \tag{2}
 \end{split}
$$
逐项说明[停时稿](rootclock.md)中需要的一致性。给定 $\mathcal F_a$，在 $\pi$ 下用 $w_j/w_a$ 代替 $w_j$。单站 (7) 从每一后续停时继续成立，上端首次过线概率也有一致 $C K^{-2}$ 上盖。具体地按 $\mathcal F_a$ 固定后，用 (14) 在末档的条件二次矩下盖控制此前任意一次过线，再送末档至无穷。低档访问数和停前四次矩证明不变，外侧乘 $w_a^2$ 后积分只付 $E w_a^2\lesssim1$。停后换测度仍用原 $\nu$，因为被展开的量已经是原 $Q_iQ_j$。事件 $\{\tau=l\}$ 属于 $\mathcal F_l$，(3) 的相对精度仍可用。对于 $i<l\le j$ 的估计，用 $\nu$ 下给定 $\mathcal F_a$ 后 $\log(w_i/w_a)$ 的单位段访问数均值有界，直接来自[内圈 (8)](rootspread.md)。这证第一式。

在 $\nu$ 下，$\log(w_n/w_a)$ 关于其均值有尾上盖 $C\exp[-c s^2/(n-a)]$，$n>a$。事实上给定 $\mathcal F_a$ 的条件均值与无条件均值相差有界，由[内圈第 5 节](rootspread.md)的后段分解，前段 $\log w_a$ 已精确减掉。其余 $n-a$ 项是同一组有界鞅差。故停时稿第 4 节的过线误差至多 $C(1+\sqrt{n-a})$。$D_a$ 相邻增量有界，并且
$$
                  D_a(n)=D(n)-D(a)+O(1)
$$
由跨过起点的两档交叉矩绝对值几何可和。证得第二式。

## 3　任意长区间的两个极限

令 $n-a\to\infty$，$L=(n-a)\log 2$，取子列使
$$
    L^{-1}\int_{a\log 2}^{n\log 2}\delta_{X_{\exp t}}\,dt
                       \Longrightarrow\lambda .
$$
有
$$
         \frac{2u_{a,n}}{L}\to\Delta_\lambda,\qquad
         \frac{D(n)-D(a)}L\to A_\lambda .                          \tag{3}
$$
第二式由[总量稿第 3 节](rootbalance.md)原证明。第一式将上稿的 $C_m$ 换成
$V=2^{3(n-a)/2}b(2^a,2^n)$，从 $a\log2$ 起切段。相同偏移平均给同一个 (4) 的压强极限，导数给 $V^2\pi/E V^2$ 下的 $\log V$ 均值。

说明此均值与 $u_{a,n}$ 的差至多 $C(1+\sqrt{n-a})$。逐图样 $w_n/w_a\asymp V$，$V$ 又可换成只读 $K_0 2^a$ 至 $2^n/K_0$ 环的可比量 $V_0$，$K_0$ 固定充分大，由内圈稿 (3) 的两端切割。在这片上的 $\nu$ 密度与 $V_0^2/E_\pi V_0^2$ 可比。确实先在 $\mathcal F_n$ 用 $w_n^2\asymp w_a^2 V_0^2$，再用分离赔率及 $E w_a^2\asymp1$。在 $V^2\pi/E V^2$ 下同样可比。而 $\log V$ 在后一律下方差至多 $C(n-a)$，由[正振幅 (4)](rootpositive.md)。替换成 $\log V_0$ 只差常数，用 Cauchy 即得所称的均值误差。这证明 (3)，所取 $a$ 可以远大于 $n-a$ 的任意固定次幂。

由 (2)–(3)，沿这列有
$$
             \frac1{u_{a,n}}\int_0^{u_{a,n}} T_a(u)\,du
                         \longrightarrow A_\lambda/\Delta_\lambda. \tag{4}
$$
负半轴的损失仍为 $O(1)$。给任意 $a,U$，可取 $n$ 使 $u_{a,n}=U+O(1)$，且 $n-a\asymp U$，只需 $U$ 足够大。由统一有界性，(4) 对这种替换不变。

## 4　极值的上限与下限

取任意 $U$ 发散列，选择逼近上确界的起点，再取上节的 $n$ 和经验极限。由 (4)，所得比值为遍历分量各自比值以 $\Delta_\theta$ 作权的平均，至多为右侧上确界。

反向固定任意 $\theta\in\mathscr E$，取前向时间平均趋于 $\theta$ 的一枚实际切线。给定任意发散列 $U$，取整数长度 $n-a$ 使 $(n-a)\log 2=2U/\Delta_\theta+O(1)$。对每个长度，用实现该切线的原格尺度列，把这段有限时间的轨道平均逼近到误差趋零，按可数稠密连续测试取对角线。实对数起点移至最近的 $a\log2$ 只改变两端定长部分。于是经验极限就是 $\theta$，(3) 给出 $u_{a,n}/U\to1$，用 $T_a$ 的上盖即可在 (4) 中换回 $U$。这给下限。

最后对逼近上确界的一列取上限证明中的经验极限。已经证明上下限相等，故该极限的遍历分解中几乎每个比值都达到上确界，证明右侧确实是最大值。由[总量稿](rootbalance.md)中的正性，(1) 随即给出所述零值判别。

本稿没有把 $T_a$ 当作各自单调的函数。控制方向的是长段上共同的平方累计及正的持续时间因子。若要用于 C，仍需另补一个原模型估计及处理无移动遍历分量的情形。
