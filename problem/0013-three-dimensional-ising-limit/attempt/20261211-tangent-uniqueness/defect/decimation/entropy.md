# 用梯度的相对熵控制前缀损失

沿用[前缀稿](prefix.md)的记号。在同一层的有限集 $S$ 上再记
$$
     K=\|(G(i,j))_{i,j\in S}\|_{\rm op}\le1+B,\qquad
     h_i=E\!\left[\frac{\Delta_i H}{D_i}
                        \log\frac{\Delta_i H}{D_i}\right] .
$$
$H$ 递增，$D_i=E\Delta_iH$。始终略去 $D_i=0$ 的项，定义 $0\log0=0$。可先在额外独立资料上对 $H$ 取均值，再计算 $h_i$。

**单层估计。** 在[任意实场赔率比较](../../box/posterior.md)和 t13v 的[远端三阶界 (3)](../../../20261211-ising-kac-fold/derivative.md)下，
$$
 \boxed{\quad
   \ell(H)\ \ge\ c\sum_i
            \frac{D_i}{1+b_i+\sqrt{b_i K h_i}} .
 \quad}                                                           \tag{1}
$$
分母中只有其余站的二点和及算子范数。若 $\Delta_i H\le L_i$，可以用 $\log(L_i/D_i)$ 代替 $h_i$。尤其若 $B$、平均梯度熵 $\bar h=\sum_iD_i h_i/\sum_iD_i$ 均有一固定上盖，则 $\ell(H)\gtrsim\sum_iD_i$。这一情形允许[前缀稿 (1)](prefix.md)下盖中的 $V_i$ 任意大。

## 新给一站的损失

固定 $i$，给定图样 $\sigma_A$，其中 $A\subset S\setminus\{i\}$。写
$$
    r_i(A)=\lim_{|y|\to\infty}
       \frac{\operatorname{Cov}(\sigma_i,\sigma_y\mid \sigma_A)}{G(0,y)} .
$$
这里保留图样值的依赖。由[有号投影](../../higher/signed.md)极限存在，$0\le r_i(A)\le1$，且 $r_i(\varnothing)=1$。对 $j\in S\setminus(A\cup\{i\})$，在该图样后再给出 $j$。令 $\delta_j$ 是 $r_i(A\cup\{j\})$ 在两号时的半差，$P$ 表原格律。则
$$
 \begin{aligned}
 0\ \le\ r_i(A)-E_P[r_i(A\cup\{j\})\mid\sigma_A]&\le G(i,j),\\
                         |\delta_j|&\le C\sqrt{G(i,j)} .           \tag{2}
 \end{aligned}
$$
第一式由全协方差和[前缀稿 (2)](prefix.md)之前的二值半差上盖即得。第二式须允许过去的图样取极不利的符号。设在当前条件律下 $m_j=E\sigma_j$，$a_{ij},a_{yj}$ 仍为 $j$ 对两站的条件半差。则
$$
 \delta_j=\lim_{|y|\to\infty}
  \frac{\kappa_3(\sigma_i,\sigma_y,\sigma_j)/(1-m_j^2)
                             +2m_j a_{ij}a_{yj}}{G(0,y)} .
$$
将三项各自中心化，给定 $j$ 后两站中心化均值分别为 $a_{ij}(\sigma_j-m_j)$ 和 $a_{yj}(\sigma_j-m_j)$，再用 $E(\sigma_j-m_j)^3=-2m_j(1-m_j^2)$ 即可核算。分母 $1-m_j^2$ 有有限能量下盖。第二项的极限绝对值至多 $2G(i,j)$，三阶项由所引 t13v (3) 支付。该处允许固定有限的任意实场，硬钉可在固定 $A$ 上取极限，因为原格远端泛函在每张固定有限表上是有限和。

## 改变前缀的概率律

任取 $Q\ll P$ 在 $\sigma_{S\setminus\{i\}}$ 上的概率律，写 $h=D(Q\Vert P)$，这里 $P$ 取同一边际。记偏差
$$
     u_j(A)=E_Q[\sigma_j\mid\sigma_A]-E_P[\sigma_j\mid\sigma_A].
$$
对 $Q$ 下有正概率的图样，
$$
  \sum_{j\notin A\cup\{i\}} u_j(A)^2
    \le 2K\, D\big(Q(\cdot\mid\sigma_A)\Vert P(\cdot\mid\sigma_A)\big) .
                                                                    \tag{3}
$$
确实，在原条件律上再加任意实场，各协方差逐项非负且至多为完整图的 $G$。所以任意实向量 $v$ 的线性和方差至多为 $|v|^\mathsf{T}G|v|\le K\|v\|_2^2$。沿实直线积分两次给中心化对数矩母函数上盖 $K\|v\|_2^2/2$。熵变分再优化 $v$ 即得 (3)。对固定 $A$ 取 $E_Q$，由链式法则右端至多 $2Kh$。

令 $A(t)$ 是参数 $t$ 在 $S\setminus\{i\}$ 上的独立抽取，与 $Q$ 无关。记
$$
                         R_i(t)=E_{A(t)}E_Q r_i(A(t)).
$$
对 $t<1$，逐个改变一枚入选指标。每个差分取遍不含该指标的其余前缀，等价于在 $A(t)$ 的未入选站上求和再除以 $1-t$。由 (2)，新给出 $j$ 时在 $Q$ 下的预期损失多出至多 $C\sqrt{G(i,j)}|u_j(A)|$。故
$$
 \begin{aligned}
   -R_i'(t)
    &\le b_i+\frac C{1-t}\,E_{A(t)} E_Q
        \sum_{j\notin A(t)\cup\{i\}}\sqrt{G(i,j)}|u_j(A(t))|\\
    &\le b_i+\frac{C\sqrt{b_i K h}}{1-t}.
 \end{aligned}                                                     \tag{4}
$$
第二行用 Cauchy 和 (3)。于是
$$
 0\le t\le\frac{c}{1+b_i+\sqrt{b_i K h}}
             \quad\Longrightarrow\quad R_i(t)\ge1/2 .              \tag{5}
$$
这里不要求 $R_i$ 单调。

现在取 $dQ=(\Delta_iH/D_i)\,dP$。在[前缀稿 (2)](prefix.md)中仅保留直接梯度，送远后就有
$$
       \ell(H)\ge\sum_i \int_0^1 E_{A(t)} E_P[r_i(A(t))\Delta_iH]\,dt
                    =\sum_i D_i\int_0^1 R_i(t)\,dt.
$$
因此 (5) 给出 (1)。把各 $b_i$ 换成 $B$，再用 Cauchy 或 Jensen，得
$$
             \ell(H)\ge
        \frac{c\sum_i D_i}{1+B+\sqrt{BK\,\bar h}} .                 \tag{6}
$$
若 $\Delta_iH\ge0$ 的总和在一阶范数下有界，(6) 仍需各站归一后的熵。只控制总和的熵不能替代此量。

## 粗细网格

取[前缀稿 (4)](prefix.md)的两层和表，$Z_j=\sigma_j+\tau_{kj}$。记
$$
 \begin{aligned}
     W_i&=F(Z^{i,2})-F(Z^{i,-2}),\qquad w_i=EW_i,\\
     h_i^*&=E[(W_i/w_i)\log(W_i/w_i)],\qquad
     h^*=\frac{\sum_i w_i h_i^*}{\sum_i w_i}.
 \end{aligned}
$$
则在 $w_i>0$ 时，$H(\sigma)=E_\tau F(Z)$ 的 $\Delta_i H/D_i$ 逐项至多为 $C E_\tau[W_i/w_i]$，由单站有限能量。故 $h_i\le C(1+h_i^*)$。例如对 $x\log_+x$ 用 Jensen，再用 $-x\log x\le1/e$ 于 $0\le x\le1$。两份平均半差皆与 $w_i$ 可比，所以 (6) 和[前缀稿 (1)](prefix.md)给
$$
   \boxed{\quad
    \alpha\ge
       \frac{c\, e^{-C B_k}}
              {1+B+\sqrt{BK(1+h^*)}}\,\beta .
   \quad}                                                         \tag{7}
$$
对任意非负 $W_i$ 的上盖 $L_i$，可用 $\log(L_i/w_i)$ 替换 $h_i^*$。例如粗指标 $S$ 在半径 $R$ 的盒内有 $N$ 站，互距至少 $c R/N^{1/3}$，$N q_R\le T$，则 $B,B_k,K\le C_T$。若所有站的上盖与均值之比至多 $e^M$，就有 $\alpha\gtrsim_T(1+M)^{-1/2}\beta$，常数与 $N,R,k$ 无关。

对固定 $k$，该范围允许 $N$ 与 $1/g_R^2$ 同阶。同一条件下[单根稿 (5)](../root.md)的充分条件通常仅允许 $N\lesssim 1/g_R$。本页控制远端磁荷比，未证明给定有限根的全部上集有序。反复平滑时 $B$ 可能随深度增加，(7) 此时仍有损失。
