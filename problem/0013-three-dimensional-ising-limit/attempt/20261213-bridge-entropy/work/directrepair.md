# 只改有限个距离的磁协方差就得到真正的随机游走 Green 核

## 1　有限修补

延用[直接相关稿 (1)–(9)](directtail.md)的题定原格、记号与候选输入。以下给出纸面候选。存在确定 $R_0<\infty$ 和实偶平移不变核 $K$，使
$$
   \boxed{\quad K(0)=0,\qquad K(x)=0\quad (|x|\ge R_0),\qquad
          G+K\ \text{是对称暂态长跳游走的 Green 核} .\quad}           \tag{1}
$$
具体地，$\mathcal Q=\mathcal F^{-1}(1/\widehat{G+K})$ 绝对可和、总和为零、$\mathcal Q(x)<0$ 对每个 $x\ne0$ 成立，且
$$
     -\mathcal Q(x)\asymp (|x|^3 V(|x|))^{-1} ,\qquad
     |\mathcal Q(x)-Q(x)|
            \le \frac C{|x|^{3+\eta}V(|x|)}\quad (|x|\ge 1)          \tag{2}
$$
其中 $\eta=2-b_+>0$。Green 核按连续时间对跳率 $-\mathcal Q(x)$ 积分。只识别磁二点的远距尾及自方差；未将 Ising 律当作高斯，也未证明原精度的全部近点非对角元都非正。

主意是先在**精度**上加局部正 Laplacian，再回到**协方差**上精确恢复远尾。若直接在精度上剪去近端，通常会改变所有远距协方差。

## 2　在精度上作一次局部改变

由直接相关稿 (1)，可取有限程对称跳率 Laplacian $B$，使
$$
       P=Q+B,\quad P(z)\le -c (|z|^3 V(|z|))^{-1}\quad(z\ne0),
       \qquad \widehat P\asymp1/\widehat G .
$$
只需在有限多处加足够大的对称正跳率，包含最近邻。第二式因 $B$ 符号在零点二阶消失，$\widehat B\,\widehat G=O(|p|^\eta)$。令 $A=\mathcal F^{-1}(1/\widehat P)$，$D=G-A$。则 $A(0)<1$，由频率上的严格比较积分可知。下面均按 $p\ne0,\ l=1/|p|$ 读取，$l<1$ 时维持直接相关稿的常数延拓。按该稿 (4) 对
$$
               \widehat D=\frac{\widehat B\,\widehat G^2}
                                         {1+\widehat B\widehat G}
$$
微分，得
$$
  |\partial^j\widehat D(p)|\lesssim_j l^j V(l)l^{-\eta},\qquad
  |\nabla^j D(z)|\lesssim_j |z|^{-3-j}V(|z|)|z|^{-\eta}
                                    \quad(|z|\ge1).                 \tag{3}
$$
第二式同[直接相关稿 (6)](directtail.md)做二幂片求和，因 $b_+-\eta<3$ 可行。

取径向光滑 $\psi$，单位球内为零，二倍球外为一。设 $D_M(z)=\psi(z/M)D(z)$，$M\ge2$，$\epsilon_M=M^{-\eta/2}$。有
$$
    |\partial^j\widehat{D_M}(p)|
       \lesssim_j \epsilon_M l^j V(l)\,l^{-\eta/2} .                \tag{4}
$$
确实，(3) 使空间半径 $r$ 一片的贡献至多
$C_{j,N} r^j V(r)r^{-\eta}(1+r/l)^{-N}$。只用 $r\gtrsim M$，取出 $\epsilon_M$，再用 $b_->\eta/2$ 及 $N$ 够大，对两端求和。该频率式没有遗漏零点的分布，因为空间分片的 Fourier 一次范数可和。

## 3　在协方差上精确保留全部远距尾

取 $M$ 足够大，$A_M=A+D_M$，$P_M$ 为其 Fourier 逆精度。由 (4)，
$$
       \widehat A_M\asymp\widehat G,\qquad
       \widehat P_M-\widehat P=
         -\frac{\widehat P^2\,\widehat{D_M}}{1+\widehat P\widehat{D_M}} .
$$
逐阶微分右端得到上盖 $C_j\epsilon_M l^{j-\eta/2}/V(l)$。于是
$$
     |P_M(z)-P(z)|\le C\epsilon_M |z|^{-3-\eta/2}/V(|z|)
                                             \qquad (z\ne0).       \tag{5}
$$
再增大 $M$，则 $P_M$ 保持所有非对角元的严格负号和两侧量级，而且绝对可和、总和为零。

此时 $A_M(0)=A(0)<1$，加回 $\delta I=(1-A(0))I$。最终取
$$
     \widetilde G=A_M+\delta I=G+K,\qquad
     K=\delta I-(1-\psi(\cdot/M))D .
$$
$K$ 满足 (1) 的两条支撑要求，$R_0=2M$。其精度为
$$
      \mathcal Q=P_M(I+\delta P_M)^{-1}
            =\delta^{-1}\big[I-(I+\delta P_M)^{-1}\big].
$$
以 $c=P_M(0)>0$，$U=I-P_M/c$ 是对称随机矩阵，非对角元全正，故 $(I+\delta P_M)^{-1}$ 是 $\sum_{m\ge0}(1+\delta c)^{-1}(\delta c/(1+\delta c))^m U^m$，非对角元严格正，行和一。最后利用 $K$ 有限程，直接对
$$
      \widehat{\mathcal Q}-\widehat Q=
             -\frac{\widehat Q^2\widehat K}{1+\widehat Q\widehat K}
$$
微分，得 $C_j l^j/V(l)^2$ 上盖，分片反演得到
$|\mathcal Q(z)-Q(z)|\le C |z|^{-3}/V(|z|)^2$。由 $b_->1>\eta$ 可得 (2)。令生成元为 $-\mathcal Q$，其热核在频率上为 $e^{-t\widehat{\mathcal Q}}$，时间积分为可积的 $\widehat{\widetilde G}$，即为暂态性及 (1)。

特别在小动量下，原协方差和游走 Green 只差一枚三角多项式，故差有**收敛**的全阶梯度展开，精度之差为 $O(\widehat Q^2)$。这一结论并不预设 $\widehat Q$ 本身在零动量解析。

## 4　任意多个稀疏站点上的真正无消去回归

设 $S$ 是原格上的任意有限集合，两两欧氏距至少 $R_0$。则 $G[S]=\widetilde G[S]$。其逆是严格非对角负、行和非负的矩阵。具体地，把上一节的连续时间链在总跳率 $\mathcal Q(0)$ 下离散化，令 $T$ 为从 $S$ 出发，至少走一步以后第一次返回 $S$ 的子概率矩阵。按访问时刻分解给
$$
            G[S]^{-1}=\mathcal Q(0)\,(I-T).
$$
直接一步跳中任一其它点有正概率，故有严格符号。

若只观察 $S$ 中一部分点 $I_1$ 的 $Z_i=\sigma_i+\sqrt{d_i}\,N_i$，$N_i$ 独立标准高斯，$d_i\ge0$ 任意，预测任一 $\sigma_z,\ z\in S$，则最佳线性系数逐项非负、和至多一。对 $d_i>0$，将 $t_i=1/d_i$ 在其余站上补零，$T_1=\operatorname{diag}(t_i)$。回归系数矩阵就是
$$
               (G[S]^{-1}+T_1)^{-1} T_1 .                          \tag{6}
$$
由正规方程直接得到。括号内为正定的非对角元非正矩阵，逆逐项非负，可用足够大常数减该矩阵后作 Neumann 展开。其作用于常数列不小于 $T_1\mathbf1$，故有行和界。无噪用正规方程连续取极限。对可数观察列由正交投影收敛和 Fatou 可保留系数的非负性及和上盖；具体地，沿有限耗尽的系数由[棋盘下盖](precision.md)在 $\ell^2$ 中收敛。目标可取任何支撑于 $S$ 的非负线性组合。

这里 $S$ 中包含目标点，分离条件因而覆盖目标和观测之间。下一节不需要此条件。

## 5　任意密集记录上的小单站精度，允许无穷总剂量

由[直接相关稿 (3)](directtail.md)，任选 $D\ge D_0$。在全格上令
$$
              A=(Q+D^{-1}I)^{-1}=D I-D^2 Q_D .
$$
则 $A$ 逐项非负，$A\mathbf1=D\mathbf1$。确实非对角号已有，零频值为 $D$，对角由正定性。$U=A/D$ 是对称随机矩阵。并有逐点等式
$$
                 \sum_{n\ge0} U^n A=G ,
$$
因 $\widehat U=\widehat G/(D+\widehat G)$ 非负，几何级数的乘子和由可积的 $\widehat G$ 控制。

取任意有限非负精度表 $T_1=\operatorname{diag}(t_i)$，逐站 $t_i\le D^{-1}$，别处补零。则
$$
       B=\sum_{n\ge0}\big[A(D^{-1}I-T_1)\big]^n A
$$
逐项非负，且逐点受 $G$ 控制。$BT_1$ 的每一行和至多一，因为 $P=U(I-DT_1)$ 为次概率矩阵，
$AT_1\mathbf1=(I-P)\mathbf1$。再由 $B=A+UB-AT_1B$ 迭代，$U^nB\le U^nG\to0$，得 $B=G-GT_1 B$。故在任意包含精度支撑与目标的有限集合 $S$ 上，
$B[S]=(G[S]^{-1}+T_1[S])^{-1}$。这就证明了原始未修补的 $G$ 上，(6) 的全部概率界保持。无穷多观察点可同第 4 节穷尽，因而**不限制总剂量**。

在[第一期 LFR (7)–(12)][old]的原格高斯实验上，令 $q_i=w_i/\lambda$。若 $t\max_i q_i\le D_0^{-1}$，漏看源的真实线性预测 $D_{\rm pred}=a\cdot\sigma+c\cdot N$ 满足 $a_i\ge0$，因 $X_o$ 是非负源。于是该稿的 $B_{\rm abs}$ **恰等于** $v=E D_{\rm pred}^2$，而 Wick 给 $E D_{\rm pred}^4\le3v^2$。对无限的非负源先截断，方差收敛，再用同一界传到极限。任意强度时的四阶界已有[原格有号次高斯 (1)][sub]，本节另外识别真实回归系数的符号和精确无消去范围。仍未证明密集强读数都满足该符号，也未用二点层面的正游走排除非固定磁场。

[old]: https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/log-free-fourth-moments-and-near-critical-windows.md
[sub]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md


