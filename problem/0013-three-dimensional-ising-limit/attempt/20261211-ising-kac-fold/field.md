# 非高斯 QFT 切线

本页的输入是[尺度稿](scale.md)的核假设及[滑动上幂稿](upper.md)的多项式反射正性输入。后者已在[厚板反射稿](reflection.md)中对同时满足轴与面对角镜像序的核推出，覆盖欧氏径向非增固定有限程核。若只用所列的亚临界反射正性输入，临界任一场切线也有相同反射正性，因可对每个格距用 $\beta\uparrow\beta_c$ 的局部自由矩逼近，再对可数稠密紧支测试作对角抽取。

**结论。** 在上述输入下，以任一非零非负 Schwartz 参考窗的真实标准差归一，任一发散实半径序列都有强 $\mathcal S'$ 场律与全部 Schwartz 混合矩收敛的共同子列。每一个这样的切线 $X$ 满足标量 OS 重构的正则性、欧氏不变性、对称性、反射正性和聚类，重构场非零，且有[严格幂稿 (8)](power.md)的全部非负探针联合负四阶累积量。互异点处各阶矩有实解析代表。本结论引用下列已有的连续场旋转论证，保留其手稿核验状态。这里未选择唯一的切线。

## 对应输入

写 $g_s=\sqrt{q(s)}$，$g_0=1$。由[全尺度平方泡](bubble.md)与[严格滑动上界](upper.md)，存在
$$
 \tfrac12<\alpha<\gamma<\tfrac34,\qquad
 c(r/s)^\gamma\le g_s/g_r\le C(r/s)^\alpha
                                \quad(1\le r\le s).                 \tag{1}
$$
固定四点的证明现在对所有大半径有效。有限图换源给每个配对的负四阶累积量两倍乘积上盖；任意偶阶自旋矩具有 Wick 上盖，直接用首个标号在带全部源的电流中至少连到另一个标号，配合一份无源电流逐项换源并归纳。均不需要最近邻。两点位移测度由 (1) 和[尺度 (4)](scale.md)在极限有密度 $k$ 满足
$$
 0<k(x)\lesssim |x|^{-2\gamma}\mathbf1_{|x|\le1}
                       +|x|^{-2\alpha}\mathbf1_{|x|>1}
$$
几乎处处，任意离零紧环带上还有一致正下界。乘积 Wick 上盖可传到核测度（各配对变量互不重叠），故无奇异接触项。平移、立方对称、排列对称、翻号、GKS 和矩确定性直接继承。有限方向的多项式反射正性如上。

二点的离零连续性可由[谱稿 (2)](spectrum.md)补出。每根所用方向的 Stieltjes 截面在实点 $t\ne0$ 满足 $|\partial_e^n s|\le C_n|t|^{-n}s$，由每项 $(t^2+\lambda)^{-1}$ 的 Cauchy 界。覆盖一个频率二幂环带为固定数个角块，在每块选与频率内积绝对值至少 $c|\xi|$ 的三个基方向，如该稿。对平滑紧支角块及环带截断，在任意 $x\ne0$ 至少一基方向与 $x$ 内积绝对值至少 $c|x|$，沿它分部积分 $n$ 次，得半径 $L\ge1$ 的逆变换分块上界
$$
 C_n(1+L|x|)^{-n}\int_{|\xi|\asymp L}s(\xi)\,d^3\xi .
$$
空间微分只增加固定的 $L$ 幂。温和性及低频局部有限性给穿孔空间光滑代表。

## 欧氏旋转、正则性与聚类

应用旧稿[原生反射、坐标谱锥与连续旋转 §2–8][rot]的连续部分。其 §2 的输入为平移立方对称、坐标及面对角镜多项式反射正性、二点 (A1)–(A2)、非负偶矩核和 Wick 支配、GKS 及配对递归，以上均已列明。该文通过平面半群的谱锥、分离点解析延拓和插入有序乘积去掉高阶角频。因此全部分离矩实解析且旋转不变。对角上无额外质量，故分布全体旋转不变，再由矩确定性得到场律欧氏不变性。由此将反射正性旋转到所有仿射面。这里没有把原格上的任意旋转当成对称，也没有仅从二点径向性推断全阶旋转。

共同二阶半范数与 Wick 界给 $|E\prod_i X(f_i)|\le C^n\sqrt{n!}\prod_i p_M(f_i)$，$p_M(f)=\sup_x(1+|x|)^M|f(x)|$，$M>3$ 固定；对绝对乘积可用次高斯矩与 Hölder。由[共同 Schwinger 正则性 §5–6][reg]中 Hermite 张量展开，任意完整 $3n$ 变量测试的增长至多为 $C_1^n\sqrt{n!}$ 乘阶数 $O(n)$ 的 Schwartz 半范数。对聚类，用[聚类稿 §2–5][cluster]。其对最近邻的唯一尺度输入 (1.5) 在此由 $G(z)\lesssim q(R)(R/|z|)^{2\alpha}$ 给出，$|z|\ge 6R$；其余是有限 FKG 协方差比较和矩控制。也可先对有界 Lipschitz 柱函数用 FKG 协方差上界，平移后跨组两点趋零，再以 $L^2$ 稠密性推广到多项式。

任取非零非负紧支光滑窗 $f$ 严格位于开半空间，$E[X(f)X(\theta f)]>0$，由离零紧环带下界。这是正的重构空间范数。四窗分离缺口在欧氏互异点也非零，由[严格幂稿 (7)](power.md)逐点下界传给任意小分离窗及连续性。因此非高斯性不会仅由重合点贡献。

## 便于后续使用的分离比较

厚度至少 $m$ 的边界可代替单层。对半径 $r$ 的盒内和半径 $s\ge C_0r$ 的外部任意可积读数 $F,H$，
$$
     |\operatorname{Cov}(F,H)|
        \le C (g_s/g_r)^a E|F|\,E|H|,\qquad
     a=1\text{，若 }F\text{ 翻号偶则 }a=2 .                         \tag{2}
$$
两块分别有界时，也可取相距 $D\gg r,l$ 的 $r,l$ 盒，将比值换成 $q(D)/(g_r g_l)$。这是[任意图样][mix]与[偶图样][even]的有限图推导。输入的两组接线二点对内外情形用[全尺度稿 (6)](bubble.md)的首盒吸收，另一组钉正磁化用 $a^+_{\lfloor s/2\rfloor}$；异径两盒的吸收先在各自完整区用单盒界，再用第一处厚壳，见[接线比较 (7)–(8)][wire]。端区不要求内部原格有生成树，可直接加组内强键，或在 FK 表论证时加入任意弱正辅助边。外部资料只需读厚边界。对两枚远盒也可在各自半径 $D/4$ 的厚边界先条件，再乘同一内外估计。后者对具有附加对称性的读数尤其有用。

[rot]: https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/rotation-audit.md
[reg]: https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/regularity-transfer.md
[cluster]: https://github.com/TheorySwampland/ising-model/blob/2507fccc6a31240fa6889daba5fb32802ced5e3b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/clustering.md
[mix]: ../20261211-tangent-uniqueness/fk/mixing.md
[even]: ../20261211-tangent-uniqueness/fk/even.md
[wire]: ../20261211-tangent-uniqueness/fk/reflection.md
