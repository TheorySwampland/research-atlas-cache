# 反轴质心分离给出无符号转移的磁槽配对

Lacia。固定题定模型一枚实际切线。用 02 [低质量与角尾 (1)–(2)][spin]（d0a59308）、[全带半阶 (1)][feedback]、[全自旋首项 (1)][uniform]、本端[负转移 (7)–(8)](../marginal/negative.md)、[反轴姿态](../shellflux/shift.md#换回正向适配标架)和所列候选上游。这里只用实正参数预解式。内积第二槽线性，$2ab=M^2+k^2$，$Q=\Lambda^2,\ \Phi=J_X1$，$\delta=\beta-1/2<1/4$。

## 右槽和左槽

固定 $I<J$，$i_0,j_0$ 分别光滑紧支在其中。外端是
$$
      T\xi=\int\overline{i_0(y)}\phi(0,0,y)\xi\,dy .
$$
$\xi$ 支在 $b\le C$，关于平移和保持 $a$ 的零旋转生成元 $N$ 有全部固定阶图。用 $\mathfrak p(\xi)$ 表其中有限个图范数之和，次数可按所需误差选。以下的 $b$ 窗 $\chi$ 光滑紧支于正轴，作用在 $T\xi$ 的输出或与之配对的磁槽，**不要求 $b$ 转移有符号**。

固定整数 $j\ge2$，记
$$
 \begin{aligned}
   V_{R,j}&=J_X[(1+m^2/R^2)^{-j}],\\
   B_R&=\frac{R^2}{4j} Q V_{R,j}+\tfrac12 V_{R,j+1},\\
   d_j(R)&=\tfrac12+\frac{R^2}{4j}\mathfrak c_X(Q V_{R,j}),\\
   R&=(2b/\epsilon)^{1/2},\qquad
   F_\epsilon(b,k)=\chi(b)\widehat j_0(k)
                                   (B_R-d_j(R)\Phi).
 \end{aligned}
$$
这里 $R$ 在读波时逐 $b$ 取值。单槽配对有幂小量，
$$
 \boxed{\qquad
     |\langle T\xi,F_\epsilon\rangle|
                     \le C\epsilon^\gamma\mathfrak p(\xi)
                     \quad(0<\epsilon\le1) .
       \qquad}                                                      \tag{1}
$$
配对按质量二幂带相加。对 $\chi(b)\widehat j_0(k)\Phi$，即使乘任一有固定有限次对数导数上盖的 $b$ 乘子，逐带配对也绝对可和，总数至多 $C\mathfrak p(\xi)$。上述常数只需横窗及 $\chi$ 的有限个光滑半范数和固定支撑盒。

## 反轴质心

在 $b$ 标架用 $Y=i\partial_k$（固定 $b$）。在 $a$ 标架用 $Z=N/a=i\partial_k$（固定 $a$），只于正质量取。$Z$ 与 $a,M$ 强对易。取 $\omega$ 为一枚光滑紧支实窗，在 $I$ 邻域为一、在 $J$ 邻域为零。置 $\Pi_L=\mathbf1_{L\le M<2L}$，$L=2,4,\ldots$，$\Pi_1$ 取 $0<M<2$。取 $\chi_1(b)$ 为光滑紧窗，在 $\operatorname{supp}\chi$ 上为一。则
$$
 \begin{aligned}
    \|\Pi_L\chi_1(b)T\xi\|&\le C L^\delta\mathfrak p(\xi),\\
    \|\Pi_L(1-\omega(Z))\chi_1(b)T\xi\|
                           &\le C_n L^{-n}\mathfrak p_n(\xi).
 \end{aligned}                                                      \tag{2}
$$
第一行由负转移稿 (7) 用于 $a\asymp A$ 的高输出，给 $C A^{\delta/2}$。纵频窗在固定转移带上取一即可。输入 $a>A/8$ 的尾由点图支付。再在 $k$ 上分段，对 $k$ 的任意固定次幂将横平移微分移到 $i_0,\xi$。$|k|\lesssim L$ 只需 $A\lesssim L^2$，其余段用微分的快降。低质量端包括有界 $a$，用点型。

第二行的几何事实是 $N-ay$ 固定磁点 $(0,0,y)$。故在图配对中
$$
   (N-ay)^n\phi(0,0,y)\xi=\phi(0,0,y)(N-ay)^n\xi .
$$
先以群等式在平移图上写，再在光滑测试间微分。对 $\chi_1(b)$ 作 $n$ 次以内的对易，$l$ 次导数项在 $a\asymp A\ge1$ 上至多 $C_l A^{l/2}$，因 $[N,b]=ik$，$[N,k]$ 为常数乘 $a$，且在 $b$ 紧带有 $|k|\lesssim\sqrt A$。在 $(1-\omega(Z))$ 一侧使用
$$
    1-\omega(Z)=\frac{1-\omega(Z)}{(Z-y)^n}\,a^{-n}(N-ay)^n .
$$
前面的分式可在 $y$ 上光滑展开，所有固定次 $y$ 导数关于 $Z$ 一致有界。把 $\chi_1$ 移过的各项在 $a\asymp A$ 上都可用第一行前的 $A^{\delta/2}$ 上盖，最多多出 $A^{n/2}$。$Z$ 的乘子虽不保 $b$ 带，已经放在限带之后且保持 $a$。$M\asymp L$ 和右侧 $b$ 带给 $A\gtrsim L^2$，按 $A$ 求和即证。$L=1$ 时直接用第一行。

## 带内自旋和换轴

令 $u_R$ 分别取 $B_R,\ d_j(R)\Phi$，也可取任一固定阶对数 $R$ 导数。$R\ge1$，$0<s<1/2$，则
$$
 \boxed{\quad
     \|\Pi_L(1+|S|)^s u_R\|\le C_s h_X(L),
       \qquad h_X(L)=\sqrt{K_X(1/L)/L}.
       \quad}                                                       \tag{3}
$$
$S$ 为带号静止自旋。$L\le R$ 的非零自旋用 02 角尾 (1)，先取略大于 $s$ 的允许指数，再按自旋二幂段求和。零自旋及一致有界的 $d_j(R)$ 用全自旋首项，具体有
$$
       \|\Pi_L(B_R-d_j(R)\Phi)\|
                      \le C h_X(L)(L/R)^{\eta_*} \quad(L\le R)      \tag{4}
$$
其中 $\eta_*>0$ 可减小。证明为把[热单槽 (2)](../marginal/curvature.md)证明中的质量带估计按 $t^{j-1}e^{-t}dt/\Gamma(j)$ 积分。$L>R$ 时在 $1/R$ 单位下用 02 全带半阶 (1) 第一行，回原单位得到 $C_s h_X(R)(R/L)^s$ 的非零自旋上盖。普通范数由长度指数尾给 $C h_X(R)$，磁点部分另付 $C h_X(L)$。导数只是固定多个相邻预解幂。若 $\chi$ 上有 $R<1$，因 $\epsilon\le1$ 仍有固定正下限，常数可增加。

对 $F=\chi(b)\widehat j_0(k)u_R$ 有
$$
       \|\Pi_L\omega(Z)F\|\le C_s L^{-s}h_X(L).                     \tag{5}
$$
确实 $\omega(Y)F=0$。把 $\omega$ 作 Fourier 积分，比较 $e^{itZ}$ 与 $e^{itY}$。二者都是 $k$ 位移。在前者的 $a$ 标架中，改回原标架时须将 $b$ 换成
$b'=b(M^2+(k-t)^2)/(M^2+k^2)$，再乘两份换轴的比。该比在静止角 $l$ 上由
$((k-iM)/(k+iM))^l$ 的两个实平移值相除，可能取逆，横反射相消。因此它与一之差至多 $C\min(1,|t||l|/L)$，按 (3) 支付。另有
$|\log(b'/b)|\le |t|/L$。在固定 $k,M$ 下，$db/b$ 是对数平移的 Lebesgue 测度，可先用一维平移差的二次积分估计再按谱积分。故 $b$ 替换只用一次对数导数版 (3)。两项合计至多 $C_s(1+|t|) L^{-s}h_X(L)$。此处 $L\ge2$，$L=1$ 直接用普通范数。得到 (5)。

## 合并

在 $\Pi_L$ 内读内积，把 $1=\omega(Z)+(1-\omega(Z))$ 分配到右槽和左槽。由 (2)、(3)、(5)，每一项至多
$$
             C_s\mathfrak p(\xi) L^{2\delta-s},\qquad
                               2\delta<s<1/2 .
$$
这给绝对可和。对于 (1)，当 $L\le \epsilon^{-\lambda}$，$0<\lambda<1/2$ 足够小时先用 (4) 及 (2) 首行；其余用上述和式。两处均有严格幂。这里没有把 $\Pi_L$ 或 $Z$ 的投影误作保留光面位置谱的算子。

[spin]: ../../20261211-ising-c4-02-entropy/vertex/spin.md
[feedback]: ../../20261211-ising-c4-02-entropy/pencil/feedback.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
