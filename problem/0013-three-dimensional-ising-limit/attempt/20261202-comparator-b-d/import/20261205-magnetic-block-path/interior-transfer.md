# 四窗的已知下界可在固定边长比的自由盒中取得

取零场最近邻三维 Ising 的精确临界耦合。四个正体窗的位置、形状与物理尺度 \(R\) 固定。设 \(C_R\) 是边长 \(AR+O(1)\) 的自由立方体，各窗支撑至面的距离至少为 \(\delta R\)，其中 \(A,\delta>0\) 固定。\(K_C=-\kappa_{4,C}(M_1,M_2,M_3,M_4)\)。用无限格的窗平均方差 \(V_\infty=\tfrac14\sum_i\langle M_i^2\rangle_\infty\) 作单位。同一套结论适用于各窗取总质量一或取格点权重之和与 \(R^3\) 同阶，两者保持相同的几何形状。

在上游四点证明选定的无界二幂列上，
\[
           K_{C_R}/V_\infty^2\ \ge\ c_{A,\delta,f}/\log R .
           \tag{1}
\]
若轴二点下幂指数 \(p_*<3/2\)，在上游的正上密度尺度中，右边可换为正常数。这覆盖同边长的 torus 中拿掉接缝、外部完全断开的真正子图。对盒外及周期接缝加回任意铁磁二体键，都保留同一原单位的下界。这个结论为逐尺度改动提供已知起点。剩余分支的常数还须从接合中得到。[上游四点和选尺](../../../20261205-four-source-bubble/four-point.md) · [负四阶的边单调性，定理 1](https://arxiv.org/html/2611.09151v1)

## 让四条磁腿留在同一个子盒

写 \(q(r)=G_\infty(0,\lfloor r\rfloor e_1)\)、\(\chi_r=\sum_{Q_r}G_\infty(0,z)\)、\(h_R=\chi_R/|Q_R|\)、\(B_R=\sum_{Q_R}G_\infty(0,z)^2\)。上游使用的尺度 \(R=2^n\) 都满足 \(q(2^{-j}R)\le6^j q(R)\) 对 \(0\le j\le n\)，故 \(h_R\asymp q(R)\)。记 \(\gamma=3-\log_2 6>0\)。按内壳求和得
\[
       \chi_{tR}\le C R^3 h_R t^\gamma \qquad (R^{-1}\le t\le 1).
\]
滑动红外界同时给 \(\chi_{\rho R}\ge c\rho^2 R^3 h_R\) 于每个固定 \(0<\rho<1\) 及充分大 \(R\)。固定 \(\rho\) 后再选 \(t<\rho/2\) 使 \(C t^\gamma<c\rho^2/2\)。由 MMS 单调性，外壳 \(Q_{\rho R}\setminus Q_{tR}\) 每站至多为 \(q(\lfloor tR\rfloor)\)，所以 \(q(\lfloor tR\rfloor)\ge c' h_R/\rho\)，其中 \(c'\) 独立于 \(\rho\)。[滑动红外界，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

将内区取为距面至少 \(\delta'R\) 的同心小立方体，\(\delta'>0\) 足够小以包含所有窗口和下文的测试盒。内区任意两点的六个自由面镜像二点之和至多 \(C_{A,\delta'} h_R\)。这是因为每个像点距源至少 \(c\delta'R\)，用 MMS 和可用尺度的固定步上界即可。取 \(\rho\) 使 \(c'/\rho>C_{A,\delta'}+1\)，再取上述 \(t\)。若 \(|x-y|_\infty\le tR/4\)，全格二点由 \(q(\lfloor tR\rfloor)\) 下盖。六面比较于是给 \(G_C(x,y)\ge h_R\)。[六面反射估计及所用的无维数限制部分](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [骨架的反射证明，式 (38)–(58)](https://arxiv.org/html/2011.02814#S3)

把这条下界沿内区接至任意一对相距 \(O_A(R)\) 的点。具体地，若距离 \(\le dR\) 已有 \(b_d h_R\)，对间距介于 \(dR\) 和 \(3dR/2\) 的两点，在其中点取边长 \(c tR\) 的测试盒 \(D\) 并与内区求交。调整固定 \(c>0\) 后，\(D\) 仍有 \(\asymp R^3\) 个点，各点到两端均不超过 \(dR\)，且至少 \(ctR\)。两条有限盒磁腿在 \(D\) 的上界为 \(C_t h_R\)，总的两访核 \(\sum_{u,v\in D}G_C(u,v)\le C R^6h_R\)。将这些界代入原源电流的中间访问式
\[
 G_C(x,y)\ \ge\
 \frac{(\sum_{u\in D}G_C(x,u)G_C(u,y))^2}
 {2\sum_{u,v\in D}G_C(x,u)G_C(u,v)G_C(v,y)}
\]
得 \(b_{3d/2}h_R\)。有限次后得到内区对所有 \(x,y\) 一致的 \(c_{A,\delta'}h_R\)。这一步使用原有的两访接腿证明。上面的选尺和内壳估计把它接到了四点对数下界的同一列。[原自由盒内点磁腿与两访公式](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/interior-point-correlation.md)

## 在盒内计算重复相遇

对四面体形状，可在四窗之间放一枚与各窗相距 \(cR\)、边长 \(cR\) 的测试盒 \(D_0\)。一般固定的四个端点也可从五枚彼此有正比例间隔的小盒中选一枚避开四端，常数依所选内区。取上游确定四端公式的测试权 \(1_{D_0}\)。每条腿在 \(D_0\) 上介于 \(c h_R\) 与 \(C h_R\)，一次访问至少为 \(c R^3 h_R^4\)。两次访问的上界只需将核 \(G_C(u,v)^2\) 上盖于全格 \(G_\infty(u,v)^2\)，故每个配对的二访量至多 \(C R^3 B_R h_R^4\)。这里 \(B_{AR}\le C_A B_R\) 由轴二点单调和壳计数给出。代回该有限图公式，逐端得
\[
       -\kappa_{4,C}(\sigma_a,\sigma_b,\sigma_c,\sigma_d)
             \ \ge\ c\,h_R^2\,\frac{R^3q(R)^2}{B_R}.
\]
对四窗积分。以窗总质量一计，\(V_\infty\asymp h_R\)，故原选尺上的 \(R^3 q(R)^2/B_R\ge c/\log R\) 给出 (1)。严格幂分支用同一比值的常数下界。周期格有相同边长时，零场负连通四点随补回的边单调，归一分母仍冻结为 \(V_\infty^2\)。[确定四端的两种配对](../../../20261205-four-source-bubble/four-point.md#四个固定源的输入)

同一接腿还有一个用途。在上游融合列上，若 \(a,b\) 相距至多 \(R^\theta\)，\(0<\theta<1\)，且 \(c,d\) 均与该对相距至少 \(\varepsilon R\)，在固定比例内盒中融合估计仍成立。若 \(\limsup R^3q(R)^2/B_R>0\) 可直接用上述常数尺度。其余分支上，在原证明的中间壳把两条近腿换成自由盒磁腿，每一条损失至多 \(C h_R\)。两腿乘积的和损失至多 \(C h_R\chi_{CR}=O(R^3 h_R^2)=o(B_R)\)。两根远腿用刚证的有限盒下界，二访量仍由全格上盖。上游的 \(B_{R^\theta}/B_R\) 上界遂给
\[
 \frac{-\kappa_{4,C}(\sigma_a,\sigma_b,\sigma_c,\sigma_d)}
 {G_C(a,c)G_C(b,d)+G_C(a,d)G_C(b,c)}
 \ \ge\ c_{A,\delta,\varepsilon}(1-\theta^{1/4}).
\]
这里融合列可以与 (1) 的列不同。这提供可直接放入下一次接合的真实自由子盒，其中已有一对近端。要把一对近端传到两个不同的宏观窗，仍需支付分开的两条腿。[上游融合列及中间壳界](../../../20261205-four-source-bubble/fusion.md)

## 宿主误差的绝对预算

沿用已有的四端自由盒绝对误差。对任意两个嵌套的零场铁磁图 \(D\subset H\)，窗非负且相同，写 \(W_H=\sum_{\pi=ij|kl}G^H_{ij}G^H_{kl}\)，\(F_H=\langle M_1M_2M_3M_4\rangle_H\)。GKS 给 \(F_D\le F_H\)，CJN 给 \(K_D\le K_H\)。故
\[
             0\le K_H-K_D\le W_H-W_D .
\]
取 \(H=\mathbb Z^3,D=C_R\) 并令盒边长为 \(MR\)。在 \(M\) 足够大时，六面镜像比较与滑动红外把各二点损失上盖于 \(C_f h_R/M\)（各窗总质量一）。各二点本身至多 \(C_f h_R\)，故 \((K_\infty-K_C)/V_\infty^2\le C_f/M\)，这条绝对误差估计在全部充分大尺度成立。固定 \(M\) 要保住衰减信号时，(1) 直接在盒内证明，免去这笔绝对费用。对实际周期宿主与同边长自由盒，另有 \(W_{\rm free}-F_{\rm tor}\le K_\infty\)。两者的数值差额已用相同的原窗与归一单位测量。[上游的绝对误差与锐度](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/free-box-transfer.md) · [自由和周期的共同方差检验](interior-window-note.md) · [八倍宿主与追加的自由链](interior-window-extension-note.md)

若只方便测一个 torus，可以用它自己的远处二点给上述费用一份上盖。取边长为四的倍数的 torus，在每个轴上各选两张相距半周期的站平面。反射 \(\rho_j\) 固定第 \(j\) 对平面。取三对平面围成的一个开子盒 \(D\)，让四窗支撑严格落在其中。对一个轴，给定两张平面的全部自旋，两半独立且互为反射。因此同半的原二点减去 \(G_T(x,\rho_j y)\)，恰是给定平面后的平均连通协方差。任意给定外场下该协方差至多为同半的零场自由二点。切去这一对面后，另两轴的反射仍保留。逐轴做三次，每个被扣的反射二点都由原 torus 的同点对上盖，得到
\[
      0\le G_T(x,y)-G_D(x,y)\le\sum_{j=1}^3G_T(x,\rho_j y).
\]
对非负窗积分，记 \(g_{ij}=[G^T_{ij}-\sum_{m=1}^3G_T(f_i,\rho_m f_j)]_+\)。便有只含一个周期宿主的严格回传式 \(K_\infty\ge\sum_{ij|kl}g_{ij}g_{kl}-F_T\)。用真的自由盒二点会给更紧的下界。反周期标签只记录模二总数，该反射比较控制真实边界的普通磁响应。[任意外场协方差的自由上界，推论 1.3](https://arxiv.org/html/2107.09243#S1)
