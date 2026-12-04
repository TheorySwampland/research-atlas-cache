# 同一条尺度列上的任意融合距离

仍在原三维最近邻、零场、精确临界的无限体积自由态工作。沿用[四端不等式与二点记号](four-point.md)。把 \(a,b,c,d\) 放在同一个平移的 \(Q_{R/64}\) 中，\(c,d\) 到集合 \(\{a,b\}\) 的距离均至少为 \(\delta R\)。不限制 \(c,d\) 之间的距离。令 \(s=1\vee|a-b|_\infty\)，\(W_\times=G(a,c)G(b,d)+G(a,d)G(b,c)\)。

**结论。** 存在一条与 \(\delta\)、四端和 \(s\) 全部无关的无界二幂列，在这条列上同时有
\[
 \frac{-U(a,b,c,d)}{W_\times}
 \ \ge\ c_\delta\,\frac{1+\log(R/s)}{1+\log R}.                       \tag{1}
\]
\(s\) 可随尺度任意改变。特别地，\(s=R/(\log R)^A\)、\(A>0\) 固定时，下界为 \(c_\delta(1+A\log\log R)/\log R\)。两种交叉配对各自的原两份有源电流接通率也有此下界，因为 \(-U=2G(a,c)G(b,d)P_{ac|bd}\)，另一配对同理。固定宏观近远比时仍只得到逆对数。这统一并加强了此前分别选列的[宏观估计](four-point.md)与[固定幂融合估计](fusion.md)。

## 只累计可用壳

令 \(q_j=q(2^j),\,s_j=2^{3j}q_j^2,\,b_n=B_{2^n}\)。称 \(j\) 可用，若 \(q_{j-i}\le6^i q_j\) 对所有 \(1\le i\le j\) 成立。记
\[
 A_n=\sum_{j=0}^ns_j,\qquad C_n=\sum_{0\le j\le n,\ j\ {\rm 可用}}s_j .
\]
MMS 的径向比较给 \(A_n\asymp b_n\)。若 \(j\) 在某个步长 \(i\) 违反条件，则 \(s_j<(2/9)^i s_{j-i}\)。按所有违反步长求和，坏指标的总质量至多为 \(A_n\sum_{i\ge1}(2/9)^i=2A_n/7\)。因而 \(C_n\asymp b_n\)。三维临界泡下界 \(b_n\gtrsim\sqrt n\) 使 \(C_n/(n+1)^{1/4}\) 的严格前缀新高无界。每个新高 \(n>0\) 自身可用，且对所有 \(0\le k<n\)，
\[
 C_n-C_k\ \ge\ C_n\left[1-\left(\frac{k+1}{n+1}\right)^{1/4}\right]
      \ \ge\ \frac{n-k}{4(n+1)}C_n,\qquad
 s_n\ \ge\ \frac{C_n}{4(n+1)}.                                      \tag{2}
\]
这里使用整个前缀的每个后段；在壳宽随 \(R\) 缩小时，它仍给显式的质量。[Duminil-Copin–Panis，Remark 1.9，式 (1.42)](https://arxiv.org/html/2404.05700v2#S1.SS2.SSS3)

令 \(R=2^n,\ k=\lceil\log_2 s\rceil\)。固定足够大的整数 \(d_0=d_0(\delta)\)。以 \(a\) 为中心，对每个可用 \(k+d_0\le j\le n-d_0\) 取一枚半开壳 \(2^j/32\le|x-a|_\infty<2^j/16\)。这些壳不交。两条近腿在第 \(j\) 壳上与 \(q_j\) 同阶，因为两种距离的 \(\ell^1\) 上界小于 \(2^j\)，\(\ell^\infty\) 下界至少为 \(c2^j\)，而 \(j\) 可用。两条远腿同理与 \(q_n\) 同阶。再取前文位于平移后 \(Re_1/4\) 附近的外盒，以支付最外层 \(s_n\)。用这批壳及外盒的并集作共同点权，记
\[
 S=s_n+\sum_{\substack{k+d_0\le j\le n-d_0\\j\ {\rm 可用}}}s_j .
\]
则四腿一访和 \(T\ge c_\delta q_n^2 S\)。两种交叉配对的二访和都满足 \(D_\pi\le C_\delta q_n^2 B_R S\)。具体地，\(H_{ac}H_{bd}\) 逐项由 \(C_\delta q_n^2\sum_{z=x,y}[G(a,z)^2+G(b,z)^2]\) 上盖，另一交叉配对同样成立。全部 \(y\) 的平方泡核行和至多为 \(B_{CR}\lesssim B_R\)。剩下的近腿平方在各壳及外盒求和至多为 \(C S\)。此计算也包括不同壳之间的二访。

可用 \(n\) 保证末尾 \(d_0\) 步的总质量至多 \(C_{d_0}s_n\)。若 \(n-k>2d_0+2\)，从 (2) 的 \(C_n-C_{k+d_0-1}\) 得 \(S\gtrsim_\delta (n-k)C_n/(n+1)\)；较窄区间直接用 (2) 的最外层。四端首碰不等式给 \(-U\gtrsim_\delta q_n^2 S/B_R\)，而 \(W_\times\asymp_\delta q_n^2\)，故得 (1)。

## 正则平方边际下的最优下界

以下附加假设 \(q(r)\asymp r^{-3/2}L(r)\)，其中 \(L>0\) 为慢变函数，并要求 \(c,d\) 彼此也相距至少 \(\delta R\)。这一段适用每个充分大尺度。令 \(n=\lfloor\log_2 R\rfloor,\ k=\lfloor\log_2 s\rfloor\) 及 \(S_{k,n}=\sum_{j=k}^n s_j\)。对[按四端分别优化的共同点权下界](capacity.md) \(\mathcal L\)，有
\[
 \frac{\mathcal L(a,b,c,d)}{W_\times}\ \asymp_\delta\
              \frac{S_{k,n}}{A_n}.                                    \tag{3}
\]
比较常数可依赖二点包络。左侧允许全空间权、任意两种配对；真二访矩与图式二访矩只差绝对常数。式 (3) 的上侧只约束这项优化。对次幂间隙 \(s=R/(\log R)^A\)，若 \(L(r)=(\log(2+r))^\alpha\)、\(\alpha>0\)，(1) 给出的量级正好与 (3) 一致。

下界可在上一节改用全部中间壳，连同外盒。现在任意固定倍率内的轴向两点可比，有限步修剪的损失可由相邻保留壳或外盒支付。于是 \(T\gtrsim q_n^2 S_{k,n}\)，\(D_\pi\lesssim q_n^2 B_R S_{k,n}\)。

为证上界，按最近端和二幂距离 \(l=2^j\) 分片，使用 [capacity.md 的式 (3) 及其后推导](capacity.md)。每片对上界的贡献至多为 \(C\,2^{3j}\sup(\prod_iG(a_i,x))/A_j\)。若 \(A_k<A_n/2\)，则 \(S_{k,n}\ge A_n/2\)，换源给 \(\mathcal L\le -U\le 2G(a,c)G(b,d)\)，已足够。以下取 \(A_k\ge A_n/2\)。

* 在近端各自的内区 \(j\le k-O(1)\)，两条远腿至多为 \(C_\delta q_n\)，另一近腿至多为 \(Cq_k\)。扣去 \(q_n^2\) 后，和至多为 \(Cq_k\sum_{j\le k}2^{3j}q_j/A_j\lesssim s_k/A_k\)。末步用 [capacity.md 式 (2)](capacity.md) 及 \(\sum_{j\le k}2^{3j}q_j\asymp2^{3k}q_k\)。
* 在靠近近对的中间壳 \(k-O(1)\le j\le n-O_\delta(1)\)，两条近腿至多为 \(Cq_j\)，两条远腿至多为 \(C_\delta q_n\)。其归一贡献至多为 \(C_\delta\sum_{j=k}^n s_j/A_j\lesssim S_{k,n}/A_n\)。有限步平移用相邻壳比较吸收。两个孤立远端各自的内壳以三个远因子 \(C_\delta q_n\) 计价，同一径向求和给 \(Cs_n/A_n\)。
* 所有端距都是 \(R\) 的固定倍数的区域，只需 \(C_\delta s_n/A_n\)。在外尾 \(j\ge n+O(1)\)，四条腿至多为 \(C q_j\)。慢变性的 Potter 界给 \(q_j/q_n\le C_\epsilon 2^{(-3/2+\epsilon)(j-n)}\)，取 \(\epsilon<3/4\)。扣除 \(q_n^2\) 后外尾和至多为 \(Cs_n/A_n\)。同一慢变估计向内也给上文所用的易感率壳和。

这些区域覆盖整格，得到 (3)。例如 \(L(r)=(\log(2+r))^\alpha,\ \alpha>0\) 时，\(s_j\asymp(1+j)^{2\alpha}\)，故 \(S_{k,n}/A_n\asymp (1+n-k)/(1+n)\)，均匀覆盖从一个格距到固定宏观比例。

## 尖峰磁窗能否收回近对

令四个非负权 \(f_i\) 支持于 \(Q_{CR}\)，允许随 \(R\) 改变并集中在个别格点。写 \(V_i=f_i^\mathsf T G f_i>0,\ \chi_l=\sum_{Q_l}G\)。对 \(1\le s\le R\)，设 \(E_s\) 为 \(|a-b|\le s\) 且四条交叉端距均至少为 \(\delta R\) 的构形。则每个尺度的**原四阶累积量**都满足
\[
 0\le\frac{\sum_{E_s} f_1(a)f_2(b)f_3(c)f_4(d)\,[-U(a,b,c,d)]}
                 {\sqrt{V_1V_2V_3V_4}}
 \ \le\ C_{\delta,C}\frac{\chi_R}{R^3}\frac{s^3}{\chi_s}
 \ \le\ C_{\delta,C}\frac{s}{R}.                                      \tag{4}
\]
证明使用普通二点能量。在边长 \(O(l)\) 的立方内，对任意 \(\mu\ge0\) 有 \(\mu^\mathsf T G\mu\gtrsim (\chi_l/l^3)(\sum\mu)^2\)：在 [capacity.md 式 (3)](capacity.md) 的嵌套分盒证明中把平方核换成原核即可。分成边长 \(s\) 的格盒，近端只能处于相同或相邻盒。对相邻盒质量用 Cauchy–Schwarz，再用非负性将各盒自身能量之和上盖于全能量，得到 \(\sum_{|a-b|\le s} f_1(a)f_2(b)\lesssim(s^3/\chi_s)\sqrt{V_1 V_2}\)。同一能量不等式在宽盒上给 \(\sum f_i\lesssim(R^3V_i/\chi_R)^{1/2}\)。最后在 \(E_s\) 有 \(-U\le2G(a,c)G(b,d)\lesssim_\delta(\chi_R/R^3)^2\)，后一步只需轴向单调与 MMS。在 \(i=3,4\) 使用宽盒估计即得第一上界；滑动尺度红外界 \(\chi_R/\chi_s\lesssim(R/s)^2\) 给第二上界。

所以，即使选用随尺度集中的任意非负线性磁探针，单靠 \(s=o(R)\) 的融合四元组，其按四窗各自标准差归一的贡献仍趋零。这里直接上盖真实四点；固定宏观比例 \(s/R>0\) 的真实接通率仍有提升空间。


这个上界在固定幂融合区可以达到同阶。具体地，在能放进上述分离盒的固定几何中（例如 \(C=1,\ 0<\delta<1/512\)），记 \(F_R(s)\) 为 (4) 左侧对四个非负测试的上确界，\(h_l=\chi_l/l^3\)。在 (1) 的共同尺度列，
\[
 c_\delta\frac{h_R}{h_s}\frac{1+\log(R/s)}{1+\log R}
       \ \le F_R(s)\le C_\delta\frac{h_R}{h_s}.                       \tag{5}
\]
取 \(f_1=f_2\) 为同一枚直径至多 \(s\)、体积 \(\asymp_\delta s^3\) 的盒指标（小 \(s\) 可用单站），\(f_3,f_4\) 为两枚直径为 \(R\) 的小固定倍数的远盒指标。盒的中心和尺寸取到四端都在 \(Q_{R/64}\)、全部交叉距离至少 \(\delta R\)。直径取上限时可将近盒边长截在 \(c_\delta R\)，体积比较常数仍独立于 \(s\)。四窗方差分别至多为 \(Cs^3\chi_s,Cs^3\chi_s,CR^3\chi_R,CR^3\chi_R\)。以 (1) 的逐点下界乘盒体积，且在记录上 \(W_\times\asymp_\delta h_R^2\)，即得 (5) 下侧。因此 \(s\le R^\theta\)、\(\theta<1\) 固定时，受限**真实**四点对全部非负磁窗的最优贡献与 \(h_R/h_s\) 同阶，常数可依赖 \(\theta,\delta\)。
