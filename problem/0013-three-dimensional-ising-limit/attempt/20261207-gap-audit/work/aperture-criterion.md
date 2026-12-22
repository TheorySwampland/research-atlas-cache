# 自由面的磁化率占体内一层的固定份额时

在三维最近邻零场临界自由态中，令 \(q_n=G_\infty(0,2^ne_1)\)、\(h_L=L^{-3}\sum_{Q_L}G_\infty(0,y)\)、\(M=L^2h_L\)。固定 \(\sqrt8<a<4\)，只取满足 \(a^nq_n=\max_{j\le n} a^j q_j\) 的二幂尺度 \(L=2^n\)。令 \(P=[-L,L]^2\cap\mathbb Z^2\) 是真实自由半空间边界上的一张方板，\(N=|P|\)，\(H_{ij}\) 表这张半空间的面两点，\(\lambda_P=\|H|_P\|\)。若这些尺度无界且在其上
\[
               \limsup \frac{\lambda_P}{M}>0 ,
\]
则原无限格有一列方差归一磁化场的非高斯极限。更确切地，给定 \(\zeta>0\)，在每个充分大的、满足 \(\lambda_P\ge\zeta M\) 的上述尺度，有同一个固定光滑体窗 \(f\) 的归一负四阶 \(d_L\ge c_{\zeta,a,f}>0\)。

[已有自由面阻尼 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/free-surface-damping.md)在全部尺度具有双侧正对数幂包络 \(q(r)\asymp r^{-3/2}(\log r)^\alpha,\ \alpha>0\) 时，给出显式 \(d_L^{1/153}\) 阻尼。这里仅使用当次尺度向内的一侧记录包络，结论只在这些记录上；以下固定 \(\zeta\) 的论证不需该全尺度假设。

## 将尖面四阶送入一个固定体窗

置 \(p=\log_2a\in(3/2,2)\)。记录条件、MMS 和三维壳计数给 \(h_L\asymp q_n\)，在 \(0\le |u|\le C_0L\) 有
\[
       G_\infty(0,u)\le C h_L\big[L/(1+|u|_\infty)\big]^p .
\]
固定 \(C_0\) 只改变常数，\(M\gtrsim L^{2-p}\to\infty\)。面核每行和至多 \(C M\)，距行站 \(\le\delta L\) 的近区行和至多 \(C M(\delta+1/L)^{2-p}\)。

在完整格记 \(S_k=\sum_{x\in P}\sigma_{(x,k)}\)，\(U_k=S_k/\sqrt{NM}\)，\(\epsilon_L=-\kappa_{4,\infty}(U_0)\)。对 \(1\le k\le L\)，
\[
 \|U_0-U_k\|_2^2 \le C(k/L)^{2-p}.
\]
证明按切向位移 \(u\) 求和，每个位移最多 \(N\) 个起点。令 \(r=|u|_\infty\)。在 \(r\le k\) 用两项绝对值及记录包络，其面和为 \(C h_L L^p k^{2-p}\)。在 \(k<r\le C_0L\)，原格加性梯度上盖使 \(k\) 次法向差的绝对值至多 \(C k\,q(\lfloor r/4\rfloor)/r\)，用平面每壳 \(O(r)\) 站与 \(p>1\) 得同一总量。最后除 \(M\)。[原格法向梯度与尖面平移](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/sharp-time-trace.md#一次切片平移)

对固定 \(0<\delta<1/4\)，令 \(\bar U\) 为 \(U_k\) 在 \(1\le k\le\lceil\delta L\rceil\) 的均值。上式、三角不等式给 \(\|U_0-\bar U\|_2\le C(\delta+1/L)^{(2-p)/2}\)。所有 \(U_k\) 的方差一致有界，正磁源的 Wick 矩上盖给它们及 \(\bar U\) 一致有界的六阶绝对矩。四阶原矩作乘积望远镜差，由一次 \(L^2\) 差与三份六阶矩控制，二点配对积也满足同阶误差。取固定非负光滑紧支撑体窗 \(f(\cdot/L)\)，在 \(P\) 及上述固定比例三维邻域为一，令 \(V_f=G_\infty(f,f)\asymp L^6 h_L\)、\(d_L=-\kappa_{4,\infty}(f)/V_f^2\)。体方差上盖由行和，下盖保留正平台内距不超过 \(L\) 的定比例点对。 \(\bar U\) 的逐站系数至多 \(C f/(\delta\sqrt{V_f})\)，四槽负累积量逐项非负，故
\[
          0\le \epsilon_L\le C(\delta+1/L)^{(2-p)/2}
                                     +C\delta^{-4}d_L .                \tag{1}
\]
这一步在完整格上进行，平移无需保持自由半图。同一方板在自由半图上的未归一四阶由完整格四阶逐项上盖。[厚化后四阶的逐槽比较](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/soft-to-hard-wall.md#体磁窗和两枚物理面)

## 在物理键范围内与正通道极点比较

写 \(b_i=\sum_{j\in P}H_{ij}\)、\(b=N^{-1}\sum_i b_i\)、\(V=Nb\)。自由面的切向平移、坐标反射及逐坐标 MMS 给 \(c b\le b_i\le C b\)，因 \(P-i\) 含边长 \(\asymp L\) 的一个象限方片，所有差集可由固定倍数方片覆盖，其和至多为象限和的固定倍数。于是 \(b\asymp\lambda_P\)，在所选尺度 \(b\asymp_\zeta M\)。令 \(B=\operatorname{diag}(b_i)\)、\(T=B^{-1/2}H B^{-1/2}\)。它半正定，相似于随机矩阵，谱在 \([0,1]\)。

镜像两个真实半空间，孔内只在对应站 \(i,\theta i\) 加真实耦合 \(x/b_i\)，孔外不接，\(0\le x<1\)。充分大 \(L\) 时这些键皆不超过 \(\beta_c\)。取 \(F=(S+S')/\sqrt2\)，\(S,S'\) 是两张对应方板磁和。真模型的 \(\operatorname{Var}_x F\le C N M\)，因为补上原物理键后由 GKS 回到完整格。以相同的零剂量面核及耦合作高斯正预解，方差恰为 \(V/(1-x)\)。这是因为面常向源在原核乘相对剂量的转置算子下为特征值一的本征向量，正通道的两层系数相等。[实际接缝与高斯正预解 (2)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/free-surface-damping.md#按剪开后的实际行和设置接缝)

置 \(U_{ij}=-\kappa_{4,\mathbb H}(S,S,\sigma_i,\sigma_j)\)、\(\widetilde U=B^{-1/2}UB^{-1/2}\)、\(Y_j=V^{-1}\operatorname{tr}(T^j\widetilde U)\)。\(U\) 逐项非负且半正定。后者可对任意有号场方向 \(w\) 使用任意场的逐对截断协方差以无场值为最大，然后对 \(S,S\) 的非负系数求和，在场 \(tw\) 的零点取二阶导数。由 \(0\preceq T^j\preceq T\) 得 \(0\le Y_j\le Y_1\) 于 \(j\ge1\)。[任意场协方差比较，推论 1.3](https://arxiv.org/abs/2107.09243)

[有限图正耦合的协方差输运式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/positive-coupling-transport.md#有限图的四阶输运)给
\[
 0\le \frac{V/(1-x)-\operatorname{Var}_x F}{V}
       \le \frac{C}{(1-x)^2}\sum_{j\ {\rm odd}\ge1}x^{j+1}Y_j
       \le \frac{C Y_1}{(1-x)^3}.                                   \tag{2}
\]
具体地，两份初始半图独立，所以四槽须同副本。正预解施于两个外磁源各给 \((1-x)^{-1}\)；同副本的内核为 \(B^{-1/2}\sum_{j\ {\rm odd}}(j+1)t^jT^jB^{-1/2}\)，从 \(0\) 至 \(x\) 积分即上式。每个有限孔先固定 \(L,x\) 作自由耗尽，有限个磁矩和按这些行和选的实际耦合连续收敛。取 \(1-x>0\) 为依赖 \(\zeta\) 的充分小固定数，使 \(C N M\le V/[2(1-x)]\)。由 (2) 知 \(Y_1\ge c_\zeta>0\)。

最后
\[
 Y_1=\frac1V\sum_{i,j\in P}\frac{H_{ij}U_{ij}}{b_i b_j}
        \le C_\zeta\big[(\eta+1/L)^{2-p}+\eta^{-p}\epsilon_L\big],
                     \qquad 0<\eta<1/4.                              \tag{3}
\]
近区 \(|i-j|\le\eta L\) 用四点交叉配对上盖 \(U_{ij}\le2b_i b_j\)，再用记录的近区面行和。其余各对 \(H_{ij}\le C\eta^{-p}M/N\)，而 \(\sum_{i,j}U_{ij}\le-\kappa_{4,\infty}(S_0)=\epsilon_L(NM)^2\)。结合 \(b_i\asymp_\zeta M\) 即证。先取 \(\eta\) 小、再取 \(L\) 大，(3) 强迫 \(\epsilon_L\ge c'_{\zeta,a}>0\)；继而在 (1) 取足够小的固定 \(\delta\)，得 \(d_L\ge c_{\zeta,a,f}>0\)。由标准宽窗方差归一的紧性及矩传递，沿子列得到原体磁化场的非高斯极限。整个推论没有把半空间的面两点假定成固定长宽比自由盒的面两点；若某有限自由盒的同一面核已满足振幅下界，增域到半空间便足以应用以上论证。



## 单个记录尺度的显式振幅界

上述比较还给每个充分大的记录尺度同一条不等式。记 \(u=2-p\)、\(s=5+3p/u\)、\(t=s(1+8/u)\)，则
\[
 \frac{\lambda_P}{L^2 h_L}\ \le\ C_{a,f}\bigl[d_L^{1/t}+L^{-u/(2s)}\bigr].       \tag{4}
\]
令 \(\rho=b/M\le C_a\)。当 \(\rho\le K L^{-u/(2s)}\) 时直接用第二项。其余情形由 \(M\gtrsim L^u\) 得 \(b\to\infty\)，所以各接缝键都能在原物理耦合以内运行。取 \(1-x=c\rho<1/2\)，常数 \(c\) 选到实际方差至多为比较方差的一半。式 (2) 给 \(Y_1\ge c'\rho^2\)。保留 (3) 中的全部行和因子后，其近区项至多为 \(C\rho^{-1}(\eta+1/L)^u\)，远区项至多为 \(C\rho^{-3}\eta^{-p}\epsilon_L\)。先取 \(\eta=c_1\rho^{3/u}\)，吸收近区并得到 \(\epsilon_L\ge c_3\rho^s\)。再在 (1) 取 \(\delta=c_2\rho^{2s/u}\)，得 \(d_L\ge c_4\rho^t\)。固定 \(c_1,c_2\) 足够小，再将 \(K\) 固定得足够大，就有 \(\eta,\delta\ge1/L\)，并可在两式中吸收取整费用。最后以 \(\lambda_P\asymp b\) 代回即证。

[同一有限孔径接合中同簇平方磁损的下界](aperture-square.md)只需要表面二点的幂指数。即使该指数达到体内一层的指数，两者振幅之比仍可趋零。这里要得到原格非高斯子列，需要无界记录上的正比例。
