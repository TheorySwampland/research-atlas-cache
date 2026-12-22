# 把泡图增长化成一个自由子盒的边界奇偶比

取两枚边长 \(\ell\) 的自由立方沿一张完整面恢复全部原键，得到 \(2\ell\times\ell\times\ell\) 的自由长方体 \(H\)。两子盒关于缝中面镜像，写 \(\theta\) 为这个反射，\(F\) 为左子盒的缝面站点。固定整数 \(M\ge16\)，\(r=\lfloor\ell/M\rfloor\)。在左盒取窗 \(U\)，令其站点到缝面的法向格距介于 \(r/8\) 和 \(r/6\) 之间，两个切向坐标到面中心的距离均至多 \(r/32\)。各界线按格点取整。于是 \(|U|\asymp r^3\)，两窗分离，所有 \(x\in U,y\in\theta U\) 有 \(|x-y|_1\le r\) 于充分大的 \(r\)。令 \(m_U\) 为窗内平均自旋，
\[
 C_{\ell,M}=\langle m_U m_{\theta U}\rangle_H,\qquad
 s_\ell=\ell^{-3}\sum_{x,y\in D_\ell}G_{D_\ell}(x,y)^2 .
\]

**定理。** 对这个三维原临界 Ising 模型，下列两条等价。

* \(\limsup_{r\to\infty} B_{2r}/B_r>1\)。
* 存在一个固定 \(M\ge16\)，使 \(\displaystyle\limsup_{\ell\to\infty}\ell^3 C_{\ell,M}^2/s_\ell>0\)。

因此，对[仓内反泡图下界](https://github.com/TheorySwampland/ising-model-cache/blob/d7b886912fc2eba77938b21c979c84709e2cc908/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)所覆盖的泡图增长路线，两枚镜像真子盒、一张缝和一对固定相对位置的窗已经完整。证明第二条就会给出方差归一非高斯子列。该等价只刻画这条充分路线。

**从两窗到泡图。** 将 \(H\) 放入 \(D_{2\ell}\) 内相邻的两枚子盒。子盒内有序站对保留原有的 \(8\ell^3s_\ell\)。另计 \(U\) 和 \(\theta U\) 间的站对，两种次序分开。增域及 Cauchy–Schwarz 给
\[
 s_{2\ell}-s_\ell\ \ge\ \frac{2|U|^2}{8\ell^3} C_{\ell,M}^2 .
\]
第二条遂迫使 \(s_{2\ell}/s_\ell\) 在无界子列超过 \(1+c_M\)。若 \(B_{2r}/B_r\to1\)，[自由边界式 (6)](native-return.md#稀疏出现的一代增长就足够)会给 \(s_{2\ell}/s_\ell\to1\)，矛盾。

**从泡图到两窗。** 取无界的 \(r\) 使 \(B_{2r}-B_r\ge c B_r\)。写 \(q(r)=G_\infty(re_1)\)、\(\chi_r=\sum_{|z|_\infty\le r}G_\infty(z)\)。由 MMS 及壳体积，\(C r^3q(r)^2\ge c B_r\)。取 \(\ell=Mr\)。在 \(H\) 内用一枚以公共面中心为中心、边长与 \(\ell\) 同阶的自由立方下盖两窗的二点。对窗内任一 \(x,y\)，无限格二点由 MMS 至少为 \(q(r)\)。六枚镜像点到源均距至少 \(c_0\ell\)。六面误差、MMS、滑动红外界与 Cauchy–Schwarz 依次给
\[
 G_\infty(y-x)-G_H(x,y)
   \le Cq(\lfloor c_0\ell\rfloor)
   \le \frac{C\chi_r}{Mr^3}
   \le \frac{C\sqrt{B_r}}{M r^{3/2}} .
\]
取只依赖所选壳份额 \(c\) 的固定大 \(M\)，右端至多 \(q(r)/2\)，于是 \(C_{\ell,M}\ge q(r)/2\)。另一方面 \(s_\ell\le B_\ell\le C M^3B_r\)。后一界在 \(Q_r\) 外用 \(G_\infty(z)\le q(r)\)，并用 \(r^3q(r)^2\le C B_r\)。代入即得第二条。[MMS 与滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3) · [六面骨架反射](https://arxiv.org/html/2011.02814#S3)

## 一枚子盒上的精确表达

设 \(t=\tanh\beta_c\)，在左侧的原自由子盒 \(D_\ell\) 定义 \(\sigma_S=\prod_{u\in S}\sigma_u\)、\(H(S)=\langle\sigma_S\rangle_{D_\ell}\)、\(J_U(S)=\langle m_U\sigma_S\rangle_{D_\ell}\)。有
\[
 C_{\ell,M}=
 \frac{\displaystyle\sum_{\substack{S\subset F\\ |S|\ {\rm 奇}}}
                  t^{|S|}\, J_U(S)^2}
      {\displaystyle\sum_{\substack{S\subset F\\ |S|\ {\rm 偶}}}
                  t^{|S|}\, H(S)^2}.                                   \tag{1}
\]
将每条跨缝自旋键写成 \(\cosh\beta_c(1+t\sigma_u\sigma_{\theta u})\)，逐项展开。两份自由子盒的期望相乘，镜像使每一项成为同一个实数的平方。分母由自旋翻转只留偶数端口，插入两个窗后分子只留奇数端口。归一化中的 \(\cosh\) 因子抵消。式 (1) 只用一枚子盒的相关函数，完整计入真实接合导致的报告取样偏差。

以 \(t^{|S|}H(S)^2\) 在偶集上抽样并归一。对任意事先指定的面站 \(u\)，利用 \(S\mapsto S\triangle\{u\}\) 的奇偶双射，(1) 也等于
\[
 E_{\rm 偶}\!\left[
   t^{\,1-2\mathbf1_{\{u\in S\}}}
   \left(\frac{J_U(S\triangle\{u\})}{H(S)}\right)^2
 \right].                                                              \tag{2}
\]
有限连通铁磁图中任一偶集有正相关，分母可逐项相除。由 Edwards–Sokal，\(H(S)\) 等于每枚 FK 簇在 \(S\) 内都有偶数站点的概率。对奇集，\(J_U(S)\) 则是先从 \(U\) 均匀抽根，只有根所在的簇在 \(S\) 中取奇数、其余均取偶数的概率。因而 (1) 直接保留端口与窗质量的关联，也可用[逐键回路分解](native-return.md#一代的非负分解)读取同一对窗。尚待估计的是 (1) 能否在无界子列达到 \(c\,\sqrt{s_\ell}/\ell^{3/2}\)。替换成单面站的二点下界会丢失偶源 \(S\) 的实际取样权。
