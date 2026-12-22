# 深谷原磁场中无质量原子与白噪声接触项的关系

在三维最近邻零场临界原格的待解平方边际 \(p_*=3/2\)，置
\[
 H_R=\chi_R/R^{3/2},\qquad S_R=2+R^{-1/2}\sum_{j\le R}(1+j)g(je_1),
                 \qquad D_R=1+\log B_R .
\]
设 \(R\to\infty\) 是任意 \(H_R S_R\le K\) 的原宽列。以 \(R^3F(R^{-2})\) 为协方差单位，取同列的任一磁场聚点，写其径向 Fourier 谱 \({\cal F}(v)\)，其中 \(v=|\xi|^2\)，\({\cal F}(1)=1\)。则聚点为高斯广义自由场，且可写作相互独立的三个高斯场之和，协方差分别是
\[
 \frac{a}{v},\qquad b,\qquad
         \int_{(0,\infty)}\frac{\rho(dm)}{v+m},\qquad a\ge c_K>0,\ b\ge0 .
                                                                        \tag{1}
\]
白噪声项的系数 \(b\) 是传播子 Stieltjes 表示的常数项。若 \(b=0\)，则 \({\cal F}(v)=1/v\) 对所有 \(v>0\) 成立。换言之，在这些原宽上每个非纯的场极限都同时含非零白噪声和固定正份额的无质量 GFF。原先的[深谷磁场判定](magnetic-scale-curvature.md)在另加端点权泡 \(U_R=O(1)\) 时取得无质量原子；本页没有这条附加条件。换成某枚固定非负非零窗的真实方差单位只改变公共常数。

## 先在真实格尺度取得无质量原子

[Duminil-Copin–Panis 折叠、MMS 和滑动红外的有向比较](coulomb-rate.md)给 \(H_rS_r\ge c,\ H_r\le CS_r\)，且 \(w\ge1\) 时
\[
 S_{wR}\le C(2+S_R/\sqrt w+H_R\sqrt w),\qquad H_{wR}\le C H_R\sqrt w .
\]
因此在整个 \(1\le w\le S_R^2\) 上，\(S_{wR}\le C_K S_R/\sqrt w\)，再对同一宽用 \(H_{wR}\ge c/S_{wR}\) 得
\[
 c_K H_R\sqrt w\le H_{wR}\le C H_R\sqrt w,\quad
 c_K w^2\chi_R\le\chi_{wR}\le Cw^2\chi_R,\quad
 H_{wR}S_{wR}\le C_K.                                                   \tag{2}
\]
所有固定倍缩宽 \(0<w<1\) 同样有 \(H_{wR}S_{wR}\le C_{K,w}\)，由 \(\chi\) 及轴和的非负性即可。实宽用取整半径，固定倍率及端点的绝对常数可调整。

若子列上 \(S_R\) 有界，已有[有界轴向历史的整场 Coulomb 定理](coulomb-rate.md)给纯 GFF。否则对给定聚点可取 \(S_R\to\infty\)。在本分支对每一大宽均有 \(\chi_r\asymp F(r^{-2})=r^{3/2+o(1)}\)，原二点与同格磁参照的盒行和误差为 \(O(r^{1+1/8})\)。归一 Stieltjes 传播子在进一步子列
\(F(v/R^2)/F(R^{-2})\to{\cal F}(v)\)；参考核上界 \(\max(1,v^{-1})\) 在三维对固定光滑窗可积，故归一原磁协方差就是该极限。另一方面 \(d_R\le C H_R^2/D_R=o(1)\) 对每枚固定非负窗成立，因 \(S_R\ge2,\ D_R\to\infty\)。原 Lee–Yang 与混合窗矩识别遂给高斯整场。[原四阶上盖与整场识别](window-bubble-bound.md) · [同格谱与实窗比较](magnetic-scale-curvature.md)

取 (2) 在每个固定 \(w\ge1\) 的极限，得 \(c_K\le v{\cal F}(v)\le1\) 对 \(0<v\le1\)。在 Stieltjes 表示中 \(a=\lim_{v\downarrow0}v{\cal F}(v)\) 正是零质量原子，这就证明 (1)。同一方差单位下 \({\cal F}(v)\le\max(1,1/v)\)，所以取真实磁窗方差后 GFF 的份额仍有只依 \(K\) 和该测试的正下界。

## 近距离磁量给真实清除平方跳付费

令 \(s\) 为工作宽，\(n=s^3,\ h=\chi_s/n,\ D_0=-\kappa_4\) 为原格四点型。固定正平台 \(\varphi\) 覆盖观测盒及其所需平移；记 \(d_s\) 为其真实方差单位的四阶，别的固定正参考窗可由[同宽覆盖及装填](window-transfer.md)比较。对 \(0<\eta<1/4\) 写
\[
                 J_s(\eta)=\chi_{\lceil\eta s\rceil}/\chi_s+
                                      \eta^{-3}d_s .
\]
[冻结终端的平方跳估计](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md)中，整个因子 \(E_s\sqrt{d_s}\) 可逐式换由 \(C J_s(\eta)\) 上盖。这里说的是同一平方跳预算的两种上盖；不需要 \(E_s\sqrt{d_s}\) 本身小于 \(CJ_s(\eta)\)。

为核查，先在固定扩大正平台上，以 \(b_s=(n\chi_s)^{-1/2}\) 写 \(w'=b_s\varphi\)、\(U(y,z)=D_0(w',w',e_y,e_z)\)。原根平方预算上盖为 \(CT\chi_s^{-2}\sum_{y,z}g(y-z)U(y,z)\)；两站都在固定倍观测盒内。逐点有 \(0\le U(y,z)\le2\langle w',\sigma_y\rangle\langle w',\sigma_z\rangle\le C h\)。最后一步由固定盒磁量的任意平移上盖。近部 \(|y-z|\le\eta s\) 因而付 \(CT\chi_{\lceil\eta s\rceil}/\chi_s\)。其余距离由 MMS 给 \(g(y-z)\le C\eta^{-3}h\)，并有 \(\sum_{y,z}U(y,z)\le C b_s^{-2}d_s\)，因为四点赤字逐项非负且平台为正。远部价格为 \(CT\eta^{-3}d_s\)。

对任意确定的有号源，沿用同一正核的空间平移平方平均：固定三个相对位移后，源权的绝对值乘积之和至多其计数 \(L^2\) 范数平方；将所有起点放入扩大正平台，同一位移组至少有 \(cn\) 个平移。近远指示只依位移，因此该预算给 \(CT J_s(\eta)\|w\|_{2,n}^2\)。在有限自由图先用无限原正核上盖，然后按固定强度、固定工作宽耗尽。于是确有[分散源原四阶返还](distributed-source.md)式 (4) 至 (7) 所需的正半定混合误差，包括钟内停时源 \(w\) 的 \(T^2\) 改进；只把误差因子改为 \(CJ_s(\eta)\)。

现在若工作宽 \(H_s S_s\le K'\)，分散源证明的 \(M_s,G_s\) 都有统一上盖。对固定内部谱带 \([l/s^2,L/s^2]\) 令 \(i_s=\min(1,\chi_s\kappa([l/s^2,L/s^2]))\)，其中 \(0<l<L<\infty\) 固定。凡 \(i_s\) 有正的子列下界，分散源取确定剂量 \(T=C_{K',l,L}/i_s\)：原 Markov 参照跨球下盖是 \(c i_s/G_s\)，停时源对同一参照的价格 \(CM_s/T\) 不超过它的一半。两端原清除的比较误差现至多为 \(C_{K',l,L}T^3 J_s(\eta)\)，同格确定逼近剩 \(o(1)\)。故在 \(s\to\infty\) 时
\[
            (\limsup i_s)^4\le C_{K',l,L}\limsup J_s(\eta).             \tag{3}
\]
若左边为零，该式直接成立；否则只沿实现上极限的子列取剂量。常数独立于 \(\eta\)。

## 接触项为零时所有内部逆谱带消失

设 \(s=wR\)，其中 \(w>0\) 预先固定，置 \(v=w^{-2}\)。归一直接传播子为
\({\cal F}_w(t)={\cal F}(vt)/{\cal F}(v)\)，故它的白噪声系数是 \(b/{\cal F}(v)\)。真实正测度 \(\sum_x g(x)\delta_{x/s}/F(s^{-2})\) 在此子列上依分布收敛到 \({\cal F}_w\) 的逆 Fourier 核，从而也依模糊拓扑收敛。确实原格到参照的误差对任意紧支光滑测试至多 \(O(s^{1+1/8}/F(s^{-2}))\)，参照用固定测试的 Fourier 快降和 Stieltjes 上盖即可。连续实空间测度由原点质量 \(b/{\cal F}(v)\) 和正 Yukawa 核的积分组成。后者在每个有界立方局部可积且无原点原子：对每个固定质量成立，并可用零点附近的非负有限测度及 Tonelli、单调收缩立方确认（\(\int(1+m)^{-1}\rho(dm)<\infty\) 保证局部总质量有限）。固定正半径的立方边界没有质量。因 \(\chi_s\asymp F(s^{-2})\)，有
\[
 \lim_{\eta\downarrow0}\limsup_{R\to\infty}\chi_{\lceil\eta s\rceil}/\chi_s
                    \le C\, b/{\cal F}(v) .                            \tag{4}
\]
先固定 \(\eta\)，取 \(R\to\infty\) 时 \(d_s\to0\)，再取 \(\eta\downarrow0\)。由 (3)–(4)，各固定内带都要向这个接触质量付费。

具体写 \(p_\infty=1/{\cal F}\)，其归一完全 Bernstein 表示的内部测度为 \(\kappa_\infty\)。原归一内带与 \(i_s\) 的换算只涉及常数：\(\chi_s p(s^{-2})\asymp1\)，归一单位带质量至多固定常数，故取 \(\min(1,\cdot)\) 不影响上盖。固定 \(0<v\le1\) 用 \(w=v^{-1/2}\)，(2) 给 \(K'\le C_K\)。对原频率使用略放大的固定带 \((v/2,4v)\) 以容纳端点原子，经 Stieltjes 弱收敛及 (3)–(4) 得
\[
 \kappa_\infty([v,2v])\le C_K p_\infty(v)
            (b/{\cal F}(v))^{1/4}\le C_K b^{1/4}v^{5/4}
                              \qquad(0<v\le1).                          \tag{5}
\]
若 \(b=0\)，同样论证在每个固定 \(v>1\) 也成立；此时容许常数依固定的 \(w\)。所以所有内部质量消失，\(p_\infty\) 只剩常数和线性项。(1) 的无质量原子强制其常数为零，再由归一 \(p_\infty(1)=1\) 得整场纯 GFF。

一般情形 (5) 给定量远场。因 \(p_\infty(0)=0,\ \lim_{v\downarrow0}p_\infty(v)/v=1/a\)，在完全 Bernstein 表示中
\[
 0\le \frac1a-\frac{p_\infty(v)}v
          =\int\frac{v}{\lambda(\lambda+v)}\,\kappa_\infty(d\lambda)
          \le C_K(b^{1/4}v^{1/4}+v),\qquad 0<v\le1.
\]
在 \(\lambda\le v\) 与 \(v<\lambda\le1\) 分二倍带以 (5) 求几何和；\(\lambda>1\) 用归一化 \(\int(1+\lambda)^{-1}d\kappa_\infty\le1\)。取倒数便得到
\[
              {\cal F}(v)=a/v+O_K(b^{1/4}v^{-3/4}+1).                  \tag{6}
\]
此外若 \(b>0\)，在原极限再作空间倍率 \(w\) 的膨胀或收缩，谱形分别在 \(w\to\infty,\,w\downarrow0\) 时趋于 \(1/v,\,1\)。对每个固定 \(w\)，这些膨胀本来就是 \(wR\) 原物理窗上的高斯子极限。对可数稠密组测试作缓慢对角选取，且令 \(wR\to\infty\)，即在同一临界格上取得纯无质量 GFF 和纯白噪声这两个真实整场子极限。

## 接触项必须由哪枚原格小盒承担

还能用同一物理窗的四阶直接选出小盒。固定任一非零非负光滑磁窗，记其原方差平方单位的缺口为 \(d_R\)，取
\[
              t_R=\lceil R d_R^{1/3}\rceil .
\]
若深谷的一条收敛子列有非纯的磁场极限，则存在 \(c>0\) 使这条子列的全部充分大宽满足
\[
 \chi_{t_R}\ge c\chi_R,\qquad
 H_{t_R}^2\ge c\,H_R^2/d_R\ge c'(1+\log B_R),\qquad
 t_R/R\to0,\quad t_R=R^{1-o(1)} .                                      \tag{7}
\]
这里 \(c\) 可依该非纯极限及深谷上界；\(t_R\) 本身不含任何需要从极限拟合的常数。由 (1)，非纯极限的逆谱不可能仿射，否则正无质量原子已使它纯 GFF；故有一条固定内部开带，使原带量 \(i_R\) 在该列有正下界。

在平方跳的近远证明中，远部可直接保留 \(q(t)\)，故两个部分合计以
\[
 C\left[\frac{\chi_t}{\chi_R}
               +\frac{R^3 d_R\,q(t)}{\chi_R}\right]
\]
为价格。这里同一归一磁窗若与证明平台不同，用固定倍覆盖装填只改常数。在 \(t=t_R\) 时，由 MMS 的 \(t^3q(t)\le C\chi_t\)，两项均至多 \(C\chi_{t_R}/\chi_R\)。先固定这条正带，剂量 \(T=O(1)\)，(3) 之前的原有限尺比较逐宽给 \(c\,i_R^4\le C_K\chi_{t_R}/\chi_R+o(1)\)。小盒随宽变化并不改变核的幂小误差或平移估计。再用同窗 \(d_R\le C H_R^2/(1+\log B_R)\)，即得 (7)。最后 \(d_R\to0\) 由深谷的同窗上盖，\(d_R^{-1}=R^{o(1)}\) 是待解分支逐宽的原反泡图界。因而这里读到的是距原宽仅一段次幂比例、却已携带固定磁量的实际较小尺度。

同一结论还能确定原谷之后的整段增长宽度。若 \(S_R\to\infty\)，任取 \(w_R\to\infty,\ w_R\le S_R^2\)，在 \(s=w_RR\) 仍有 \(H_sS_s\le C_K\)。对任意固定 \(0<\delta<1\)，最终 \(\delta w_R\ge1\)，(2) 在两端给 \(\chi_{\delta s}/\chi_s\le C_K\delta^2\)。因此 \(s\) 宽的每个聚点均无白噪接触项，按已证刚性必是纯 GFF。沿这些真实宽度的整列遂趋同一无质量 GFF，即使 \(w_R\) 接近区间右端也成立。

最后，(7) 完全判定了先前 \(U_R\) 有界而 \(S_R^2\) 与 \(D_R\) 可比的深谷。记
\[
 U_R^2=1+\sum_{x\in Q_R}\frac{1+|x|_\infty}{R}g(x)^2 .
\]
在 \(H_RS_R\le K\) 的任一非纯聚点子列上必有 \(U_R^8\ge c D_R\)。事实上加权 Cauchy–Schwarz 给
\(\chi_t\le U_R(\sum_{Q_t}R/(1+|x|_\infty))^{1/2}\le C U_R\sqrt R\,t\)（\(1\le t\le R\)）。将 (7) 的 \(t_R\) 代入得到 \(H_R\le C U_R d_R^{1/3}\)，再用同宽上盖得 \(U_R^3\ge c H_R D_R\)。旧的[轴和与端点权泡，式 (11)](magnetic-scale-curvature.md) \(S_R^2\le C U_R^2 D_R\) 及 \(H_RS_R\ge c\) 给 \(H_R\ge c/(U_R\sqrt{D_R})\)，故得所称八次幂。于是
\[
              H_RS_R\le K,\quad U_R=o(D_R^{1/8})
       \quad\Longrightarrow\quad
       \text{在该原宽整列上收敛至纯无质量 GFF}.                         \tag{8}
\]
它尤其取消了旧定理在 \(U_R=O(1)\) 时对 \(S_R^2/D_R\to0\) 的另行要求。
