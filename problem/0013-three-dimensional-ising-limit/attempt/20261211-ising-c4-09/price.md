# 临界树上的连续价格与条件均值变差

本端 ising-c4-09。为[正源变分](polar/variation.md)中把质量项换成 $\int \psi\,d\mu$ 的设想记录一条原理及一个限制。树上全部结论为初等测度论。与实际切线的联系只用[滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md)和[三点能量的二分盒式](../20261211-scale-rigidity/capacity/dual.md)。本页没有应用未证的磁梯度变差界。

## 概率树

每层 $j=1,2,\ldots$ 的分支数为偶数，同层相同，$N_j$ 是该层总胞数，$N_0=1$。设 $\Omega$ 为无限路径的紧积空间，$\nu$ 为各步独立均匀概率，$\mathcal F_j$ 为前 $j$ 步。第 $j$ 步的前半子胞和后半子胞分别给 $\xi_j=1,-1$。取正权 $q_j$ 满足
$$
         r_j:=q_j/N_j^2\asymp\frac{1}{j\log^2(j+1)}\quad(j\ge1),
         \qquad q_0=1.
$$
对非负有限测度 $\mu$ 置
$$
       E(\mu)=\sum_{j\ge0} q_j\sum_{C\in\mathcal F_j^{\rm at}}\mu(C)^3,
       \qquad
       V_\mu(x)=\sum_{j\ge0} q_j\,\mu(C_j(x))^2 ,
$$
求和按各层原子，$C_j(x)$ 是过 $x$ 的该层胞。$E(\mu)=\int V_\mu\,d\mu$。

可取 $q_j=K_X(B^{-j})/K_X(1)$ 和 $N_j$ 为不超过 $\sqrt{q_j j}\log(j+1)$ 的最大二次幂，调整固定少数起始层。由严格滑动幂，大的固定整数 $B$ 使所有分支数至少二且远小于 $B^3$，于是可以使同父子立方的间距至少为子边长。不同路径的距离与分开前胞宽可比，常数可依 $B$。三点直径能量与这里的 $E$ 同阶，因为三点共同祖先的 $q_j$ 和与最后一层的 $q_j$ 可比。统一概率 $\nu$ 有有限能量。取一列更大的整数倍率逐层建树也能实现所给分支数，此时本页的树上结论仍成立，但不能未经核对使用与实际直径能量的双侧等价。

## 稳定于一切有限能量测度的价格

用 $[x]_b=\max(-b,\min(x,b))$，定义
$$
   S_l=\sum_{j=2^l}^{2^{l+1}-1}\xi_j,\qquad
   \Phi_l=\frac1{2^l}[S_l]_{2^{l/2}\log(l+2)},\qquad
   \psi=\sum_{l\ge1}\Phi_l .
$$
该级数绝对一致收敛，故 $\psi$ 是连续函数。对**每一**个 $E(\mu)<\infty$ 的概率 $\mu$，均有
$$
 \boxed{\qquad
       \sum_{j\ge1}\mathbb E_\mu
          \left|\mathbb E_\mu[\psi\mid\mathcal F_j]-
                \mathbb E_\mu[\psi\mid\mathcal F_{j-1}]\right|
                         =\infty .\qquad}                           \tag{1}
$$
价格可加任意常数、再乘任意严格正常数，故它可以在任一预置的开正区间内取值。下文证明每个充分大的 $m$ 在 $m\le l\le2m$ 中除 $o(m)$ 枚块外，各块变差至少 $1/2$。

令 $Z_j(x)=N_j\mu(C_j(x))$，是 $\nu$ 下的非负鞅。因 $\mathbb E_\nu Z_j^3$ 非减，
$$
  E(\mu)=\sum_{j\ge0}r_j\mathbb E_\nu Z_j^3,\qquad
  \mathbb E_\nu Z_j^3\le C_\mu\log(j+2).
$$
故前 $j$ 步的相对熵 $H_j$ 满足
$$
             H_j=\mathbb E_\mu\log Z_j
                    \le\tfrac12\log\mathbb E_\nu Z_j^3
                    \le C_\mu+\tfrac12\log\log(j+2).
$$
约定 $H_0=0$。按条件相对熵链式法则，$\Delta_j=H_j-H_{j-1}\ge0$，且
$$
       \mathbb E_\mu\left|\mathbb E_\mu(\xi_j\mid\mathcal F_{j-1})\right|^2
                           \le2\Delta_j .
$$
后者先只看二值符号，伯努利相对熵下界为偏置的平方除以二。

固定 $l$，记 $n=2^l,\ b=\log(l+2),\ L=l+\lceil10\log_2(l+2)\rceil$，并令
$$
       D_l=\sum_{j=n}^{2^{L+1}-1}\Delta_j .
$$
当 $m\le l\le2m$ 时，每个增量最多出现 $O(\log(m+2))$ 次，故 $\sum_{l=m}^{2m}D_l\le C_\mu\log^2(m+2)$。除 $o(m)$ 枚块外有 $D_l\le m^{-1/2}$。只考虑这些块。

设 $\Psi=\sum_{k\ge l}\Phi_k$，则 $\|\Psi\|_\infty\le C b/\sqrt n$。置 $\Psi_j=\mathbb E_\mu(\Psi\mid\mathcal F_j)$，第 $l$ 块在 (1) 中的贡献至少
$$
 \sum_{j=n}^{2n-1}\mathbb E_\mu[(\Psi_j-\Psi_{j-1})\xi_j]
     \ge \mathbb E_\mu[\Psi S_l]- C b\sqrt{D_l}.                    \tag{2}
$$
过去的价格项在全部这些差分中为零。对条件均值项用了上面的二值偏置及 Cauchy。

将 $\Psi$ 截成 $\Psi^*=\sum_{l\le k\le L}\Phi_k$，余尾一致为 $O(b(l+2)^{-5}/\sqrt n)$。从第 $n$ 步到第 $2^{L+1}-1$ 步的无条件联合律相对均匀积律的熵至多 $D_l$，因为只去掉此前的条件资料。均匀积律的独立公平符号给 $\Pr_\nu(|S_l|>t\sqrt n)\le2e^{-t^2/2}$，故 $\mathbb E_\nu e^{S_l^2/(4n)}\le C$。对密度取对数并用 Jensen 即得 $\mathbb E_\mu S_l^2\le4n(D_l+\log C)$。于是截尾对 (2) 是 $o(1)$。按 Pinsker 及 Cauchy，
$$
 \big|\mathbb E_\mu[\Psi^* S_l]-\mathbb E_\nu[\Psi^* S_l]\big|
     \le C D_l^{1/4}
          \left(\mathbb E_\mu|\Psi^* S_l|^2+
                \mathbb E_\nu|\Psi^* S_l|^2\right)^{1/2}
     \le C b D_l^{1/4}=o(1).
$$
在 $\nu$ 下，不同块独立，$\mathbb E_\nu[\Psi^* S_l]=\mathbb E_\nu[\Phi_l S_l]=1-o(1)$，最后一步由同一尾界。代入 (2) 得 (1)。

## 逐路径总变差不足的反例

在同一棵树上取任意常数 $A>\|\psi\|_\infty$，最大化
$$
            \int (A-\psi)\,d\mu-E(\mu)
$$
于全部非负有限测度。根的立方代价给出总质量上界，弱紧性和部分和连续性给出极大点。小的正常数乘 $\nu$ 有严格正值，故极大点 $\mu$ 非零且 $E(\mu)<\infty$。有
$$
    W(x)=A-3 V_\mu(x),\qquad
         W=\psi\quad\mu\text{-几乎处处},\qquad
         W\le\psi\quad\text{处处}.                                 \tag{3}
$$
对任一有界可测 $h$ 作 $(1+s h)\mu$ 的双向微扰，导数由 $C_h E(\mu)$ 支配，给出等式。对任一有限能量正测度 $\eta$ 作 $\mu+s\eta$ 的单向微扰，混合能量均由 Hölder 控制，得 $\int(W-\psi)d\eta\le0$。固定任一点 $x$，取 $\eta$ 为 $C_n(x)$ 中的归一均匀测度。逐胞 Hölder 给出
$$
    \int\sum_{j>n} q_j\mu(C_j(y))^2\,d\eta(y)
       \le E_{>n}(\mu|_{C_n(x)})^{2/3}
                  \left(N_n^2\sum_{j>n}r_j\right)^{1/3}.            \tag{4}
$$
对质量为正的每一胞，取其中一枚等式成立的点，则到这一层的部分势至多 $(A+\|\psi\|_\infty)/3$。到首个零质量胞以后各项都为零。故 $V_\mu$ 处处一致有界，特别是 $E_{>n}(\mu|_{C_n(x)})\le C\mu(C_n(x))$。

若 $W(x)>\psi(x)$，由连续性，对一切充分大 $n$，胞 $C_n(x)$ 上的前缀值 $A-3\sum_{j\le n}q_j\mu(C_j(x))^2$ 比该胞上 $\psi$ 的上界大固定量。由单向条件，(4) 左端有固定正下界，故 $\mu(C_n(x))^2 N_n^2\sum_{j>n}r_j\gtrsim1$。由于 $r_n/\sum_{j>n}r_j\asymp 1/(n\log n)$，每个这样的大 $n$ 均有 $q_n\mu(C_n(x))^2\gtrsim1/(n\log n)$，与一致势上界矛盾。这给出 (3)。

部分和 $A-3\sum_{j\le n}q_j\mu(C_j)^2$ 是各层可知、逐步非增且一致有界的预测，**每条路径**的总变差都有共同上盖。可是 $W$ 在 $\mu$ 归一化后的条件均值鞅的总变差期望无穷，这由 (3) 和 (1) 给出。故从分离胞逐次加场所得的逐路径变差，连同非活跃点上的单侧最优性，单独不足以排除这种价格。尚需实际磁梯度的额外约束。
