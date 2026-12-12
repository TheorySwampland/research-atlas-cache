# 紧横窗的七次角尾

本端 ising-c4-02，Lacia。采用 [换轴波](square.md) 及其全部候选前提。以下在伸缩不变概率下的增广网工作，记 $G,\nu,Z_v,v_q,J,D_v,L_v,r_v$ 如该页。$v_q$ 是 [接触波 (1)](../contact.md) 中的有理向量，$V=|v|$。本页以对一个横动量的分部积分加强 [二次矩 (2)](square.md#结论)，不需要提高一般局部向量的反向旋转阶数。

## 结论

取 $g\in C_c^\infty(\mathbb R^\times)$，$g(x)=\int\varphi(q)e^{iqx}dq$。取非负整数 $l$，假定 $\varphi$ 在原点前 $l$ 项 Taylor 系数均为零，等价于
$$
        \int x^m g(x)dx=0\qquad(0\le m<l).
$$
$l=0$ 无此条件。写 $T_v=T_v(g,0)=-v^2G(g)Z_v$，$E_v(u)=\|D_v u\|^2$。则
$$
    \boxed{\quad
       \sup_{|v|\ge 1} E_v(\mathbf1_{|L_v|>K}T_v)
                          \le C_{g,l} K^{-7-2l}\qquad(K\ge1).
    \quad}                                                          \tag{1}
$$
尤其 $L_v$ 在这些向量上的任意 $s<7/2+l$ 次绝对幂有一致质量图上盖。由此 [二次矩 (2)](square.md#结论) 的 $f$ 可取任意连续、增长至多 $C(1+|x|)^s$ 的函数，$0\le s<7/2+l$，仍允许 [联合谱 (7)](../review/joint.md#概率下的剖面混合) 的质量窗与该稿的去平均范围。此处要求 $c=0$，不含纯二次剖面。

## 换轴后再积分

令 $P$ 为去掉静止自旋 $\pm2$ 的投影。由 [07 完整向量式 (1)](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，对 $v\ne0,q\ne0$，
$$
       P\frac{v^2}{q^2}\nu(q)Z_v=P\mathscr R(v+q)\nu(v) Z_q .
$$
$P$ 与换轴及质量、$L_v$ 强对易。以 $d(q)=q^2\varphi(q)$ 记系数。由 $g(0)=0$ 和 $Z_q=Z-v_q$，在质量图中有
$$
         P T_v=P\int d(q)\mathscr R(v+q)
                          (N_v-\nu(v)v_q)dq,\qquad N_v=\nu(v)Z .    \tag{2}
$$
左侧 $\nu(q)$ 在 $Z_v$ 上的图界见 [07 正则性](../../20261211-ising-c4-07-radial-comparison/wave/regular.md)，右侧的绝对可积性也由下节给出。被 $P$ 去掉的部分满足 $|L_v|\le2/V$，所以只在有界角带内。$T_v$ 的无窗图范数已有一致上盖，见 [联合谱 (7) 后](../review/joint.md#概率下的剖面混合)，也可用 [07 位置尾 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md#位置测度) 及换元对实虚部各自估计。

## 有理波的任意阶图导数

对每个整数 $j\ge0$、$q\ne0,V\ge1$，
$$
    \boxed{\qquad
       \|D_v \nu(v)\partial_q^j v_q\|
           \le C_j |q|^{1/2-j}(1+|q|/V).
        \qquad}                                                     \tag{3}
$$
事实上
$$
        v_q=J_t\frac{q^2}{M^2+q^2}-q W_q,\qquad
             W_q=J_w\frac M{M^2+q^2}.
$$
源端的 $M$ 是同一质量变量。第一项的 $j$ 次导数在普通范数为 $O_j(|q|^{1/2-j})$，乘 $M$ 后为 $O_j(|q|^{3/2-j})$，按 $M=|q|s$ 直接积分。$W_q$ 的 $j\ge1$ 次导数对应少一个 $|q|$。对这些项用
$$
        \|M\nu(v)z\|\le C(\|Mz\|+V\|z\|)
                      \qquad(z\in\operatorname{Dom} M),
$$
见 [高横动量 (4) 后](../high.md#一份高频读数) 的有界剖面图作用。

尚需 $\|M\nu(v) W_q\|\le C V |q|^{-1/2}$。对 $q=1$ 这就是同一稿中 $u_*$ 的调和近似。一般 $q$ 可由伸缩得到，或用 $W_q$ 的相同近似，$(M^2+q^2)W_{q,\epsilon}=J_w[M H_0(\epsilon M)]$ 的源项支在 $\Lambda\le C\epsilon$，范数至多 $C\epsilon^{-3/2}$。实虚剖面分别用 $\Gamma\le C V^2$、$\|W_q\|\le C |q|^{-1/2}$ 和 $|\nu(v)|\le V^2\kappa/2$ 消去源项即可。图微分在每个离零紧段可先从 $W_q-W_{q_0}$ 作起，差的源端质量图已可直接微分。由此得 (3)。

## 相位分部积分

令
$$
       c_v(q,M)=\frac{(v+q)^2+M^2}{v^2+M^2},\qquad
       \mathcal P_v u=\partial_q(c_v u).
$$
由 $\partial_q\mathscr R(v+q)=-iL_{v+q}\mathscr R(v+q)$，对光滑且支撑离零的快降波 $u(q)$ 有
$$
  L_v^n \int \mathscr R(v+q)u(q)dq
        =(-i)^n\int \mathscr R(v+q)\mathcal P_v^n u(q)dq .          \tag{4}
$$
假设右端所需导数在质量图中快降。先取正质量紧带与有限自旋投影，故即使 $v+q=0$ 也无奇点。因 $c_v$ 是质量谱乘法，换轴中反射不改变它，(4) 可直接迭代。再解除谱带。$c_v$ 与其前两阶导数至多是 $C(1+|q|)^2$，高阶导数为零。因此右侧图范数上盖只需 $u$ 到 $n$ 阶的固定多项式权积分，与 $V\ge1$ 无关。对在零点光滑且无须截断的 $u$ 同一证明适用。

先处理 (2) 中的 $N_v$ 项。对任意固定整数 $n\ge0$，
$$
 \left\|D_v L_v^n\int d(q)\mathscr R(v+q) N_v,dq\right\|
                   \le C_{n,g}.                                     \tag{5}
$$
确实 $c_v-1=(2vq+q^2)/(v^2+M^2)$，它及各导数都有前述多项式上盖再乘 $V^{-1}$。故 $\mathcal P_v^n d$ 与 $d^{(n)}$ 的 $L^1$ 算子范数差至多 $C_{n,g}/V$。因 $\|D_v N_v\|^2=2B V$，此误差有界。余下的积分以 [位置角窗乘子 (3)](../spin.md#把自旋谱乘法化成换轴) 换为 $\mathscr R(v) f_n(L_v)$，算子范数误差仍为 $O_{n,g}(1/V)$，其中
$$
            f_n(x)=\int d^{(n)}(q)e^{iqx}dq=-(-i x)^n g''(x).
$$
此窗光滑紧支且离零。由 [逐枚角尾 (1)](../tail.md#结论) 或其不变概率版本，$\|D_v f_n(L_v)N_v\|$ 一致有界。$1\le V\le 2$ 可直接用 $\|D_v N_v\|$。这证明 (5)。

最后处理 (2) 中的 $\nu(v)v_q$。取实光滑 $\chi$，在零附近为一，支在 $[-2,2]$。把 $u(q)=d(q)\nu(v)v_q$ 分成乘 $\chi(K q)$ 和其补的两项。由 (3) 和 $d(q)=O_g(|q|^{2+l})$，第一项有
$$
     \int\|D_v\chi(Kq)u(q)\|dq\le C K^{-7/2-l}.
$$
第二项的 $j$ 次导数在 $0<|q|\le1$ 至多 $C_{j,g,l}|q|^{5/2+l-j}$，含有截断导数时由 $|q|\asymp1/K$ 得到。无穷端一致快降。取 $n=l+4$，则
$$
     \int\| D_v \mathcal P_v^n((1-\chi(Kq))u(q))\|dq\le C\sqrt K .
$$
把 (4) 用于此项，投影到 $|L_v|>K$ 后乘回 $K^{-n}$，得 $C K^{-7/2-l}$。连同 (5) 及低自旋部分，这给出 (1)。在大角环上对 $|x|^{2s}$ 作二幂求和，配合 [联合谱 (7)](../review/joint.md#概率下的剖面混合) 即得角窗去截断的结论。

## 限制

(1) 没有把 $g$ 趋向整个 $y^2$ 的一致性。若取 $g$ 逐渐覆盖大横向位置，其 Fourier 系数在 $q=0$ 缩窄，分部积分的高阶导数费用会增长。这里未得到 [07 临界角增量](../../20261211-ising-c4-07-radial-comparison/wave/gram.md#剩下的是转动) 的消去。

## 有些阶数确实取到

再用 [半轴角尾 (3)](../side.md#位置侧) 的 Laplace 公式。对 $x>0$，记
$$
      K_n(x)=\left[\iota(J_t-iJ_w)
                          (M^n e^{-xM})\right](x),\qquad n\ge0 .
$$
方括号中 $M$ 是源端变量，外部的 $x$ 在位置乘子 $X$ 的谱表示中取值。在每个正距紧环中，可先用独立的复参数 $z$ 代 $x$，再取 $z=x$。这是该稿所用的一维 Sobolev 对角限制，也可在复右半平面的可数个圆盘上展开 Hilbert 值幂级数，在小同心盘上取各系数模长之和的 $L^2$ 界，得到几乎处处同时全纯的代表。

存在 $c_n\ge0$ 使正半轴的平方范数测度为 $c_n x^{-2n-2}dx$。事实上位置按长度伸缩时，源端质量按倒数变换，
$U_a J_j(M^n e^{-xM})=a^{n+1/2}J_j(M^n e^{-axM})$。在膨胀空间中位置谱段同时扩大 $a$ 倍，故扩大后测度乘 $a^{-2n-1}$，得到上述密度。负半轴用 $J_t+iJ_w$，由反射得到同一系数。

设 $m_l=\int y^l g(y)dy\ne0$，且更低的矩均为零。则
$$
 \lim_{K\to\infty}K^{7+2l}
    \lim_{R\to\infty}\operatorname{av}_R
              E_v(\mathbf1_{|L_v|>K}T_v)
        =\frac{|m_l|^2 c_{3+l}}{2(l!)^2(7+2l)} .                    \tag{6}
$$
内极限只需取充分大 $K$。确实 $A(g)$ 在位置轴上的平方测度没有离零原子。对固定非零点，位置投影本身为零，因为伸缩将它搬到不可数多个不同的点，而膨胀空间可分。故 [联合稿 (7)](../review/joint.md#概率下的剖面混合) 及 (1) 允许用区间窗，内极限即 $\|\mathbf1_{|X|>K}A(g)\|^2$。

设 $x$ 正且大于 $g$ 支撑半径的两倍，则 [半轴角尾 (3)](../side.md#位置侧) 中始终 $x+y>0$，不要求支撑在单侧。于是
$$
       A(g)(x)=-\tfrac12\int g(y)
              [\iota(J_t-iJ_w)(M^3 e^{-(x+y)M})](x)\,dy .
$$
按 $y$ 作 Taylor 展开，首项为 $-(-1)^l m_l K_{3+l}(x)/(2l!)$。在 $x\in[K,2K]$ 上余项的二次范数至多 $C K^{-9/2-l}$。具体换单位 $x=K u$ 后，$u\in[1,2]$，剥去 $K^{-7/2}$ 的波范数，余下是参数 $y/K$ 的 $l+1$ 阶余项。对角限制所需的质量指数及其任一固定阶导数在 $\Re(u+y/K)\ge1/2$ 一致平方可积。负侧同理，首系数模长相同。逐环求和并积分主项即 (6)。

只要 $D>0$，无穷多个 $n\ge3$ 有 $c_n>0$。否则对几乎每个正位置谱点，解析函数
$$
      z\longmapsto [\iota(J_t-iJ_w)e^{-zM}](x)
$$
在 $z=x$ 的所有充分高阶导数都是零，因而是有统一次数上界的多项式。在正距紧环内用固定个数的正实节点插值，可将它读作 Hilbert 值多项式。其范数在 $z\to+\infty$ 至多 $C z^{-1/2}$，故为零。由源端正半轴指数函数的全系性，
$\mathbf1_{X>0}\iota(J_t-iJ_w)=0$。但在共同交换谱中，中心化概率 $\rho$ 若满足 $\rho((0,\infty))=0$ 则必为 $\delta_0$。故 $J_t-iJ_w$ 的像全支在 $\mu(\{0\})=1$ 的谱子空间。由 [07 完整式 (1)](../../20261211-ising-c4-07-radial-comparison/global/vector.md#结论)，$\mu(\{0\})$ 消灭 $J_t,J_w$，只能是两个正交标签皆零，与 $D>0$ 矛盾。

因此在前件成立且 $D>0$ 时，无穷多个 $l$ 的幂次 (1) 对相应紧窗是准确的。这一障碍本身不要求 $B>0$。
