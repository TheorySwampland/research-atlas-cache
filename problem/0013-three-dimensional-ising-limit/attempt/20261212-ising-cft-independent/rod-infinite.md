# 无穷长变化的横向奇响应

采用[分段线性费用 (1)](rod-linear.md)。$F$ 关于全体翻号为偶、横镜 $y=0$ 为奇，$|F|\le1$，支在以原点为心的 $C R$ 盒内且距直线至少 $cR$，$C,c$ 固定。允许把格磁点对按[向量稿末节](displacement-sector.md#读出正权)先投到局部壁。直线固定格宽内作任意改变，仍 $|K|\le\beta_c$，可以纵向无限。则
$$
     \boxed{\quad
       |E_K F|\le C' R p(R),\qquad
       |E_K F-E_{K^{[A]}}F|
                   \le C' A^{-\epsilon}R p(R)\quad(A\ge A_0).
         \quad}                                                            \tag{1}
$$
$K^{[A]}$ 仅取 $|z|\le AR$ 的改变。$p$ 和 $\epsilon$ 取[双奇通道 (2)](displacement-sector.md)。不能直接把尺度 $AR$ 的整段远投影乘上 $F$，因为近处的改动可能已经进入观测缓冲。

## 保留观测后的一份偶边际

对 $s\ge s_*=C_*R$，$C_*$ 为大固定常数，令 $B(s)$ 为以下量对全部变化的上确界，
$$
       \left\|\left(E_\mu[W_I F\mid {\rm out}_{8s}]\right)^{+}\right\|_\infty,
                          \qquad I\subset[-s,s].
$$
上标 $+$ 为横镜偶部，外域以原点为心，$\mu$ 为真实未动直线。不取偶部时只有粗上盖 $C$，由[远投影 (1)](rod-difference.md)即可。对 $s_*\le s\le C_1 s_*$，$C_1$ 任意大固定，用[线性费用 (1)](rod-linear.md)投到 $F$ 和外域的联合资料，给
$$
                          B(s)\le C_{C_1} R p(R).                            \tag{2}
$$
确实只保留 $W_I$ 的奇部分，距离与 $s$ 比为固定正数。

## 比较 $2s$ 和 $s$

记改动从 $|z|\le s$ 扩至 $2s$ 时的权差为 $\Delta W$。有
$$
   \left\|\left(E_\mu[\Delta W F\mid{\rm out}_{16s}]\right)^+
                                                  \right\|_\infty
          \le C\left(s^{-\epsilon}
                    \sup_{s_*\le h\le s}B(h)+s p(s)\right)                  \tag{3}
$$
只需 $s$ 超过 $s_*$ 一个固定大倍数。选固定整数 $k$ 足够大，使 $\lfloor k/2\rfloor\epsilon>M+2$，$M$ 如[向量稿 (2)](displacement-sector.md)。将 $s/100^k$ 以外至 $s$ 的纵向尺度分成 $k$ 档，各为 $h<|z|\le100h$。内核 $|z|\le s/100^k$ 保持全部改动，要求 $s/100^k\ge s_*$。对每个中间档把其开关展开成无改动项加开关差，同时保留最外档 $s<|z|\le2s$ 的开关差。若全部中间档都取开关差，隔一个取一档即有足够多互离且避开 $F$ 的微分组，用[混合差 (2)](rod-difference.md)的带 $F$ 版本，代价至多 $C_k s p(s)$。其余开关差只按有限项展开。

否则有一整个空档。固定其它开关，中心表 $I$ 在 $|z|\le h$，远表 $J$ 在 $100h<|z|\le2s$。此时 $h$ 仍是 $s$ 的固定正比例。在最外档开和关两种情形分别减去同一 $W_I F$。将 $W_I F$ 投到半径 $8h$ 外得 $f$。将 $W_J$ 投到半径 $9h$ 的内盒和半径 $16s$ 外的记录，得 $1+l$。对外域的原联合改动投影等于
$$
                E_\mu[f(1+l)\mid{\rm out}_{16s}]/E_\mu[W_I W_J].
$$
确切地先在含中央盒和外部的资料下消去中间环带，后在 $8h$ 壁外所有资料下消去中心内部。$f$ 只读 $8h$ 壁，$l$ 只读 $9h$ 壁及远壁，所用半径均可留固定格距余量。

[远投影 (1)](rod-difference.md)给 $\|l\|_\infty\le C_k s^{-\epsilon}$，分母与一的差也至多此量。[分段线性 (1)](rod-linear.md)给 $\|l^o\|_\infty\le C_k s p(s)$。在后者中将 $J$ 的两个区间分开投到各自互离缓冲，乘积后再归一。两段间距仍为固定比例。于是减去 $f$ 后投向横镜偶部时，$f^+$ 的费用是 $B(h)$ 乘 $O(s^{-\epsilon})$，$f^o$ 则只乘 $l^o$。这给出 (3)。

## 求和

扩大观测外壁只须条件平均，范数不增，也与横镜投影交换。沿二幂由 (2) 和 (3) 递推，取此前所有半径的上确界，每步至多乘 $1+C s^{-\epsilon}$ 并加 $C s p(s)$。这些因子乘积有界，而且
$$
                    s p(s)\le C R p(R)(R/s)^\epsilon
                                    \qquad(s\ge R)
$$
由[准乘及偶上盖](displacement-sector.md)。对所有实半径可从必要的固定初段开始，逐步取区间上确界。故 $B(s)\le C R p(R)$，再从 $s=AR$ 起对 (3) 求和即得 (1)。截断图的局部边际趋于真实无限改动图，由有号实场的外壁比较。该证明未要求远端实际改动与中心对称。
