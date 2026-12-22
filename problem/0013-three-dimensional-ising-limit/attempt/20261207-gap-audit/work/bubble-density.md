# 三维临界泡图的平均壳质量必须增长

在各条最近邻键耦合相同的三维零场临界 Ising 无限自由态，沿用 \(g,q,\chi_R,B_R,d_R\) 的[全窗记号](window-bubble-bound.md)。固定一枚光滑非负磁窗，它在下文所用固定倍立方上至少为一。存在常数 \(c,R_0>0\)，使
\[
 B_R\ \ge\ c\log R\,(\log\log R)^{1/100}\qquad(R\ge R_0).                 \tag{1}
\]
从而 \(\limsup_{r\to\infty} r^{3/2}q(r)/(\log\log r)^{1/200}>0\)。这里没有幂尺度振幅可比的假设。输入包括前轮的同宽四阶上界、原临界两点的同格谱近似，以及真实双真空清除的冻结终端和六面出口公式。下面保留这些公式的形状依赖，尤其允许在一次谱带选择后把测试宽度移到邻近的另一壳。指数 \(1/100\) 只作为宽松的有效幂次。

原缓存已经证明 \(B_X/[\log X(\log\log X)^{\sigma_0}]\to\infty\)，其中 \(\sigma_0=1/[12(8K+21+7D_0)]\) 为旧文给出的较小幂。它还给出更强的**前缀峰值**，例如 \(\log(2+\max_{s\le X}s^{3/2}q(s))\gtrsim \sqrt{(\log\log X)\log\log\log X}\)。本页全泡幂次可取 \(1/100\)，末节直接估计指定外环自身；同一构造还在许多实际原宽度留下 (9) 的正向四阶下界。较大的前缀峰可出现在指定环带以前，未被本页的轴向上极限改进。[原有全截止微小幂](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/iterated-bubble-growth.md) · [原有前缀峰与当前实际值的联合约束](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

将折叠出口在半径和自由域上取平均，下面 (10) 的环带幂次可提高到 \(1/33\)，(11) 中的同窗正向下界可提高到 \(c(2+m)^{-32}\)。以下先证明选尺和保留原窗的基本估计，再在同一批宽度上使用改进的出口核。[平均出口估计](averaged-exit.md)

## 在一个截止半径内选择磁振幅可控的中心

先取截止 \(2^J\)，令
\[
 A_i=2^{3i/2}q(2^i),\qquad m=1+B_{2^J}/J .
\]
若 \(m\ge\log J\)，(1) 已成立，以下假设 \(m<\log J\)。MMS 在 \(2^{i-3}\le|z|_\infty<2^{i-2}\) 给 \(\sum_{i=0}^J A_i^2\le C B_{2^J}\)。将 \(A_i^2\) 在 \([0,J]\) 外暂置零，只用于选中心。整数上一维非中心 Hardy–Littlewood 极大弱 \((1,1)\) 界给一个 \(k\in[J/3,J/2]\)，使每个含 \(k\) 的区间上该序列的均值至多 \(C m\)。也可将越过阈值的区间按长度选互不交子族；三倍扩张盖住全部坏中心，其数目至多 \(CJm/(\text{阈值})\)。包含 \(i,k\) 的最短区间于是给
\[
 A_i\le C\sqrt{m(1+|i-k|)},\qquad
 A_i\ge \frac{c}{\sqrt{m(1+|i-k|)}}\qquad(0\le i\le J).                \tag{2}
\]
第二式由 [Duminil-Copin–Panis 的轴向折叠下界及幂壳展开](window-bubble-bound.md) 得到：\(1\le CA_i\sum_{h\le i}2^{-(i-h)/2}A_h\)，而 \(\sqrt{1+|h-k|}\le\sqrt{1+|i-k|}\sqrt{1+i-h}\)。有限个小 \(i\) 以临界固定耦合处的正两点吸收。截断外的实际二点没有改动。

令 \(R=2^k\)。对 \(4\le s\le 2^{J-3}\)，按壳求和或只在内接壳取下限，(2) 和 MMS 给
\[
 c\,s^{3/2}[m(1+|\log(s/R)|)]^{-1/2}
 \le u_s:=\chi_s\le
 C\,s^{3/2}[m(1+|\log(s/R)|)]^{1/2}.                                   \tag{3}
\]
同样两侧包络乘 \(s^{-3}\) 可用于 \(s\) 距离带内的 \(g\)，常数和固定倍距无关紧要。

## 在有真实跳谱的尺度上重新居中

用固定的[同格磁 Markov 参照](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)。该输入给 \(C_*=F(\mathcal L)\)，以及无需振幅假设的绝对误差
\(\lvert g(z)-C_*(z)\rvert\le C_\nu(1+|z|)^{-2+\nu}\)，任一固定 \(\nu>0\)。\(p=1/F\) 有正表示
\[
 p(s)=a+bs+\int s/(s+\lambda)\,\kappa(d\lambda).
\]
对 \(s\) 在 \(R\) 的任意预定 \(m^{\pm C_0}\) 倍范围内，(3) 给 \(u_s\gg s^{1+\nu}\)（取 \(\nu=1/8\)）。故 \(C_*\) 的 \(Q_s\) 行和与 \(u_s\) 一致可比。格简单游走质量 \(\lambda\) 的 Green 在该盒的行和与 \((\lambda+s^{-2})^{-1}\) 一致可比，按 Stieltjes 谱积分便有 \(F(s^{-2})\asymp u_s\)。该盒比较也覆盖下文再乘一项固定 \(m\) 幂的半径。[格参照的小球驻留及跳核](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md)

置 \(P(t)=u_Rp(t/R^2)\)。在包含端点的紧化半轴上以核 \(t(1+v)/(t+v)\) 表示它，零、无穷处的核值分别为 \(1,t\)。其正测度 \(\mu\) 的总质量 \(P(1)\asymp1\)；内部部分是 \(u_R\kappa(d(v/R^2))/(1+v)\)。由 (3)，对 \(t\) 在任意预定的 \(m^{\pm C_0}\) 范围内
\[
 P(t)\le C m\,t^{3/4}\sqrt{1+|\log t|}.
\]
取 \(t_-=[C_1(2+m)]^{-16}\)、\(t_+=[C_1(2+m)]^{16}\)，常数 \(C_1\) 预先固定足够大。由 \(\mu([0,t_-])\le2P(t_-)\)、\(\mu([t_+,\infty])\le2P(t_+)/t_+\)，两尾不能承担总质量的一半。在 \(O(1+\log m)\) 枚四倍频带中取 \(v\in[\tau,4\tau]\) 上的一枚，\(\tau\) 为四的整数次幂，质量至少 \(c/(1+\log m)\)。重选 \(r=R/\sqrt\tau=2^{k'}\)，有 \(|k'-k|\le C(1+\log m)\)。由表示本身 \(P(\tau)\le C\max(1,\tau)\)，且 \(u_r/u_R\asymp1/P(\tau)\)，所以
\[
       u_r\,\kappa([r^{-2},4r^{-2}])\ \ge\ c/(1+\log m).                 \tag{4}
\]
这样跨宏观距离时不必为高质量谱的短程传播付指数代价。

记 \(D=(2+m)[1+\log(2+m)]\)。 (2)–(3) 以 \(k'\) 为中心仍成立，只需将 \(m\) 替为 \(C D\)。尤其 \(r^{-3/2}u_r\) 介于 \(c/\sqrt D\) 与 \(C\sqrt D\)，且对 \(1\le s\le C_2r\)，
\[
  g(z)\le C D\,h(r/s)^{7/4}\quad (|z|_\infty\asymp s),\qquad
  u_{\delta r}/u_r\ge cD^{-1}\delta^{7/4},\qquad h=u_r/r^3 .           \tag{5}
\]
这里 \(0<\delta\le1\) 且 \(\delta r\ge4\)。两式均可用 \(\sqrt{1+|\log\delta|}\le C\delta^{-1/4}\) 核对；(5) 仅首式使用 \(h\)。

## 原清除与同格参照在该尺度的两种费用

取 \(n=r^3\)、\(\delta=c_0/D\)。内外源 \(f_-,f_+\) 为格胞体元 \(1/n\) 下总质量一的非负 bump，内源在中心半径 \(c'\delta r\) 球的内半球内，外源在 \(Q_{2r}\) 外固定距离的半径 \(c' r\) 球内。\(0\le f_-\le C\delta^{-3}\)，\(0\le f_+\le C\)。场归一取 \(\sigma(w)=(n u_r)^{-1/2}\sum_x w_x\sigma_x\)，\(A=g/u_r,\ B=C_*/u_r\) 视为作用于计数空间的矩阵，二次量用格胞内积 \(n^{-1}\sum\)。在 \(P=Q_r\setminus Q_{\lfloor\delta r\rfloor}\) 以每站 \(1/u_r\) 的率开钟至 \(T\)，\(\mathcal A_T\) 为真实双真空清除后的平均余域归一协方差，\(A_T,B_T\) 分别为同一 \(P\) 带局部精度 \(T\) 的确定岭核。

1. 真实余域的壳源上盖为
   \[
           \mathcal A_T(f_-,f_+)\le C D\delta^{-3/2}/\sqrt T .          \tag{6}
   \]
   为核对这里没有全尾包络费用，取半宽 \(\lfloor r/2\rfloor\) 的[六面折叠出口](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/stopped-shell-contact.md)。逐键原权由 \([g(z)-g(\theta z)]g(w-\theta w)\) 上盖。距对应面至少 \(cr\) 时全和至多 \(C\sqrt D r^{-3/2}u_{Cr}\le CD\)；终端限到 \(Q_{2\delta r}\) 时至多 \(C D\delta^{3/2}\sqrt{1+|\log\delta|}\le CD\delta^{5/4}\)。近面的第 \(l\) 层用 DCP 梯度 \(C(1+l)\sqrt D\,r^{-5/2}\)，其另一腿至多 \(C\sqrt D(1+l)^{-3/2}\sqrt{1+\log(Cr/(1+l))}\)。每层 \(O(r^2)\) 键，和亦为 \(O(D)\)。选小 \(c_0\)，两次 Markov 及根被面吞掉的 \(o(1)\) 概率给一枚确定出口，核总量 \(\le CD\)，落在内核直径内的质量 \(\le1/2\)。任一删域作同一平移 Simon–Lieb 出口；在内核内再次落下的分支是 \(\ell^2\) 范数至多 \(1/2\) 的正算子，其余首次落点全部在 \(P\)。故最后壳源的格胞 \(L^2\) 范数至多 \(CD\|f_-\|_{2,n}\le CD\delta^{-3/2}\)。壳源的平均真实余方差至多其平方范数除以 \(T\)；外源方差一致有界。协方差 Cauchy–Schwarz 即得 (6)。

2. 同格参照在相同位置有
   \[
          B_T(f_-,f_+)\ge \frac{c}{1+\log m}\frac{u_{\delta r}}{u_r}
                      \ge cD^{-4},\qquad T\ge0.                         \tag{7}
   \]
   这一步用 (4)。对距离 \(\asymp r\) 的两站，\(\lambda(\lambda+\mathcal L)^{-1}\) 在 \(\lambda\asymp r^{-2}\) 时的核至少 \(c/n\)，由积分到时间 \([r^2,2r^2]\) 的局部中心极限定理得。于是 \(p(\mathcal L)\) 的一次实跳至少 \(c/[n u_r(1+\log m)]\)。只保留内外两球，在其外杀死，再取两球间一次正跳。半径 \(s\) 球内一个单位高度 bump 的杀死精度能量至多 \(Cs^3/u_s\)，由 \(p(t)\le C(1+s^2t)/u_s\) 以及格梯度平方总和 \(O(s)\) 得；故该 bump 的抵达前 Green 二次量至少 \(cs^3u_s\)。取磁源为同一 bump 的质量一版本、在内外两球相乘，配合上述跳率和归一化，费用即 \(u_{\delta r}/[u_r(1+\log m)]\)。球内没有钟，故下界对 \(T\) 一致。[单次跨球正跳与两球二次量](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md)

3. 真实平方跳的误差为
   \[
     |(A_T-\mathcal A_T)(f_-,f_+)|\le C D^3 T^3\sqrt{d_r},
       \qquad T\ge1 .                                                     \tag{8}
   \]
   令 \(V_w=\langle w,Aw\rangle_n\)。采用原[冻结终端平方和恒等式](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-free-tangent/work/bulk-mask-increment.md)及[平移平方平均](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md)。其对任意确定源的半正定上盖是
   \[
   (A_T-\mathcal A_T)(w,w)
     \le C\mathcal E\sqrt{d_r}\,[T^2\|w\|_{2,n}^2+T^3 V_w],\qquad
   \mathcal E=1+\sup_v\frac{\sum_{|z-v|\le C_2 r}g(z-v)^{3/2}}{nh^{3/2}}
     \le C D^{3/2}.
   \]
   最后使用 (5) 的 \(3(7/4)/2<3\)。具体地，归一根势平方跳 \(\sum_s E\|\Delta f_s^w\|^2\le C T\mathcal E\sqrt{d_r}\|w\|_{2,n}^2\)：先在正平台四阶 Hessian 上取平方根，再按 \(g^{3/2}\) 行和估计，剩余三个位移固定时以 \(\sum_i|w_iw_{i+v}|\le\sum_iw_i^2\) 平移。平台选择固定，不随内球变小。在冻结终端的第二项将 \(w\) 换成确定的回归向量，计数空间归一后其平方范数至多 \(V_w/(4T)\)。将两项分别乘 \(2T,2T^3\) 即得上式；这说明全部比例只进入可见的 \(\mathcal E\)。有界窗口上 \(\|A\|_{2\to2}\le C\)，故分别代两源后取几何平均，内源只多 \(\delta^{-3/2}\)。由 \(\delta=c_0/D\) 得 (8)。

在固定倍观测盒，谱近似给 \(\|A-B\|_{2\to2}\le C r^{1+1/8}/u_r\le C\sqrt D\,r^{-3/8}\)。两次确定岭恒等式把这项至多放大 \(C(1+T)^2\)，混合源再乘 \(C\delta^{-3/2}\)。这是用全格的二点行列而只作观测盒内的确定逆。取
\[
                      T=C_3D^{13}.
\]
(6) 至多为 \(CD^{-4}/\sqrt{C_3}\)，选大 \(C_3\) 使其小于 (7) 的一半。由于 \(D=O(\log J[1+\log\log J])\) 且 \(r=2^{\Theta(J)}\)，确定岭比较误差也小于 (7) 的四分之一。这样由 (7)、(8) 得到同一原宽窗上的正向估计
\[
                     d_r\ge c D^{-92}.                                  \tag{9}
\]
取热力学极限时先固定截止、折叠出口、磁源和 \(T\)，再耗尽自由图；这里不让增长剂量与有限体积的误差换序。

## 回到原截止的泡图

前轮无条件同宽上界给 \(d_r\le C [u_r^2/r^3]/[1+\log B_r]\)。由 (2) 的新中心及 \(B_r\ge c\log r\)，这至多为 \(CD/\log J\)。因此
\[
 D^{93}\ge c\log J,\qquad
 \frac{B_{2^J}}J\ge \frac{c(\log J)^{1/93}}{1+\log\log J}
                      \ge c'(\log J)^{1/100}
\]
于充分大的 \(J\)。第二步用了一开始的 \(m<\log J\)，其补集直接满足末式。泡图单调性补上二幂之间的半径。又由 MMS \(B_{2^J}\le C(1+\sum_{i\le J} A_i^2)\)，故 (1) 蕴含开头的轴向振幅上极限。估计 (9) 发生在 \(2^{J/3-O(1+\log m)}\le r\le2^{J/2+O(1+\log m)}\) 内的原磁窗。这里的 \(D\) 本身可以趋于无穷，所以 (9) 还不能给出原四阶的正常数子列。

## 每个固定幂环带中的平均壳质量

更具体地，对每个预定 \(0<\theta<1/2\)，所有充分大的 \(X\) 都有
\[
 B_X-B_{X^\theta}\ \ge\ c_\theta\log X\,(\log\log X)^{1/100}.            \tag{10}
\]
先取 \(X=2^J\)，\(p_0=\lceil\theta J\rceil+4\)，将第一节的极大函数输入限在 \([p_0,J]\)，且取
\(m=1+(B_{2^J}-B_{2^{\theta J}})/J\)。MMS 收取 \(A_i^2\) 的实际内壳均严格位于 \(Q_{2^J}\setminus Q_{2^{\theta J}}\)。设 \(\eta=(1-2\theta)/5\)。从 \([2p_0+\eta J,J-\eta J]\) 中选中心 \(k\)，区间长度至少 \(c_\theta J\)，极大阈值 \(C_\theta m\) 即可。于是 (2) 的上界在 \(p_0\le i\le J\) 仍成立，\(k'\) 与 \(k\) 最多相差 \(O_\theta(1+\log m)\)。

小尺度原二点改用三维红外上界 \(g(z)\le C/(1+|z|)\)。在距 \(k\) 为 \(O_\theta(1+\log m)\) 的各待用指数 \(i\)，(2) 下界证明中的旧卷积至多 \(C2^{p_0-i/2}=o(1)\)，故所有谱测试半径、内外球以及 (4)–(7) 所需的下界均保留。计算这些半径的 \(u_s\) 时，小于 \(2^{p_0+O(1)}\) 的旧量至多 \(C2^{2p_0}\)，比 \(s^{3/2}/\sqrt{m(1+|\log(s/R)|)}\) 低阶。在 (6) 折叠近面求和，旧 \(l\) 用 \(\sum_{l\le C2^{p_0}}(1+l)q(l)\le C2^{p_0}\)，其总费用至多 \(C\sqrt D\,r^{-1/2}2^{p_0}=o(1)\)。在 (8) 计算 \(\mathcal E\) 时，旧距离的 \(3/2\) 次方总量至多 \(C2^{3p_0/2}\)，分母 \(nh^{3/2}\ge c_\theta r^{3/4}D^{-3/4}\)。因 \(k'>2p_0+\eta J/2\)，旧费同样低阶。其余壳用原估计；谱近似的绝对行和输入本来就不区分距离。这样仍有 \(D^{93}\ge c_\theta\log J\)，得到二幂截止上的 (10)。一般 \(X\) 可对下方二幂使用任意固定 \(\theta'\in(\theta,1/2)\)，其内半径最终大于 \(X^\theta\)。

把 (10) 的外、内边界各往里取一枚固定倍率再用 MMS 上界，得到每个这样的幂带都存在 \(X^\theta\le s\le X\)，使 \(s^{3/2}q(s)\ge c_\theta(\log\log X)^{1/200}\)。例如先用截止 \(X/2\) 和 \(\theta'\in(\theta,1/2)\) 得到内置的环带，再取所占二幂壳中 \(A_i\) 最大的一枚。此站点可随截止改变。

若读出原四阶，(9) 可同时在多枚宽度上取得。对 (10) 的同一截止令 \(m=1+(B_X-B_{X^\theta})/\log_2 X\)（改变绝对常数不影响下界）。对任何 \(\log m=o(\log X)\) 的截止序列，选中心、移频、有限剂量比较一直到 (9) 都成立：放大极大函数阈值可留下至少 \(c_\theta J\) 个中心，每个最终宽度的二进指数 \(k'\) 至多接收 \(C_\theta(1+\log m)\) 个 \(k\)。全段的确定误差为 \(2^{-c_\theta J+O_\theta(\log(2+m))}\)。因此对每个充分大的二幂截止，在该环内至少有 \(c_\theta J/(1+\log m)\) 个不同原二幂宽度满足
\[
 d_r\ge c_\theta\,[\, (2+m)(1+\log(2+m))\,]^{-92}.                      \tag{11}
\]
任意截止可直接从 \(\lfloor\log_2 X\rfloor\) 作 \(J\)，内端指数改为 \(\lceil\log_2(X^\theta)\rceil+4\)，重新取其已知磁质量作极大阈值。若 \(m=(\log X)^{o(1)}\)，这些宽度的正向原窗四阶均至少为 \((\log r)^{-o(1)}\)。此结论保留可能慢慢趋零的四阶，尚未达到正常数。

若限于尚待裁决的 \(p_*=\liminf(-\log q(s))/\log s=3/2\) 分支，则 (10)–(11) 在**每个** \(0<\theta<1\) 都成立。在 \(p_0+\eta J\le k\le J-\eta J\) 选择中心，\(\eta<(1-\theta)/3\) 固定。对任意充分小的 \(\nu>0\)，该分支给 \(g(z)\le C_\nu(1+|z|)^{-3/2+\nu}\)，于是旧卷积成为 \(C_\nu2^{(1/2+\nu)p_0-i/2}\)。旧 \(u_s\)、折叠近面的轴和、\(3/2\) 次方行和分别至多 \(C_\nu2^{(3/2+\nu)p_0}\)、\(C_\nu2^{(1/2+\nu)p_0}\)、\(C_\nu2^{(3/4+3\nu/2)p_0}\)。选择 \(2\nu p_0<\eta J/2\)，三项在上段所列归一下都指数小。因此所需内外指数间距可从 \(k\gtrsim2p_0\) 缩到 \(k>p_0+\eta J\)。此分支自动有 \(\log m=o(\log X)\)；(11) 的证明无需对各固定倍径振幅另作比较。

## 只向内截止的既有泡图付费

还可令内半径 \(r_0=r_0(X)\) 任意变化。设 \(2\le r_0<X/2\)，
\[
 J=\lfloor\log _2X\rfloor,\quad p=\lceil\log _2r_0\rceil+4,\quad
 B_0=1+B_{r_0},\quad h_0=\lceil\log _2 B_0\rceil+C_0,\quad H=J-p-h_0 .
\]
这里及下文的常数与这两个半径无关。若 \(H\ge C_1[1+\log(2+\log(2+J))]\)，则
\[
 B_X-B_{r_0}\ \ge\ cH\,(\log(2+J))^{1/100}.                         \tag{12}
\]
令 \(m=1+(B_X-B_{r_0})/H\)。在 \(H\to\infty,\ \log(2+m)=o(H)\) 的任意截止序列上，环内另有至少 \(cH/(1+\log(2+m))\) 枚不同原二幂宽满足 (11)，常数可取绝对常数（允许依赖固定窗）。当 \(1+B_{r_0}\) 远小于 \(r_0\) 时，该式减少了只用红外点值上界时小尺度所占的空间。对任意大 \(X\) 可统一写成
\[
 B_X-B_{r_0}\ \ge\ c
 \left[\log\!\frac X{r_0(1+B_{r_0})}
 -C\{1+\log\log\log(e^{e^e}+X)\}\right]_+
 (\log\log X)^{1/100}.
\]

证明中先假设 \(m\le\log(2+J)\)，其余情形已直接满足 (12)。将极大函数的整数输入截断在 \([p,J]\)，由 MMS 的内壳比较，其 \(\ell^1\) 质量至多 \(C(B_X-B_{r_0})\)。在
\([p+h_0+H/3,p+h_0+2H/3]\) 内保留 \(cH\) 枚极大值不超过 \(Cm\) 的中心 \(k\)。对每个中心，在随后用到的各个指数 \(|j-k|\le C_2[1+\log(2+m)]\) 有
\(j\ge p+h_0+H/4\)，且 \(j\le J-H/4\)，只须将 \(C_1\) 取得充分大。对于上面的多宽结论，这一间距来自 \(\log(2+m)=o(H)\)。回到 (2) 时，\(i<p\) 的历史部分付费
\[
 \sum_{i<p}2^{-(j-i)/2}A_i
 \le C2^{-(j-p)/2}\sqrt{B_0}\le C2^{-H/8}.
\]
这里 \(\sum_{i<p}A_i^2\le C B_{2^p}\) 来自 MMS 的内壳，\(B_{C2^p}\le C'B_{r_0}\) 来自前轮的滑动红外泡图倍增估计；\(C\) 是各行中所需的预定固定倍率。DCP 的下界分母中的历史项现在一致有界，故 (2) 在待用谱窗内的下半仍成立。截断点以上的上半及其求和保持原来的极大函数估计。

谱测试、出口求和和 \(3/2\) 次方的行和还用到三个小尺度量。Cauchy–Schwarz、轴向 MMS 的内壳比较及 Hölder 分别给
\[
 \chi_{C2^p}\le C2^{3p/2}\sqrt{B_0},\quad
 \sum_{l\le C2^p}(1+l)q(l)\le C2^{p/2}\sqrt{B_0},\quad
 \sum_{Q_{C2^p}} g^{3/2}\le C2^{3p/4}B_0^{3/4}.
\]
第二项使用 \(\sum_{l\le C2^p}(1+l)^2 q(l)^2\le C B_{C'2^p}\)。以 (2) 的体积分母 \(2^{3j/2}/\sqrt{m(1+|j-k|)}\)、(6) 的轴和乘子 \(\sqrt D\,2^{-k'/2}\)、(8) 的行和分母 \(2^{3k'/4}D^{-3/4}\) 分别归一，其余量至多为
\[
 C\sqrt{m(1+|j-k|)}\,2^{-3H/8},\qquad
 C\sqrt D\,2^{-H/8},\qquad CD^{3/4}2^{-3H/16}.
\]
在 \(H\ge C_1(1+\log(2+m))\) 统一足以吸收这些量，且对轴和的短项可用 \(C_1\) 加强为任意固定 \(D\) 的负幂。证明 (7) 中 \(\delta r\) 的相关指数也处在上述待用区间。其余符号、剂量、混合源和固定倍率同 (2)–(9)。由于这些中心 \(k\ge J/3-O(1)\)，(8) 以前的确定谱误差仍为 \(2^{-cJ+O(\log(2+m))}\)，而 \(1+\log B_{2^{k'}}\ge c\log(2+J)\)。从而 \(D^{93}\ge c\log(2+J)\) 推出 (12)。对 \(H\to\infty,\log(2+m)=o(H)\) 的多宽断言只取至 (9)；计算每个 \(k'\) 的原像个数同 (11)。

还可把 (12) 的内边界费用改成近期壳的加权平方和。固定充分大的整数 \(c_*\) 以包含上段所有固定倍率，并置
\[
 E_p=1+\sum_{0\le i\le p+c_*}2^{-(p-i)/4}A_i^2 .
\]
用 \(h_0=\lceil\log_2 E_p\rceil+C_0\) 计算的 \(H\) 同样满足 (12) 及其多宽版本。事实上对所有所需旧壳有 \(A_i\le\sqrt{E_p}\,2^{(p-i)/8}\)。DCP 卷积的旧费因此至多 \(C2^{-(j-p)/2}\sqrt{E_p}\)。MMS 上盖逐壳对旧 \(\chi\)、旧轴和、旧 \(3/2\) 次方行和分别给求和项 \(C2^{3i/2}A_{i-O(1)},C2^{i/2}A_{i-O(1)},C2^{3i/4}A_{i-O(1)}^{3/2}\)（少数最小壳付常数）。三个几何级数完全保留上列以 \(B_0\) 为参数的界，只需把 \(B_0\) 换成 \(E_p\)。而 \(E_p\le C(1+B_{r_0})\) 仍由固定倍率 MMS 与泡图倍增给出。这样远在内边界以前的旧泡质量只按几何衰减进入。
