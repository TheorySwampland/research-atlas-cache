# 四臂辨认在一列原尺度上已有足额磁权

在精确临界三维最近邻模型中，记 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle_\infty$，$A(n)=n^{3/2}q(n)$。沿用本尝试的有限自由宿主 $H_W$、归一非负磁窗 $f_x\le C_f W^{-3}$、$G=\langle F^2\rangle_H$ 与 $L_x=\langle F\sigma_x\rangle_H$。以下为[四臂起点判据](planted-current.md)选尺，未用临界指数存在性。

**结论。** 存在无界宽度列，及五个在缩放坐标中固定、相互间距为正的格盒位置。在第一个盒里选共同起点，另四盒各放一枚带标签的窗端。以原磁律抽四臂，隐藏颜色，只向辨认者给出四端和总整数图。在这个五盒条件律上的辨认成功率为 $a_W$。沿所选列，
\[
 -\kappa_{4,H}(F)/G^2\ \ge\ c_f A(W)^2 a_W,\qquad A(W)\ge c>0.       \tag{1}
\]
同一列上已有 $-\kappa_{4,H}(F)/G^2\gtrsim_f1/\log W$。宿主到全格的窗方差比一致有正下界。故对这一判据，剩下的尺度估计是 $A(W)^2 a_W$ 的正下界。只需在该列的子列上成立。五盒由有限分划及抽列得到，定理并未指定模拟中使用的中央盒。

## 用二点函数选尺

三维的 Duminil-Copin–Panis 定理 1.3 给
\[
 q(n)\ge\frac{c}{\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)} .
\]
令 $A^*(n)=\max(1,\max_{1\le k\le n}A(k))$。在 $k\le n$ 用 $q(k)\le A^*(n)k^{-3/2}$，在 $n<k\le4n$ 用 $q(k)\le q(n)$；MMS 壳和将整个分母上盖为 $C n^{3/2}A^*(n)$，包括 $k=0$。于是每个充分大的 $n$ 都有 $A(n)A^*(n)\ge c$。若 $A$ 有界，则整个尾部的 $A(n)$ 既有正下界又有有限上界，从而 $q(n)\asymp n^{-3/2}$、$B_W\asymp\log W$。此时选尺及宏观分离适用于所有大宽度，固定五盒时仍可抽列。若 $A$ 无界，取无界的前缀新高。两种情形均给
\[
  A(W)\ge c,\qquad \max_{1\le j\le W} A(j)\le C A(W).                \tag{2}
\]
若盒宽需为八的倍数，向下取整并用 $q$ 单调即可。于是 $\chi_W\asymp W^3q(W)$，上盖在 $j\le W$ 用 $q(j)\le CA(W)j^{-3/2}$，下盖用 $\ell^1$ 球内 MMS。相差固定倍数仍成立；外壳 $j>W$ 用 $q(j)\le q(W)$。同理泡图 $B_{CW}=\sum_{|z|_\infty\le CW}g_{0z}^2\le C' A(W)^2(1+\log W)$。[定理 1.3，式 (1.13)](https://arxiv.org/html/2404.05700v2) · [有限宿主和固定窗的方差比较](separator-revealment.md)

成立于所有宽度的 $G\asymp_f W^{-3}\chi_W$、$\sup_x L_x\le C_fG$ 给 $G\asymp_f A(W)W^{-3/2}$。令 $D=\operatorname{supp}f$，$T=\sum_{x\in D}L_x^4$。由 Hölder，
\[
 G=\sum f_xL_x\le (\sum f_x^{4/3})^{3/4}T^{1/4}\le C_f W^{-3/4}T^{1/4}.
\]
反向由 $|D|\le C W^3$ 和 $\sup L_x\le C_f G$。故 $T/G^2\asymp_f W^3G^2\asymp_f A(W)^2$。

## 五个位置可以同时分开

在上述 $D$ 上抽取四臂，真起点 $x$ 的权为 $L_x^4/T$，每一外端的条件概率质量为 $f_a g^H_{xa}/L_x$。对 $1\le s\le W$ 以及任意格站 $z$，均有
\[
 \sum_{a\in B_s(z)} f_a g^H_{xa}
    \le C_f W^{-3} A(W)(s+1)^{3/2}.
\]
把 $|x-a|_\infty\le s$ 的部分按壳求和，其余至多 $C(s+1)^3 q(s)$，再用 (2)。给定 $x$，$z$ 可取成 $x$ 或另一枚已抽外端；尚待抽的一端仍是独立的真实磁腿。对 $x$ 积分用 $\sum_{x\in D} L_x^3/T\le C_f/G$。于是五枚标记的任一对相距不超过 $s$ 的总概率至多 $C_f((s+1)/W)^{3/2}$。取小的固定 $\delta>0$，五标记全都相距大于 $\delta W$ 的原磁份额至少为一半。

在缩放坐标中把整个宿主以直径小于 $\delta/4$ 的有限盒分划。全分离事件只会进入盒与盒相距至少 $\delta/2$ 的有序五元组（格点舍入吸收在常数里）。总磁权只分成固定多份，所以沿一条无界子列有同一个有序五元组始终取得 $c_fT$ 以上的未归一磁权。限制起点及四端到这些盒，余下四端组的 $-U_4$ 仍逐项非负。于是将辨认不等式逐项按原 $\prod f_{a_i}$ 求和并用 $T/G^2\asymp A(W)^2$，得 (1)。如果限制在观测数据所用的某一预先指定五元组，其磁权须另行检查。

为核对同列上的已知费用，在 $D$ 上数两枚独立增广磁源根的共同访问数 $N$。单访恒等式给 $EN=T/G^2$。两访上盖给 $EN^2\le C_f W^3 G^2 B_{CW}$。有限图上的首次命中换源不等式 $-\kappa_{4,H}(F)/G^2\ge (EN)^2/(4EN^2)$ 与 (2) 即给 $c_f/\log W$。此为完整窗同列的下界，五盒限定只用于 (1)。在待解的平方边际，因而[增长邻域绕路定理](source-detour.md)在这条辨认尺度列上也能排除渐近全部单侧必经接通。[首次命中不等式 (12)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md)
