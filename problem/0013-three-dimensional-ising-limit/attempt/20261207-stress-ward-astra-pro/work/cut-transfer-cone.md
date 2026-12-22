# 原切面两侧磁态的能量与切向动量

在每一格距的无限临界自由态中，取沿 $n=e_3$ 的格点镜 OS 转移 $T=e^{-H}$ 和切向格移 $S_i=e^{iP_i}$，$i=1,2$。$P_i$ 取 $[-\pi,\pi]$ 内的主值，$H$ 非负，$T=0$ 的部分约作 $H=+\infty$。在原磁自旋及其格移、转移生成的空间中，联合谱有一条与格距无关的界
$$
             H\ \ge\ c\max(|P_1|,|P_2|).                              \tag{1}
$$
常数 $c>0$ 是绝对常数，未校准连续光速。(1) 来自同一格模的坐标镜与面对角镜。它约束原两枚磁窗制备的奇态，包括切面剪切作用前后的两份外态。下面只在这两个外态上作投影。

## 用两种格镜估计同一切向高阶差

固定 $q=e_i$，在整数二维平面上写 $g(j,k)=G(jq+kn)$。若 $h$ 足够大且 $|j|,|k-2h|\le h/3$，对 $w=n,n+q$ 以及 $0\le l\le c_1h$，有
$$
       |\Delta_w^l g(j,k)|\le (C l/h)^l,\qquad \Delta_w=\tau_w-1 .    \tag{2}
$$
$l=0$ 取上界一。两个点在 $w$ 投影之间有 $\gtrsim h$ 空层。用该坐标或面对角方向的合法格点镜，先将相距较远的点移近 $m\asymp h$ 个 $w$ 步，仍保留一段空隙。将它移回的矩阵元写成 $\langle B,T_w^{m}A\rangle$，再增加步数时每步恰多一个 $T_w$。两个反射态范数至多一。由 $0\le T_w\le1$，
$\sup_{0\le t\le1} t^m(1-t)^l\le (l/m)^l$，给出 (2)。在 $n+q$ 方向，一步跨两个整数投影层，反射面仍穿格点；横向或奇偶偏移可留在两端。此处各阶用同一个收缩及同一空隙。[原格两种镜的正转移与矩引理 (7)–(12)](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/lattice-higher-point-convergence.md)

令 $m=2l\le c_2 h$。为同时使用 (2) 的两个方向，在这张二维格上选截断 $b$，在 $(0,2h)$ 周围半径 $h/20$ 内等于一，支撑在 $h/5$ 内，且
$$
 \|\Delta_w^a b\|_\infty\le (Cm/h)^a\qquad (0\le a\le m).
$$
具体可将半径 $\lfloor h/8\rfloor$ 的方块指示与 $m$ 个半径 $\lfloor h/(100m)\rfloor$ 的方块均匀概率卷积。每作一个差，作用于一个新的概率核，在两种方向的 $\ell^1$ 代价均为 $O(m/h)$；将 $c_2$ 取得足够小以吸收取整及 $m$ 步移位。由有限差分乘积律，$\|\Delta_w^m(bg)\|_2\le Ch(Cm/h)^m$，其中 $O(h)$ 是支撑站数的平方根。二维 Plancherel 与
$$
 |e^{i\xi}-1|\le |e^{i(\nu+\xi)}-1|+|e^{i\nu}-1|
$$
给 $\|\Delta_q^m(bg)\|_2\le Ch(C'm/h)^m$。因此位于平顶内、中心为 $(0,2h)$ 的 $m$ 阶切向差满足相同上界。这里对函数整体作 Fourier 估计，避免对混合格差或连续插值另加假设。

记 $d\mu$ 为格点磁态 $\sigma_0\Omega$ 的 $(H,P_i)$ 联合正谱测度，上述中心差乘 $(-1)^l$ 恰为
$$
 \int e^{-2hE}|e^{ip}-1|^{2l}\,d\mu(E,p)
                       \le Ch(Cl/h)^{2l}.                             \tag{3}
$$
因为在同一格点镜 Hilbert 空间，$g(j,2h)=\langle\sigma_0\Omega,T^{2h}S_i^j\sigma_0\Omega\rangle$。给定 $0<p_0\le\pi$，$|p|\ge p_0$ 上 $|e^{ip}-1|\ge 2p_0/\pi$。取 $l=\lfloor c_3 h p_0\rfloor$，$c_3>0$ 固定充分小，得
$$
 \int_{|p|\ge p_0}e^{-2hE}\,d\mu\le Ch\exp(-c_4 h p_0)
 \quad (h p_0\ge C).                                                  \tag{4}
$$
在同一原格令 $h\to\infty$。若 $\mu$ 在 $|p|\ge p_0,\ E<c_4p_0/2$ 有正质量，则某个 $E\le c_4p_0/2-\eta$ 上亦有正质量，与 (4) 矛盾。取可数稠密的 $p_0$ 并对两个切向轴使用此证，即得 (1)。对 $\sigma_0\Omega$ 应用任何切向位移及法向转移都保留同一支撑，线性组合与范数极限也一样。

## 在 Ward 单位中压缩原四、六次之和

分别在下、上两张相邻切层制备原磁态 $\Phi_f,\Phi_g$。坐标差一个法向格步由两态间的 $T$ 或插入承担。令 $d>0$ 小于两磁窗到切口的法向缓冲。对所有充分大的 $R$ 可在每个态抽出 $h=\lfloor dR/2\rfloor$ 步，即 $\Phi=T^h\widetilde\Phi$，$\|\widetilde\Phi\|\le C$。为验证后一界，将整个相应磁窗向切口平移 $h$ 步；反射平方给其与镜像的二点和，每个格端到另一端仍距 $\gtrsim R$。用原两点上盖 $C\chi_R/R^3$，窗权绝对值之和 $O(R^3)$，以及 $A_R^2=R^3\chi_R$ 得结论。由 (1) 有
$$
 \|P_i^a\Phi\|\le c^{-a}\|H^a\Phi\|\le C_a R^{-a}
 \quad(a=1,2,\ldots),\qquad
 \|\mathbf1_{H>\lambda}\Phi\|\le C e^{-h\lambda}.                    \tag{5}
$$
既定接触是 $R$ 乘一步切向平移的中心差矩阵元。保持其定向后，用 $iP_q$ 代 $(S_q-S_q^{-1})/2$ 的绝对代价为 $O(R^{-2})$，由 $|p-\sin p|\le|p|^3/6$ 即得。真实源的传播已包含于两个外态。

在同一切层坐标上写 $M_x$ 为点自旋乘子。格点镜固定该站，故它是范数一的自伴算子。实际单位切面元的层间插入为
$$
 K_x=M_x T M_{x+q}-M_{x+q}T M_x,\qquad \|K_x\|\le2 .
$$
每个有限切盘 $|x|_\infty\le L$ 的原读数是 $\gamma R\sum_x\langle\Phi_f,K_x\Phi_g\rangle$。由[单位宽矩形的折叠远尾 (5)](rectangle-shear-response.md)，舍去此盘外的原带符号面元，逐元绝对代价合计不超过 $C\delta_R R^2/L$，$L\ge C_0R,\ \delta_R=\chi_R/R^2\le C$。选任意 $D>0$，取 $L=\lceil R^{D+3}\rceil$、$\lambda=b_D\log R/R$，$b_D$ 仅依固定缓冲及 $D$ 且足够大。在每个外磁态上施加 $\Pi_\lambda=\mathbf1_{H\le\lambda}$，以 (5) 及 $O(R L^2)$ 的盘算子范数控制投影误差，得
$$
 N_1=\gamma R\sum_{|x|_\infty\le L}
     \langle\Pi_\lambda\Phi_f,K_x\Pi_\lambda\Phi_g\rangle
             +O_D(R^{-D}).                                            \tag{6}
$$
同一投影对原接触的误差为 $O_D(R^{-D})$。在两个保留态上，$|P_1|,|P_2|\le\lambda/c$ 是精确谱约束。这里先在原态控制盘外，(6) 无需假设投影后的无限切面绝对可和。若记 $\mathcal C_R^{\rm low},N_R^{\rm low}$ 为上述两个投影读数，则真正四、六次体项的半空间带符号和为
$$
 \mathcal D_R=\mathcal C_R^{\rm low}-rN_R^{\rm low}+O_D(R^{-D}).
$$
因此在既定非零接触子列上，所有法向传播能量高于 $b_D\log R/R$ 的外态对原误差的影响已达到任意逆幂精度。[真空谱矩](shear-spectral-bound.md)控制 $K_x\Omega$；(5)–(6) 保留剪切两个物理磁外态的联合能量、动量。压缩后的 $K_x$ 在此奇谱中的阶一有向矩阵元仍待与 $\mathcal C_R^{\rm low}/r$ 匹配。

## 非零接触在原点自旋联合谱中的份额

对原来的正下窗与其法向镜像平移 $m=3R/2$ 格的上窗，记 $d\mu_f(E,p)$ 为下层物理磁态 $\Phi_f$ 的 $(H,P_q)$ 联合谱权。沿接触为正的定向，原接触恰为
$$
           \mathcal C_R=R\int e^{-E}\sin p\,\sin(mp)\,d\mu_f(E,p).
$$
确实在相邻两张格点镜的坐标中，空切口为 $T$，上磁态为下磁态的 $m$ 格平移；中心一步差与此平移配对后取实部。[固定两窗的切向中心差 (2)](flat-flux-calibration.md) 在 $R|p|<a$，积分绝对代价至多 $Ca^2$，因为 $m=3R/2$ 且磁态范数一致有界。在 $RE>B$，以 (1) 换 $R|\sin p|\le RE/c$，并对 $\Phi=T^h\widetilde\Phi$ 用 (5)，积分绝对代价至多 $C\sup_{x>B}x e^{-d'x}$，其中 $d'>0$ 固定。取 $a>0$ 充分小、$B$ 充分大，沿 $\mathcal C_R\ge c_0>0$ 的原尺度，固定谱区
$$
       \mathcal S_R=\{R|p_q|\ge a,\quad RH\le B\}
                 \subset\{ca\le RH\le B,\ a\le R|p_q|\le B/c\}
$$
中的带符号接触至少为 $\mathcal C_R-c_0/2$。被积函数在 $\mathcal S_R$ 内有界，故 $\mu_f(\mathcal S_R)\ge c'>0$。

更换成同一原格的单点自旋谱测度 $\mu_\sigma$，可读出两侧界
$$
        c'\frac{\chi_R}{R^3}\ \le\ \mu_\sigma(\mathcal S_R)
               \ \le\ \mu_\sigma\{H\le B/R\}
               \ \le\ C_B\frac{\chi_R}{R^3}.                          \tag{7}
$$
下界因 $\Phi_f$ 是以 $A_R^{-1}f(y/R)$ 对 $T^{h_y}S_1^{y_1}S_2^{y_2}\sigma_0\Omega$ 的和，其联合乘子至多 $C R^3/A_R$。上界由
$\mu_\sigma\{H\le B/R\}\le e^{2B}\langle\sigma_0\Omega,T^{2R}\sigma_0\Omega\rangle=e^{2B}G(2Rn)$ 以及原二点上盖。故在同一批原接触尺度上，低能点自旋谱权有固定比例位于能量和非零切向动量都与 $1/R$ 可比的范围。式 (7) 未给逐动量的色散分支或孤立粒子壳。对原生剪切，目前 (6) 中还包含该固定谱区以外、最高达 $b_D\log R/R$ 的外态及不同能量间的矩阵元。

## 在两个原切面自旋之间插入物理转移

在 $K_x$ 中可以把 $T$ 换成 $T-1$，因 $M_x$ 与 $M_{x+q}$ 对易。$M_{x+q}\Phi_g$ 和 $M_x\Phi_f$ 都在自旋翻转偶扇区。下面保持两外态不动，只平滑这次偶扇区的传播。取一个非负非零 $\varphi\in C_c^\infty((1,2))$，$s>0$ 足够小，$h=sR$。对正奇数 $H$ 令 $w_H=\varphi(H/h)/\sum_{j\ {\rm odd}}\varphi(j/h)$，其余取零。定义正谱乘子
$$
 F_h(T)=\frac{1+T}{2}\sum_{H\ {\rm odd}} w_H T^H .
$$
当 $h$ 足够大，它满足 $0\le F_h(e^{-E})\le e^{-hE}$，以及 $1-F_h(e^{-E})\le (2h+1)E$。令 $N_{1,h}^{\rm ev}$ 是在原 $N_1$ 的两种取向中都用 $(T-1)F_h(T)$ 的读数。对于每个固定小 $s$，
$$
       N_{1,sR}^{\rm ev}= W_1+O(s\delta_R)+o_s(1) .                   \tag{8}
$$
$W_1$ 为原一格剪切的两个交叉配对。这里的 $o_s(1)$ 沿所有合法格距；对 $\delta_R\to0$ 分支可直接用 $|N_{1,sR}^{\rm ev}|\le C_s\delta_R$。特别可取 $s_R\downarrow0,\ h_R=s_RR\to\infty$ 使 $N_{1,h_R}^{\rm ev}= W_1+o(1)$。平滑乘子在每个固定 $RE\le B$ 上一致趋一。

为证，写 $A(H)$ 为在原两外态之间将 $K_x$ 中的 $T$ 换为 $T^H$ 所得整面读数。在 $H$ 次真实传播的中点重新定切口，将下、上外窗分别向 $-n,+n$ 平移 $(H-1)/2$ 个格距，记作 $f_H,g_H$。奇数 $H$ 保证这两个平移都是整数，两个内端相距 $H$ 格，外端及半空间到内端的格距与制备 $\Phi_f,\Phi_g$ 时完全相同。因此 $A(H)=H N_R^{f_H,g_H}(H,1)$，后者使用[矩形剪切](rectangle-shear-response.md)的原归一化。恒等式 $(T-1)F_h=\sum_Hw_H(T^{H+2}-T^H)/2$ 于是给
$$
 N_{1,h}^{\rm ev}=\frac12\sum_H (w_{H-2}-w_H)\, H N_R^{f_H,g_H}(H,1),
 \quad \sum_H\frac{H}{2}(w_{H-2}-w_H)=1,\quad
 \sum_H H|w_{H-2}-w_H|\le C_\varphi.                                 \tag{9}
$$
末界用 $w_H=O(h^{-1})$, $w_{H-2}-w_H=O(h^{-2})$ 和 $H\asymp h$，均对充分大的 $h$ 一致。每个 $H$、每一格距都可先取有限切盘再耗尽。

固定 $s$ 后，(9) 用到 $sR\le H\le 2sR+2$。在 $\delta_R\to0$ 的分支，矩形 (5) 直接上盖 $|N_R^{f_H,g_H}(H,1)|\le C\delta_R/s$。在 $\liminf\delta_R>0$ 的分支，矩形 (1)、(4)、(5) 给实际读数与相同矩形的交叉配对相差 $o_s(1)$。这里沿用该结果的 Coulomb 四点输入。证明对上述一族平移窗一致：远尾只用共同光滑包络和法向缓冲，近盘中 $H/R$、两窗位移遍历紧集，所有分离的格点四点都在同一无碰撞紧集；差商估计用同一组固定阶导数上界。再用矩形 (6) 把配对换回单格，代价至多 $Cs\delta_R$。最后将 $f_H,g_H$ 平移回 $f,g$，固定阶光滑范数的代价为 $O(s)$；对每一项用[原磁腿平面梯度界 (3)](flat-flux-exhaustion.md)，所以 $|W_R^{f_H,g_H}(1,1)-W_1|\le Cs\delta_R$。结合 (9) 的两条权和得 (8)。取缓慢的 $s_R$ 只在这一步使用对角序列。

令 $N_{1,h}^{\rm rem}$ 在同一偶扇区插入 $(T-1)(1-F_h(T))$。原 $N_1=N_{1,h}^{\rm ev}+N_{1,h}^{\rm rem}$。对 $N_{1,h}^{\rm ev}$ 也可作 (6) 的两外态投影。具体地，矩形 (5) 给盘外误差 $C\delta_R R^2/(HL)$，(9) 后为 $O(\delta_R R^2/(hL))$，$h\ge1$。盘内均有 $\|(T-1)F_h(T)\|\le1$；因此两笔可用 (6) 同一个盘及同一物理能量阈值到任意逆幂精度。在取定的 $h_R$ 上，
$$
  \mathcal D_R=\mathcal C_R-rW_1-rN_{1,h_R}^{\rm rem}+o(1).
$$
采用[固定切面二点系数](fixed-shift-spectrum.md)，若 Ward 匹配，原物理磁外态之间这份互补偶扇区响应必须给 $rN_{1,h_R}^{\rm rem}=(1-2r\gamma L_c)\mathcal C_R+o(1)$，在非零接触尺度具有严格正的阶一份额。式 (8) 算出具体平滑谱乘子的读数。对每个能窗取锐投影后的有符号和仍需另作估计，尤其 (8) 没有给 $1-F_h$ 所配有符号谱测度的总变差。

同日的 Ising cache 用跨整面的层差谱恢复连续二点质量测度，并在有时间片磁迹的子列上用一套对称张量表示能量、动量；这里式 (7) 取原格非零切向动量，式 (8) 在给定的单位剪切和原磁窗之间插入中间偶态传播。两者给出互补的测量。[平面层差的微观谱](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-stress-reconstruction/work/native-plane-response.md) · [带内守恒与原磁平移谱](https://github.com/TheorySwampland/ising-model-cache/blob/606228dcc16c447eab0f7479325a261aba274f00/research/critical-3d-ising-stress-scale-path/work/slab-spectrum.md)
