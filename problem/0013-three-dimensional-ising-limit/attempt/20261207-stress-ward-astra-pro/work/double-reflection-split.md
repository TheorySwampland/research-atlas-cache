# 双反射给四次通量分裂项的两阶格差

取原临界最近邻 Ising 的无限自由态，\(a=1/R\)，\(A_R^2=R^3\chi_R\)，\(u_R=\chi_R/A_R\)，\(F_f=A_R^{-1}\sum_y f(ay)\sigma_y\)。两枚固定的光滑紧支磁源 \(f,g\) 相隔正的宏观距离。以下的通量和用有界应变直接对格点求和，已经包含原得分的 \(R/2\) Ward 归一化。

对[无迹投影 (5)](shear-projection.md)中的标准四次通量，两个外源接到不同累积量块的全部 \(3|1\) 项，在无迹投影后总计为
\[
                      O(R^3a^2u_R^2)=O(\chi_R/R^2).                 \tag{1}
\]
同一界适用于双线性无迹通量的两个交叉配对。粗红外界给沿全部尺度的 \(O(1)\)；沿 \(\chi_R/R^2\to0\) 的尺度得到绝对 \(o(1)\)。这里估的是把原体项和已固定的散度合并**以后**的通量，原四次体项各族中的大分裂项仍按[固定近根下的族内抵消](fixed-root-cancellation.md)处理。

## 一枚外源的双反射比较

固定锚点 \(x=0\)，其余锚点由平移得到。对不同轴 \(i,j\)，以 \(\theta_1\) 交换坐标 \(i,j\)，以 \(\theta_2\) 将这两个坐标换为 \((-y_j,-y_i)\)。两镜垂直，其群 \(H\) 有四元。记字符为 \(\gamma=(\gamma_1,\gamma_2)\in\mathbf F_2^2\)，投影 \(P_\gamma=|H|^{-1}\sum_h\gamma(h)h\)，其中 \(\gamma(\theta_\ell)=(-1)^{\gamma_\ell}\)。取正腔 \(y_i>|y_j|\)，\(u=e_i\)。对支撑于星 \(\{0,\pm e_i,\pm e_j,\pm e_k\}\) 的固定自旋翻转奇多项式 \(L\) 有
\[
 \begin{split}
 |\langle (P_\gamma L)\sigma_y\rangle|&\le C_L K_\gamma(u,y)
       \quad (y_i\ge |y_j|),\\
 K_\gamma(u,y)&=\langle(P_\gamma\sigma_u)(P_\gamma\sigma_y)\rangle
      =\tfrac14\sum_{h\in H}\gamma(h)G(y-hu)\ \ge0 .                 \tag{2}
 \end{split}
\]
特别地，光滑磁源在任一相同宏观紧集内的锚点一致满足
\[
          |\langle (P_\gamma L)_x F_f\rangle|
                         \le C_{f,L}\,a^{\gamma_1+\gamma_2}u_R.      \tag{3}
\]

**(2) 的局部换端。** 在双镜对称的有限自由盒中，每一轨道在闭腔取一代表。写 \(X_\alpha=P_\alpha\sigma\)。四站轨道要么只激活一色且幅度为一，要么四色幅度均为 \(1/2\)。把 \(11\) 色统一变号后，四色型轨道的四个符号乘积为 \(+1\)。二站轨道只激活一色，一站轨道只激活 \(00\)。两端取同腔代表后，每个最近邻边轨道的作用量为 \(m\beta_c\sum_\alpha X_\alpha(v)X_\alpha(w)\)，\(m\) 是原键数。两道镜的法向格坐标每步最多变化一，因此边不会跳过镜面。这个正权分解及其有限局部换端的先例见[双镜磁剪切](https://github.com/TheorySwampland/ising-model-cache/blob/6f168062cc88dcb2f5d594d99ee2066e2114be95/research/critical-3d-ising-yang-mills-transfer/work/shear-magnetic-return.md)。

给定幅度型，将每条活跃同色键作高温奇偶展开，边权为 \(\cosh J\,(\tanh J)^\omega\)，\(\omega=0,1\)，\(J=m\beta_c |X_\alpha(v)X_\alpha(w)|\)。对每站允许的符号求和，带标记分子是非负和。在纯色站，入射边与标记的总奇偶须为零。在四色站允许总奇偶向量属于 \(\{0000,1111\}\)。分母对所有分子相同。特别是两个同色标记给 \(K_\gamma\ge0\)；原来统一变号的两个因子相消。

将 \(P_\gamma L\) 展成单色槽的单项式。每一项的槽数为奇数，颜色的字符和为 \(\gamma\)。若 \(b\in\mathbf F_2^4\) 记录四色槽的奇偶数，则 \(b=e_\gamma\bmod\langle1111\rangle\)，因为“槽数奇偶、两个字符坐标”这三个独立线性条件的核由 \(1111\) 生成。外部 \(\sigma_y\) 可投影到同一个字符。取展开系数绝对值后，只需逐项将近端的全部标记送到 \(u\)。

对本题星形支撑，只需改变 \(u,u+e_k,u-e_k\) 三个四站轨道，令它们都为四色型。原来活跃的颜色全部保留，新活跃边的初始奇偶置零。四枚横向邻点都属于 \(u\) 的轨道；中心和 \(\pm e_k\) 在两镜交线上，所带标记只能是 \(00\) 色。把中心标记沿 \(0,u\) 移动，把 \(\pm e_k\) 的标记沿 \(\pm e_k,u\pm e_k,u\) 移动，路径上相应颜色边的奇偶翻转。去掉旧近端标记，在 \(u\) 放一枚 \(\gamma\) 标记。纯色站原奇偶约束比四色站更强；在 \(u\) 余下的奇偶为 \(0\) 或 \(1111\)，故新图可行，外端标记原样保留。这也覆盖外端碰到改动窗口的情况。改动区域固定，非零 \(J\) 介于 \(\beta_c/4\) 和 \(4\beta_c\) 之间，符号求和的站因子、幅度、边权之比和逆像数均有统一界。与两标记分子比较即可得 (2)。先作有限盒比较，再取自由耗尽，得到其中的平移不变二点公式。

**(3) 的光滑权。** 在相对于锚点的格坐标 \(z\) 中取 \(n_1=z_i-z_j,\ n_2=z_i+z_j\)。外源在腔中只留下 \(P_\gamma f\)。沿两条垂直法线作差分积分给
\[
       |P_\gamma f(a(x+z))|
         \le C_f\prod_{\ell:\gamma_\ell=1} a n_\ell(z)
                     \quad (n_1,n_2\ge0).
\]
用径向光滑紧支权 \(\psi(az)\) 截断右边，使其在所需各反射支撑上等于一。所得 \(W_\gamma(z)=C_f\psi(az)\prod_{\gamma_\ell=1}a n_\ell(z)\) 在闭腔非负，在全格具有字符 \(\gamma\)。按轨道大小求和，(2) 将绝对值之和上盖为 \(\sum_z K_\gamma(u,z)W_\gamma(z)\)。将 \(G(z-hu)\) 的移位移到 \(W_\gamma\)。有一枚奇字符时作一次格差；两枚时四点 \(u,\theta_1u,\theta_2u,\theta_1\theta_2u\) 是平行四边形顶点，交错和是两个固定步长的混合格差。因此权的上界为 \(Ca^{\gamma_1+\gamma_2}\)。支撑在 \(O(R)\) 盒，二点质量至多 \(C\chi_R\)（盒比较），除以 \(A_R\) 即得 (3)。用光滑多项式上盖保留了两阶差分所需的正则性。

## 四次分裂项

记 \(I_i=\{\pm e_j,\pm e_k\}\)，\(Q_i=:\!\prod_{s\in I_i}\sigma_{x+s}\!:\)，\(W_P=:\!\prod_{p\in P}\sigma_{x+p}\!:\)。所有系数都是原态的累积量。\(Q_i\) 对两外源的精确响应为一个六点累积量，加上
\[
 S_i(f,g)=\sum_{s\in I_i}
    \langle W_{I_i\setminus\{s\}}F_f\rangle\,
    \langle\sigma_{x+s}F_g\rangle+(f\leftrightarrow g).             \tag{4}
\]
两道镜各自都将 \(I_i\) 送到 \(I_j\)。在群同时作用于两件局部算符、保持磁源固定时，\(S_i-S_j\) 恰为 \(S_i\) 的 \(11\) 投影乘二。投影后，两条**分别取期望**的外腿只能带下列有序字符：
\[
             (00,11),\quad(11,00),\quad(10,01),\quad(01,10).
\]
(3) 给每一乘积 \(Ca^2u_R^2\)，包括三槽腿为 \(11\) 的情形。故 \(|S_i-S_j|\le Ca^2u_R^2\) 逐锚点成立。这说明第二个格距如何由同一条腿承担，或分落在两条腿上。不可直接对共同期望中的两枚外源作这种乘法。

## 双线性配对与余下的连通系数

取[原键通量 (1)](shear-projection.md)的 \(J_i^q/2\)。可先对立方群作张量平均：将原有向边流随格对称搬运，反向边换号并换到其正向锚点，同时按向量规则变换 \(q\)，最后取平均。每一份的后向散度都是同一个原双线性得分，因为这个得分按向量协变，故此步在每一格点保持散度。再平均入边和出边，得到中心化双线性 \(L_i^q(x)=\sum_{s,t}\ell_{iq}(s,t)\sigma_{x+s}\sigma_{x+t}\)，包含原系数 \(1/2\)。它在格点反演下为偶；对角分量互为置换，非对角分量在相应坐标反射下为奇。[对称剪切代表元](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/compact-symmetric-shear.md)给出了非对角分量的显式面元式。

每个交叉配对由两个单腿轮廓 \(V_f(ax+as)V_g(ax+at)\) 构成，再加 \(f,g\) 互换，其中 \(V_f(\xi)=A_R^{-1}\sum_zG(z)f(\xi+az)\)。在所需宏观紧集上，\(V_f\) 及其前两阶导数均为 \(O(u_R)\)。在 \(ax\) 展开两腿。常数项在无迹分量中消失，因 \(\sum_{s,t}\ell_{iq}(s,t)\) 是立方不变的二阶张量。一次项在每个分量内因反演消失。固定偏移的二阶余项为 \(O(a^2u_R^2)\)。这里无需对两条共处一个累积量的磁腿作光滑性假设。

具体地，令 \(E_{iq}=\partial_i v_q-\delta_{iq}\operatorname{div}v/3\)。取固定紧支光滑无散度 \(v\)，或取[双翼检验](shear-projection.md)中带非零接触的 \(v=h e_1\)。第二种情形的标量项按坐标互换在格上消去。中心化双线性流时，以及将四、六次修正的中心应变换为 \(\partial_q v_q\) 时，误差用全局部偶响应支付，总计 \(o(1)\)，见同文 (5)。六次修正是格点标量。现在只余
\[
 \begin{split}
 {\cal D}_R[v]={}&{\cal C}_R[v]
   +\sum_{x,i,q} E_{iq}(ax)\sum_{s,t}\ell_{iq}(s,t)
                    \kappa_4(\sigma_{x+s},\sigma_{x+t},F_f,F_g)\\
 &+t_4\sum_{x,q}E_{qq}(ax)\,
          \kappa_6((\sigma_{x+s})_{s\in I_q},F_f,F_g)
       +O(\chi_R/R^2)+o(1).                                        \tag{5}
 \end{split}
\]
这里 \({\cal C}_R[v]=\sum_q[\langle F_{D_{q,a}(v_q f)}F_g\rangle+\langle F_f F_{D_{q,a}(v_q g)}\rangle]\)，\(D_{q,a}\) 为中心差分。\(t_4\) 与[标准体项 (2)](folded-bulk.md)完全相同。由 \(d_x^q=\sigma_{x-e_q}-\sigma_{x+e_q}\)，该一阶矩系数是 \(-\tfrac14\sum_{|I|=3}b_I\)。[原系数 (3)](reflected-split.md) 中六项 \(\alpha\) 和四项 \(\gamma\) 之和至少为 \(3C^2S^2-2CS^3>0\)，故 \(t_4<0\)。对角权点态无迹，可用 \(Q_q-\sum_jQ_j/3=\sum_j(Q_q-Q_j)/3\)；(4) 的逐点界正好适用。应变紧支内至多 \(O(R^3)\) 个锚点，给出 (1)。

Ising cache 在同一精确模型的[伸缩对数红外估计 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/6f168062cc88dcb2f5d594d99ee2066e2114be95/research/critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)中报告 \(\chi_R/R^2\le C_\zeta\exp[-c_\zeta(\log R)^\zeta]\)，\(0<\zeta<1/3\)。这里只需比值趋零；该仓库的[状态记录](https://github.com/TheorySwampland/ising-model-cache/blob/44f72c23089c2549d3640db83075ee4fb706f925/research/critical-3d-ising-lorentzian/output/status.md)将定性结论和伸缩对数界均列为待独立复核。采用这一研究输入，(5) 的全部乘积项在绝对 Ward 尺度为 \(o(1)\)。双反射证明本身给出 (1)。即使采用该输入，仍须证明 (5) 的两个**全连通带符号和之和**等于 \(-{\cal C}_R[v]+o(1)\)。原接触在所构造的尺度上有固定正的绝对值下界，逐项小量的论证不能代替这个系数匹配。
