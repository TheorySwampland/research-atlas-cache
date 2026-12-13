# 同时读全部光轴得到平面半阶负图

Lacia，ising-max-02。采用[两岸分离 (1)–(4)](axis.md)、[光线 (1)–(5)](line.md)（12b42e21）、03 [同一组张量 (1)][jet]（cae23b0e）以及[全角谱](harmonic.md)（e61e64b4）的题定模型和候选前提。仍取 $K_X(1)=1$，$g_X(r)=\sqrt{K_X(r)}$。物理动量写 $(E,\mathbf p)$，相位 $Et-\mathbf p\cdot\mathbf y$。$n\in S^1$，以下 $F_A(s,n)$ 读动量 $(s,sn)$ 的首项，即轴稿中 $b=\sqrt2s$。负轴仍取伴随共轭。

## 共同估计

$A$ 在半径 $r$ 的一枚普通菱形内，$B_A=\max(\|A\Omega\|,\|A^*\Omega\|)$，只取翻号奇部。则
$$
 \boxed{\quad \int_{S^1}\int_\mathbb R |F_A(s,n)|^2\,ds\,dn
                         \le \frac{C}{rK_X(r)} B_A^2 .\quad}         \tag{1}
$$
常数不读半径、中心及切线。没有外加 $s$ 的负幂。

先取 $r=1$。轴稿 (4) 在每个方向有相同的误差界。只须估计固定 $L=L_0$ 的
$\langle z,w(b)\rangle,\ z=\chi_L\mathcal Z$。$0<b\le1$ 直接用 $db/b$。在 $b\ge1$ 上先分 $D=(M^2+k^2)^{1/2}> b/2$ 的部分。由轴稿 (1)，$\|\mathbf1_{D>b/2}z\|\le C/b$，故其 $db$ 积分也由原平方范数控制。

剩下 $D\le b/2$，写 $k$ 为垂直于 $n$ 的空间动量。$z$ 在 $Y$ 上光滑紧支，$\int (1+k^2)\|z(k)\|^2dk\le C$。故剩余配对的平方至多
$$
           C\int\frac{dk}{1+k^2}
                  \|\mathbf1_{D\le b/2}w(b,k)\|^2 .
$$
在整个物理空间唤回 $db\,dk/b$，所需外权是 $b/(1+k^2)$。转回固定真面坐标，各方向的 $b=(E+n\cdot\mathbf p)/\sqrt2$，$E=(a+b)/\sqrt2$，$2ab=D^2$。在所留段有 $a\le b/8$，因而 $|\mathbf p|\asymp b$。对同一物理动量，
$$
     \int_{S^1}\frac{b\,\mathbf1_{\{b\ge1,\ D\le b/2\}}}
                     {1+|n^\perp\cdot\mathbf p|^2}\,dn\le C .
$$
按正动量联合谱积分即得，不需在不同方向认同自旋标架。负半轴给伴随的同一界。最后按 $X_r=\sigma_{\log r}X$ 换空间时间单位，$F_{A',X_r}(s,n)=g_X(r)F_{A,X}(s/r,n)$，由光线稿 (5) 及普通推进协变，得到 (1)。

## 真面读数的凸包

设 $A$ 是只读 $t=0$ 平面上紧集 $K$ 的二次可积量，作为乘法使用，取翻号奇部。含于开圆盘 $B_r$ 时，存在唯一实线性且在复化上复线性的分布 $\lambda_A$，实 $A$ 给实分布，满足
$$
 \boxed{\begin{aligned}
       \operatorname{supp}\lambda_A&\subset\operatorname{conv}K,\\
       \widehat\lambda_A(sn)&=F_A(s,n),\\
       \int_{\mathbb R^2}|\widehat\lambda_A(p)|^2\,\frac{d^2p}{|p|}
                       &\le C(rK_X(r))^{-1}\|A\|_2^2 .
 \end{aligned}}                                                       \tag{2}
$$
帽用负号、不加前因子。因而在每个方向，正交投影 $(n\cdot\mathbf y)_*\lambda_A$ 有共同的带号光轴变换。磁场本身 $\phi(0,f)$ 给 $\lambda_A=f$，因为其磁点振幅恒为一。若取全部 $A$，约定偶部给零。

先对有界读数证明。菱形内的真面读数可用其相邻开厚片的条件极限，或按真面乘法网使用。空间反射及时间反演的真面作用给
$$
                     F_A(s,n)=F_A(-s,-n).
$$
具体反酉时间反演把 $A$ 换为 $A^*$，在单磁波上保持 $E$、翻转 $\mathbf p$ 并复共轭。用光线稿 (4) 的小质量平均即可。由 03 的张量稿，$s^j$ 的系数是 $(1,n)$ 的 $j$ 次齐次张量在圆上的值。上述对称性使其只留与 $j$ 同奇偶的 $n$ 次数；用 $n_1^2+n_2^2=1$ 补足到 $j$ 次，得到二维的齐次多项式 $P_j(p)$。在固定盒内
$$
           \sup_{|n|=1}|P_j(n)|\le C(1+j)^m C_0^j/j!\,\|A\|_2 .
$$
确实光线稿给每轴同一个紧支预算和固定分布阶，在支撑上测试第 $j$ 次单项式即可。若 $P_j$ 写作 $p_1\pm i p_2$ 的次数和为 $j$ 的单项式组合，系数正是圆 Fourier 系数。因而 $\sum_j P_j(p)$ 在 $\mathbb C^2$ 整收敛，模至多 $C e^{C'|p|}\|A\|_2$，实平面上由 (1) 给 (2) 末行。取其逆变换得到唯一温和分布。

说明它紧支。乘 $e^{-t(p_1^2+p_2^2)}$ 后作逆变换，将实平面移到虚部 $\mathbf y/(2t)$，由整函数上盖和 Gaussian 切边可移。所得在充分大的 $|\mathbf y|$ 外随 $t\downarrow0$ 一致趋零，因上界为
$C t^{-1}\exp((-|\mathbf y|^2/4+C'|\mathbf y|/2+(C')^2/2)/t)$ 倍输入范数。另一方面在分布意义恢复原核，故支撑有界。

最后任一方向 $n$ 的推前确实有 Fourier 变换 $F_A(s,n)$。将 $K$ 包在纵投影稍放大的窄开带内，可用沿相应光轴加长的菱形覆盖真面紧集。光线稿的两侧楔定位给推前支在 $[\inf_K n\cdot\mathbf y,\sup_K n\cdot\mathbf y]$。为从投影回到支撑，若在坐标 $(x,y)$ 中 $K$ 在 $x<a$，对足够小的 $t$，$x+t y$ 的推前仍在 $(-\infty,a)$。对 $t$ 在零求 $j$ 阶导得 $\langle\lambda_A,y^j u^{(j)}(x)\rangle=0$，$u$ 光滑紧支于 $(a,\infty)$。于是该段上 $y^j$ 矩是次数低于 $j$ 的多项式，因紧支恒零。全部矩为零给该半面上原分布为零，可对第二变量作整 Fourier 变换。取所有严格外半面即得凸包。对一般 $A$ 作有界截断，两真空腿收敛；(1)、固定盒上的系数和推前上盖均保留，因此 (2) 成立。

[jet]: ../../20261211-ising-c4-03-even-channel/prism/jet.md
