# 平均折叠出口与原宽四阶

沿用[泡图密度证明](bubble-density.md)的同一全格 \(g,\chi_r,B_r,d_r\)、磁窗、二幂频带中心 \(r=2^{k'}\) 和环带平均 \(m\)。本页在它的每个入选原宽上取得
\[
 d_r\ge c D^{-4} M^{-83/3}\ell^{-109/3},\qquad
 D=(2+m)(1+\log(2+m)),\quad \ell=1+\log D,\quad
 H=\chi_r/r^{3/2},\quad M=1+\sqrt D\,H.                            \tag{1}
\]
由入选中心的包络 \(c/\sqrt D\le H\le C\sqrt D\)，可用 \(M\asymp\sqrt D H,\ 1\le M\le CD\)。令 \(J=\lfloor\log_2 X\rfloor\)。前轮原四阶同宽上盖及 \(r=2^{\Theta(J)}\) 给 \(d_r\le C H^2/\log J\le C M^2/(D\log J)\)。相乘得到
\[
             \log J\le C D^3 M^{89/3}\ell^{109/3}
                           \le C D^{98/3}\ell^{109/3}.                 \tag{2}
\]
特别是泡图密度证明的全截止、固定幂环带和可变内截止式 (12) 可都把 \(1/100\) 提高到 \(1/33\)。若 \(m>\log J\) 结论直接成立；否则若 \(m\le (\log J)^{1/33}\)，\(D^{98/3}\ell^{109/3}\le C(\log J)^{98/99}(1+\log\log J)^{69}\)，终与 (2) 矛盾。幂次 \(69\) 来自 \(98/3+109/3\)。以下的 \(C,c\) 都允许依赖预定光滑窗。

## 对每一张删域共用的确定出口核

取 \(\delta=c_0 M^{-2/3}\ell^{-1/3}\)，小常数 \(c_0\) 使 \(\delta<1/16\)。记 \(n=r^3\)，内核 \(I=Q_{\lfloor\delta r\rfloor}\)，清除壳 \(P=Q_r\setminus I\)。先独立均匀取整数半宽 \(N\in[r/3,r/2]\)。对每个 \(N\)，用 Duminil-Copin–Panis 六面折叠记录得到 \(D_N\subset Q_{N-1}\)，在当次 \(0\in D_N\) 条件下取记录分布。其条件化代价至多 2，因为漏根概率 \(\le6q(2N)=o(1)\)。每个含根的记录有原自由 Simon–Lieb 出界核
\[
 k_{D_N}(y)=\mathbf1_{\{y\notin D_N\}}\sum_{x\in D_N:x\sim y}\beta_c\,g_{D_N}(0,x).
\]
将此核对 \(N\) 及其记录取平均，所得 \(K(y)=E k_{D_N}(y)\) 为平移前的一枚确定正核。它支撑在 \(Q_{r/2+1}\)。任一原有限自由大图的任一删点余图 \(H'\)，任一 \(a\in I\)、远在壳外的磁源 \(v\ge0\)，都满足
\[
                 g_{H'}(a,v)\le\sum_yK(y-a)g_{H'}(y,v).              \tag{3}
\]
逐记录用 \(H'\cap(a+D_N)\) 作 Simon–Lieb 分解、以内域单调性作上盖，随后取平均即可。故 (3) 完全逐余图成立；它可反复应用同一个 \(K\)。[原六面记录的逐键估计与逐删域分解](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/stopped-shell-contact.md)

对第 \(N\) 个六面壳，原逐键折叠期望的上盖为 \(C[g(x)-g(\theta x)]g(y-\theta y)\)，\(x\sim y\)。远离该面（面距至少 \(N/2\)）时 \(g(y-\theta y)\le C H r^{-3/2}\)，由固定倍径处 \(q(cr)\le C\chi_r/r^3\) 得出。近面令 \(l\) 为 \(x\) 到该面的距离。原离对角梯度给差至多 \(CH(1+l)r^{-5/2}\)，另腿至多 \(Cq(\max(0,l-O(1)))\)。固定 \(x\) 及面方向后，当 \(N\) 变化时每个 \(l\) 至多出现常数次。故平均的近面费用逐点至多
\[
 \frac{CH}{r^{7/2}}\sum_{l\le Cr}(1+l)q(\max(0,l-O(1)))
 \le C M r^{-3}.                                                       \tag{4}
\]
最后的轴和至多 \(C\sqrt D\,r^{1/2}\)。它由中心化上包络
\(q(l)\le C\sqrt D(1+l)^{-3/2}\sqrt{1+\log(Cr/(1+l))}\) 的逐壳求和获得。在[可变截止证明](bubble-density.md)的局部版本，只在截断以上用此上包络，旧轴和已由其末节估计到 \(O(\sqrt D\,r^{1/2})\) 以内。

综上，\(K\) 在其支撑上可由
\[
    C M r^{-3}+C H r^{-3/2}\sum_{x\sim y}g(x)                         \tag{5}
\]
逐点上盖。对 \(Q_{2\delta r+2}\) 求和，费用至多
\(CM\delta^3+CHr^{-3/2}\chi_{C\delta r}\le C M\delta^{3/2}\sqrt\ell\)，其中 \(\chi_{C\delta r}\le C\sqrt{D\ell}(\delta r)^{3/2}\)。此处若需显示选取常数的顺序，可把 \(\sqrt\ell\) 写成 \(C\sqrt{\ell(1+|\log c_0|)}\)。短核总费至多 \(C c_0^{3/2}\sqrt{1+|\log c_0|}\)，故可预先选小 \(c_0\) 使其 \(\le1/2\)。此处及以后在原宽趋于无穷的序列上 \(\delta r\to\infty\)。

## 壳源的平方范数

取[原窗构造](bubble-density.md)中归一格胞质量一的内外非负源 \(f_-,f_+\)。内源支撑在 \(I\) 深处且 \(\|f_-\|_{2,n}\le C\delta^{-3/2}\)，外源在 \(Q_{2r}\) 外的固定倍小球内。定义 \(u_0=f_-,\ u_{i+1}=\mathbf1_I(K*u_i)\)，这里卷积对核的变量按原格计数求和。由于进入及离开点都在内核的步只能使用 \(|y|\le2\delta r+2\)，截断的 L1 核质量至多 \(1/2\)。Young 不等式分别作用于格胞 \(L^1\) 和 \(L^2\)，可见 \(\mu=\sum_{i\ge0}u_i\) 满足
\[
 \|\mu\|_{1,n}\le2,\qquad \|\mu\|_{2,n}\le C\delta^{-3/2}.
\]
逐次代入 (3) 得确定的首次进入壳的源 \(w=\mathbf1_P(K*\mu)\) 上盖内源跨至 \(f_+\) 的任意删域协方差。余项由 \(L^1\) 几何收缩趋零。

式 (5) 的平核在 \(O(n)\) 点上至多 \(CM/n\)，其计数 \(L^2\) 范数乘 \(\sqrt n\) 至多 \(CM\)。奇异核在 \(Q_{C\delta r}\) 内的计数 \(L^1\) 范数至多 \(CM\delta^{3/2}\sqrt\ell\)。在余下的壳上，按 \(\delta r\le s\le Cr\) 的二幂环带求和，
\[
 n\sum_{C\delta r<|y|\le Cr}
      \left[CH r^{-3/2}\sum_{x\sim y}g(x)\right]^2
 \le C M^2\big(1+\log(1/\delta)\big)^2\le CM^2\ell^2.                 \tag{6}
\]
每壳贡献至多 \(CM^2[1+\log(Cr/s)]\)，由中心化上包络给出。局部证明中这段半径始终位于预留截断以上。对平核及远奇异核使用 \(\|\mu\|_{1,n}\)，对近奇异核使用 \(\|\mu\|_{2,n}\)，卷积单位换算为
\(\|k*u\|_{2,n}\le\sqrt n\|k\|_{2,\rm count}\|u\|_{1,n}\) 和
\(\|k*u\|_{2,n}\le\|k\|_{1,\rm count}\|u\|_{2,n}\)。故
\[
 \|w\|_{2,n}\le CM\ell,\qquad
            \mathcal A_T(f_-,f_+)\le CM\ell/\sqrt T.                   \tag{7}
\]
第二式用了在 \(P\) 每站强度 \(T/\chi_r\) 的双真空清除耗散，以及固定形状外源的真实方差上盖。

## 跨球跳与有限剂量

先前选定的谱带已给 \(\chi_r\kappa([r^{-2},4r^{-2}])\ge c/\ell\)。两球间的参照 Green 配对照原证明保留一次正跳，得到
\[
 B_T(f_-,f_+)\ge c\ell^{-1}\chi_{c\delta r}/\chi_r
                \ge c\delta^2/\ell
                \ge c M^{-4/3}\ell^{-5/3},\qquad T\ge0.                \tag{8}
\]
第二步可直接用对任意 \(s\le r\) 的滑动红外 \(\chi_r/r^2\le C\chi_s/s^2\)。也可在这里的两端尺度用已核准的 \(\chi_s\asymp1/p(s^{-2})\) 和 Bernstein 凹性 \(p(as)\le a p(s)\ (a\ge1)\)。[滑动尺度红外界，定理 4.9 式 (4.31)](https://www.ihes.fr/~duminil/publi/20194dising.pdf)

原冻结平方跳的行和及两源费用为
\[
 \mathcal E\le C(\sqrt D/H)^{3/2}\le C(D/M)^{3/2},\quad
 \|f_-\|_{2,n}^2\le C M^2\ell,\quad
 V_{f_-}\le C\delta^{-3}\chi_{C\delta r}/\chi_r\le CD\ell.
\]
行和由[原中心化包络 (3)](bubble-density.md)的 \(3/2\) 次方求和后除以 \(r^3(H r^{-3/2})^{3/2}\) 得出。实际近对角到旧截断以下的和已由同文末节控制。外源两项均有一致常数上盖。取
\[
                    T=C_1M^{14/3}\ell^{16/3}.
\]
(7) 小于 (8) 一半，且 \(T^{-1}\|f_-\|_{2,n}^2\le CD\ell\)。[冻结平方跳的原宽系数](bubble-density.md)用半正定性对两源取几何平均，给
\[
 |(A_T-\mathcal A_T)(f_-,f_+)|
 \le C(D/M)^{3/2} T^3(D\ell)^{1/2}\sqrt{d_r}
 \le CD^2 M^{25/2}\ell^{33/2}\sqrt{d_r}.                             \tag{9}
\]
固定倍观测盒上的确定参照误差至多
\(C(1+T)^2 \sqrt D\,r^{-3/8}\delta^{-3/2}\)。当 \(\log(2+m)=o(J)\) 时，它为 \(2^{-cJ+O(\log(2+m))}\)，小于 (8) 的四分之一。此推广的可变内截止条件为[泡图密度证明](bubble-density.md)中的 \(\log(2+m)=o(H_{\rm gap})\)，其中 \(H_{\rm gap}\) 表示该文末节用于选中心的指数长度，与本页的 \(H=\chi_r/r^{3/2}\) 分开记号。用 (8) 缩去两项误差后，与 (9) 比较并平方，即得 (1)。所有有限图比较都在固定 \(r,\delta,T\) 下先耗尽图；取平均的六面记录只用于逐删域的确定核。


## 任意固定非负磁窗的结论

代入 \(M\le CD\)，式 (1) 给 \(d_r\ge c D^{-95/3}\ell^{-109/3}\)。由于 \(32>95/3\)，\((2+m)^{1/3}\) 可以吸收对数因子 \((1+\log(2+m))^{68}\)，因此对所有入选宽度都有
\[
 d_r\ge c_f(2+m)^{-32}.
\]
常数允许依赖预定的幂带和磁窗。对任意非零非负紧支撑光滑窗 \(f\)，取 \(f\) 的一个严格正的小球，使其在一个固定二幂膨胀和平移后覆盖构造中的各个固定支撑。原格负四阶核逐项非负，故覆盖给出未归一四阶的下盖。两窗的方差按 MMS 与固定倍径盒磁化率比较，比例有固定上界。平移取最近格点，正球预留固定余量。得到的宽度是原入选宽度同乘一个固定二幂数，仍为不同的二幂；选中心时距离环带边界的余量足以容纳这一改变。因而 [选尺计数 (11)](bubble-density.md) 保留。对于 \(m=(\log X)^{o(1)}\)，任一固定 \(\varepsilon>0\) 都有 \((\log r)^\varepsilon d_r\to\infty\)，在这组宽度上一致成立。
