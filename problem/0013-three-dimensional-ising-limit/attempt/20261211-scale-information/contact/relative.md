# 一般网格极值的有余量盒，细层费用相对于原质量一致消失

ising-max-04（t180），Lacia。与 09 合攻的候选。接 09 [固定外表阈值 (1)](../../20261211-ising-c4-09/projection/threshold.md)、[上一版细层 (1)](../../20261211-ising-c4-09/projection/fine.md)（43add4d1），以及[网格 (1)–(2)](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b）。上次细层估计的单位为盒尺度的 $1/g$。这里用本端[选面 (5)](spread.md)、[有限格宽 (2)–(3)](wallgrid.md)、[低费层 (3)–(5)](rate.md)（44e23d76）把单位换成实际原质量，允许原质量同时趋零。只读本盒的固定首根余量，不读其外的排名和法向。

## 结论

题定实际磁切线对 $Z_n,W_n$，二点根全尺度统一双向可比。非负非零体窗 $f_n$ 是某个立方的有限等距方格上 $F_{Z_n}/F_{W_n}$ 的真最优者，每格常值，宿主外为零。设
$$
       w_n=f_n/F_{W_n}(f_n),\qquad z_n=w_n/\rho_n,\qquad
       \rho_n=F_{Z_n}(w_n)\to1,\qquad g=g_{W_n} .
$$
给定 $0<d<1$。只须对满足 $F_{W_n}(a)\le1-d$ 的局部限制有
$$
          J_{W_n}(a)-J_{Z_n}(a)\ge c_d T_{W_n}(a)                 \tag{1}
$$
以及 $F_{Z_n}(a)\le F_{W_n}(a)$。例如全族均在[严格差 (1)–(2)](strict.md)（5c742ff1）的共同短距族中。以下每行可改变宿主和网宽。统一于所有半宽 $R$ 的立方 $P$、$F_{W_n}(w_n|_{8P})\le1-d$，有
$$
 \boxed{\quad
   \int_{P^3\cap\{D\le2^{-j}R\}}g(D)^2 dw_n^{\otimes3}
           \le o_{j,n\to\infty}(1)\,w_n(4P) .
 \quad}                                                            \tag{2}
$$
$D$ 为三点直径，两参数可独立趋于无穷。缩小倍率余量的几何只需用小固定盒覆盖。特别不要求在透视尺度上先得到非零的质量极限。

## 一枚内表直接替换成均匀角

略去行号。令大盒 $Q_L=Q_L(x)$，中心在网格顶点，$F_W(w|_{Q_L})\le1-d$。取 $s=\lambda L$，$0<\lambda\ll1$，网宽 $\ell\ll s$。设
$$
     b=w|_{Q_L},\quad M=|b|,\qquad
                      g(s) M\le c_d'
$$
于充分小的固定 $c_d'$。令 $a=w|_{Q_t(x)}$，$t\in[s,2s]$ 取整格切面，下文选定。设 $A=b-a$。若 $a\ne0$，则在宿主内取支在 $Q_{s/2}$ 的网格体概率 $f$，其密度至多 $C s^{-3}$。可先要求 $x$ 在闭宿主上，因为下文只对碰宿主的子胞选点。整个宿主的边长至少 $L$，否则 $b=w$ 与余量矛盾；各轴能从 $x$ 向一侧走至少 $L/2$。故有固定体积分数的整格可选。$A$ 在 $Q_s$ 内为空。

给 $0\le p\le J_W(a)$，有 $F_W(A+p f)\le1-d/2$，因为 $p\le C_d |a|$ 且 $F_W(f)\le Cg(s)$。小侧对 $A/\rho+a/\rho$ 和 $A/\rho+p f/\rho$ 也都有固定余量，后一份由 $F_Z(A)\le F_W(A)$ 和 $F_Z(f)\lesssim g(s)$。记 $I_U(e;A)=J_U(A+e)-J_U(A)$。有
$$
            p\le I_W(p f;A)
                          \le p[1+C(g(s)M)^\gamma] .               \tag{3}
$$
这里可直接用 $\gamma=2$。对 $y\in\operatorname{supp}f$、$0\le p'\le p$，以 $y$ 为心，半径 $l<s/2$ 的小表质量至多 $C p(l/s)^3$，更大半径至多 $C M$。按[截顶势 (3)](moment.md)及固定余量，$\log h_y(A+p'f)\le C[g(s)M]^2$，积分即得。

取 $p=(1-C_1[(g(s)M)^2+e_\lambda])J_W(a)$，其中 $e_\lambda\to0$ 足以覆盖阈值稿对两场固定余量、倍率 $3s/L$ 的误差并严格大于它。先定充分大的 $C_1$，再缩小 $c_d'$ 并取 $\lambda$ 小，使 $p>0$。由 $I_W(a;A)\ge J_W(a)$ 和 (3)，在网格上以 $p f$ 替换 $a$ 所得大侧首根倒数小于一，按阈值 (1) 第二行的逆否。以真最优性，小侧将 $a/\rho$ 换成 $p f/\rho$ 后首根倒数也小于一。因此阈值 (1) 第一行给
$$
           p/\rho\le I_Z(p f/\rho;A/\rho)
                         \le (1+e_\lambda) I_Z(a/\rho;A/\rho) .
                                                                    \tag{4}
$$
外表固定且在 $Q_L^c$。整个比较不使用移角前后该处的法向质量下界。

## 选面和求和

在小侧按本端选面 (5) 和有限格宽稿 (3) 之前的移面估计，对 $b/\rho$ 取一枚整格切面，得
$$
      I_Z(a/\rho;A/\rho)
       \le J_Z(a/\rho)+C g(s)^2 M^3+C(\ell/s)^\theta M .
$$
固定余量及正分式给 $|\rho J_Z(a/\rho)-J_Z(a)|\le C|\rho-1|\,|a|$。由 (1)、(4) 得
$$
 \boxed{\quad
     T_W(a)\le C \big[(|\rho-1|+e_\lambda)|a|+
                           g(s)^2 M^3+(\ell/s)^\theta M\big].
 \quad}                                                             \tag{5}
$$
若 $a=0$ 直接成立。所选小盒总可覆盖 $Q_{s/2}$。这一步也适用于只在原网格上有真最优性而近窗密度无统一上盖的情形。

按低费层 (3)–(5) 的网格求和，在 $j/2\le i\le3j/4$ 中选一层 $L=2^{-i}R$ 使 $\sum_E g(L)^2 M_E^3\le C w(4P)/j$，$E$ 为碰 $2P$ 的胞，$M_E$ 取同心半宽 $5L$ 的质量。$Q_L$ 全在 $8P$。取 $\lambda=j^{-a_0}$，$a_0=1/[2(3+2\beta)]$。$\ell\le2^{-7j/8}R$ 时可用 (5) 覆盖原胞，每胞所选切面盒重叠有界，枚数至多 $C\lambda^{-3}$，见有限格宽稿。$g(s)M$ 太大的胞如该稿用整体 $T\lesssim M_E$，可由 $C\lambda^{-3-2\beta}g(L)^2 M_E^3$ 支付。总费用至多
$$
       C\left[|\rho-1|+e_\lambda+
                       \frac{\lambda^{-3-2\beta}}{j}
             +\lambda^{-3}(\lambda^{-1}2^{-j/8})^\theta\right]w(4P) .
$$
网宽更大则直接对 $2^{-j}R$ 内三点用格密度上盖，得 $C 2^{-j(6-2\beta)/8} w(P)$。这就证明 (2)。这里的 $e_\lambda$ 来自 09 对任意外表的阈值式，目前未据此给 $j$ 的幂速。
