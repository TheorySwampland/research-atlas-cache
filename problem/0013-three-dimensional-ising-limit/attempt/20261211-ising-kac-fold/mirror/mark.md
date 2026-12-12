# 第一层根给出真面随机能量测度

仍取[原格](../ATTEMPT.md)和任一方差一实际切线。采用 05 端[热浴非线性标定 (2)–(5)][entropy]、[短时环境 (1)–(3)][root]、[随机测度 (1)–(8)][measure]、[两点核 (1)–(4)][kernel]、03 端[重权混合][mix]、[两端秩一][annealed]和各自的候选输入。目标是恢复**同一份真实面记录中**的双点积分，只有均值标定还不够。文中全按条件推导。

并行稿 07 端[格点质量 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/review-heat/mass.md)也给出了下文 (1)，其中还允许乘子读根，取该稿 $C=a_0\theta$ 即可。下文保留从外侧重权比较得到的证明及分离核的联合版本。

## 两种层记录

写 $\xi$ 为原格零层，$s_i$ 为其上方第一层的自旋，$\Gamma_\xi$ 为给定 $\xi$ 后的上侧协方差。令 $D_i$ 为零层单站半差，
$$
  a_i=\operatorname{Var}_\pi(\xi_i\mid\xi_{\ne i}),\quad
  G_i(J)=D_i E[J\mid\xi]=\kappa_i\Gamma_\xi(s_i,J),\quad
                       \kappa_i=(2s r_i)^{-1}
$$
用[翻转公式 (1)](flip.md)。$a_i,\kappa_i$ 在固定正界间。$H=A_1^0$ 为 05 的正高度磁参考，$H_y=A_1^y$ 为移动参考，$A_r^y$ 为同稿窄窗，格上用对应尺度和单位，允许在小清洁盒壁作等价的有界预测。下文采用固定参考 $H$ 的 $M=M^H,b_J,k$。$J$ 为固定正高度的连续有界紧支柱读数或正磁窗，亦可先平移正高度。用
$$
  \rho=\rho_{2,0},\quad
  \mathscr U=L^2(a_0\,d\rho)\ \text{中不读原点的子空间},\quad
  W=\Pi1,\qquad \lambda_R=\gamma_* R/2
$$
表示 07 端[普通热浴 (1)、(6)][ordinary]里的环境、零谱投影及物理速度。$W>0$ 几乎处处，$\|W\|^2=\langle1,W\rangle$。$\theta_i=\theta(\tau_i\xi)$ 表移根后读一个固定有界连续环境函数，不读根的符号。

**结论。** 沿实现列，对任一连续紧支实位置权 $f$，
$$
 \boxed{\quad
   M_R^\theta(f):=\lambda_R\sum_i
           f(i/R)\,a_i\theta_i\, G_i(H)^2
       \ \longrightarrow\
        \frac{\langle1,\theta\rangle_{\mathscr U}}{\|W\|^2_{\mathscr U}} M(f)
        \quad\text{于二次空间强收敛}.
 \quad}                                                            \tag{1}
$$
采用[真面预测 (7)][sharp]在变动二次空间的强收敛。即先以固定真面柱函数在两边作同一个有界连续逼近，误差按格宽上极限后可任意小。因而可与紧支位置上的其它标记及条件预测联合取极限。$W$ 可能没有有界连续版本，不能把 $W$ 直接逐站代入 (1)。

在互隔紧片上还可联合使用
$$
 \begin{split}
    b_{J,R}(i)&=G_i(J)/G_i(H)\ \longrightarrow\ b_J(y),\\
    k_R(i,j)&=\frac{\Gamma_\xi(s_i,s_j)}
                      {\Gamma_\xi(s_i,H)\Gamma_\xi(s_j,H)}
                                 \ \longrightarrow\ k(y,z)
                 \qquad (i/R\to y,\ j/R\to z).
 \end{split}                                                       \tag{2}
$$
收敛在紧集的统一范数下依概率成立，分离距固定时有统一确定上盖，正磁窗比有正下盖。第一行只须一个紧片。等价的使用方式是先用有限固定细网格取值插值，余项依概率趋零，再用 (1) 的二次有界总质量控制积分。

## 固定位置的两个商

按[两点核证明][kernel]，对给定 $y$，把第一层根 $s_i$ 换成 $A_r^y$ 时，$b_{J,R}$ 的误差至多 $C r^\epsilon$，常数对紧片一致。这里需要最里端宽度取到一格。直接用[热浴非线性标定 (4) 的两个根][entropy]，在高度 $\asymp R$ 的轴站上取共同分母，半环上的有序误差先配对第一层正根及窄窗，均保留各自的根振幅。换为 $H$ 分母由固定比例的正下盖保证。对 $k_R$，另一个端点也可能很小。先将其投到与第一端留固定距离的半盒侧顶，减去预测的极小值并除以该端实际振幅，得到有界外函数。在给定底面下可作此操作。[两端比较 (4)][kernel]使该振幅与相应 $\Gamma_\xi(s_j,H)$ 双向可比。故第一端的替换误差仍为 $C r^\epsilon$。换完第一端再换第二端，同法对窄窗使用这条振幅比较。

固定 $r$ 后只需传递固定正宽度窗和清洁分母。由[真面预测][sharp]可在有限位置上传递。位置的等度连续性可先在固定 $r$ 用光滑平移窗的差和分母下盖，有界上侧柱读数不移动。磁窗有号差的条件矩用各点在清洁小盒中的预测及条件二点上盖，亦可在共同壳上作替换。送 $r$ 趋零给 (2)。对同一物理位置取近站或有界格移结论相同。

## 从均值到带外记录的比较

取 $\theta$ 为固定局部环境函数，非局部连续函数最后一致逼近。令 $y=i/R$，写
$$
 \begin{split}
  V_R(y)&=R^2\lambda_R a_i\theta_i G_i(H)^2,\\
  V_{r,R}(y)&=d_{r,R}\,\Gamma_\xi(A_r^y,H)^2,\qquad
  d_{r,R}=\frac{e_0(H,H)}{E_\pi\Gamma_\xi(A_r^0,H)^2}\asymp r^{-3},\\
              c_\theta&=\langle1,\theta\rangle/\|W\|^2 .
 \end{split}
$$
按格胞延拓。$e_0(H,H)$ 在最后分子取所定切线、原点的物理能量密度。固定 $r$ 后 $V_{r,R}$ 在紧片积分趋于 05 的 $V_r^H$。以下比较对任意 $y$ 所在固定紧片成立。

对每个固定小 $v>0$，令 $L_R\ge0$ 只读距 $y$ 至少 $v$ 的面记录，$E L_R\le1$，可以逐 $R$ 改变。则
$$
 \lim_{r\downarrow0}\limsup_R\,
       \sup_{y,L_R}\left|E[(V_R(y)-c_\theta V_{r,R}(y))L_R]\right|=0.
                                                                    \tag{3}
$$
在[热浴标定 (4)][entropy]的证明里保留这一乘子即可，具体说明局部步骤。令 $X_l$ 为高度 $lR$ 处的归一轴站。以 $l=c v$ 或更小的固定数作外参考，$b=\Gamma_\xi(X_r,X_l)$。两份未平方的响应分别提出
$$
              G_i(X_l)/b,\qquad \Gamma_\xi(A_r^y,X_l)/b .
$$
按该证明，两商都可相对误差 $O_v(r^\epsilon)$ 换成只读半径 $r^{3/4}$ 内记录的非负量。对 $H,H_y$ 两个外读数，剩下的响应除以 $b$ 后为同一个有界外函数 $N_J$ 加 $O_v(r^\epsilon)$。$N_{H_y}$ 有正下盖。外函数可只读半径 $\sqrt r$ 外，故乘 $L_R$ 后仍是这样的函数。为使所得**绝对**误差对 $L_R$ 一致，还需
$$
        E[b^2 L_R]\le C_v E b^2 .
$$
这是把 $b$ 先上盖到半径 $2l$ 内的侧顶振幅，再按[两段比较][second]的平方下盖和[相对混合][outside]分开 $L_R$。取 $c$ 充分小即可。于是[重权混合][mix]在 $b^2$ 的归一权下分离内外时，两种响应具有相同的外因子，误差趋零。对 $H_y$ 取外乘子一固定两份常数。$a_i$ 可用固定局部函数一致逼近，其上下界固定，$\theta$ 的有号项分开处理。

具体说，移动参考下
$$
        R^2\lambda_R\, E G_i(H_y)^2
                     \ \longrightarrow\ e_0(H,H)/\|W\|^2 .
$$
这是[热浴非线性标定 (3)–(4) 后的常数识别][entropy]，沿任一路径抽取常数后，用一枚总能量非零的预测和 $W$ 校正后的范数相等确定。乘上 $a_i\theta_i$ 使其极限再乘 $E_\rho[a_0\theta]$，由[根环境 (1)][root]所用的[局部标定 (2)][tilt]。另一份归一的窄窗以移动参考取期望就是 $e_0(H,H)$。这给 (3) 中的系数。乘子一般无统一上确界时，可先对每张有限表截断，再以所述相对密度界通过。

## 二次闭合

列出近碰撞和远端挖孔两步，避免从 (3) 直接推断二次收敛。令 $h=R^{-1}$，在格上把第一层根视为宽度 $h$ 的根。取严格壁幂 $1<p<3/2$，$a=3-2p<1$。对任意 $P,Q\in\{|V_R|, V_{r,R}\}$，
$$
           E[P(y) Q(z)]\le C_\theta (h+|y-z|)^{-2a}
                          \quad (h\ll r\ll1).                     \tag{4}
$$
在距离 $\lesssim h$ 时各项用确定上盖 $C h^{-a}$。其余情形按[随机测度 (4)–(5)][measure]，对任一宽度 $w\in\{h,r\}$ 小于 $c|y-z|$ 的端，只保留半宽 $c'|y-z|$ 内的近侧振幅，外侧因子按壁幂上盖。近端振幅平方均值至多 $C(w/|y-z|)^3$，对第一层根就是[两段平方比较][second]。由相对混合分开。宽度比距离不小的端直接上盖。两份标定因子分别为常数倍 $h^{-3},r^{-3}$。故得 (4)。

固定 $\delta>0$，取 $|y-z|\ge\delta$，$v\ll\delta$。将 $Q(z)$ 内半径 $v$ 的 $y$ 邻域面图样填成固定值，得到 $Q^{[v]}(z)$。则
$$
     E|Q^{[v]}(z)|\le C_{\theta,\delta},\qquad
     E[P(y)|Q(z)-Q^{[v]}(z)|]\le C_{\theta,\delta} v^\epsilon .       \tag{5}
$$
对带符号 $V_R$ 本身同样成立，第一式用绝对值。由[随机测度 (7)][measure]中补洞的证明，$z$ 端在半宽 $c'\delta$ 的侧顶投影不受改动，其振幅平方保留，另外的改动由共同实场相对赔率给 $C_\delta v^\epsilon$。两端局部振幅平方分开后即得第二式。局部 $\theta$ 最终不动，$a_i$ 在远处改变下的差随 $R$ 趋零，后者由[普通热浴 (1)][spin]的可和影响上盖。此处对 (5) 只需在 $R$ 上极限后成立。

先用 (4) 付出 $C_\theta \delta^{2-2a}$ 去掉近带。对余下各对先用 (5)，再把 $Q^{[v]}$ 的正负部当作 (3) 的外函数，用 (3) 先送 $R$ 后送 $r$。再送 $v,\delta$ 到零，得
$$
     \lim_{r\downarrow0}\limsup_R
        E\left|\int f(y)[V_R(y)-c_\theta V_{r,R}(y)]\,dy\right|^2=0 .
$$
与[随机测度 (1)][measure]合用证 (1)。一致逼近一般 $\theta$ 只用 (4) 的二次总量界。固定位置权用连续函数时格胞与点值的误差同样消失。

[entropy]: ../../20261211-ising-c4-05/evolution/heat-entropy.md
[root]: ../../20261211-ising-c4-05/evolution/heat-root.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
[annealed]: ../../20261211-ising-c4-03-even-channel/annealed.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/shell/ordinary.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[second]: ../../20261211-ising-c4-05/second.md
[tilt]: ../../20261211-ising-c4-05/evolution/tilt.md
[outside]: ../../20261211-tangent-uniqueness/fk/mixing.md
[spin]: ../../20261211-ising-c4-07-radial-comparison/shell/spin.md
