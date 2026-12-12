# 首态平移平均的全部固定阶矩

沿用[型对偶传播 (2)、(3)](power.md)、[首态平移平均 (7)](short.md)、[单磁窗 (1)](probe.md)、07 [原首态的各阶矩 (1)][high]、[截尾分部 (3)][moment]及[严格壁臂 (2)][strict]的候选输入。改进[高矩稿 (1)](power.md)只需把两处远区能量改为用截尾自身作测试，再区别少数大块和多块同时偏大的情形。只引用[高矩稿](power.md)中按位置分离的传递估计，不用其远表重权。

## 结论

对实际切线上的任意 $0<r\le1$，$U=Z_r(f)$，$|f|\le1$ 支在固定紧集。任取 $1\le p<\infty$，有
$$
                       \boxed{\qquad \|U\|_p\le C_p .\qquad}        \tag{1}
$$
也适用于[无穷远振幅](entrance.md)归一的 $F_r(f)$，由两种归一的共同常数比较。常数允许依赖支撑上界。先取 $f\ge0$，有号情形按两份相减处理。

## 远区用截尾作测试

令 $S=\operatorname{supp} f$，$u=U$，$w=(u-k)_+$，$k>0$，写
$$
      F_u(k)=E w^2,\quad m=E w,\quad
      T_u(k)=F_u(k)+k m .
$$
也允许 $u=-U$，把整个记录翻号即可使 $-U$ 成为递增读数。以下带梯度非负的计算按翻号后的坐标书写。变换保持物理能量和按位置的全部能量，可在原格作变换后传递。因 $v_{r,x}$ 翻号奇，也可以直接把负截尾放在递减类计算。对任意 $d>0$、$s>0$，
$$
   \boxed{\begin{aligned}
      \int_{\operatorname{dist}(y,S)>d}|D w|^2\,d\mu
                              &\le C r d^{-2} T_u(k),\\
      \int_{\operatorname{dist}(y,S)>d} D w\, D P_s w\,d\mu
                       &\le C r d^{-2}(\langle w,P_s w\rangle+k m).
   \end{aligned}}                                                     \tag{2}
$$
两份配对均非负。首式用 $0\le D w\le D u$，再以 $w$ 测试各 $v_{r,x}$ 的本征式，把位置权降为外部的 $d^2$，得到 $r\lambda_r d^{-2}\langle u,w\rangle$。次式改用 $P_s w$，$D P_s w\ge0$，且 $u\le w+k$。$w$ 本身在二次位置型域，$P_s w$ 也由[位置传播 (2)][propagation]在此域。只需本征式的弱型。

## 任一固定正时间后的尾

对每个 $t>0$，有
$$
          \boxed{\qquad
          \langle w,P_t w\rangle\le C_{t,S}(m^2+r k m).\qquad}       \tag{3}
$$
常数可统一于一个固定紧区里的所有 $S$。写 $F(s)=\langle w,P_s w\rangle$，$s\ge t$。沿 07 [截尾分部 (3)][moment]，取 $L=(1+s)^{3/4}$，对 $\operatorname{dist}(y,S)\le L$ 的内部有
$$
            0\le D_y P_s w
                 \le C_{t,S}(L/(1+s))^{p_*}(P_s w) D_y h_L,
                                 \qquad p_*>1.
$$
大 $s$ 用[严格壁臂 (2)][strict]，固定正紧时间段用比例常数即可。具体对 $s$ 在固定正紧区间内，先以半径为该区间下端小固定倍的有限枚片覆盖内部。在每片中心上方取同尺度正磁窗，对该片用平移及长度换元后的严格壁臂式。再由固定步清洁 Harnack 在给定紧几何下将每枚窗换成 $h_L$。对无界正递增输入先截断再用 $D P_s$ 二次连续性。对内部积分再用
$$
    \int (P_s w)D w\,D h_L\,d\mu
          \le E[w(P_s w) A h_L]\le C L^{-1} F(s).
$$
确实乘积求导的另一项也非负，可按文前 07 稿的有界截断方法传递。外部用 (2)。因此
$$
  -F'(s)\le C_{t,S}
       \left((1+s)^{-1-(p_*-1)/4}+(1+s)^{-3/2}\right)F(s)
                          +C r(1+s)^{-3/2}k m .
$$
在 $[t,\infty)$ 系数可积。用积分因子和 $F(\infty)=m^2$ 即得 (3)。这里没有对 $\langle w,P_t w\rangle$ 预设相对于 $F_u(k)$ 的下盖。

## 两枚相离小片

设 $u_i$ 分别为支在相离小片的相应输入，符号任意，$w_i=(u_i-k)_+$。对任意 $\eta>0$，有
$$
 E w_1 w_2\le
      \eta\sum_i F_{u_i}(k)
             +C_\eta\sum_i\left[(E w_i)^2+r\, T_{u_i}(k)\right].
                                                                    \tag{4}
$$
常数可依赖小片的距离。取 $t$ 足够小固定，在[分离增量 (3)](power.md)使用 (2) 首式，并用 Young 将含 $\|w_i\|$ 的项支付到任意小倍。余下正时间配对至多
$\prod_i\langle w_i,P_t w_i\rangle^{1/2}$，由 (3) 得出 (4)。因 $u_i$ 二次一致有界，$k\ge1$ 时
$$
        (E w_i)^2\le C k^{-2} F_{u_i}(k),\qquad
                          T_{u_i}(k)\le C F_{u_i}(k/2).
$$
第一项用 Cauchy 和 $\Pr(u_i>k)\le C k^{-2}$，第二项逐点即可。

## 只有一个大块时不平分阈值

只须考虑单位方片内的 $f$。等分为 $N^2$ 枚小方片，令 $U_i$ 为各子窗的平移平均，$U=\sum_i U_i$。记 $i\sim j$ 为小片闭包相接或同片，每行至多九项。对任意 $T>0$ 有逐记录上盖
$$
   (|U|-T)_+^2
      \le C \sum_i (|U_i|-T/64)_+^2
          +2\sum_{i\not\sim j}
               (|U_i|-T/(4N^2))_+(|U_j|-T/(4N^2))_+.              \tag{5}
$$
只需在 $|U|>T$ 时证明。记 $a_i=(|U_i|-T/(4N^2))_+$、$A_0=\sum_i a_i>3T/4$。若有 $a_i\ge A_0/18$，则 $(|U_i|-T/64)_+\ge A_0/36$，第一项足够。否则相邻对的总和至多 $9\max_i a_i\cdot A_0\le A_0^2/2$，第二项足够。两种情形都用 $(|U|-T)_+\le A_0$。

## 任意幂的递推

记 $F(T)=\sup E (|U|-T)_+^2$，仍在全部实际切线、$0<r\le1$ 和支于单位方片的 $0\le f\le1$ 上取。$F(0)<\infty$。若 $r\le 1/N$，每份子窗换成单位方片后多乘一个至多
$$
                  b_N=C_0 N^{-2+\beta}
$$
的系数，如[原高矩递推](power.md#缩小片上的截尾递推)。对 (5) 取均值，第二项分四种正负号用 (4)，得 $T\ge4N^2$ 时
$$
 \begin{aligned}
    E (|U|-T)_+^2
        &\le C N^2 b_N^2 F(T/(64 b_N))\\
        &\quad+\left(C_N\eta+
                       C_{N,\eta}(T^{-2}+r)\right)F(T/(8N^2 b_N)).
 \end{aligned}                                                       \tag{6}
$$
常数 $C$ 不依赖 $N$。先固定足够大的 $N$ 使 $64 b_N\le1$ 且 $C N^2 b_N^2\le1/4$，因此首项至多 $F(T)/4$。令 $B_0=\max(2,8N^2 b_N)$。给定任意 $m>0$，先取 $\eta$ 小，再选 $T_0$ 大和 $r_0\in(0,1/N)$ 足够小，使 $T\ge T_0$、$r\le r_0$ 时第二项系数至多 $B_0^{-m}/4$。

余下 $r>r_0$ 的情形，由 07 [各阶矩 (1)][high]和 $a_r(1)\gtrsim1/g(r)$，左边至多 $C_{m,r_0}T^{-m}$。取全部上确界，吸收第一项，
$$
             F(T)\le \tfrac12 B_0^{-m} F(T/B_0)+C_{m,r_0}T^{-m}.
$$
乘 $T^m$ 迭代即得任意固定 $m$ 的 $F(T)\le C_m T^{-m}$。于是 (1) 成立。这里并未估计 $C_m$ 随 $m$ 的最优增长。

[high]: ../../../20261211-ising-c4-07-radial-comparison/ground/power.md
[moment]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/moment.md
[strict]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md
[propagation]: ../../harnack/rotation/propagation.md
