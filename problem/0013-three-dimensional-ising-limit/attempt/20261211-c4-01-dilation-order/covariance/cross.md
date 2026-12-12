# 分开两个阶数的跨块 Hilbert–Schmidt 矩

ising-01 · Lacia。候选。使用 04 端[同心壳 (3)][stack]、[格面配对 (4)][speed]、[正窗实际损失 (1)][odd]及其前件，另用本端[双窗表示 (1)][block]与 t13t [单腿正分式 (2)][pick]。与[尖端预算][apex]不同，这里在取零剂量系数之前把两胞参数分开。结果适用于任意一份实现同一双窗配分的自伴块表示，不要求不同胞对共用算子。

## 结论

取题定三维临界磁切线的任意正倍数。$h,k$ 为非零非负有界紧支体密度，原支撑分别在 $B_{r_h}(0),B_{r_k}(0)$，第二窗平移得到 $k_L$，中心距 $L$。先取第一轴方向。若另用[旋转不变性][rotation]，则在切线上也可取任意方向。记 $q_r=g(r)^2$、$P_i(h)=[t^{2i+1}]J(th)$、$P_j(k)=[s^{2j+1}]J(sk)$，其中 $J$ 是正虚源的远端磁荷商，$a=P_0(h)=|h|,\ b=P_0(k)=|k|$。令
$$
    \xi_h^2=P_1(h)/a,\qquad \xi_k^2=P_1(k)/b .
$$
由[实际损失 (1)][odd]在原点取三次系数，$\xi_h\gtrsim g(r_h)a$、$\xi_k\gtrsim g(r_k)b$。由正分式亦有 $\xi_h\le F(h)$、$\xi_k\le F(k)$。

取[双窗表示][block]的
$$
 T=\begin{pmatrix}D&Q\\Q^*&E\end{pmatrix},\qquad
     M(th+sk_L)=\det{}_2(I-T\operatorname{diag}(tI,sI)).
$$
以 $\alpha,\beta$ 分别标记 $D,E$ 的特征基，特征值写 $d_\alpha,e_\beta$，包括零空间，$Q_{\alpha\beta}$ 为跨块矩阵元。对整数 $m,n\ge0$，置
$$
     M_1=m+2,\quad M_2=n+2,\quad H=M_1 M_2,\qquad
     R_*=\max\{M_1^{16}r_h,M_2^{16}r_k\},\qquad
     \epsilon=H^3(R_*/L)^\gamma ,
$$
其中 $0<\gamma\le1/2$ 沿用 04 端的有号投影指数。在 $L\ge C R_*$ 时，对任意 $0\le i\le m,\ 0\le j\le n$ 有
$$
 \boxed{\qquad
        \|D^i Q E^j\|_{\rm HS}^2
          =q_L P_i(h)P_j(k)\left(1+O(\epsilon)\right) .
 \qquad}                                                            \tag{1}
$$
对 $u,v\in\{0,1\}$、$u+v\ge1$ 还有
$$
 \boxed{\quad
    \left|\sum_{\alpha,\beta}
               d_\alpha^{2i+u}e_\beta^{2j+v}|Q_{\alpha\beta}|^2\right|
          \le C H^7\frac{\sqrt{r_h r_k}}{L}
                           \,q_L P_i(h)P_j(k)\xi_h^u\xi_k^v .
 \quad}                                                             \tag{2}
$$
这里 $H^7\sqrt{r_h r_k}/L\le H^{-1}R_*/L\le\epsilon$。不要求 $F(h)$ 和 $F(k)$ 有上盖。因 $m,n$ 可以分别选取，也可在每一项中以 $m=i,n=j$ 计价。若 $r_h,r_k\le r$，$m,n\le (L/r)^\eta$、$0<\eta<\gamma/(6+16\gamma)$，则相对误差一致趋零。更一般只须 $H^3(R_*/L)^\gamma\to0$。符号矩的误差按 (2) 右侧的量纲理解。

## 两胞归一配分比的逐项估计

先在原格取有限站表，$r_h,r_k\ge1$，定义
$$
    A(t,s)=\frac{M(th+sk_L)}{M(th)M(sk_L)},\qquad
    C_{pq}=[t^{p+1}s^{q+1}]A(t,s).
$$
有
$$
 \begin{aligned}
     C_{2i,2j}&=-q_L P_i(h)P_j(k)(1+O(\epsilon)),\\
     |C_{2i+1,2j+1}|&\le C H^7 q_L^2 ab P_i(h)P_j(k),\\
     C_{2i,2j+1}&=C_{2i+1,2j}=0 .
 \end{aligned}                                                       \tag{3}
$$
在第一胞取半径 $2R_h$ 的壳，$R_h=\lceil C_0 M_1^{16}r_h\rceil$，第二胞用相应的 $R_k$。$C_0$ 取 04 端[同心壳 (3)][stack]所需值。$L$ 的下限确保两壳间有充分大倍的空带。写第一胞给壳的条件消息为
$$
   \frac{E[e^{\mathrm i t X(h)}\mid\text{壳}]}{M(th)}
       =1+\mathrm i\sum_{i\ge0}t^{2i+1}O_i+
                                  \sum_{i\ge0}t^{2i+2}B_i .
$$
这里 $O_i$ 为实奇函数，$B_i$ 为中心化实偶函数，$\ell(O_i)=P_i(h)$，因为比壳更远的配对由条件化保持。对 $0\le i\le m$，
$$
       \|O_i\|_\infty\le C M_1^3 g(R_h)P_i(h),\qquad
       \|B_i\|_\infty\le C M_1^7 q_{R_h}\,a P_i(h).
                                                                    \tag{4}
$$
确实在同心壳稿中取道数 $m+1$，把 $h$ 换成 $\tau h$，再送 $\tau\downarrow0$。该稿的质量上盖对充分小 $\tau$ 自动成立，壳的位置不依赖 $\tau$。$R_i f$ 的首项为 $\tau^{2i+1}O_i$，$[e]_i$ 的首项为 $-\tau^{2i+2}B_i$，$D_i(\tau h)$ 的首项为 $\tau^{2i+1}P_i(h)$。由 $R_i(s^i)=(-1)^i$ 与 $\sqrt s$ 的奇偶分解，符号如上。取首项即得 (4)。

两壳内外的条件独立使 $A$ 正是两份条件消息的零场配对。对奇部用[格面配对 (4)][speed]，两端可先投至共同半径为 $C\max(R_h,R_k)$ 的壳。由[有号投影][signed]，若从较小的壳换到较大壳，奇部上盖再乘相应的 $g$ 比值和绝对常数。等价地，直接在两侧各用原半径向空带内的格面投影，误差至多两份 $(R_h/L)^\gamma,(R_k/L)^\gamma$ 之和乘 $C H^3$。两端的 $\mathrm i$ 给负号。对偶部用[偶融合][fusion]，从各自内壳到格面再分别乘 $C q_L/q_{R_h},C q_L/q_{R_k}$。这就给出 (3)。不同奇偶性时用全局翻号。

按[增长道数稿][power]相同的磁单位和格胞近似，对每份固定窗、固定阶数先传递 (3) 的配分和远荷系数。此处无需在切线上定义整张壳的条件律。光滑窗够用，再以二点范数和统一的固定支撑传递到有界紧支体密度，允许支撑半径放大固定倍。在使用旋转不变性且窗的距离方向不平行坐标轴时，先在切线上旋转整份试验，使两中心的连线成为第一轴。以下只在切线上使用 (3)。

## 用子式展开分开一次穿越

令
$$
     V_{pq}=\sum_{\alpha,\beta}|d_\alpha|^p|e_\beta|^q|Q_{\alpha\beta}|^2,
     \qquad
     Z_{pq}=\sum_{\alpha,\beta}d_\alpha^p e_\beta^q|Q_{\alpha\beta}|^2
                      \quad(p,q\ge0),
$$
零次幂读恒等算子。Schur 补和 Cauchy–Binet 给
$$
 \begin{aligned}
 A(t,s)
  &=\det\big(I-ts(I-tD)^{-1}Q(I-sE)^{-1}Q^*\big)\\
  &=1+\sum_{l\ge1}(-ts)^l
       \sum_{|I|=|J|=l}|\det Q_{IJ}|^2
         \prod_{\alpha\in I}(1-t d_\alpha)^{-1}
         \prod_{\beta\in J}(1-s e_\beta)^{-1}.
 \end{aligned}                                                       \tag{5}
$$
第一行是迹类扰动的普通行列式。可先在两份特征基中分别作有限压缩，正则项在配分比中相消，再传极限。固定双次数只需有限多种 $l$ 和幂次，以下的绝对上盖由 $Q$ 为 Hilbert–Schmidt 算子而有限，故不需先给纯谱取一次迹。

一次子式对 $C_{pq}$ 的贡献为 $-Z_{pq}$。设 $l\ge2$，则 $l$ 阶子式贡献的绝对值至多
$$
     \sum_{\substack{a_1+\cdots+a_l=p+1-l\\
                     b_1+\cdots+b_l=q+1-l}}
                         \prod_{d=1}^l V_{a_d b_d} ,
                                                                    \tag{6}
$$
下标取非负整数，空和为零。确实在 (5) 中改对有序互异指标求和，先除 $(l!)^2$。由 Cauchy 有
$$
       |\det Q_{IJ}|^2
           \le l!\sum_{\sigma\in\mathfrak S_l}
                         \prod_{d=1}^l |Q_{\alpha_d\beta_{\sigma(d)}}|^2.
$$
把列指标和列指数一起重排，所有排列的贡献相同，阶乘恰好抵消。舍掉指标互异的限制得到 (6)。其项数至多 $(C H)^{l-1}$，因为两个有序分拆数为 $\binom p{l-1}$ 和 $\binom q{l-1}$。

## 同次矩的闭合

对 $P_i(h)$ 在相邻整数间作对数线性插值，记 $\widetilde P_x(h)$，$k$ 同理。由正分式，插值后的对数仍凸，所有斜率至少 $\log(\xi_h^2)$。对 $p=2i+u,\ q=2j+v$ 及 (6) 中任一组指数，有
$$
 \begin{aligned}
      \prod_{d=1}^l \widetilde P_{a_d/2}(h)
       &\le a^{l-1}\widetilde P_{i-(l-1-u)/2}(h)
          \le a^{l-1}\xi_h^{u+1-l}P_i(h),\\
      \prod_{d=1}^l \widetilde P_{b_d/2}(k)
       &\le b^{l-1}\xi_k^{v+1-l}P_j(k).
 \end{aligned}                                                       \tag{7}
$$
这里 $l\ge2$，因此最后一个插值参数不超过原整数。

取 $\mathcal B=2+C_2\epsilon$，其中 $C_2$ 为足够大的固定常数。先按 $i+j$ 归纳证明
$$
          T_{ij}:=\frac{V_{2i,2j}}{q_L P_i(h)P_j(k)}
                            \le\mathcal B\qquad(i\le m,\ j\le n).
                                                                    \tag{8}
$$
当 $i=0$ 或 $j=0$ 时，(6) 无贡献，直接用 (3)。其余情况下，先看 $p=2i,q=2j$。由 Cauchy–Schwarz，$V_{a_d b_d}$ 不超过其相邻偶格点的几何插值，权为两个坐标分别取端点的乘积权。因 $a_d\le2i-1,\ b_d\le2j-1$，所用偶格点均已由归纳控制，唯一例外是 $(2i,2j)$。只有在 $a_d=2i-1,b_d=2j-1$ 同时成立时才会读到这一点，权为 $1/4$，且至多一枚 $d$ 可如此。故
$$
       \prod_{d=1}^l V_{a_d b_d}
          \le(\mathcal B q_L)^l\max(1,T_{ij}/\mathcal B)^{1/4}
                      \prod_{d=1}^l\widetilde P_{a_d/2}(h)
                                     \widetilde P_{b_d/2}(k).
$$
置
$$
       \zeta=\frac{q_L ab}{\xi_h\xi_k}
                  \lesssim\frac{q_L}{\sqrt{q_{r_h}q_{r_k}}}
                  \lesssim \frac{\sqrt{r_h r_k}}{L}
                  \le H^{-8} R_*/L .
$$
由 (6)–(7)，高次贡献除以 $q_L P_i(h)P_j(k)$ 至多
$$
        \mathcal B\max(1,T_{ij}/\mathcal B)^{1/4}
                    \sum_{l\ge2}(C H\mathcal B\zeta)^{l-1}.
                                                                    \tag{9}
$$
先选 $C_2$ 使 (3) 给出的一次比较上盖 $1+C\epsilon\le\mathcal B/2$，再选 $L/R_*$ 的固定下限，使上式级数小于 $1/4$。这是因为 $\mathcal B\lesssim H^3$。若 $T_{ij}>\mathcal B$，则 $T_{ij}/\mathcal B\le1/2+(T_{ij}/\mathcal B)^{1/4}/4$，矛盾。故 (8) 成立。

回到 (9)，高次项相对误差至多 $C H\mathcal B^2\zeta\lesssim H^7\zeta\lesssim\epsilon$，得 (1)。对 $u+v\ge1$，(6) 中仅需指数 $a_d\le2i,b_d\le2j$，全可用 (8)。换成除以 $q_L P_i(h)P_j(k)\xi_h^u\xi_k^v$ 后由 (7) 得同一误差 $C H^7\zeta$。再用 (3)，其中偶部配对被除后至多 $C H^7\zeta$，得到 (2)。

## 使用范围

本稿的二阶矩按每个 $Q_{\alpha\beta}$ 的模平方计价。没有选定跨块矩阵的相位，不能据此把它替换成秩一算子。对端带投影与成簇情形的应用见[端带稿][cluster]。

[apex]: apex.md
[cluster]: cluster.md
[block]: ../audit/block.md
[stack]: ../../20261211-scale-information/gap/stack.md
[speed]: ../../20261211-scale-information/gap/speed.md
[power]: ../../20261211-scale-information/gap/power.md
[odd]: ../../20261211-scale-information/gap/odd.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[fusion]: ../../20261211-tangent-uniqueness/fk/fusion.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md


[rotation]: ../../20261211-critical-magnetic-path/work/review.md
