# 随机逐站移角给出的根命中平方根指数尾

Lacia，ising-max-09。有限图候选。本稿只用[双流删根 (2)][del]（e0a8b8ce）、01 [导数中转 (3)–(4)][inc]（545845c2）的代数和一枚自旋的二值性。对真实命中单独估计时给出比[有号矩 (1)](signed.md)（4e071c24）更好的阶数，保留任意实角和远端移心。所用离散试验只为证明上盖，不要求在原格运行任何模拟。

## 陈述

取有限连通零场铁磁图，实角 $v$ 只需 $M(v)=E_0 e^{\mathrm i\sigma(v)}\ne0$，不要求非负或在首根前。记 $q_i=-D_i\log|M|$，$\Gamma_{ij}=D_jq_i$。取非零非负表 $a,b,\mu$，$\Gamma_{ab}>0$。双流带端根 $K$ 的概率与质量记为
$$
     \Pr_*(K)=\phi_K(v)^2/\Gamma_{ab}(v),\qquad
     \phi_K(v)=c_K M_{G-K}(v)/M(v).
$$
$c_K^2$ 为零场带端权，含 $a,b$ 端点求和。可保留端点在记录里。各图配分用各自零场归一。以 $S_0=\operatorname{supp}\mu$ 记
$$
  X(K)=\sum_{i\in K}\mu_i,\qquad
  L=\sup_{i\in S_0}\Gamma_{i\mu},\quad
  P=\sup_{i\in S_0}\Gamma_{ai},\quad B=P\Gamma_{\mu b}/\Gamma_{ab}.
$$
存在绝对常数 $c,C>0$ 使
$$
  \boxed{\qquad E_* X\,\exp(c\sqrt{X/L})\le C B .\qquad}           \tag{1}
$$
因而整数 $m\ge1$ 时，$E_*X^m\le C_1^m(m!)^2 BL^{m-1}$。也可交换 $a,b$。对含端点 $a$ 是单站的情形，有号矩稿的[移心 (7)–(8)](signed.md#保留同一根律的移心)可直接给任意实数 $\lambda$ 下的同一根律上盖，右侧用 $B_\lambda$，平方根内用 $L_\lambda$。所有概率均为起始角的概率。真实命中不包含删图虚磁化损失的平方。

## 一次移角

在整段证明中 $v,q,\Gamma,\phi_K$ 也表示更新后的量。只要母图配分非零，就有
$$
  \Gamma_{ij}\ge0,\qquad
  |D_k\Gamma_{ij}|^2\le4\Gamma_{ij}\Gamma_{ik}\Gamma_{kj}.         \tag{2}
$$
后式中 $i,j$ 可为非负表。第一式用 $\sum_K\phi_K^2$，第二式也可从下一行的二次式对任意实 $\delta$ 非负直接得到，故不需假设余图分母非零。

只在站 $k$ 加角 $\theta$，选择支使
$$
     \delta=\frac{\sin\theta}{\cos\theta-q_k\sin\theta},\qquad
     \cos\theta-q_k\sin\theta>0.
$$
这对每个实 $\delta$ 都可行，分母为 $[(1+q_k\delta)^2+\delta^2]^{-1/2}$。由 $M(v+\theta e_k)=M(v)(\cos\theta-q_k\sin\theta)$，对 $v$ 微分时先固定 $\theta$，得
$$
  \Gamma_{ij}^+=\Gamma_{ij}+\delta D_k\Gamma_{ij}
                                      +\delta^2\Gamma_{ik}\Gamma_{kj}.
                                                                    \tag{3}
$$
令 $\delta$ 等概率取 $\epsilon,-\epsilon$，并写 $E_k$ 为这次平均。若 $k\notin K$，$\phi_K^+$ 是关于 $\delta$ 的一次多项式，故 $E_k\phi_K^+=\phi_K$。若 $k\in K$，余图配分不变，
$$
 E_k\phi_K^+=m_k\phi_K,\qquad
 m_k=\tfrac12\sum_{\pm}\sqrt{(1\pm q_k\epsilon)^2+\epsilon^2}.
$$
当 $\epsilon\le1$ 且 $|q_k|\epsilon\le1/2$ 时，$m_k\ge1+\epsilon^2/4$，只需把每一项减去 $1\pm q_k\epsilon$ 再有理化。这是**有号平方根**的期望，不能用事后取绝对值替换。

## 仅停用行和过大的站

先设 $P>0$。写 $m_0=\sum_i\mu_i$，$T=\eta/L$，$\eta>0$ 是充分小的绝对常数，$n$ 为充分大的整数。取
$$
     h=T/n,\qquad \epsilon^2=m_0 h .
$$
每步按 $\mu/m_0$ 抽取站 $k$，若已停用则什么也不做，否则作上节的随机移角。当前活动站集为 $S\subseteq S_0$，只允许缩小。每次更新前在 $S$ 上维持
$$
       R_i=\sum_{j\in S}\mu_j\Gamma_{ij}\le2L,\qquad
       p_i=\Gamma_{ai}\le2P .
$$
更新后先以同一 $S$ 计算 $\widetilde R_i,\widetilde p_i$，将超出对应门槛的站全部永久停用。其余站的行和因 (2) 只会更小。设 $\mu_{\min}$ 为最小正权。活动站有 $(1+q_k^2)\mu_k\le2L$，故 $n$ 够大保证上节的小步条件，全程母图配分非零。

对每个固定 $i\in S_0$ 和 $0<s\le T$，有
$$
     \limsup_{n\to\infty}\Pr(i\text{ 在前 }\lfloor s/h\rfloor
            \text{ 步内停用})\le 2\exp[-c_0/(L s)].                 \tag{4}
$$
此处概率只读移角试验。证明时按活动期看 $\widetilde R_i-R_i$ 除以 $L$ 或 $\widetilde p_i-p_i$ 除以 $P$，在停用后记增量为零。各增量的条件均值介于零和 $4Lh$ 之间。确实第一份未归一均值为 $h\sum_{k\in S}\mu_k\Gamma_{ik}R_k$，第二份为 $h\sum_{k\in S}\mu_k\Gamma_{ik}p_k$。条件二阶矩皆至多 $C L h$。例如第一份线性项由 (2) 在平方后得到
$$
     4h R_i\sum_{k\in S}\mu_k \Gamma_{ik} R_k\le C L^3 h ,
$$
第二份把 $R_i,R_k$ 换成 $p_i,p_k$ 即可。归一后二次项的单步绝对值至多 $C\epsilon^2 L/\mu_{\min}=o_n(1)$，故二次项的二阶矩也满足要求；线性项用 (2) 同样有确定的 $o_n(1)$ 步长上盖。

若站 $i$ 在此前停用，至少有一份增量的前缀和超过一，因为每次缩小 $S$ 只会压低 $R_i$。扣掉可预测均值至多 $4\eta$，取 $\eta\le1/8$。对归一居中增量 $Z$，任何固定 $\lambda>0$ 且 $n$ 充分大时有 $E[e^{\lambda Z}\mid\text{历史}]\le e^{C\lambda^2 Lh}$，直接用 $|\lambda Z|\le1$ 的二阶展开。将指数乘每步 $e^{-C\lambda^2 L h}$，停在居中前缀首次超过 $1/2$ 或给定末步，得概率上盖 $e^{-\lambda/2+C\lambda^2 Ls}$。用 $\lambda=c'/(Ls)$ 并合计两份即证 (4)。不在 $i$ 上作全表并界。

## 根平方总量

记 $\mathbf E$ 为移角试验的期望。由 (3)，在 $S$ 仍用原权 $\mu$ 时，$\Gamma_{ab}$ 的条件均值增量至多 $2P h\sum_{k\in S}\mu_k\Gamma_{kb}$。后一个和（不含 $2Ph$）下一步的条件均值至多为自身乘 $1+2Lh$，因为更新前的 $R_k\le2L$，并且更新后允许再停用若干站。因此
$$
  \sum_K\big[\mathbf E\phi_K(v_n)^2-\phi_K(v_0)^2\big]
      =\mathbf E\Gamma_{ab}(v_n)-\Gamma_{ab}(v_0)
      \le 2P T e^{2LT}\Gamma_{\mu b}(v_0).
                                                                    \tag{5}
$$
下标是步数。若 $P=0$，可先在 $a$ 增加任意严格正的小表，在最终不等式中连同权重一起取极限。

## 每份指定记录的下盖

固定 $K$，令 $X_S=\sum_{k\in K\cap S}\mu_k$，$x=X(K)/L$。给定每一步之前的历史，$\phi_K$ 的条件均值乘数
$$
    b_K=1+\sum_{k\in K\cap S}\frac{\mu_k}{m_0}(m_k-1)
                                   \ge 1+h X_S/4 .
$$
令 $D_K$ 为到末步的这些乘数之积。按每步除掉该乘数得到鞅，故
$$
      \phi_K(v_0)^2\le
           \mathbf E[D_K^{-2}]\ \mathbf E[\phi_K(v_n)^2].           \tag{6}
$$
尤其每份在 (5) 的差额都非负。对 $x>0$，取 $s=T/\max(1,\sqrt{x})$。若到 $\lfloor s/h\rfloor$ 时 $X_S<X(K)/2$，按 (4) 对 $K$ 中各站按 $\mu_i$ 求和再用 Markov，上极限概率至多 $4e^{-c_0/(Ls)}$。另一事件上到该步的所有 $X_S$ 均至少为 $X(K)/2$，故 $D_K^{-2}$ 的上极限至多为 $e^{-sX(K)/4}$。

当 $0<x\le1$ 时这给 $\limsup\mathbf E D_K^{-2}\le1-c_1 x$，因好事件的概率至少为一半。当 $x\ge1$ 时得到
$$
    \limsup\mathbf E D_K^{-2}
       \le e^{-\eta\sqrt x/4}+4e^{-c_0\sqrt x/\eta}
       \le e^{-\eta\sqrt x/8}
$$
只须预先取 $\eta$ 足够小。由 (6)，(5) 中每份差额的下极限至少为 $c_2 x e^{c_3\sqrt x}\phi_K(v_0)^2$，小 $x$ 和大 $x$ 分别减去一即可。$x=0$ 时取零。有限图可将同一带端点集及整根站集的质量合并，故可在有限和中使用。代回 (5)，两侧乘 $L/\Gamma_{ab}(v_0)$，得 (1)。

在题定原格对任一固定试验先取自由耗尽，再送远标，保留 (1) 的上极限即可，同[有号稿 (7)–(8)](signed.md#保留同一根律的移心)。全程没有为每个 $K$ 重新选择移角过程，只在 (6) 后用该记录自己的时间。仍未把 $L$ 或 $L_\lambda$ 统一改成零场行和，因而未排除[盒列 (2)](../projection/column.md)的反测情形。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[inc]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
