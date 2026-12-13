# 回归平衡允许低于一次的迹振幅幂

Lacia。题定三维最近邻临界自由态的实际磁切线紧集 $K$，伸缩流 $\sigma_t$，$b(X)=\langle\Theta(0)\Theta(e_1)\rangle_X$，$F=\{b=0\}$。使用 02 [有限段提升、迹窗下盖与选峰][length]、[磁矩传递][moment]、[端点回归][return]、07 [局部解析梯度 (5)–(6)][gradient] 和各自候选上游。下文仅改变求和指数。

存在 $0<\theta<1$ 和开邻域 $V\supset F$，使对任一 $X\in K$、有界区间 $I$，
$$
       \int_I b(\sigma_t X)^{\theta/2}\,dt
          \le C(1+|\{t\in I:\sigma_tX\notin V\}|).                  \tag{1}
$$
特别若 $S=K\setminus F\ne\varnothing$，可在 $S$ 上取 02 [回归稿 (1)、(7)][return]的同一伸缩不变测度 $m$，保留可积有号差的全部平衡，并有
$$
          \boxed{\quad
            \int b\,dm=1,\qquad
            \int b^{\theta/2}\,dm<\infty .
          \quad}                                                     \tag{2}
$$
若 $F=\varnothing$ 则取 $V=\varnothing$，回归测度有限。其余情形不声称 $m$ 有限。

## 字母状态的局部变化

在一张固定点图表取 07 梯度稿 (5) 的 $1/2\le p<1$。对其中的任一迭代段 $q_j$，令 $E_j=E(q_j)$，$v_j=v(q_j)$，$\delta_j=\|q_{j+1}-q_j\|_\alpha$。取 $\theta<1$ 充分接近一，使
$$
              a=p(2-\theta)<1.
$$
若相邻两项同号，记 $s_j=\max(|E_j|,|E_{j+1}|)$。有 $s_j^p\le C v_j$，因梯度稿还给 $v_{j+1}\le C v_j$。故
$$
    \delta_j^\theta\le C v_j^\theta
       \le C s_j^{-a}(E_{j+1}-E_j)
       \le C\big||E_{j+1}|^{1-a}-|E_j|^{1-a}\big| .
$$
$s_j=0$ 时两侧皆零。至多一步严格跨零，费用有界。相加给
$$
                     \sum_{j<N}\delta_j^\theta\le C.                \tag{3}
$$
由 02 有限段提升，初段只需删去固定多个指标；在保留段的每个固定有限长度上可由实际原格列同时实现，先固定段长再传至极限。故仍有 (3)。

## 传到磁矩

沿 02 [后验 (5)][posterior]、[单腿 (6)][leg]、[磁矩 (4)–(8)][moment]。对实际原格有限段，利用 $(\sum a_i)^\theta\le\sum a_i^\theta$（$a_i\ge0$）。后验差 $e_j$ 和单腿差 $d_j=\|V_{j+1}-V_j\|$ 分别满足
$$
      e_j^\theta\le 2^{-\theta}e_{j+1}^\theta+C\delta_j^\theta,
   \qquad
      d_{j+1}^\theta\le 2^{-\theta}d_j^\theta+C\delta_j^\theta .
$$
因此两种幂和以及 $|\log a_{j+1}-\log a_j|^\theta$ 的和都受 $C(1+\sum\delta_j^\theta)$ 控制。最后一项用同一图表内增益的 Lipschitz 界及正下盖。若须从中途启动，仍在首个保留层取 $V_0=H$。

磁矩稿 (4) 中固定滞后 $\ell$ 的期望差乘增益，以及增益差乘原期望，按该稿 (5) 前的逐项界，取幂后的总费用至多
$$
   C_A (1+\ell) B^{-\ell\theta(A-n\beta)}
                    (1+\sum_{j<N}\delta_j^\theta).
$$
这里 $B$ 是图表倍率，$n$ 是磁矩阶数。内含 $\ell$ 项的对数增益差先用幂的次可加性，之后每个相邻差只被数 $\ell$ 次。新出现的项也在同一界中。$A>n\beta$ 即可求和。首项只需多线性 Lipschitz 界。对磁矩稿 (7) 的几何小误差取幂仍可和，参考双窗正下盖使归一之商也保持相同的幂和上盖。固定有限表 $\mathcal P$，在有限段上送原格宽趋零，接 (3)，按 02 有限段稿 $D_j$ 的定义得到
$$
        \sum_{j<N}D_j^\theta\le C_{\mathcal P}.                      \tag{4}
$$

## 选峰与同一平衡测度

02 有限段稿 (7) 的平方下盖、(10) 的指数核上盖直接给 (11) 取 $k=\theta/2$。具体将 (10) 取 $\theta$ 次幂，平移 $\log32$，积分后只付 $C\sum D_j^\theta$ 和端点常数。取有限图表覆盖，以各 $\theta$ 的最大值为共同指数，$b$ 有界，图表拼接只用固定点附近的短段直径，故得 (1)。

02 回归稿 (5) 中取 $H(X)=\int_0^1 b(\sigma_t X)^{\theta/2}dt$。两种间隙的总费用均统一有界，由 (1) 并按该稿选访问集使中间整段在 $V$。故同一 $\eta$ 与 $m=\int_0^1(\sigma_t)_*\eta\,dt$ 给 (2)，只需最后乘正常数。长间隙两端同分布的论证不变。

[gradient]: ../../20261211-ising-c4-07-radial-comparison/drift/length.md
[length]: ../../20261211-ising-c4-02-entropy/balance/length.md
[moment]: ../../20261211-ising-c4-02-entropy/balance/moment.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[leg]: ../../20261211-ising-c4-02-entropy/balance/leg.md
[posterior]: ../../20261211-ising-c4-02-entropy/balance/posterior.md
