# 自由半盒的低剂量接面能支付多少同簇平方磁损

取零场铁磁图 \(J\) 的两个相同副本，在接面站 \(z\in\Sigma\) 及其镜像 \(\theta z\) 之间加无量纲耦合 \(s\in[0,\beta_c]\)，得 \(P_s\)。真实三维半盒使用原临界最近邻内键及自由边界。取半盒非负磁窗 \(Y=\sum_i f_i\sigma_i\)，固定 \(G_J(Y,Y)=1\)。两半对称窗为 \(X=(Y+\theta Y)/\sqrt2\)。定义 \(v_s=G_{P_s}(X,X)\)、\(D_s=-\kappa_{4,P_s}(X)\)。从 \(J\) 的两份独立零源整数流之并取完整分量 \(C\)，含孤站。令 \(n_C=|C\cap\Sigma|\)、\(C_z\) 为含 \(z\) 的分量。在 \(P_s\) 中同时删去 \(C,\theta C\) 得 \(P_s^{-C}\)，记
\[
 x_s(C)=v_s-G_{P_s^{-C}}(X,X).
\]
所有删图始终使用原窗系数，在删站处补零。以下 \(K(a,b,c,d)=-\kappa_{4,J}(a,b,c,d)\)，\(G=G_J\)。

记 \(\mathcal I_{[0,t]}\) 为原接面微分式在 \(0\le s\le t\) 的未乘磁损分量强度，\(d\mathcal I=\mu_s\,ds\)。已知 \(D_t-D_0\ge3\mathcal I_{[0,t]}(x_s^2)\)。本文估计的是右边这一特定支。置
\[
 G_\Sigma=(G(z,u))_{z,u\in\Sigma},\quad
 \lambda=\|G_\Sigma\|_{2\to2},\quad
 g_u=G(u,Y),\quad S=\sum_{z\in\Sigma}g_z^2,\quad r=S/\lambda .
\]
接面非空时 \(\lambda\ge1\)。协方差正半定给 \(g_\Sigma g_\Sigma^{\mathsf T}\preceq G_\Sigma\)，故 \(0\le r\le1\)。若 \(S=0\)，下文含 \(S\) 的分式只对 \(S>0\) 使用，此时的零下界可另行取零。若 \(S>0\)，用普通半盒双真空 \(\mathbb E_{00}\) 定义
\[
 m=\frac{\mathbb E_{00}\sum_C n_Cx_0(C)^2}{S}\in[0,1],\qquad
 \alpha=\min\{\beta_c,1/20\}.
\]
有限图的定量结论为
\[
 \boxed{\quad
 \mathcal I_{[0,\alpha m/\lambda]}(x_s^2)\ \ge\ \tfrac12\alpha r\,m^2 .
 \quad}                                                               \tag{1}
\]

在三维剩余的平方边际，可在无界的一列 \(L\) 上令 \(h_L=\chi_L/L^3\)、\(\tau_L=L^3h_L^2/B_{CL}\)，其中 \(B_R=\sum_{Q_R}G_\infty(0,u)^2\)，\(C\) 为覆盖半盒的固定倍数。对深部形状固定、非负且有正平台的平滑窗，本文得到
\[
 m\ge c_f\tau_L^2,\qquad
 \boxed{\quad
 \mathcal I_{[0,\beta_c]}(x_s^2)
 \ \ge\ c_f r\,\tau_L^4
 \ \ge\ \frac{c_f}{(L^2h_L)^2(\log L)^4}.
 \quad}                                                               \tag{2}
\]
同列 \(h_L=L^{-3/2+o(1)}\)。因此对每个 \(\eta>0\)，充分大的所选 \(L\) 满足 \(\mathcal I_{[0,\beta_c]}(x_s^2)\ge c_{f,\eta}L^{-1-\eta}\)。首次损失的总量 \(A=v_{\beta_c}-1\asymp1\)，而 \(\mu_s(1)\le|\Sigma|\)，故仅用 Cauchy–Schwarz 得 \(\mathcal I(x_s^2)\gtrsim L^{-2}\)。另一方面，完整 \(D_{\beta_c}-D_0\) 已可把两左两右的四枚分离子窗用于原自由盒 \(c/\log L\) 下界，其混合四阶在两半独立时为零。完整增量还有另一项非负支。式 (2) 将实际的平方支单独下盖，尚未给出固定正的极限。

## 普通磁损根与接面的谱费用

以 \(W_H(s)=Z(P_s(H))/Z(P_0(H))\) 记任一诱导子图 \(H\subset J\) 的接面配分比。两份独立无缝自旋的期望给 \(W_H(s)=\mathbb E_{H,0}^{\otimes2}\exp(s\sum_{z\in H\cap\Sigma}\sigma_z\tau_z)\)。[普通簇强度 (2)](seam-measure.md) 给出对任意非负 \(F(s,C)\)
\[
 \mu_s(F)=\sum_{z\in\Sigma}\mathbb E_{00}\!\left[w_s(C_z)F(s,C_z)\right],
 \qquad w_s(C)=e^{-sn_C}\,W_{J-C}(s)/W_J(s)\in(0,1].
\]
\(W_{J-C}\le W_J\) 随补上物理铁磁键逐项由 GKS 得到。用 \(x_0(C)=1-G_{J-C}(Y,Y)\) 定义概率
\[
 \mathbb E_\Pi F=\frac1S\sum_{z\in\Sigma}\mathbb E_{00}[x_0(C_z)F(z,C_z)] .
\]
归一用 \(\mathbb E_{00}x_0(C_z)=g_z^2\)，可由下面的有场恒等式二阶微分，也可由[普通损失偏置 (8)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/finite-field-thermal-spectrum.md)直接取得。特别 \(m=\mathbb E_\Pi x_0\le1\)。这份取样同时保留面根及其普通双真空的完整分量。

对确定 \(C\) 以 \(\Delta G(u,v)=G(u,v)-G_{J-C}(u,v)\) 记实际核损失，删图补零。这里的两点核损失逐项非负。对 \(z\in\Sigma\) 和任意 \(u,v\in\Sigma\)，有
\[
 \mathbb E_{00}[x_0(C_z)\Delta G(u,v)]
 \le 2 g_z\{G(z,u)g_v+G(z,v)g_u\}.                                  \tag{3}
\]
确实，普通 \(z\) 根的有场恒等式是
\(\operatorname{Var}_h\sigma_z=\mathbb E_{00}\exp(2\phi_{C_z}(h))\)，
其中 \(\phi_C(h)=\log\langle e^{h\cdot\sigma}\rangle_{J-C}-\log\langle e^{h\cdot\sigma}\rangle_J\)。这是 \(zz\) 源加真空的有场协方差式，两枚源重合，所得根就是普通双真空 \(C_z\)。在零场沿 \(Y,Y,u,v\) 微分，右侧等于
\(2\mathbb E\Delta K(Y,Y,u,v)+4\mathbb E[x_0\Delta G(u,v)+2\Delta G(Y,u)\Delta G(Y,v)]\)；
三项由铁磁四阶增键单调与 GKS 非负。左侧用 \(\operatorname{Var}_h\sigma_z=1-\langle\sigma_z\rangle_h^2\)，等于
\(2[2g_zK(z,Y,u,v)+G(z,u)K(z,Y,Y,v)+G(z,v)K(z,Y,Y,u)]\)。
四点换源给 \(K\) 不大于任一二点配对积的两倍。尤其 \(K(z,Y,u,v)\le G(z,u)g_v+G(z,v)g_u\)。删去旧等式右侧其余两项即得 (3)。标签重合时仍按形式位置微分，删去某标签时相应删图读数为零。[重标磁源的有场删簇式](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/conditional-arc-scale.md#每组带固定标签的访问) · [普通根的极化等式 (10)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/vacuum-erasure-separated-window.md)

在 (3) 中令 \(u=v\)，此时 \(\Delta G(u,u)=\mathbf1_{\{u\in C_z\}}\)，对 \(u,z\in\Sigma\) 求和得 \(\mathbb E_\Pi n_C\le4g_\Sigma^{\mathsf T}G_\Sigma g_\Sigma/S\le4\lambda\)。对压强须比较两张图的差。令 \(G_C=G_{J-C}|_\Sigma\)。当 \(b=s\lambda<1\) 时，
\[
 0\le\log\frac{W_J(s)}{W_{J-C}(s)}
 \le \frac12\sum_{k\ge1}\frac{s^{2k}}{k}
               \operatorname{tr}(G_\Sigma^{2k}-G_C^{2k}).
\]
这是[相对压强比较 (8)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/antisymmetric-plane-transport.md)。简证如下。在完整双层面上以 \(A\) 为交换两面的匹配矩阵，\(M_t\) 为两点矩阵，随接缝微分有 \(M'_t=M_t A M_t-K_t:A/2\)。这里 \(K_t:A/2\) 对每条无向缝键恰取一次。非负四阶使 \(M_t\) 逐项受以 \(M_0\) 为初值的正预解 \(\bar M_t=M_0(I-t A M_0)^{-1}\) 上盖。两图相减时，逐项的四阶差仍非负，故 \(\Delta M'_t\le\bar M_{J,t}A\Delta M_t+\Delta M_t A\bar M_{J-C,t}\)，右侧两系数非负。两个正预解之差满足相同初值的等式，逐项线性比较后对 \(\frac12\operatorname{tr}(A\Delta M_t)\) 积分，即得上式。这里两边相对于各自的无缝图归一。

每个 \(2k\) 次迹差用望远镜拆开、用逐项正性上盖为 \(2k\operatorname{tr}[(G_\Sigma-G_C)G_\Sigma^{2k-1}]\)。从 (3) 求和 \(z\)，取迹得
\[
 \mathbb E_\Pi\log\frac{W_J(s)}{W_{J-C}(s)}
 \le \frac{4s^2}S g_\Sigma^{\mathsf T}G_\Sigma^2
                  (I-s^2G_\Sigma^2)^{-1}g_\Sigma
 \le \frac{4b^2}{1-b^2}.
\]
结合足迹界与 \(1-e^{-t}\le t\)，在 \(0\le b\le1/2\) 上有
\[
                   \mathbb E_\Pi(1-w_s)\le 4b+4b^2/(1-b^2)\le7b .    \tag{4}
\]

## 同一剂量的实际磁损

先对任意半盒 \(H\) 保留同一非负窗系数。写 \(V=G_H(Y,Y)\)、\(S_H=\sum_{\Sigma}G_H(z,Y)^2\)、\(\lambda_H=\|G_H|_\Sigma\|\)，删站补零。若 \(s\lambda_H<1\)，则
\[
 \frac{sS_H}{1+2s\lambda_H}\ \le\ v_s(H)-V\
                         \le\ \frac{sS_H}{1-s\lambda_H}.              \tag{5}
\]
上界在上节两点的逐项正预解中加入外磁源 \(X\) 的行和列即可。初始面内核为两个 \(G_H|_\Sigma\) 对角块，\(X\) 到两面的初始腿各为 \(g_{H,\Sigma}/\sqrt2\)；匹配 \(A\) 交换两个相等分量。去掉零次项后的二次型恰为 \(s\,g_{H,\Sigma}^{\mathsf T}(I-sG_H|_\Sigma)^{-1}g_{H,\Sigma}\)，所以这里没有额外的因子二。

为证下界，设 \(V>0\)，按 \(f_i f_jG_H(i,j)/V\) 取两枚磁端，抽一份 \(ij\) 源、加一份独立真空，在 \(H\) 中得完整有源根 \(K_*\)，\(N=|K_*\cap\Sigma|\)。[反对称磁根公式 (3) 与两访估计](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/antisymmetric-plane-transport.md)给
\[
 C_s^-(Y,Y)=G_{P_s(H)}(Y_1,Y_1)-G_{P_s(H)}(Y_1,Y_2)
   =V\,E\!\left[e^{-sN} W_{H-K_*}(s)/W_H(s)\right]
   \le V E e^{-sN}.
\]
同层两点 \(G_{P_s(H)}(Y_1,Y_1)\ge V\) 由 GKS，故跨层两点至少 \(V(1-Ee^{-sN})\)。实际 \(v_s(H)\) 是同层与跨层两点之和，从而 \(v_s(H)-V\) 也有这个下盖。一访等式和两访上盖是 \(VE N=S_H\)、\(VE N^2\le2g_{H,\Sigma}^{\mathsf T}(G_H|_\Sigma)g_{H,\Sigma}\le2\lambda_H S_H\)。两者允许磁端和面站重标。用 \(1-e^{-t}\ge t/(1+t)\) 后按 \(sN\) 加权作 Cauchy–Schwarz，得 \(E[1-e^{-sN}]\ge (sEN)^2/(sEN+s^2EN^2)\)。这证明 (5) 的下界。若 \(S_H=0\) 或 \(s=0\)，下界为零；若 \(V=0\)，有效非负窗在 \(H\) 上为空，整式两边均零。[原磁根一访及两访的有限图证明](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/current-encounter.md#两访的精确删簇式)

对 \(J\) 用 (5) 下侧，对 \(J-C\) 用上侧。删图有 \(S_{J-C}\le S\)，谱半径由非负矩阵逐项比较给 \(\lambda_{J-C}\le\lambda\)。因为 \(x_s\ge0\)，当 \(b=s\lambda\le1/2\)，
\[
 x_s(C)\ge \left[x_0(C)-\frac{3r b^2}{(1-b)(1+2b)}\right]_+
          \ge [x_0(C)-3r b^2]_+ .
\]
在 \(\Pi\) 下只出现 \(x_0>0\)；其它分量的正支付可以舍去。用 \((a-d)_+^2/a\ge a-2d\) 及 (4)，得到
\[
 \mu_s(x_s^2)\ge S\mathbb E_\Pi[w_s x_s^2/x_0]
 \ge S[m-7b-6rb^2]\ge S(m-10b).
\]
对 \(0\le b\le\alpha m\) 积分，每单位 \(s\) 至少支付 \(Sm/2\)，上限 \(s\le\beta_c\) 因为 \(\lambda\ge1\)。这即 (1)。[接面正平方分支 (2)–(3)](../../20261205-scale-polyline/work/seam-sign-temperature.md)

## 从一枚边界磁端取得原半盒的平方损失

对任何 \(z\in\Sigma\) 有
\[
 \mathbb E_{00} x_0(C_z)^2\ \ge\ \tfrac18 K(z,Y,Y,Y)^2 .            \tag{6}
\]
使用[实场下的原簇占站式 (8)–(10)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/finite-field-thermal-spectrum.md)。在 \(tY\) 场下，令 \(\Gamma_t(z,u)\) 为截断二点。偶性给 \(G(z,u)-\Gamma_t(z,u)=t^2K(z,u,Y,Y)/2+O(t^4)\)。在其式 (10) 乘回 \(m_t(z)^2\)，除以 \(t^2\)，由 (8) 的有限图展开得到
\[
 \tfrac12G(z,u)K(z,u,Y,Y)
 \le \mathbb E_{00}[x_0(C_z)\mathbf1_{\{u\in C_z\}}]
 \le G(z,u)K(z,u,Y,Y).                                               \tag{7}
\]
若 \(g_z=0\)，右边的 \(K(z,Y,Y,Y)\) 由配对上界也为零。(7) 的上盖另取测试窗为单个 \(\sigma_v\)，其裸磁损正好为 \(\mathbf1_{\{v\in C_z\}}\)，且 \(K(z,u,v,v)=2G(z,v)G(v,u)\)。故三站同簇概率至多 \(2G(z,u)G(u,v)G(v,z)\)，重标亦成立。置 \(H_z=\sum_{u:G(z,u)>0} f_u\mathbf1_{\{u\in C_z\}}/G(z,u)\)，则 \(\mathbb E_{00}H_z^2\le2G(Y,Y)=2\)。有限零场铁磁图上 \(G(z,u)=0\) 表示两站处于不同的正键连通分量，混合累积量 \(K(z,u,Y,Y)\) 也为零，可略去。用 (7) 下侧得 \(\mathbb E[x_0 H_z]\ge K(z,Y,Y,Y)/2\)，Cauchy–Schwarz 给 (6)。

## 同一列上的三条深部磁腿

现在取 \(J\) 为边长 \(L\) 的自由立方体，\(\Sigma\) 是它的一面，母盒是两立方的原镜像接合。也可取固定长宽比、保持下面内区估计的矩形盒。取距每个面均至少 \(\delta L\) 的固定非负光滑窗，有一枚固定比例的正平台。半盒方差归一后
\[
 \max_i f_i\le C_f/(L^3\sqrt h),\qquad
 c_f\sqrt h\le g_u\le C_f\sqrt h\quad(u\in U=\operatorname{supp}f),\qquad h=h_L .
\]
下界使用同一尺度的自由盒内区所有两点 \(G_J(u,i)\ge c h\) 及正平台，上界使用全格行和。整个母盒中同样的内区下盖和归一给 \(G_{P_{\beta_c}}(Y_1,Y_2)\ge c_f\)。[自由盒内点磁腿与反泡图同尺度的证明](../../20261205-scale-polyline/work/interior-transfer.md)

固定任一面站 \(z\)，令 \(a_u=G(z,u)\)。对[有限图固定四源不等式 (2)](../../20261205-four-source-bubble/four-point.md#四个固定源的输入)取 \(w=\mathbf1_U\)，源为 \(z,i,j,k\)。该式写成 \(T\le\sqrt K(\sqrt{D_1}+\sqrt{D_2})\)，其中 \(D_1,D_2\) 是两种配对的二访图。按 \(f_i f_j f_k\) 求和并用 Cauchy–Schwarz 及 \((a+b)^2\le2(a^2+b^2)\)。三枚 \(Y\) 槽相同，每种配对的二访图求和后恰是 \(4\sum_{u,v\in U}a_u g_u g_v^2 G(u,v)^2\)，一访图求和后为 \(\sum_{u\in U}a_u g_u^3\)。因此
\[
 K(z,Y,Y,Y)\ge
 \frac{\big(\sum_{u\in U}a_u g_u^3\big)^2}
 {16\sum_{u,v\in U} a_u g_u g_v^2 G(u,v)^2}
 \ge c_f\frac{h^{3/2}\sum_{u\in U}a_u}{B_{CL}}
 \ge c_f\frac{L^3 h^2}{B_{CL}}g_z .                                  \tag{8}
\]
若 \(g_z=0\) 只取零下界，其余情形分母为正。中间一步用每行 \(\sum_{v\in U}G(u,v)^2\le B_{CL}\)。最后一步用 \(g_z\le(\max f_i)\sum_{u\in U}a_u\)，因此 (8) 对界面边缘的站同样成立。将 (6)、(8) 对面站求和给 \(m\ge c_f\tau_L^2\)。

为统一选尺，写 \(q_n=G_\infty(0,2^n e_1)\)、\(b_n=B_{2^n}\)、\(v_n=8^n q_n^2/b_n\)。上游的壳和与三维泡图增长给 \(\sum_{j\le n}v_j\ge c\log(n+1)-C\)。固定 \(\sqrt8<a<4\)，把每个 \(n\) 指派给 \(a^j q_j\) 在 \(0\le j\le n\) 的最后最大点 \(k\)。此 \(k\) 自身为前缀记录，且
\[
               v_n\le(8/a^2)^{n-k} v_k .
\]
对各 \(k\) 的所有后继求几何级数，记录上的 \(v_k\) 因此承接前缀总和的固定比例。由调和级数，有无穷多个记录满足 \(v_k\ge c'/k\)。写 \(L=2^k\)。在记录上 \(q_{k-j}\le a^j q_k\)，比上游自由盒内区估计要求的 \(6^j\) 更强，因而 \(h_L\asymp q_k\)，\(\tau_L\gtrsim1/\log L\)。固定倍数的泡图 \(B_{CL}\lesssim_C B_L\) 由 MMS 与壳计数。二维面的每个距离壳只含 \(O((2^{-j}L)^2)\) 个站，故 \(a<4\) 给
\[
 \lambda\le\max_{z\in\Sigma}\sum_{u\in\Sigma}G_J(z,u)
 \le C L^2 q_k\sum_{j=0}^k(a/4)^j\le C L^2h_L .
\]
面站本身给的常数可由末个壳吸收。这次记录指派使面行和及反泡下界落在同一列。[上游壳和与原自由尺度](../../20261205-four-source-bubble/four-point.md#选尺及证明)

最后对原母盒的 \(G_{P_{\beta_c}}(Y_1,Y_2)\) 在左半 \(J\) 用 Simon–Lieb 割面上盖。令 \(g'_z=G_{P_{\beta_c}}(\theta z,Y_2)\)，则
\[
      c_f\le G_{P_{\beta_c}}(Y_1,Y_2)
        \le C_{\beta_c}\sum_{z\in\Sigma}g_z g'_z
        \le C_{\beta_c}\sqrt{S}\,\bigg(\sum_{z\in\Sigma}(g'_z)^2\bigg)^{1/2}.
\]
\(z\) 到窗支撑有固定比例距离，MMS 和记录上的固定倍距估计给 \(g'_z\le C_f\sqrt h\)。故 \(S\ge c_f/(L^2h_L)\)，\(r\ge c_f/(L^2h_L)^2\)。与 (1)、(6)、(8) 合并即得 (2)。这里没有假设自由表面有统一有限的面磁化率，也没有将给深窗两站同簇取权的普通分量换作首次磁损取权。

在两枚三角形、两条镜像缝键的图上，[有理数核对](check_seam.py)逐个面站验证了 (6)。另外在三个满足 \(\lambda\log h\le m/20\) 的有理数 \(h=e^s\) 上，保留全部标记分量计算 \(\mu_s(x_s^2)\)，逐一验证了式 (1) 证明所用的下界 \(Sm/2\)。
