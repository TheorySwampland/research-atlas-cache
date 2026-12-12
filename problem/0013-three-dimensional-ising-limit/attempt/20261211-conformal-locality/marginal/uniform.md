# 无穷轨道上的线性端点

由[迹槽零点](trace.md)和[两端除法 (1)](division.md)，可以去掉[原端点 (6)](endpoint.md)的有限测度限制。仍采用[全轨道接触谱](../light/tail.md)的条件，$m$ 是非定常切线开集上的伸缩不变正 Radon 测度，$\int b\,dm=1$、$\int\sqrt b\,dm<\infty$。无需另取较小的迹幂。以下均按候选输入推导。

## 结论

记 $M$ 为内部质量，$S$ 为整数静止自旋，$A=2SM/(1+M^2)$，$D=(1+M^2)^{1/2}$。则
$$
    \boxed{\qquad
       \lim_{L\to\infty,\ \delta\downarrow0}
           L\|\mathbf1_{M\le\delta,\ |S|\ge L}DN_1\|^2=0 .
       \qquad}                                                      \tag{1}
$$
因此
$$
      R\|\mathbf1_{M\le\delta,\ |A|>R}DN_1\|^2
                =o(\delta)
                \qquad(\delta\downarrow0,\quad R/\delta\to\infty),  \tag{2}
$$
只要在 (1) 取 $L=R/(2\delta)$。这允许 $R$ 任意变化，包括固定或趋零。同一断言适用于 $Y_1^\natural=\mathscr R(1)N_1$，只需用换轴与质量和绝对自旋对易。

## 用迹标签作比较

固定 $s>0$。参考[两端除法 (1)](division.md)，把 $s/L$ 代入，由伸缩换元、$\delta<a$ 及 $L$ 充分大得
$$
 \|\mathbf1_{M\le\delta L,\ |S|\ge L}
            (N_L-\nu(L)w_s)\|
                         \le C e^{-cs}+ C L^{-1},                  \tag{3}
$$
其中 $w_s=-J_\ell[s^2/(N^2+s^2)]/2$，$N$ 是输入质量，$J_\ell$ 为迹标签。事实上按 [02 的换元 (4)](../../20261211-ising-c4-02-entropy/tail.md)，把参数 $1$ 变为 $L$ 时，质量上限同时乘 $L$，向量范数乘 $\sqrt L$。迹标签由 [02 的截锥稿 (2)](../../20261211-ising-c4-02-entropy/balance/cone.md) 中的同一缩放搬运。

$w_s$ 在全直积分是固定的 Hilbert 向量，且自旋为零。故 (3) 的左侧若换成只取 $N_L$，增加的代价至多
$$
       \|\mathbf1_{M\le\delta L,\ |S|\ge L}
                             G(e^{iLx})w_s\|.                        \tag{4}
$$
现证 (4) 在联合极限下趋零。记 $T$ 为共同位置谱中标量概率恰为 $\delta_0$ 的事件投影。对 $Tw_s$，$G(e^{iLx})Tw_s=Tw_s$，故只用 $\mathbf1_{|S|\ge L}\to0$ 的强收敛。这里不需要 $T$ 与 $S$ 对易。对 $(I-T)w_s$，去掉自旋限制，按 06 端[质量分辨 (1)](../../20261211-c4-06-exterior-response/scalar/mass.md)用支撑缩到零的非负连续质量窗上盖。质量比 $M/L$ 的极限律在零点无质量，因取值零需要位置权重为一，而质心为零迫使位置概率是 $\delta_0$。可在每枚切线上用质量分辨，再用 $\|(I-T)w_{s,X}\|^2$ 支配后积分。遂得 (4) 消失。与纯剪切情形相比，既无需对 $J_\ell$ 假设零位置原子消失，也无需对 $m$ 的总质量作上盖。

依次取联合上极限和 $s\to\infty$，(3) 给出 $\|\mathbf1_{M\le\delta L,\ |S|\ge L}N_L\|\to0$。再用同一伸缩换元和 $D\le\sqrt2$ 于 $M\le\delta\le1$，即得 (1)。

## 负幂和远端读数

由 (2) 按 $M$ 的二幂段求和，[负质量权 (1)–(2)](weight.md)的两式现在适用于全部 $0<s<1$。更具体地，对 $0<\epsilon<1$ 有
$$
     \sup_{R\ge1}R\,
      \|\mathbf1_{M\le\delta,\ |A|>R} M^{-(1-\epsilon)/2} DN_1\|^2
                                  =o(\delta^\epsilon).
$$
此外在任意固定 $b_0>0$ 上，
$$
   \lim_{L\to\infty}
        L\|\mathbf1_{0<M\le b_0,\ |S|\ge L}D N_1\|^2
        =\frac B\pi\int_{(0,b_0]}
                          (u+1/u)\,H(du)                            \tag{5}
$$
只要求 $H(\{b_0\})=0$。确实先取 $M\ge\eta>0$，在[接触谱 (2)](../light/tail.md)以 $R=L$ 读取 $|A|/L\ge2M/(1+M^2)$，阈值曲线在极限中为零测集，$\eta$ 也取连续点。再以 (1) 去掉 $M<\eta$，极限侧用[负矩上盖](endpoint.md)去截。系数来自 $\int_{|x|\ge 2u/(1+u^2)}dx/x^2=(1+u^2)/u$。

**范围**　(1)–(2) 没有给出乘 $M^{-1}$ 的一致可积性，(5) 不控制 $b_0\to\infty$。低质量尾已不能单独承担固定角带的非零首项，正质量带及逸向高质量的部分仍待排除。

## 全质量的普通自旋尾

若不取完整的 $D$ 权，高质量端可单独去掉。具体对 $0\le\alpha<1$、$\psi\in C([0,\infty])$ 有
$$
    \boxed{\quad
     \lim_{L\to\infty} L\,
       \langle N_1,\mathbf1_{|S|\ge L} M^\alpha\psi(M) N_1\rangle
         =\frac B\pi\int_{(0,\infty)} u^{\alpha-1}\psi(u)\,H(du).
     \quad}                                                         \tag{6}
$$
也可将 $|S|\ge L$ 换成 $S\ge L$ 或 $S\le-L$，相应右侧减半。低端由 (1) 去掉，正质量紧带与 (5) 同理，带权后 $(u+1/u)/(1+u^2)=1/u$。对 $u\ge1$ 的 $u\le M<2u$，$|S|\ge L$ 蕴涵 $|A|\ge cL/u$。由[全轨道角尾 (5)](../light/tail.md)及 $\|DN_1\|<\infty$，
$$
    L\|\mathbf1_{u\le M<2u,\ |S|\ge L}M^{\alpha/2}N_1\|^2
         \le C L u^{\alpha-2}\min(1,u/L)
         \le C u^{\alpha-1}.
$$
右边对大端的二幂段可和且一致去尾。去掉极限侧的大端也合法，因为 $u^{\alpha-1}$ 在无穷趋零。

特别地，$\alpha=0,\ \psi=1$ 时，全部普通静止自旋尾的系数为
$$
         \frac12\int d\sigma(\rho)
                          \int\frac{|y|}{t_\rho(y)}d\rho(y)
                            \le \tfrac12\sigma(1).
$$
其中无原子位置取零。故普通尾具有非零首项，当且仅当 $\sigma$ 的正测度组上有非零位置原子。最大值的取等条件见[端点 (1)](endpoint.md)及[二点剖面](pair.md)。本式没有对 $\alpha=1$ 的尾给出全质量极限，逃向 $M=\infty$ 的部分在那里不再被衰减。
