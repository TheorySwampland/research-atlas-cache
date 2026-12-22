# 用有源分量的全部访问矩传递同宽四阶

在三维最近邻、零场、精确临界的无限自由态，令 \(d_W=u(P^4)/g(P,P)^2,\ h_W=\chi_W/W^3,\ u=-U_4\)，其中 \(P\) 是总权一的固定形状非负光滑体窗。固定 \(0<\rho<M\)，指定四端各对最大范数距离在 \([\rho W,MW]\)。令 \(C_1\) 足够大，容纳这组四端和下面平移过的磁窗，且
\[
             \inf_{|z|_1\le C_1 W}g(0,z)\ge \eta h_W,\qquad 0<\eta\le1 .
\]
对每个充分大的原宽和每个这样的四元组，有
\[
 \boxed{\displaystyle
   \frac{u(a_1,a_2,a_3,a_4)}{h_W^2}
       \ \ge\ \frac{c_{\rho,M,P}\eta^3 d_W}
                      {\log^6(C_{\rho,M,P}/(\eta d_W))}.}              \tag{1}
\]
对三种指定配对，原两份有源整数电流接通四标记的概率各有同型下界。特别是二点平台一致时，原四阶只损失对数的六次幂。[此前同台下界](diameter-transfer.md)为 \(c\eta^7d_W^8\)。本页只需在三次移槽中控制实际磁根的访问量，全部高阶矩所付的内部二点组成一条链。

## 从带场根恒等式提取访问矩

在有限自由铁磁图记 \(G=(g_{ij})\)，磁端为 \(a,p\)，完整有源加真空并分量为 \(K\)。对任意确定站集 \(S\) 及其对角指示矩阵 \(D_S\)，有
\[
  g_{ap}E^{ap,0}|K\cap S|^n
       \le 2^{-n} k_{n+1}\big[(G D_S)^nG\big]_{ap},\qquad n\ge1,       \tag{2}
\]
其中 \(k_j=(-1)^{j-1}(\log\cosh)^{(2j)}(0)\)。\(g_{ap}=0\) 的通道取零。对一般非负磁窗端点可直接按端权求和。这是[原仓的带场恒等式与连通链收缩 OM6、OM9–OM13](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-current-all-occupation-moments.md)在此处所需的版本。旧稿末端的条件 \(q_iF_i\le w_i\) 用于把链收成源向量；(2) 保留链，允许两端都是指定格站，以下另按空间求和。

为核对，记 \({\cal U}_{2j}=(-1)^{j-1}\kappa_{2j}\)，\(M_H(h)=E_H\exp(\sum h_i\sigma_i)\)，\(\phi_K=\log(M_{H-K}/M_H)\)，删站的场坐标设为零。[两流根恒等式](root-magnetic-loss.md)逐端给
\(\operatorname{Cov}_h(\sigma_a,\sigma_p)=g_{ap}E^{ap,0}\exp(2\phi_K)\)。
按任意 \(n\) 个形式标记 \(z_i\) 各取两次导数并在零场乘 \((-1)^n\)。指数求导的每项均非负，因为 \((-1)^j\partial^{2j}\phi_K={\cal U}_{2j,H}-\widetilde{\cal U}_{2j,H-K}\ge0\)，奇阶项为零。这个逐槽增域比较使用 [Camia–Jiang–Newman 定理](https://arxiv.org/abs/2207.12247)及[作者的修正证明](https://arxiv.org/abs/2611.09151)。对被删标记用原有符号累积量非负，对全部幸存的标记则将触根耦合降到零。特别地 \(-\partial_z^2\phi_K=\mathbf1_{\{z\in K\}}\)。只留每个形式标记与自身配对的求导项，得
\[
   2^n g_{ap} P^{ap,0}(z_1,\ldots,z_n\in K)
       \le {\cal U}_{2n+2}(a,p,z_1,z_1,\ldots,z_n,z_n).
\]
物理位置相同的标记继续按不同槽取导数，重复端 \(a=p\) 对应两流真空在该站的标根。

把右侧的两个外端设为各一槽，把每对内部标记接到一个度二变量。设某因子的两个选定槽为 \(i,j\)，其余形式槽为 \(L\)。对 \(\partial_{J_{ij}}{\cal U}(L)\ge0\) 展开有
\[
 {\cal U}(i,j,L)\le
 \sum_{\substack{I\subset L\\ |I|\ {\rm odd}}}{\cal U}(i,I){\cal U}(j,L\setminus I).
\]
缺键从零取右导数，同站键为常数，此时分拆为等号。连通关联图从 \(a\) 到 \(p\) 有欧拉迹，度至少四的因子会被访问至少两次。取一次离开它及下一次返回它的槽为 \(i,j\)。因子外的这段迹把两个新因子接住，所以每项分拆仍然连通。反复分拆直至因子都是二阶，即得到穿过每个内部形式变量一次的磁链。从一个 \(2r\) 阶因子开始完全分拆，叶项数至多 \(k_r\)。确实按 \(|I|\) 的递推正是单自旋的同站分拆，初值 \(k_1=1\)。所有 \(z_i\) 在 \(S\) 上独立求和，各链的和相同，得到 (2)。在复圆盘 \(|t|\le1\) 内 \(\log\cosh t\) 解析有界，故 \(k_{n+1}\le C(2n+2)!\)。这一步保留了全部访问的阶数增长。

## 在原宽控制一枚根的访问尾部

\(S\) 为一枚平移后窗的支撑，直径 \(O_P(W)\)，置 \(N=|K\cap S|/\chi_W\)。下文外端 \(A\) 为指定站，\(p\) 为一枚相距至少 \(\rho W\) 的指定站或总权一的平移磁窗。用 \(g(A,p)\) 对磁端取权。有普适于该固定几何的 \(c,C>0\)，使
\[
          \frac{g(A,p)}{h_W}E^{Ap,0} e^{c\sqrt N}\le C .              \tag{3}
\]
常数独立于 \(d_W,\eta\) 和泡图。证明使用 (2)，在任一自由宿主中均可用无限自由态的二点上盖链。任一站向 \(S\) 中的行和至多 \(C_P\chi_W\)，这是 MMS 与固定倍径比较给出的任意平移磁量界。若 \(p\) 是磁窗，链的末腿求和至多 \(C_Ph_W\)，其余 \(n\) 个行和依次支付。若两端均为站，则每条 \(n+1\) 腿的链有一条长度至少 \(\rho W/(n+1)\)。这条腿由 MMS 上盖为 \(C_{\rho,P}(n+1)^3 h_W\)。当该距离小于一时，\(g\le1\)、\(\chi_W\ge1\) 也给同一上盖。在这条腿断开求和，从两个外端分别求行和，合计恰付 \(n\) 次；再计 \(n+1\) 种断点。因此
\[
   h_W^{-1}g(A,p) E^{Ap,0} N^n\le C^{n+1}(n+1)^4(2n+2)! .
\]
\(n=0\) 用外端分离或磁窗的同宽上盖。除以 \((2n)!\) 后求 \(\cosh(c\sqrt N)\) 的级数，固定足够小的 \(c>0\) 即收敛，且 \(e^v\le2\cosh v\) 对 \(v\ge0\) 成立，证 (3)。

在这份未归一根律记 \(\mu=(g(A,p)/h_W)P^{Ap,0}\)。任意可随整根变化的 \(0\le Z\le1\)，写 \(m=\int Z\,d\mu>0\)，则
\[
                 \int NZ\,d\mu\le C m\log^2(C/m).                    \tag{4}
\]
事实上 \(Z\,d\mu\) 在 \(N>t\) 上的质量至多 \(\min(m,C e^{-c\sqrt t})\)。从零积到 \(t_0=c^{-2}\log^2(C/m)\)，再从 \(t_0\) 积指数尾，即得 (4)，常数可增大使对数至少为一。

## 将访问界代回三个磁端

如[按直径传递](diameter-transfer.md)式 (5)，先对第一枚端点取平均，选到 \(u(x,P,P,P)\ge u(P^4)\)，再同时平移 \(x,P\)，使 \(x=a_1\)。令 \(P'\) 为平移后的窗。在其余三次移槽中，新端记为 \(A=\delta_{a_i}\)，其他三槽任择一个为 \(p\)，另两槽为 \(q,r\)。设 \(v_{\rm old}=u(P',p,q,r)/h_W^2,\ v_{\rm new}=u(A,p,q,r)/h_W^2\)。用[逐站守恒式 (2)](four-point-port.md)，取试探权 \(P'_y/g(A,y)\le C_P/(\eta\chi_W)\)。去掉非负的共同根项，得到
\[
    v_{\rm old}\le C_P\eta^{-1}\sum_p\frac{g(q,r)}{h_W}
                                 \int N Z\,d\mu,\qquad
     Z=1-\frac{g_{H-K}(q,r)}{g(q,r)}.
\]
其中删域延拓和端窗积分与原移槽式相同。在每个配对上，删根等式给
\[
     m=\int Z\,d\mu=\frac{u(A,p,q,r)}{2h_Wg(q,r)} .
\]
\(g(q,r)\le C_{\rho,P}h_W\)，故 \(m\ge c v_{\rm new}\)。将 (4) 代入，三项皆有 \([g(q,r)/h_W]m=v_{\rm new}/2\)，得到
\[
       v_{\rm old}\le C\eta^{-1}v_{\rm new}\log^2(C/v_{\rm new}).       \tag{5}
\]
各步旧的两访下界 \(v_{\rm new}\ge c\eta v_{\rm old}^2\) 仍成立。因此三个非零中间量的 \(\log(C/v_{\rm new})\) 均至多 \(C'\log(C'/(\eta d_W))\)。以 \(v_0\ge c_Pd_W\) 起步，将 (5) 连用三次即得 (1)。有限自由宿主在每个固定宽度先耗尽，使有限多条所需的下磁腿同时保住 \(\eta h_W/2\)。链上盖 (3) 对宿主一致，故 (1) 回到无限自由态。最后 \(u=2g_{ij}g_{kl}P^{ij,kl}(\text{四标接通})\)，分离时 \(g_{ij},g_{kl}\le C_\rho h_W\)，给出三个接通率下盖。

## 在平方边际选到多少这样的宽度

若 \(p_* =3/2\)，固定 \(0<\gamma<3/2\) 及 \(0<\theta<1\)。在每个二幂指标区间 \([\theta J,J]\) 内，有渐近下比例至少 \((3/2-\gamma)/(2-\gamma)\) 的宽度 \(W=2^j\)，其 (1) 中可取固定 \(\eta_{\gamma,M,P}>0\)。这里只用[二点前缀记录](joint-marked-width.md)式 (2)。具体地 \(X_j=\chi_{2^j}=2^{(3/2+o(1))j}\)，滑动红外使 \(Y_j=\sup_{k\ge j}4^{j-k}X_k\) 满足 \(X_j\le Y_j\le CX_j,\ Y_{j+1}\le4Y_j\)。\(\log_2Y_j-\gamma j\) 的前缀最大值在该段净增 \((3/2-\gamma)(1-\theta)J+o(J)\)，每次刷新至多 \(2-\gamma\)。记录宽有 \(\chi_u/\chi_W\le C_\gamma(u/W)^\gamma\) 于 \(1\le u\le W\)。选固定小 \(\kappa_\gamma>0\) 使 \(\chi_{\lfloor\kappa_\gamma W\rfloor}\le\chi_W/2\)；环带磁量与 MMS 因而给 \(q(\lfloor\kappa_\gamma W\rfloor)\ge c h_W\)。此段的长度是 \(W\) 的固定倍数，[两访延拓](diameter-transfer.md)将它经有界次推进到 \(C_1W\)，常数可依 \(\gamma,M,P\)。

特别是在固定窗 \(d_W\to0\) 的分支上，给定任意 \(\varepsilon>0\)，在每个这样的区间有渐近下比例至少 \(3/4\) 的宽度，使所有指定构形的 \(u/h_W^2\) 及三个真实接通率**同时至少为 \(d_W^{1+\varepsilon}\)**。对每个固定 \(\gamma\)，(1) 在记录上的下盖是 \(c_\gamma d_W/\log^6(C_\gamma/d_W)\)，故大宽度上超过 \(d_W^{1+\varepsilon}\)。所问性质使用同一门槛，其下比例至少为所有 \((3/2-\gamma)/(2-\gamma)\) 的上确界 \(3/4\)。这个比较传递原宽已具有的份额；\(d_W\) 在无界尺度的常数下界仍待证明。

还可按原宽协方差直接判定。在 \(p_*=3/2\) 上，设同格参照归一谱 \(F(s/W^2)/F(W^{-2})\) 与纯白噪声谱 \(1\) 保持固定正距离（局部一致拓扑的任一相容度量）。则 (1) 的 \(\eta\) 在这些宽度上有一致正下界。否则抽一条反例列使谱收敛为 \(A(s)\ne1\)。[原格正二点测度的谱极限](magnetic-contact-rigidity.md)使 \(\sum_z g(z)\delta_{z/W}/F(W^{-2})\) 模糊收敛到 \(A(|k|^2)\) 的实空间核，且 \(F(W^{-2})\asymp\chi_W\)。在 Stieltjes 表示中 \(A\ne1\) 意味着至少有非零 Yukawa 质量（包括零质量 Green 核）；其核在每个远离原点的开环带都严格为正。在 \(2 C_1<|x|_\infty<3 C_1\) 中选一枚固定非零非负光滑测试，便有该环带的原二点和至少为 \(c_A\chi_W\)。MMS 使其中每条磁腿至多 \(q(\lceil C_1W\rceil)\)，于是 \(q(\lceil C_1W\rceil)\ge c_A' h_W\)，与 \(\eta\to0\) 矛盾。

因此在 \(d_W\to0\) 的列上，只要某个固定 \(\varepsilon>0\) 的 \(d_W^{1+\varepsilon}\) 下盖逐宽被某个宏观分离构形或某一配对打破，沿这条违反列的归一协方差必趋于纯白噪声。在固定参考窗方差归一后，正窗四阶比较与 Lee–Yang 矩判据还给该列整场的白噪声极限。[白噪声协方差与原场识别](recurrent-plane-spectrum.md)

上述违反还会迫使未来物理宽度的磁化率几乎停住，这项定量估计无需预设 \(p_*\)。在 (1) 取 \(\eta=\min\{1,q(\lceil C_1W\rceil)/h_W\}\)，MMS 给出所需平台。若 \(d_W\to0\)，而同一宽度的某个指定四阶或接通率小于 \(d_W^{1+\varepsilon}\)，则
\[
 \frac{q(\lceil C_1W\rceil)}{h_W}
             \le C_\varepsilon d_W^{\varepsilon/3}\log^2(C/d_W).
\]
确实 (1) 排除了大宽度的 \(\eta=1\)；在 \(\eta>d_W^{\varepsilon/3}\) 时其对数由 \(C_\varepsilon\log(C/d_W)\) 上盖，另一种情形已满足本式。于是对每个固定 \(0<b<\varepsilon/9\)，有
\[
 0\le\frac{\chi_{\lfloor Wd_W^{-b}\rfloor}-\chi_{\lceil C_1W\rceil}}
               {\chi_{\lceil C_1W\rceil}}
     \le C_{\varepsilon,\rho,M,P}\,
                d_W^{\varepsilon/3-3b}\log^2(C/d_W)\ \longrightarrow\ 0 .
\]
这里可选 \(C_1\ge1\)。新增的每条磁腿至多 \(q(\lceil C_1W\rceil)\)，而新增站至多 \(C W^3d_W^{-3b}\)。这将指定四端发生的幂次损失变成了可在原格二点函数上直接反查的必要条件。

[自由方环有理数核验](check_magnetic_port_moment.py)复用原方环的两色正整数支撑枚举及独立自旋二点，对全部 16 组有序外端、15 个非空观察站集及一至八阶逐一核对 (2)。1,920 项全部成立，一阶均取等。
