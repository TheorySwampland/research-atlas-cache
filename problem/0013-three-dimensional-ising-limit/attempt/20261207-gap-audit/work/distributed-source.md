# 按真实小球磁量布置内源，回到同一窗的四阶

在三维临界最近邻原格，记 \(Q_r=[-r,r]^3\cap\mathbb Z^3\)、\(\chi_r=\sum_{Q_r}g\)、\(H=\chi_r/r^{3/2}\)、\(P=r^{-1/2}\sum_{l\le r}(1+l)g(le_1)\)，并置
\[
 n=r^3,\quad h=\chi_r/n,\quad
 M=1+H(2+P),\quad G=1+H^2+M^{2/3},\quad
 E=1+\frac{\sum_{Q_{Cr}}g(z)^{3/2}}{n h^{3/2}} .
\]
这里 \(C\) 为覆盖下文固定观测盒的绝对常数，\(G\) 是无量纲量。MMS 给 \(H\le C(2+P)\)，故 \(1\le G\le CM\)。取磁逆谱 \(p=1/F\) 的跳测度 \(\kappa\)，对任意事先固定的 \(0<a<b<\infty\) 写
\(I=\min\{1,\chi_r\kappa([a/r^2,b/r^2])\}\)。
在待解分支 \(p_*=3/2\)，对每枚固定非负非零光滑体窗的原四阶 \(d_r=-\kappa_4(F_r)/\operatorname{Var}(F_r)^2\)，任何 \(I^{-1}=r^{o(1)}\) 的无界列上成立
\[
                d_r\ \ge\ \frac{c_{f,a,b}\,I^8}{E^2 M^7 G^7}.          \tag{1}
\]
之前的[每个幂宽窗口内的真曲率](magnetic-spectral-turn.md)给 \(K_r\ge 3/16-o(1)\) 的原宽。归一逆谱概率 \(\mu_r\) 满足 \(K_r=2\int z(1-z)d\mu_r(z)\)，两端小邻域的贡献一致小。因此可固定 \(a,b\) 使这些宽的 \(I\ge c>0\)；(1) 给的是同一批原宽。另一个应用是[泡图环带的原宽选取](bubble-density.md)，其定量改进见末节。

## 只把小球的总磁量与真实振幅匹配

取 \(\theta=c_1/M\)；它是内源在宏观内区的体积分数。取小固定 \(c_0\)，在 \(t_0=\lfloor c_0 r\theta^{1/3}\rfloor\) 处，滑动红外给 \(\chi_{t_0}/\chi_r\ge c c_0^2\theta^{2/3}\)。因 \(G\ge M^{2/3}\)，可取更小的固定 \(b_0>0\)，使第一次达到 \(b_0\chi_r/G\) 的整数半径 \(t\le t_0\)。在这里 \(M=r^{o(1)},\ \chi_r=r^{3/2+o(1)}\)，故 \(t\to\infty\)，并由固定倍径比较得到
\[
      b_0/G\le\chi_t/\chi_r,\qquad \chi_{C't}/\chi_r\le C_{C'}b_0/G     \tag{2}
\]
对每个固定 \(C'\) 成立；首越的相邻半径也按倍径比较。选择常数次序为先定 \(c_0\)，再取小 \(c_1\)，最后取小 \(b_0\)。

在 \(Q_{r/12}\) 的规则立方网格上取中心，格距 \(l=\lceil t\theta^{-1/3}\rceil\)。取离该立方边界至少 \(t\) 的全部中心，各放半径 \(t\) 的小立方，令 \(J\) 为其并。选定常数保证 \(l\le 2c_0r\)、不同小立方互不相交，中心数 \(N\asymp(r/l)^3\)，\(|J|\asymp n\theta\)。对任意平移 \(y\) 有
\[
   \sum_{x\in J}g(x-y)\ \le\
                   C\big(\chi_{Ct}+\theta\chi_r\big).                  \tag{3}
\]
确实，距 \(y\) 至多 \(Cl\) 的中心只有常数个，每个小立方的任意平移二点和至多 \(C\chi_{Ct}\)，用 MMS 壳比较即可。在 \(Cl\le s\le Cr\) 各二倍环带内至多 \(C(s/l)^3\) 个小立方，每个贡献至多 \(Ct^3q(cs)\)，\(q(s)=g(se_1)\)。由 MMS 内接不交壳，\(\sum s^3q(cs)\le C\chi_{Cr}\)。若 \(y\) 离内区超过 \(Cr\)，则直接用 \(|J|q(cr)\le C\theta\chi_r\)。同理 (3) 对有限个最近邻平移成立。

采用[六面平均折叠出口](averaged-exit.md)的正核 \(K\)。它支撑在 \(Q_{r/2+1}\)，逐余图均可使用同一份确定 Simon–Lieb 出口。该文的逐面证明直接给
\[
        K(y)\le CM/n + C h\sum_{x\sim y}g(x).
\]
近面差估计在不规则原宽也可直接核对。距折叠面 \(u\) 的站，其法坐标 \(k\asymp r\)，映射后增加 \(2u\)。逐层正转移 \(T_0\) 给 \(T_0^k(1-T_0^{2u})\ge0\)；对两种切向平移的一站自旋作 Cauchy–Schwarz，故反射前后的差至多 \(q(k)-q(k+2u)\le C(u/k)q(\lfloor k/2\rfloor)\le Cuh/r\)。中间由轴向正 Laplace 表示逐指数得出。将半宽在 \([r/3,r/2]\) 平均，对固定站每个 \(u\) 只出现常数次。于是平项使用原轴和 \(P\)，远面项用固定倍径处 \(q(cr)\le C h\)。由 (2)–(3)，对所有 \(y\)，\(\sum_{x\in J}K(y-x)\) 和 \(\sum_{x\in J}K(x-y)\) 均至多
\(C[M\theta+H^2(b_0/G+\theta)]\le1/2\)，最后依次定小 \(c_1,b_0\)。

在每枚小立方的内半球放同形正光滑源，质量归一后在 \(N\) 枚间等分；总内源记 \(f_-\)，格胞 \(L^1\) 质量一，\(\|f_-\|_\infty\le C/\theta\le CM\)。外源 \(f_+\) 质量一、高度有界，支撑在 \(Q_{2r}\) 以外的一枚固定倍球，两源距离 \(\asymp r\)。钟区取 \(S=Q_r\setminus J\)。逐余图在 \(J\) 内反复使用 \(K\)，第一次离开 \(J\) 必在 \(S\)。上述两向收缩使出发累计源 \(\mu\) 的 \(L^\infty,L^1\) 范数至多对应 \(f_-\) 的两倍。确定的停时壳源 \(w=\mathbf1_S(K*\mu)\) 满足
\[
 0\le w\le CM\,\mathbf1_S,\quad
 \mathcal A_T(f_-,f_+)\le\mathcal A_T(w,f_+),\quad
 \|f_-\|_{2,n}^2\le CM,\quad V_{f_-}\le C M/G .                       \tag{4}
\]
第二式是双真空清除以后逐余图比较再求均值；首式由 \(\mu\) 的支撑与 \(\sum_{x\in J}K(y-x)\le1/2\)。这里 \(\langle u,v\rangle_n=n^{-1}\sum u_xv_x\)，\(V_f=\langle f,(g/\chi_r)f\rangle_n\)。最后一项由 (3) 配 \(f_-\) 的 \(L^\infty,L^1\) 分别得 \(C\theta^{-1}(b_0/G+\theta)\le CM/G\)。

## 把停时源放进同一张参照的杀死区域

记 \(B_T\) 为同格 Markov 协方差 \(F(\mathcal L)/\chi_r\) 在 \(S\) 上加精度 \(T\) 后的核。因 \(p(\mathcal L)\) 生成次 Markov 过程，
\[
  TB_T\mathbf1_S\le1,\qquad
  B_T(w,f_+):=\langle w,B_T f_+\rangle_n\le CM/T.                       \tag{5}
\]
第一式是全程被强度 \(T\mathbf1_S\) 杀死的概率至多一，可先加正质量再取极限。第二式用 (4) 的逐点上盖及外源的非负单位质量。另一方面，在每枚小立方及外球中分别做[一次真实正谱跳的两球下盖](averaged-exit.md)，每对只保留这两个未布钟的球并在其余位置杀死，不妨忽略所有别的小立方。格能量给小球驻留 \(\gtrsim\chi_{ct}\)，跨跳率 \(\gtrsim I/(n\chi_r)\)；内球的宏观位置只在 \(Q_{r/12}\) 内改变，常数统一。对 \(N\) 个单位源平均并用 (2) 得
\[
                         B_T(f_-,f_+)\ge c I/G,\qquad T\ge0.            \tag{6}
\]
这里 \(F((ct)^{-2})\asymp\chi_{ct}\) 用固定倍径盒行和比较。原磁与同格核的绝对行和误差 \(O(t^{1+1/8})\) 可吸收，因为 \(\chi_{ct}\gtrsim\chi_r/G=r^{3/2+o(1)}\)、\(t\le r\)。

记 \(A_T\) 为原协方差 \(g/\chi_r\) 的同钟区确定 ridge。对 \(D_T=A_T-\mathcal A_T\)，[冻结终端平方跳与空间平移估计](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md)给正半定性和
\[
  D_T(v,v)\le C_f E\sqrt{d_r}\big[T^2\|v\|_{2,n}^2+T^3 V_v\big],
                 \qquad T\ge1.
\]
对支撑在 \(S\) 内的 \(w\)，更有
\[
                D_T(w,w)\le C_f E\sqrt{d_r}\,T^2\|w\|_{2,n}^2.         \tag{7}
\]
为此在冻结漂移式中保持真实终端回归向量。以格胞归一写 \(K_0=(g/\chi_r)|_{S,S}\)，钟区势初值为 \(K_0w\)，故确定终端 \(v=(1+TK_0)^{-1}K_0w\) 满足 \(\|v\|_{2,n}\le\|w\|_{2,n}/T\)。根平方跳费用 \(\le C_f TE\sqrt{d_r}\|\cdot\|_{2,n}^2\)，两个输入 \(w,v\) 分别乘 \(2T,2T^3\)；代入正好给 (7)。对一般 \(f_+\) 仍用 \(V_{f_+}+\|f_+\|^2_{2,n}\le C\)。此处 \(d_r\) 是固定正磁窗的四阶，增大的固定平台可用[原窗覆盖与装填](window-transfer.md)比较，所有小球组成的变形源只进格胞范数。原格与同格的确定 ridge 算子差至多 \(C(1+T)^2r^{1+1/8}/\chi_r\)，对本次所有混合源均再乘 \(r^{o(1)}\)；证明逐 \(r,T\) 耗尽自由宿主后才让宽度增长。

取 \(T=C_2MG/I\)，大 \(C_2\) 使 (5) 小于 (6) 四分之一。用 (4) 先在真实余图比较，再在两侧分别换回同一确定参照；其余差的绝对值由 (7) 和一般平方跳的混合 Cauchy–Schwarz 上盖为
\[
  C_f E\sqrt{d_r}\,\big[T^3\sqrt{M/G}+T^{5/2}M\big]
                     \le C'_f E T^3\sqrt{M/G}\sqrt{d_r}.
\]
这里用了 \(T\ge MG\)、\(\|w\|^2_{2,n}\le CM^2\)。确定 ridge 的幂小误差为 \(o(I/G)\)。以 (6) 的剩余差比较并平方即得 (1)。此处 \(T^{-1}\) 的价格来自先对同一张参照的停时壳源使用 (5)，且原余图至参照之间的两项四阶误差都已支付。

## 全宽唯一协方差与无条件泡图增长

若 \(p_*=3/2\) 且以固定正磁窗方差为单位的全场协方差有唯一全宽极限，[唯一性证明](magnetic-plane-residual.md)给 \(F(t)\) 在零点正则变差、指数 \(-3/4\)。故 \(p(s/r^2)/p(r^{-2})\to s^{3/4}\)，归一跳谱在任一固定正内部带收敛到具有严格正密度的测度，\(I\ge c\) 对全部大宽成立。\(\chi_s\asymp F(s^{-2})\) 及 Potter 界给在 \(1\le s\le r\) 上 \(g(se_1)/h\le C_\xi(r/s)^{3/2+\xi}\)。取 \(0<\xi<1/4\)，于是 \(P\le CH,\ E\le C\)。原折叠 \(HP\ge c\) 给 \(H\ge c\)，从而 \(M,G\asymp(1+H)^2\)。结合[同一窗四阶上盖](window-bubble-bound.md)得到逐宽
\[
 d_r\ge c_f(1+H)^{-28},\qquad
 H\ge c_f (1+\log B_r)^{1/30},\quad B_r=\sum_{Q_r}g^2 .               \tag{8}
\]
这对进出低谷的慢变振幅亦为真；未得正常数四阶。

另取[原环带密度证明的各入选宽](bubble-density.md)，沿用其
\(D=(2+m)(1+\log(2+m)),\ \ell=1+\log D,\ M_0=1+\sqrt D H\)。
该文及[平均折叠核](averaged-exit.md)给 \(I\ge c/\ell\)、\(1\le M_0\le CD\)、\(M,G\le CM_0\)、\(E\le C(D/M_0)^{3/2}\)。原选尺定理在 \(\log(2+m)=o(J)\) 或其可变截止的相应范围保证上述误差有足够的小幂余量。具体地，工作宽 \(r=2^{\Theta(J)}\)，\(\chi_r/G=r^{3/2+o(1)}\)；(2) 的小宽也有 \(\chi_{ct}\gg t^{1+1/8}\)。此处即使不处于 \(p_*=3/2\) 分支也可直接使用相同证明：原宽的 \(M,T,\|w\|\) 皆为 \(r^{o(1)}\)，而 (3) 是对包括全部小尺度的真实 \(\chi_{Ct}\) 作估计。由 (1) 得各入选宽满足
\[
 d_r\ge c_f\,\ell^{-8} D^{-3}M_0^{-11}
        \ge c_f\ell^{-8}D^{-14}\ge c'_f(2+m)^{-15}.                   \tag{9}
\]
与原宽上盖 \(d_r\le C H^2/\log J\le C M_0^2/(D\log J)\) 合并，给
\[
                     \log J\le C\ell^{8}D^{2}M_0^{13}
                               \le C\ell^{8}D^{15}.                    \tag{10}
\]
故旧密度定理的全截止、固定幂环带、可变内截止的每一种增长结论都可把 \(1/33\) 提至任意预定 \(\gamma<1/15\)，例如 \(1/16\)。即若 \(m\le(\log J)^\gamma\)，(10) 右侧为 \(O((\log J)^{15\gamma}(1+\log\log J)^{23})=o(\log J)\)。原来许多入选物理宽的数目保持原估计；(9) 更新其在每枚固定原窗上的四阶价格。此前已排除整尾夹在 \(r^{-3/2}(\log\log r)^b\) 的固定倍数之内，这里 (8) 的振幅约束只需在某些实际宽观测低谷，(9)–(10) 还允许不规则的原磁历程。
