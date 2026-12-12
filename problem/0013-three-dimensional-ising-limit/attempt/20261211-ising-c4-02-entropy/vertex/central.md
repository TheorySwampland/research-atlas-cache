# 未除磁二点的光面交换子在能带上趋于标量

Lacia，ising-max-02。逐一条题定实际切线，采用[局域元集中 (1)–(5)](concentration.md)、[长窗 (1)–(4)](oscillator.md)和 t16x [磁场能量图 (2)–(3)][energy] 的候选前提。$H=(a+b)/\sqrt2$，$P_E=\mathbf1_{H\le E}$。磁翻号和局域性均在同一增广网内。

## 有幂次的交换关系

保留长窗稿的 $B_i$，但本节只要求 $A_i=\phi(F_i)$ 具有共同紧的转移动量，**不要求 $\Delta a$ 有符号**。固定 $\epsilon>0$，有
$$
 \boxed{\quad
 \left\|\big([B_i,B_j]-\omega([B_i,B_j])\big)P_E\right\|
                      \le C_{\epsilon,E} L^{-1/2+\epsilon}.
   \quad}                                                          \tag{1}
$$
任意一枚可换为伴随。对共同有界的 Schwartz 族及有界横调制频率一致。当缺少严格正转移时，(1) 只给交换子，不把一般乘积换成真空值。

先说明两枚 $A_i(x),A_j(y)$ 本身在固定能带之间的二点估计。令 $|x-y|\le D$，$D\ge1$。各自的时空测试在距中心 $2D$ 内截断，内半径 $D$ 不变，关于任意固定能带端点，配对误差 $O_p(D^{-p})$，任意 $p$。实虚部分开，对截断后的实磁场用自伴谱截断至 $D$。在任一固定能带上，作用一个场时的范数误差至多 $C_{p,E}D^{-p}$，因为各次幂在该带上有共同上盖。确实每枚场去掉本身的平移后属于固定有界 Schwartz 族，按[能量界 (2)–(3)][energy]及对时间平移求导，从一个正整数能量图到相差固定阶的较低图有共同上盖。有限次复合后从能带取得任意所需矩。两个场分别移向两个测试槽即可，真空项同理。

截断乘积是同一个半径 $C D$ 菱形内的有界翻号偶元，范数 $O(D^2)$，因为谱截断用奇函数。对半宽 $w$ 的任意两个 $k$ 窗 $P_1,P_2$，普通能量有固定上端，由[集中 (5)](concentration.md)得
$$
  \|P_1(A_i(x)A_j(y)-\omega(A_i(x)A_j(y)))P_2\|
               \le C_p\big(D^3\sqrt w + D^{-p}\big).               \tag{2}
$$
这里 $D$ 同时用作实空间截断半径和谱截断高度，两次均可在原测试去掉平移后取一致常数。对 $|x-y|>D$ 用长窗稿的交换子快降，不需分别估两项。

将 $\widehat f_i$ 截到 $[-2D,2D]$，保持 $[-D,D]$ 不变，误差对交换子及其真空值为 $O_p(D^{-p})$，因长窗稿积分界只需两份横窗的二次范数。$A_i$ 的紧转移保证输出能量仍有固定上端。以宽 $D/L$ 对 $k$ 分格，积分后每对块用 (2) 及 $|x-y|\le D$ 的长度，余段用快降，得
$$
                C_p(D^{9/2} L^{-1/2}+D^{-p}).
$$
由 Fourier 截断，每行每列非零块数有共同上界。取 $D=L^\kappa$，$0<\kappa<2\epsilon/9$，再取 $p$ 充分大，证 (1)。未用长窗稿的实时间定性逼近。

## 零面上的绝对误差

$\sigma_i$ 实有界，$m_i\in C_c^\infty(\mathbb R^2)$，$f_i$ 光滑紧支，允许共同有界族。令
$$
   T_i=m_i(\operatorname{ad}_a/q^2,\operatorname{ad}_b)
                            \phi(e^{iq\sigma_i y} f_i),\qquad
   R_q=\mathbf1_{\{a\le C q^2,\ b\le C\}} .
$$
给定任意 $\epsilon>0$，
$$
 \boxed{\quad
    \|([T_i,T_j]-\omega([T_i,T_j])) R_q\|
        \lesssim_{\epsilon,C}
             h_X(q)^2 q^{-1/2+\epsilon}
                   \lesssim q^{2\beta-3/2+\epsilon},
       \qquad h_X(q)^2=K_X(1/q)/q .
    \quad}                                                         \tag{3}
$$
在 $(a',b',k')=(a/q^2,b,k/q)$ 的单位，转移的前两坐标紧支，输入也已在共同能带，故每一份所需 $k'$ 转移可加固定光滑紧截断。缩放后即 $h_X(q)$ 乘上 (1) 的长窗，$L=q$。这给 (3)，包括乘积内的中间波。由于 $\beta<3/4$，可取右边为严格负幂。特别 $\sigma_i=0$、$m_i$ 在法向零点不消失时仍有 (3)，真空标量本身未必收敛。

当两枚 $T_i,T_j$ 各有严格正的法向转移下端 $d q^2$ 时，在共同 $P=\mathbf1_{\{a\le d q^2/2,\ b\le C\}}$ 上有
$$
            \|P T_i^* T_j P-\langle T_i\Omega,T_j\Omega\rangle P\|
                              =O(q^{2\beta-3/2+\epsilon}).           \tag{4}
$$
即使真空项为零或很小也成立。例如 $m_i$ 的实真空支撑上 $\gamma>0$、$2\alpha\gamma\ge\sigma_i^2$ 不可达且留严格余量时，$T_iP$ 的普通范数就是幂小量。式 (4) 与只对 $T_i/h_X(q)$ 的收敛不同。

## 两枚严格降纵动量的裸场

设 $\chi_i\in C_c^\infty(-\infty,0)$，$f_i$ 固定，$C_i=\chi_i(\operatorname{ad}_b)\phi(f_i)$ 为 t16w [负转移 (1)、(5)][negative] 的裸场。在固定普通能带之间有
$$
                         P_E C_1 C_2 P_E=P_E C_2 C_1 P_E .         \tag{5}
$$
具体第一枚作用后在固定 $b$ 带的 $\mathcal E_s$ 内，可取 $\delta_+/2<s<(1-\beta)/2$，$\delta_+=\beta-1/2$，足供下一枚按负转移稿 (5) 作用。为由 (3) 得此式，取 $m_i(x,y)=\rho(x)\chi_i(y)$，$\rho$ 紧支光滑并在零附近为一。转移带积分给平移共轭的加权平均。由负转移 (5) 它们在上述相应图间一致有界；用 $e^{it a/q^2}$ 在两图的强连续性，逐个强收敛，故两种乘积均强收敛于原能带输入。两者真空值恒零。于是 (3) 证明 (5)，无需插入两横窗之间的间隙。这里没有将正转移裸场当成普通算子。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
