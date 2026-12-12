# 改权后的终止配对与跳跃型

ising-c4-04，Lacia。用 [全矩阵观测 (1)–(6)](affine.md) 的有限表构造。现在 $X=(\sigma_1,\ldots,\sigma_n)$ 取值于 $\{-1,1\}^n$ 的任一子集 $\Omega$，每个坐标都非恒定。$\pi$ 是 $\Omega$ 上的严格正概率，允许无翻号对称。全过程均不要求后验保持正关联。

## 改权及终止

令 $u_i(t)=C_t(\sigma_i,\sigma_i)=1-m_i(t)^2$，$m_i(t)=E_t\sigma_i$。以
$$
          \left.\frac{d\mathbb Q^i}{d\mathbb P}\right|_{\mathcal F_t}
                 =\frac{e^t u_i(t)}{u_i(0)}                         \tag{1}
$$
改变路径律。$\mathcal F_t$ 是报告滤过。按 [全矩阵 (3)](affine.md)，各有限时刻的路径律相容。在连续路径的典范空间上以整数时间递增延拓，使用原始滤过，不需在无穷时刻有密度。$\mathbb Q^i$ 下任一有限时刻 $u_i(t)>0$，因若到达零将保持零。

对任意 $F:\Omega\to\mathbb R$，记 $p_t^\pm=p_t(\,\cdot\mid\sigma_i=\pm1)$，$E_t^\pm$ 为相应期望。则
$$
  E_t^+ F,\ E_t^- F \quad\text{在 }\mathbb Q^i\text{ 下都是鞅}.          \tag{2}
$$
事实上 $u_i E_t^\pm F=\pm 2 C_t(F\mathbf1_{\sigma_i=\pm1},\sigma_i)$，用 [全矩阵 (3)](affine.md) 及 (1) 即得。

**终止。** 在 $\mathbb Q^i$ 下，几乎必然存在有限时刻，从此 $p_t^+$、$p_t^-$ 各为单个图样的点质量。令相应图样为 $\alpha^+,\alpha^-$，则
$$
           \mathcal L_{\mathbb Q^i}(\alpha^\pm)
                               =\pi(\,\cdot\mid\sigma_i=\pm1).      \tag{3}
$$
对任意另一个固定坐标 $j$，两支在该坐标都已确定所需的时间 $\tau_{ij}$ 有与 $n,\pi$ 无关的上盖
$$
             \mathbb Q^i(\tau_{ij}>t)
                        \le C(1+t)e^{-2(\sqrt2-1)t}.               \tag{4}
$$

为证，令 $a=p_t(\sigma_i=1),\,b=1-a$。取 $m^\pm=E_t^\pm\sigma_j$、$u^\pm=1-(m^\pm)^2$、$c^\pm=C_t^\pm(X,\sigma_j)$。按 (2) 和商的 Itô 公式，在 $\mathbb Q^i$ 下 $m^\pm$ 的二次变差率为
$$
                    q^\pm=(c^\pm)^\top D_t c^\pm .
$$
换测度不改变连续路径二次变差。也可先在 $u_i\ge\epsilon$ 上取商再送 $\epsilon\downarrow0$。将 $\sigma_j$ 减去其在 $1,\sigma_i$ 上的线性回归，所得变量在 $p_t$ 下的方差为 $a u^++b u^-$，因 $\sigma_i$ 二值。该余量在两支上与 $\sigma_j$ 的条件协方差分别为 $u^\pm$。由于 $c^\pm\in\operatorname{ran} C_t$，在 $C_t,D_t$ 配对中用 Cauchy 得
$$
                  q^\pm\ge (u^\pm)^2/(a u^++b u^-).
                                                                    \tag{5}
$$
两支方差都为零时分式置零。令 $\lambda=2(\sqrt2-1)$。由
$$
          \frac{(u^+)^2+(u^-)^2}{\max(u^+,u^-)}
                                \ge \lambda (u^++u^-)
$$
及平方鞅公式，得 $E_{\mathbb Q^i}(u^++u^-)\le2e^{-\lambda t}$。

再用两支的二元熵之和 $H_t=h(m^+)+h(m^-)$，其中 $h(x)$ 是概率 $(1+x)/2$ 的二元熵。因为 $h''(x)=-1/(1-x^2)$，由 (5) 有
$$
        E_{\mathbb Q^i} H_t - E_{\mathbb Q^i} H_T
              \ \ge\ \tfrac12\int_t^T\mathbb Q^i(\tau_{ij}>v)\,dv .
$$
确实在正方差的支上将 $q^\pm/u^\pm$ 相加，所得至少为一，单支方差为零后该支保持常值。可用二元概率分别加 $\epsilon$ 的平滑熵再用单调收敛。由 $h(x)\le C u\log(e/u)$、$u=1-x^2$，以及凹性，$E_{\mathbb Q^i} H_t\le C(1+t)e^{-\lambda t}$。取 $T=t+1$ 即得 (4) 的平移版，改常数后得 (4)。一共只有有限个坐标，故两支均在有限时间内退化。由 (2) 得 (3)。

## 同一无序配对

写 $V=\sum_i u_i(0)>0$，$\mathbb Q=V^{-1}\sum_i u_i(0)\mathbb Q^i$。在 $\mathbb Q$ 下终止后得到一个无序对 $E=\{\alpha,\beta\}$，其中两图样不同。令
$$
        D(E)=\{j:\alpha_j\ne\beta_j\},\qquad d(E)=|D(E)|.
$$
则对每个 $i$，
$$
    \frac{u_i(0)}{V}\,\mathbb Q^i(E=e)
       = \frac{\mathbf1_{i\in D(e)}}{d(e)}\,\mathbb Q(E=e).           \tag{6}
$$
确实，给定截至 $t$ 的路径，混合中选到 $i$ 的条件概率为 $u_i(t)/\sum_j u_j(t)$。终止后，不同两图样的分歧站恰好有同一正方差，其余为零。取极限即得 (6)。这给出不同标记在双方都分歧的无序对上的相容性。

定义无序对权
$$
                   w(e)=\frac{V}{4d(e)}\,\mathbb Q(E=e).
$$
由 (3)、(6)，对每个图样 $\alpha$ 和每个坐标 $i$，
$$
    \sum_{\beta:\,\beta_i\ne\alpha_i} w(\{\alpha,\beta\})
          =\tfrac12\pi(\alpha)(1-\alpha_i E_\pi\sigma_i).            \tag{7}
$$
例如 $\alpha_i=1$ 时右边是 $\pi(\alpha)\pi(\sigma_i=-1)$，因为 $u_i(0)=4\pi(\sigma_i=1)\pi(\sigma_i=-1)$。无须假定在一次跳跃的其它分歧站上也取相同的翻转方向。

## 同时取等的谱隙

对任意实 $F,G$，
$$
 \begin{split}
   \mathcal E(F,G)
       &:=\lim_{t\to\infty} e^t E C_t(F,G)\\
       &=\sum_{e=\{\alpha,\beta\}}w(e)
                 (F(\alpha)-F(\beta))(G(\alpha)-G(\beta)).
 \end{split}                                                        \tag{8}
$$
为证，左边取极限前等于
$$
        V E_{\mathbb Q}
                    \frac{C_t(F,G)}{\sum_j u_j(t)} .
$$
当分母为零时，$p_t$ 已是点质量，原期望中没有贡献。被积函数一致有界。在 $p_t$ 下独立取两个图样，它们不等的概率至多 $\sum_j u_j(t)/2$，而协方差是两份函数之差乘积期望的一半。终止后，分式恰好等于分歧对上的函数之差乘积除以 $4d(E)$。支配收敛即得 (8)。

定义可逆生成元
$$
          \mathscr L F(\alpha)
            =\sum_{\beta\ne\alpha}
             \frac{w(\{\alpha,\beta\})}{\pi(\alpha)}
                                  \big(F(\beta)-F(\alpha)\big) .
$$
其 Dirichlet 型为 (8)，用的是对无序对只求和一次的约定。由 [全矩阵 (3)、(6)](affine.md) 得
$$
 \begin{split}
      -\mathscr L(\sigma_i-E_\pi\sigma_i)&=\sigma_i-E_\pi\sigma_i,\\
      \mathcal E(F,F)-\operatorname{Var}_\pi F
        &=\int_0^\infty e^v E\|F-E_vF-\mathscr P_v F\|_{p_v}^2\,dv\ge0 .
 \end{split}                                                        \tag{9}
$$
$\mathscr P_v$ 为居中线性投影。故谱隙恰为一，等号函数正是全体仿射函数。有限表上非仿射函数在初始时有严格正余量。零场翻号对称时，由 (7) 每一站在任一当前图样上的翻转总速率恰为 $1/2$。

一个可用的矩恒等式是，对中心化线性函数 $S$，
$$
   \sum_{e=\{\alpha,\beta\}} w(e)(S(\alpha)-S(\beta))^4
           =4E_\pi S^4-3\mathcal E(S^2,S^2).                        \tag{10}
$$
这是 $4(a-b)(a^3-b^3)-3(a^2-b^2)^2=(a-b)^4$ 与 $\mathcal E(S,S^3)=E_\pi S^4$ 的直接结果。故左边至多 $E_\pi S^4+3(E_\pi S^2)^2$。本页没有断言它由二点函数单独确定。
