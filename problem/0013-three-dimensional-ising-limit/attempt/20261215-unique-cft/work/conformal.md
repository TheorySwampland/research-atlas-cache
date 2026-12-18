# 一枚实际伸缩固定场的 Ward 输入

目标是循环中任意给定的一枚实际磁场 $\mu$ 的特殊共形一阶恒等式。此处不从别的场选择保角代表。以下为数学接口与候选推导，未声明整条链已经在 Lean 中验证。尤其[全格距候选结论][result]仍依赖其上游输入。区分两种情形。

* [取等集][landing]中的 $Q$ 有一份额外的模数据。若其全部上游都成立，可沿[菱形][diamond]、[磁矩][ward]得到 $Q$ 自己的 Ward 恒等式。
* 只给一枚全实伸缩固定的实际切线时，可走[有限维报告](conformal-observation.md)。这条推导不要求它带有任何熵势取等序列，也不使用极限场的时间切片 Markov 性或模群。它需要原格的量化混合、镜像奇和相同实场下的分歧耦合。下文依据 [Ising II][II] 的思路列出简化和精确接口。

## 已有磁场与所需结论

取一列原格单位 $R_j\to\infty$，$Z_j>0$。记
$$
     M_R(f)=R^{-3}\sum_i f(i/R)\sigma_i,\qquad
     M_{R_j}/Z_j\ \Rightarrow\ X .
$$
要求紧支实光滑窗的混合矩也收敛。$X$ 具有平移、正交和全实伸缩协变，归一化后分离二点核为 $|x-y|^{-q}$，$q=2\Delta\in(1,3/2)$。原格全尺度幂比较见[两枚分离窗](direct-power.md)与[擦场 (1)](conformal-screen.md)。其中严格范围用于证明，最终题面可以只陈述同一场与指数的唯一性。

令 $e$ 为一个固定坐标单位向量。对每一紧支实光滑 $f$，
$$
 \begin{gathered}
     D_b(y)=1-2b\cdot y+|b|^2|y|^2,\qquad
     g_b(y)=\frac{y-|y|^2 b}{D_b(y)},\\
     f_h(y)=f(g_{-he}(y))D_{-he}(y)^{\Delta-3},\\
     L_\Delta f(y)=(|y|^2e-2(e\cdot y)y)\cdot\nabla f(y)
                                      +2(\Delta-3)(e\cdot y)f(y).
 \end{gathered}
$$
在 $D_{-he}=0$ 的唯一极点取零。$h$ 充分小时 $f_h$ 具有共同紧支，因为其支撑包含于 $g_{he}(\operatorname{supp}f)$，且极点附近恒零。相应差商的目标是
$$
    \frac{E\cos X(f_{h_k})-E\cos X(f_{-h_k})}{2h_k}\ \longrightarrow\ 0
      \quad\text{对某列 }h_k\downarrow0.
       \tag{1}
$$
测试变换的指数来自换元 Jacobian 和场权，$f'_0=L_\Delta f$。由紧支上光滑收敛和二点上盖可在 $L^2$ 中微分，故 (1) 给
$$
                  E[\sin X(f)\,X(L_\Delta f)]=0.
       \tag{2}
$$
取 $f=\sum_j t_j f_j$，在原点逐个参数求导即可得到全部偶阶磁矩的变分式，奇阶由翻号对称。分离窗缩至点给分离点 Ward 恒等式。只需先证支撑在 $B_{1/8}(0)$ 的 $f$，因为以原点为中心任意放大使全部紧支可用，$g_{he}(\lambda x)=\lambda g_{\lambda he}(x)$，伸缩变换只使参数乘一个固定正数。以正交协变取得其它方向。此处只给 Ward 以前的推导。

## 只用给定的一列格距

[有限维报告](conformal-observation.md)可按该列而非全部格距使用。写 $G(x)=E\sigma_0\sigma_x$、$g_s^2=G(\lfloor s\rfloor e_1)$。对每个固定 $t>0$，
$$
              {g_{tR_j}^2\over Z_j^2}\ \longrightarrow\ t^{-q}.
       \tag{3}
$$
证明只用 MMS 的 $G(|x|_1e_1)\le G(x)\le G(|x|_\infty e_1)$ 与轴向单调。对 $0<\epsilon<t$，以单位积分非负窗分别探测原点和 $(t-\epsilon)e_1$。取支撑充分小，所有位移 $x$ 都有 $|x|_1<\lfloor tR_j\rfloor$，故归一二点平均上盖于较近尺度的球形二点极限，并从上控制 $g_{tR_j}^2/Z_j^2$。精确地，先除以两枚窗的格点质量之积，此积趋于一。类似探测 $(t+\epsilon)e_1$ 使所有 $|x|_\infty>\lfloor tR_j\rfloor$，从下控制该比值。先取 $j\to\infty$ 再缩窗，最后取 $\epsilon\downarrow0$。这也给 $g_{R_j}/Z_j\to1$ 及 $g_{tR_j}/g_{R_j}\to t^{-\Delta}$。若二点系数为 $A>0$，则 (3) 右边多 $A$，预先把单位改成 $\sqrt A Z_j$ 即可，最后整体乘回原场不改变 Ward 方程。

每组固定观测参数 $N,L,M,h$ 下，将 $R_j$ 改为最接近的 $4N$ 倍数 $\widetilde R_j$，丢掉有限个初始项。$M_{\widetilde R_j}(f)=M_{R_j}(f_{\lambda_j})$，这里临时记 $\lambda_j=\widetilde R_j/R_j$ 且 $f_\lambda(x)=\lambda^{-3} f(x/\lambda)$。测试在共同紧支上光滑收敛，原格二点上盖与配对界给同一场和矩极限。(3) 的证明仍适用。这样小格中心处站镜保持全偶子格。无需同一枚格距同时满足全部无穷多对格要求。

每个固定格距和有限几何表只涉及有限多枚自旋。可先在自由图上证明格点不等式，再令自由图耗尽。不同镜面可用各自对称耗尽，固定格距时由有限自旋边际极限得到同一套期望。有限几何的密度是有限个移位高斯之和。正负对数和固定阶矩可先对该固定格距用位移上界作支配，不把这一步的常数带到下一极限。所有需要一致性的引理另有下文的格点上盖。

## 有限维报告的依赖顺序

1. [擦场 (1)](conformal-screen.md)的幂、平方泡与正边界臂。[普通单端][hit]和[实场交叉比][odds]给小片和相对远端的整表上盖。由[偶图样][even]和[站镜奇][odd]取得
   $$
       |\operatorname{Cov}(U,V)|
        \le C(g_t/g_s)^{1+i}(s/t)^j E|U|E|V|.
   $$
   $i=1$ 需要 $U$ 翻号偶，$j=1$ 需要 $U$ 关于过中心的坐标站镜为奇。只需一个局部盒版本。两盒版用两张隔开两盒的分离面，并将各自的中心化读数投影到对应分离面，两个一致上盖相乘。镜奇证明只用普通带孔格图内的接线比较，无需下一项的一般外图版本。
2. [单站差到体积](conformal-contact.md)用普通单端、一般图的二次型分隔、单站镜像奇，取得任意铁磁外部的体积平均。再用两副本分区和外 $E$ 簇的揭示换回有号分歧簇的一阶矩。这里只须一枚有完整无场缓冲的盒，允许盒外任意共同实场。
3. [局部擦场](conformal-screen.md)用有限维高斯旋转控制两种条件密度的正负矩。局部去掉观测场前后，对事件作 Hölder 比较，对质量用[加权版 (7)](conformal-contact.md)。单带用中段条件对数比、高斯投影和分离面改动。多带留正比例间距，输入联合律用有限分离片的密度上盖，核的收缩逐带相乘。这代替 [Ising II 的薄簇指数尾][screen]。
4. [局部重叠与碰撞](conformal-collision.md)用任意有界权的双副本平方积分。孤立对扣掉零场二点的导数，孤立三点仅需普通图样的奇通道。最终只按最近二至四个标签分类。全部剩余标签按局部重叠矩一次积分，幂因子均可和。
5. [有限维报告 (2)–(7)](conformal-observation.md)把粒度足够细时的局部位置扰动送到对数密度的 $L^2$ 误差。全域固定几何的高矩只须八色分块、同色相隔和第 3 项的小盒正矩。相似变换在同一场 $X$ 上精确抵消。有限格上的站镜与翻号在修正后的局部读数上保持精确奇偶性。用 (3) 处理每个固定层长的磁权。
6. [有限维报告 (8)](conformal-observation.md)给出 (1) 的定量上界。固定宏观参数先取微观极限。随后取 $N$ 为二幂，$M=\lceil N^\lambda\rceil$、$L=N^A$、$h=N^{-B}$，先选 $\lambda,A,B$，再选对数比较损失和屏蔽幂。这里未用原格对同时变化的任意尺度有一致渐近极限。

这条路线的前件均有明确的原格或有限维模型内容。尚须逐项形式化，尤其不能由一条二点幂律直接宣称任意翻号偶、站镜奇图样的估计。该推导未证明原格极限唯一。若只已知某个伸缩固定的实际切线，其结论也只对该切线成立。

## 模公式需要的额外资料

[取等集][landing]定义
$$
 G_*=\{Q:\ \exists\,\epsilon_j\downarrow0,\ t_j\to\infty,\
       Y_{t_j}\to Q,\ M'_{\epsilon_j}(t_j)\to0\}.
$$
在旧候选链中，$Q\in G_*$ 需要[移动角表][lift]及[内探头][inner]的全臂传递，给出实际直扫率 $c_R=i_Q(2R)$ 和单条轨道的可积预算。[净损失][net]的原量词只在长时间经验概率几乎处处成立。对指定的 $Q$ 要用[带权轨道版本][turn]中的尺度级数及相应的修正。$c_R=i_Q(2R)$ 已够，不必再断言接触下包络与它相等。需要零的是固定物理长臂的完整条件互信息极限
$$
     0\le\limsup_{n\to\infty}
       {d_R^{(4^{-n})}(u,u)\over 2u}
          \le c_R-i_Q(2R)=0,\qquad u>0,
$$
不能换成只读有限列磁窗的经典条件互信息。传递本身还依赖[正距代数和量子变分](locality.md)。

随后要把严格类空时的趋零损失传到极端速度，得到[半轴四角模等号][sector]，保留射线剔除和有限角缝逼近。从[高度测度][height]到[两只盘 (5)–(6)][two]需要把有界轮廓公式用于二次无界轮廓。该稿再从上顶波方程取得[截锥平均 (A)][cap]。只有这两部分同时可用，[菱形的平移公式 (1)][diamond]才有同一份高度测度和各类时方向的仿射斜率。仅有竖直方向的模公式不能给空间平移的一次项。它还要用楔模作用认出推进生成元。

最后在[共同域][domain]取平移和热演化后的局部真空向量。以 $Q_0=R^2H/2-RK_R$ 表示固定域中的算子差，$R\asymp h$ 的实时间光滑磁窗 $v_h$ 有 $\|Q_0v_h\|\le C h^{1-\Delta}$。变换到任一固定充分大的 $R$ 后对窗取极限。这里所需的闭算子是 $K_R$ 与 $H$，没有自动得到差的闭性。由[面磁能量估计][energy]和[磁矩 (4)–(7)][ward]，还须在 $\|\xi\|+\|H\xi\|+\|K_R\xi\|$ 的联合图范数中逼近，才能把单场真空向量式用于多点乘积，最后用管内边值取欧氏 Ward。

上述模数据不能从“$Q$ 是伸缩固定点”这一个假设读取。[候选结论][result]的量词安排是先在 $G_*$ 上使用它们，待全部极限唯一且 $G_*$ 非空后，再识别该同一场。若在唯一性之前只建立全实伸缩固定性，第 1–6 项的有限维报告路线可以提供所缺的共形磁矩，不负责其它使用模数据的网代数结论。

[result]: ../../20261214-absolute-magnetization/work/result.md
[landing]: ../../20261214-absolute-magnetization/work/landing.md
[diamond]: ../../20261214-absolute-magnetization/work/diamond.md
[ward]: ../../20261214-absolute-magnetization/work/ward.md
[lift]: ../../20261214-absolute-magnetization/work/lift.md
[inner]: ../../20261214-absolute-magnetization/work/inner.md
[net]: ../../20261214-fixed-point-subtraction/work/net.md
[turn]: ../../20261214-fixed-point-subtraction/work/turn.md
[sector]: ../../20261214-fixed-point-subtraction/work/sectorcut.md
[height]: ../../20261214-fixed-point-subtraction/work/level.md
[two]: ../../20261214-fixed-point-subtraction/work/twodisk.md
[cap]: ../../20261211-ising-c4-02-entropy/cap.md
[domain]: ../../20261211-ising-c4-02-entropy/domain.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[hit]: ../../20261211-tangent-uniqueness/core/hit.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[even]: ../../20261211-tangent-uniqueness/fk/even.md
[odd]: ../../20261211-conformal-locality/fold/vector.md
[II]: https://github.com/ACACIA0047/research-release/blob/319d07f4cd73fa5fe98e93de455ab9a40d39f0d9/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex
[screen]: https://github.com/ACACIA0047/research-release/blob/319d07f4cd73fa5fe98e93de455ab9a40d39f0d9/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex#L378-L449
