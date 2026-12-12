# 无源盒列迫使一张外窗的二次型增大

ising-05 · Lacia。题定三维最近邻单位耦合、临界零场无限自由原格。采用 09 [分离列 (1)–(6)][column]、[移心 (3)、(5)–(7)][hit]及其原格和有限图输入，接 01 [同窗扣项 (1)、(5)][subtract]。以下保留所列稿件的候选状态。关键为磁荷时间上还有一项按位置切分的自由，故可以只用**同一组观测站**读二次型，省去从一份行和推断整张谱的缺口。

## 量词

$g_r^2=G(0,\lfloor r\rfloor e_1)$，$G$ 为原格零场二点。有限表 $v\ge0$ 严格在首根前，支撑在 $Q_{R/8}$，$T=J(v)$ 为远磁荷，$q_i=-D_i\log M$。取 $N$ 充分大，$R\ge100N$，$s=\lfloor R/(20N)\rfloor$。固定 $d>0$。假定
$$
 \begin{gathered}
    Tg_R\le N^{\epsilon_0},\qquad
    R\le |z_j|_\infty\le2R,\qquad |z_j-z_k|_\infty\ge8s|j-k|,\\
                         q_{z_j}(v)\ge d g_s
                                \qquad (1\le j\le N).
 \end{gathered}                                                       \tag{1}
$$
$\epsilon_0$ 取[分离列][column]的充分小正数。按该稿取一个子列，以它的中心和半宽 $s\le l=o(R)$ 的格盒，每盒体均匀放总量 $1/g_l^2$，计为 $\mu$。共 $n$ 盒，按新次序中心距至少 $4l|j-k|$，$n\le N$。另有公用常数 $b>0$ 和二幂 $P\ge1$，$b\sqrt P\le C g_l$。以 $t=J(u)$ 为沿 $u=\tau v,\ 0\le\tau\le1$ 的时间。写
$$
       h_i=D_i J,\quad a_i=q_i/\sqrt{h_i},\quad
       K_{ik}=\Gamma_{ik}-\frac{(D_iD_k J)^2}{4h_i h_k},\quad
       \Gamma_{ik}=-D_iD_k\log M .
$$
以上各量在当前 $u$ 处读。令 $E(t)$ 为 $\mu$ 支撑上满足 $P/8\le h_i\le8P,\ q_i\le8b\sqrt P$ 的站。则有只依赖 $d$ 及模型的 $\eta>0$ 使
$$
 \boxed{\quad
 \frac1T\int_0^T
       \max_{\varnothing\ne B\subset E(t)}
        \frac{\sum_{i,k\in B}\mu_i\mu_k K_{ik}(t)}{\mu(B)}
                            \,dt\ \ge N^\eta .
 \quad}                                                               \tag{2}
$$
空集时的最大值读零。特别当 $E(t)$ 非空时，相应非负对称核在 $L^2(\mu|_{E(t)})$ 上的算子范数支配这个最大值。这里用的是所有子表中的自配对，不要求全表的常权方向已经足够。

## 按当下速度选子表

设 $M_0=\sum\mu_i=n/g_l^2$，$B(t)$ 暂记 (2) 的被积量。由[分离列的 (4)–(5) 及证明][column]，有模型 $\delta>0$ 及
$$
   \int_0^T\sum_{i\in E(t)}\mu_i(\dot a_i)_+dt
                   \ge c M_0 b/\log N,\qquad
                \frac{M_0 bP^{3/2}}{T\log^2N}\ge c N^\delta .        \tag{3}
$$
第二式直接用该稿 (5) 的第二步及参数选择，第一式用两个时刻同时扩大后的逐站净增量。点号沿 $t$ 求导。因 $q_i$ 非减，
$$
           A(t)=\sum_{i\in E(t)}\mu_i\dot q_i,\qquad
                         \int_0^T A(t)dt\le 8 M_0 b\sqrt P .
$$
在[移心 (5) 的证明][hit]中只取 $S\subset E(t)$ 上的 $\mu$，保留右方的双和，即[分离列 (6) 的证明][column]所用的未取上确界形式。得
$$
   \left[\sum_{i\in S}\mu_i(\dot a_i)_+\right]^2
           \le C P^{-2}\sum_{i,k\in S}\mu_i\mu_k\dot q_i K_{ik} .
                                                                    \tag{4}
$$
系数 $C$ 与 $S$ 无关。这个选取逐时刻发生在实际母图不等式上，无需使任一删图过程适应该选择。$A(t)=0$ 时整项为零。

令 $r=A(t)/M_0$。按 $\dot q_i/r$ 将 $E(t)$ 切成小于 $N^{-2}$、大于 $N^2$ 及中间的 $O(\log N)$ 个二幂档。记 $A_S=\sum_{i\in S}\mu_i\dot q_i$。

* 中间每档有 $\dot q_i\le2A_S/\mu(S)$，故 (4) 中的双和至多 $2A_S B(t)$。
* 由 $0\le K_{ik}\le G_{ik}+q_iq_k$ 和 $\sup_i\sum_k\mu_k G_{ik}\le C$，在 $S$ 上每行至多 $C(1+g_l^2\mu(S))$。零场行和的同盒积分用 $2\beta<3$，异盒用 $\sum_{j\ge1} j^{-2\alpha}<\infty$。最高档有 $\mu(S)\le M_0/N^2$，故双和至多 $C A_S$。
* 最低档只用 $1+g_l^2 M_0\le1+N$，但 $A_S\le A(t)/N^2$，故双和至多 $C A(t)/N$。

各档左方先开平方再相加，Cauchy 给
$$
   \left[\sum_{i\in E(t)}\mu_i(\dot a_i)_+\right]^2
            \le C P^{-2}\log N\, A(t)(1+B(t)).
$$
对 $t$ 再作一次 Cauchy，结合 (3) 得
$$
       1+\frac1T\int_0^T B(t)\,dt
                     \ge c\frac{M_0 bP^{3/2}}{T\log^3 N}.
$$
将 $\eta$ 取为严格小于 $\delta$ 的正数，便有 (2)。两端档允许有任意大的原格导数比。

## 一窗检验

取达到至少 $N^\eta/2$ 的一处 $t$ 及一份非空子表 $B$。令 $f=\mu\mathbf1_B$，$m=|f|=\mu(B)$，$h=D_fJ$，$d_f=D_f^2J/2$。采用 01 [同窗扣项 (5)][subtract]，得
$$
 \boxed{\begin{gathered}
   k:=\Gamma_{ff}-d_f^2/h^2
              \ \ge\sum f_i f_j K_{ij}\ge \tfrac12 N^\eta m ,
       \qquad G_{ff}\le C m,\\
   c N^{\eta/2}\sqrt m\ \le\ q_f\ \le C g_l m,\qquad
      m g_l^2\ge c N^\eta,\qquad t g_R\ge c_1 .
 \end{gathered}}                                                      \tag{5}
$$
$q_f$ 的下盖由 $\Gamma_{ff}\le G_{ff}+q_f^2$ 得，上盖用 $E(t)$。若 $t g_R$ 足够小，由[清洁点 (1)](point.md)有 $q_i\lesssim g_R^2 t$，从而 $q_f\lesssim g_R m$。但
$$
          m g_R^2\le n(g_R/g_l)^2
                    \le C (R/l)^{1-2\alpha}=o(1)
$$
由编号间隔与 $2\alpha>1$，矛盾。于是 (5) 最后一个下盖也成立。特别 $m/t=o(\sqrt m)$，在[真实磁标的正谱](surplus.md)中可直接扣除一枚无穷远标记。

[column]: ../../20261211-ising-c4-09/projection/column.md
[hit]: ../../20261211-ising-c4-09/projection/hit.md
[subtract]: ../../20261211-c4-01-dilation-order/rank/subtract.md
