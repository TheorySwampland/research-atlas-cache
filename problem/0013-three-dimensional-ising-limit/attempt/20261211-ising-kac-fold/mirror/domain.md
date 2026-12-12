# 以位置能量控制联合型的逼近

本页接[跳跃下盖 (2)](jump.md)。与 05 端[联合入域][domain]同时得到同一条路线。为便于复用，直接引用该稿的局部化、固定层数测试合法性和全平面尾，以下只给**不需要跨层梯度估计**的偏导消去、位置误差的另一界及强逼近。使用 05 端[方片 (1)–(6)][cell]，不使用其 (7)。其余前提为 03 端[正则 (1)、(6)][regular]、07 端[弱式 (1)–(2)][weak]与[联合闭型 (1)–(4)][form]及各稿的候选输入。

## 结论与依赖

任一实际切线上，固定正磁参考 $H$，$F$ 为任意有界、正高度紧支读数，$b=b_F$，$\mu=\pi_X M$。则
$$
 \boxed{\quad b\in\mathscr V,\qquad
           D_z b(y)=c_F(y,z)-b(y)c_H(y,z)
                  \quad E M(dy)M(dz)\text{ 几乎处处}.\quad}         \tag{1}
$$
$\mathscr V$ 为 07 的联合型核闭包。特别[传递 (1)][transfer]及其[熵恒等式 (1)][entropy]的入域前件已可从[位置跳能](jump.md)得到，不须先取得记录能量的另一下盖。上游普通热浴标定和校正不调用本页。尚无跨尺度选择。

令 $g=\zeta b$，$\zeta$ 为光滑紧支截断。写 $r_z(y)=\zeta(y)(c_F(y,z)-b(y)c_H(y,z))$，在证明前只作可积函数使用。记
$$
   J_\xi(g)=\iint k(y,z)|g(y)-g(z)|^2 M(dy)M(dz),
                \qquad J(g)=E J_\xi(g)<\infty .
$$
由 07 弱式，按[局部化 (2)][domain]，对下面统一有界的测试有
$$
   \left|E\iint D_z v(y)r_z(y)M(dy)M(dz)\right|
                                    \le C(1+\sqrt{J(v)}).
                                                                    \tag{2}
$$

## 嵌套网格

用 05 端[方片稿][cell]的共同均匀随机平移网格。平移平均记 $E_*$，$s_j=2^{-j}$，$N\le j\le 2N+1$，$B_j=B_j(y)$ 为含 $y$ 的半开方片，$m_j=M(B_j)$。在 $B_j$ 上以 $M$ 作归一平均记为横线加下标 $j$。取门 $p_j=\chi(L_{B_j})$，$N\le j\le2N$。用光滑非减函数 $F_0$，在 $(-\infty,0]$ 为零，$[1/2,\infty)$ 为一。置
$$
    S_j=N^{-1}\sum_{i=N}^j p_i,\quad
    a_j=F_0(S_j)-F_0(S_{j-1}),\quad
    a_{2N+1}=1-F_0(S_{2N}),\qquad
    v_N(y)=E_*\sum_j a_j\bar g_j .
$$
$S_{N-1}=0$。每个 $a_j$ 在其方片内为常数，所有权之和为一，$v_N\to g$ 一致。由[固定层逼近][domain]的 (3)–(4) 及其后说明，$v_N$ 在联合域中并可用于 (2)。这里只在平移平均后使用测试。固定 $N$ 的记录导数由
$$
 D_z\bar g_j=\bar r_{j,z}+\ell_j(z),\qquad
 \ell_j(z)=\frac2{m_j}\int_{B_j}(g(x)-\bar g_j)c_H(x,z)M(dx)        \tag{3}
$$
和普通乘积法则给出，其中 $\bar r_{j,z}$ 是对 $y$ 平均。使用弱式时可先对位置卷积，有限展开并对各系数用 03 的高矩逼近。此步只需 $r$ 的位置一次积分的高矩，不能假定其平方积分已有限。

以下好事件采用[方片稿 (4)–(6)][cell]，置 $A_N=C N^\beta$，此页 $0<\beta<1/2$ 是方片稿中的 $\beta_*$，不表示磁指数。每个相关位置的最后余权及其偏导均为零。$a_j\le C/N$，$a_j>0$ 或 $D p_j\ne0$ 时 $m_j\ge c w_{s_j}(y)^2/s_j$。另有
$$
   \|D p_j\|_{L^2(M)}^2\le C A_N^2/s_j ,
       \qquad
   \int k(y,z)(1\wedge |z-y|^2/s_j^2)M(dz)\le C A_N/s_j            \tag{4}
$$
在所用加宽紧片上成立。坏事件概率可取至多 $C_K e^{-KN}$，$K$ 充分大时所有固定阶粗矩 $C_\delta e^{C N}$ 都可用 Cauchy 吸收，见方片稿末段。筛选阈值 $\delta$ 先随 $K$ 固定。

## 位置误差

在支持的固定加宽片置
$$
       e_j(y)^2=\frac{C s_j}{w_{s_j}(y)^2}
               \int_{|x-y|\le 2s_j}|g(x)-g(y)|^2 M(dx).
$$
当 $m_j$ 满足上述下盖时 $|\bar g_j-g(y)|\le e_j(y)$。而且对同一记录
$$
                   \sum_j s_j^{-1}\int e_j^2\,dM\le C J_\xi(g) .  \tag{5}
$$
确实 $|x-y|=s\le 2s_j$ 时，$w_{s_j}(y)^{-2}\le C(s/s_j)^{2p}k(y,x)$，$p>1$，几何求和即可。

设两点距离 $d$，同格时所有祖先也相同。故逐档相减，在首次分开以前没有贡献。分开后先分别减去 $g(y),g(z)$，早先相同的权总和介于零与一之间。给定记录，网格在第 $j$ 档将两点分开的概率至多 $C(1\wedge d/s_j)$。于是好事件部分对 $v_N(y)-v_N(z)$ 的上盖为
$$
    |g(y)-g(z)|+
           \frac C N\sum_j(1\wedge d/s_j)(e_j(y)+e_j(z)).
$$
第二项的跳能费用按 Cauchy、(4)–(5) 至多 $C A_N J(g)/N$。坏事件也保留最细档分开这一条件，否则阶梯函数在两点相同。具体以坏网格在该记录下的概率 $q(\xi)$ 写，上盖为 $C\min(q,1\wedge 2^{2N+1}d)$。平方后可用 $C q^{1/2}(1\wedge 2^{2N+1}d)^{3/2}$。$k$ 的局部积分带 $3/2$ 次幂仍由[方片稿 (5)][cell]同样的档和控制，$3/2>1$。在质量上盖也失败时用该稿的全档随机包络。故此处总费用为 $o(1)$。远紧片以外用统一收敛和 07 的[全平面尾][tail]。结果为
$$
            \sup_N J(v_N)<\infty,\qquad J(v_N-g)\longrightarrow0.   \tag{6}
$$
第二式可先在固定分离带用一致收敛，再由以上估计在其余近带只留 $C J(g)$ 相应的尾。

## 门的逐参数偏导

关键只用每一级自己的 $D p_i$ 上盖。把 $a_j$ 暂视为有限个标量 $p_i$ 的函数，记 $\partial_i$ 为相应普通偏导。因 $\sum_j a_j=1$，**对每个 $i$ 单独**有 $\sum_{j\ge i}\partial_i a_j=0$。故精确地
$$
 \sum_j (D_z a_j)\bar g_j
       =\sum_j a_j E_j(z),\qquad
 E_j(z)=\sum_{i<j}
         \frac{\partial_i a_j}{a_j}(\bar g_j-\bar g_i)D_z p_i .     \tag{7}
$$
零分母时该项取零，因 $i<j$ 时相应偏导也为零。右侧每个 $E_j$ 仍在整个第 $j$ 级片内常数。对 $i<j\le2N$，
$$
 \boxed{\quad
     \frac{|\partial_i a_j|^2}{a_j}
       =\frac1{N^2}\,
          \frac{|\int_{S_{j-1}}^{S_j} F_0''(u)\,du|^2}
               {\int_{S_{j-1}}^{S_j} F_0'(u)\,du}
       \le \frac{C p_j}{N^3} .
 \quad}                                                            \tag{8}
$$
理由是非负光滑的 $F_0'$ 满足 $|F_0''|^2\le 2\|F_0'''\|_\infty F_0'$，由二次 Taylor 上盖在极小步长处取值得到。用 Cauchy 再用 $S_j-S_{j-1}=p_j/N$。最后的余权用 $|F_0'|^2\le C(1-F_0)$，上盖 $C/N^2$，且只在坏事件需要。

在好事件上以 $N+1$ 项的 Cauchy 直接估计 (7)，无需不同档导数的内积上盖。用 (4)、(8)，
$$
 \sum_j a_j\|E_j\|_{L^2(M)}^2
   \le \frac{C A_N^2}{N^2}
                \sum_{i<j}\frac{e_i(y)^2+e_j(y)^2}{s_i}
   \le \frac{C A_N^2}{N}\sum_j\frac{e_j(y)^2}{s_j}.
$$
这里只在 $D p_i\ne0$ 和 $a_j>0$ 时需要相应质量下盖。积分后由 (5) 得 $o(1)$。余权和坏事件用同一粗矩处理。

对 (3) 的第二项，用[方片稿 (5)][cell]的 $\sqrt k$ 行和在放大方片内作 Schur 上盖，外部按固定的距离档求和，得到[入域稿 (8) 后的估计][domain]
$$
   m_j\|\ell_j\|_{L^2(M)}^2
       \le \frac{C_\delta A_N^2}{w_{s_j}(o_j)^2}
          \iint_{B_j\times B_j}|g(x)-g(y)|^2M(dx)M(dy)
$$
于 $a_j>0$，$o_j$ 为片心。乘 $a_j\le C/N$，用 (5) 同样的几何和即可。故
$$
      T_N:= E E_*\int\sum_j a_j\|\ell_j+E_j\|_{L^2(M)}^2 dM
                          \le C_\delta A_N^2 J(g)/N+o(1)=o(1).      \tag{9}
$$

## 平均导数的平方与强收敛

将 $v_N$ 用于 (2)。先不取绝对值，(3)、(7) 给其左端为
$$
    Q_N+O(\sqrt{Q_N T_N}),\qquad
      Q_N= E E_*\int\sum_j a_j\|\bar r_{j,\cdot}\|_{L^2(M)}^2 dM.
$$
确实每个乘子在第 $j$ 级片上常数，可把另一边未经控制的 $r$ 也换成片内平均。由 (6)、(9)，$Q_N$ 一致有界。对每份固定平移网格，片平均对 $M$ 是逐级条件期望。对 $E M M$ 可积的局部 $r$ 先作逐记录鞅收敛，再用 Fubini 和 Fatou，得 $r\in L^2(E M M)$。现在可对片平均使用二次鞅极大不等式及二次收敛，任意在 $j\ge N$ 的凸平均都在二次空间趋于 $r$，界对网格平移可积。利用 (9) 即得
$$
                D v_N\to r\quad\text{于 } L^2(E M M).
$$
配合 (6)，这是指定联合型中的**强逼近**。用[入域稿末节][domain]的全平面截断，在弱式测试 $\zeta_L^2 b$，再用 $J(b)<\infty$、$J(\zeta_L)\to0$，得全局记录平方可积及 (1)。由有界性及上述尾部，$\zeta_L b$ 也在联合型中强收敛。

[cell]: ../../20261211-ising-c4-05/evolution/cell.md
[domain]: ../../20261211-ising-c4-05/evolution/domain.md
[regular]: ../../20261211-ising-c4-03-even-channel/regular.md
[weak]: ../../20261211-ising-c4-07-radial-comparison/shell/mark.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[entropy]: ../../20261211-ising-c4-07-radial-comparison/shell/entropy.md
